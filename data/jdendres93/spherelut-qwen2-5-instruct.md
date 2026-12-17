# jdendres93/SphereLUT-Qwen2.5-Instruct

## Resumen

SphereLUT-Qwen2.5-Instruct es un conjunto de checkpoints pre-cuantizados en formato propietario `.slm` v1 derivados de Qwen/Qwen2.5-7B-Instruct y Qwen/Qwen2.5-0.5B-Instruct, publicados por jdendres93 (Jordan D. Endres) para el runtime SphereLUT v2.1.0, un motor de inferencia en C++20 sin dependencias de Python que implementa una cuantizacion de red de retículos mediante tablas de consulta algebraicas Kerdock K(4) (sin multiplicaciones en la decodificacion).

El checkpoint principal codifica el modelo de 7B a 2,5625 bits por dimension (bpd) con 5 etapas K(4) y entrenamiento con cuantizacion consciente (QAT), ocupando 4,05 GiB; el checkpoint borrador de 0,5B usa 8 etapas K(4) y destilacion del 7B, con 0,70 GiB. La propuesta es relevante por su enfoque poco habitual: en lugar de cuantizacion escalar o de bloques tipo GGUF, usa cuantizacion vectorial sobre reticulos con decodificacion por LUT, lo que permite decodificacion especulativa exacta y decodificacion restringida por gramatica (JSON-Schema y CRANE) a nivel de runtime.

El proyecto incluye 26 pruebas formales en Lean 4.36.0, binarios precompilados para Windows/Linux x64, soporte CUDA `sm_89` y AVX-512 en Zen 5, y un servidor HTTP compatible con la API de OpenAI con tool calling. La licencia de los checkpoints es Apache-2.0, heredada de los modelos base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) cuantizado con red de reticulos Kerdock K(4) y decodificacion por LUT |
| Parametros totales | 7B (checkpoint principal derivado de Qwen2.5-7B-Instruct); 0,5B (checkpoint borrador derivado de Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el runtime reporta 2.771 tokens reutilizados en `--prefix-cache` en pruebas de 4 turnos |
| Tipos de cuantizacion | `5x K(4)` QAT a 2,5625 bpd (7B, 4,05 GiB); `8x K(4)` destilado a 4,0625 bpd (0,5B, 0,70 GiB) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | `.slm` v1 (formato propietario del runtime SphereLUT, con cabecera de verificacion SHA-256 embebida) |

## Arquitectura y entrenamiento

Los checkpoints derivan de Qwen2.5-7B-Instruct y Qwen2.5-0.5B-Instruct, arquitecturas transformer densas de la familia Qwen2.5. Sobre esos pesos se aplica una cuantizacion vectorial por reticulos basada en el codigo algebraico Kerdock K(4): cada bloque de pesos se representa mediante indices en una tabla de consulta (lookup table) con estructura algebraica, lo que permite decodificar sin operaciones de multiplicacion (`0-mul`). El checkpoint de 7B usa 5 etapas K(4) con QAT (cuantizacion consciente del entrenamiento) hasta 2,5625 bpd; el de 0,5B usa 8 etapas K(4) a 4,0625 bpd y fue destilado a partir del 7B-Instruct para servir como modelo borrador en decodificacion especulativa.

Segun la model card, los checkpoints incorporan cabeceras SHA-256 verificables, codebooks K(4) congelados con deriva nula (`0.0` drift) y paridad densa-vs-empaquetada nula en la capa 0, e indices `lm_head` con `OptLR32 1.0b` MIPS. El runtime asociado implementa decodificacion especulativa emparejada exacta (`--draft-k 2`), prefill fusionado con WMMA, cache de prefijo sin VRAM (`--prefix-cache`) y decodificacion restringida por gramatica mediante Byte-DFA Canonical-BPE para JSON-Schema y Natural-EOS CRANE. El proyecto incluye 26 pruebas formales en Lean 4.36.0 sobre el runtime. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, heredadas de Qwen2.5-Instruct.
- Razonamiento y matematicas: 83,93% en GSM8K segun la model card.
- Seguimiento de instrucciones: 65,06% en IFEval Strict.
- Tool calling y function calling compatibles con la API de OpenAI (`tools`, `tool_choice`, `parallel_tool_calls`).
- Decodificacion restringida por esquema JSON (JSON-Schema Byte-DFA) y modo CRANE de EOS natural.
- Decodificacion especulativa emparejada con el checkpoint borrador de 0,5B.
- Cache de prefijo sin VRAM para reducir el TTFT en conversaciones multi-turno.
- Modo agente con razonamiento multi-paso orientado a llamadas a herramientas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets) y la cache de prefijo reduce el TTFT un 28,78x en turnos sucesivos (de 1.907,8 ms a 66,3 ms sobre 2.771 tokens reutilizados), lo que mejora la latencia percibida en chats largos.
- Generacion de codigo y llamadas a funciones en produccion: con 100% de cumplimiento de esquema de herramientas y 93,75% de exactitud en tool calling, es adecuado para pipelines que requieren salidas JSON estrictas validadas por esquema, como agentes de CI/CD o automatizacion de tareas.
- Extraccion estructurada de datos: la decodificacion restringida por JSON-Schema garantiza salidas conformes a un esquema definido, util para parsear documentos o formularios en pipelines ETL.
- Asistentes locales en estaciones de trabajo: el checkpoint principal ocupa 4,05 GiB y, junto al borrador de 0,70 GiB, cabe en menos de 4,50 GiB de VRAM combinada, lo que permite desplegarlo en GPUs de consumo como la RTX 4070 Ti SUPER.
- Servidores de agentes con latencia baja: el runtime expone un servidor HTTP compatible con OpenAI con decodificacion especulativa, alcanzando 384,71 tok/s en tool calling con `B=1` en la RTX 4070 Ti SUPER.
- Evaluacion e investigacion en cuantizacion: el formato `.slm` y las pruebas formales en Lean 4 permiten estudiar cuantizacion por reticulos y verificar propiedades del runtime en entornos academicos.
- Despliegue en CPU de alto rendimiento: la ruta AVX-512 para Zen 5 y el fallback escalar C++20 permiten ejecutar el modelo sin GPU en servidores x64 modernos.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 4070 Ti SUPER, `B=1`, 5 repeticiones en reposo, 0 discrepancias greedy):

| Engine | GSM8K (1.319) | IFEval Strict (541) | Tools Schema (64) | Tools Exact (64) | CRANE (64) | 50-Schema JSON (50) | Tool-Calling B=1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Qwen2.5-7B-Instruct (ref.) | 91,13% | 72,64% | 96,88% | 92,19% | 6,2% -> 100,0% | 78,00% | — |
| SphereLUT v2.1 (5x K(4) + borrador 0.5B) | 83,93% | 65,06% | 100,00% | 93,75% | 0,0% -> 96,9% | 100,00% | 384,71 tok/s (2,562x) |
| llama.cpp i1-IQ2_XS (2,30 GiB) | 76,57% | 63,96% | 92,19% | 81,25% | 3,1% -> 71,9% | 100,00% | 187,51 tok/s |
| llama.cpp i1-Q2_K (2,81 GiB) | 86,50% | 70,24% | 92,19% | 90,62% | 1,6% -> 100,0% | 100,00% | 176,24 tok/s |
| llama.cpp i1-Q4_K_M (4,36 GiB) | 90,75% | 73,20% | 90,62% | 84,38% | 14,1% -> 100,0% | 100,00% | 123,00 tok/s |

Velocidades adicionales reportadas en RTX 4070 Ti SUPER: 213,22 tok/s en ChatML libre (1,484x frente a 143,65 tok/s sin especulacion), 248,98 tok/s en JSON+CRANE (1,605x), y reduccion de TTFT de 28,78x con `--prefix-cache` en 4 turnos. El checkpoint de 0,5B reporta 69,33% de acuerdo top-1 con el 7B-Instruct.

## Requisitos de hardware

- VRAM estimada: 4,05 GiB para el checkpoint principal de 7B y 0,70 GiB para el borrador de 0,5B; combinados, menos de 4,50 GiB.
- GPU recomendadas: NVIDIA `sm_89` (RTX 4070 Ti SUPER es la plataforma de referencia); otras GPUs CUDA compatibles no se detallan en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs con al menos ~4,5 GiB de VRAM libre del rango `sm_89`.
- Opciones de despliegue: runtime SphereLUT v2.1.0 con binarios precompilados para Windows/Linux x64, backend CUDA o AVX-512 (Zen 5) con fallback escalar C++20; servidor HTTP compatible con OpenAI (`--serve`). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 384,71 tok/s en tool calling con `B=1` en RTX 4070 Ti SUPER; TTFT de 66,3 ms tras cache de prefijo en un escenario de 4 turnos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SphereLUT-Qwen2.5-Instruct (7B, 5x K(4)) | 7B | no disponible | 83,93% | Apache-2.0 | Hugging Face + runtime SphereLUT |
| Qwen2.5-7B-Instruct (BF16) | 7B | no disponible en la informacion | 91,13% | Apache-2.0 | Hugging Face |
| llama.cpp i1-Q4_K_M (Qwen2.5-7B) | 7B | no disponible | 90,75% | Apache-2.0 (derivado) | GGUF, llama.cpp |
| llama.cpp i1-Q2_K (Qwen2.5-7B) | 7B | no disponible | 86,50% | Apache-2.0 (derivado) | GGUF, llama.cpp |

Frente a las cuantizaciones GGUF de llama.cpp, SphereLUT sacrifica algo de calidad en GSM8K (83,93% frente a 86,50% de Q2_K y 90,75% de Q4_K_M) y en IFEval, pero obtiene mejor cumplimiento de esquema de herramientas (100% frente a 90,62-92,19%) y mayor velocidad en tool calling (384,71 tok/s frente a 123-187 tok/s), ademas de decodificacion restringida por gramatica integrada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2.5, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B; la decodificacion restringida por esquema reduce errores de formato, no de contenido.
- Idioma: solo ingles segun la etiqueta de la model card; el rendimiento en castellano no esta evaluado.
- Licencia: Apache-2.0 permite uso comercial, pero el runtime SphereLUT se distribuye bajo MIT OR Apache-2.0 y los checkpoints dependen de ese runtime propietario para su formato `.slm`.
- Dependencia de plataforma: el formato `.slm` v1 no es compatible con ecosistemas estandar como llama.cpp, vLLM o Transformers; requiere el runtime SphereLUT v2.1.0.
- Hardware: la ruta CUDA esta limitada a `sm_89`; en otras arquitecturas solo se menciona AVX-512 (Zen 5) o el fallback escalar, sin datos de rendimiento.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el proyecto es de autor individual; conviene validar el rendimiento en el caso de uso propio antes de produccion.
- Longitud de contexto: no se especifica en la model card; no asumir la ventana nativa de Qwen2.5 sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5-Instruct
- Checkpoints base: https://huggingface.co/jdendres93/SphereLUT-Qwen2.5
- Repositorio del runtime: https://github.com/inSeas0n/SphereLUT
- Releases v2.1.0: https://github.com/inSeas0n/SphereLUT/releases/tag/v2.1.0
- Preprint tecnico: https://jordanendres.com/papers/spherelut.pdf
- Benchmarks interactivos: https://jordanendres.com/spherelut
- DOI Zenodo v2.1.0: https://doi.org/10.5281/zenodo.25315005
- DOI Zenodo concepto: https://doi.org/10.5281/zenodo.25168960
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base borrador: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- ORCID del autor: https://orcid.org/0009-0007-1081-324X
