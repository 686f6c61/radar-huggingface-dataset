# CanadaApollo6/GLM-5.3-Flash-Uncensored-M3TiS-v2

## Resumen

GLM-5.3-Flash-Uncensored-M3TiS-v2 es un bundle de pesos cuantizados del modelo GLM-5.3-Flash, desarrollado originalmente por Z.AI y distribuido sin filtros por dealignai, que CanadaApollo6 ha reempaquetado para el motor de inferencia M3TiS. El modelo base es un transformer MoE de 320.000 millones de parametros totales con 18.000 millones activos por token, y este bundle lo comprime hasta 98,54 GiB mediante una cuantizacion mixta EXL3 de 3 y 2 bits sobre los expertos enrutados, manteniendo la columna vertebral de texto en BF16 nativo.

La relevancia del paquete es practica: permite ejecutar un modelo de escala 320B en una unica RTX 3090 de 24 GiB combinando VRAM, RAM del host y NVMe mediante el motor M3TiS, con velocidades de 79,66 tok/s en edicion de codigo Rust y 59,49 tok/s en prosa. El checkpoint real en safetensors declara 9.143.958.334 parametros, muy por debajo de los 320B anunciados en la model card, lo que sugiere que solo una fraccion de los tensores se almacena en formato safetensors estandar y el resto vive en el contenedor propietario `M3TISPK2`.

El modelo conserva la licencia MIT del modelo base y hereda la naturaleza "uncensored" del checkpoint intermedio, es decir, sin el alineamiento de seguridad original. Esta pensado para desarrolladores que quieran experimentar con modelos de gran escala en hardware de consumo y para investigadores interesados en tecnicas de cuantizacion extrema y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal KDA y MLA latente |
| Parametros totales | 320.000 millones (declarados); 9.143.958.334 en safetensors estandar |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | EXL3 mixta: 3,0 bpw (30% expertos) y 2,0 bpw (70% expertos); media 2,30 bpw; backbone BF16; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (backbone BF16) y contenedor propietario `M3TISPK2` (`.m3tis`) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura MoE con 42 capas de mezcla de expertos y 288 expertos por capa, lo que suma 12.096 expertos enrutados. La columna vertebral de texto combina 34 capas de atencion lineal KDA (Kernelized Decoupled Attention) con 11 capas de atencion latente MLA e indexadores DSA, ademas de 3 capas MLP densas, routers y expertos compartidos. Incluye hyper-connections y una capa MTP (multi-token prediction) que este bundle elimina, junto con el codificador de vision, para reducir el tamano.

El reempaquetado de CanadaApollo6 aplica una cuantizacion por relevancia: los 3.629 expertos mas utilizados segun el ranking Zipf (30% superior) se mantienen a 3,0 bpw EXL3, mientras que los 8.467 expertos de la cola fria se recuantizan en GPU con beam-Viterbi MCG a 2,0 bpw. El resultado es un contenedor de 81,51 GiB alineado a 4K que reduce un 33% las transferencias desde NVMe. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 128K tokens.
- Generacion y edicion de codigo, verificada en Rust con compilacion y tests (`rustc --test`) en los benchmarks del autor.
- Razonamiento de multiples pasos y soporte de agentes, heredado del modelo base.
- Decodificacion especulativa mediante el drafter DFlash2 de incoai, con tasas de aceptacion del 98,2% al 98,9% en edicion de codigo.
- Cache de prefijos en disco (`M3TISPFX` v2) para reanudar conversaciones largas con TTFT de 0,21 s.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": sin el alineamiento de seguridad del modelo original, lo que elimina rechazos pero tambien salvaguardas.

## Casos de uso

- Edicion de codigo Rust en produccion: el modelo alcanza 79,66 tok/s medianos en edicion de 512 tokens y genera parches que pasan `rustc --test`, por lo que puede integrarse en pipelines de CI/CD para refactorizacion automatizada con verificacion de compilacion.
- Asistente de programacion en estacion de trabajo local: con una RTX 3090, 64 GiB de DDR5 y un NVMe, un desarrollador puede ejecutar un modelo de 320B sin depender de la nube, manteniendo el codigo en local.
- Analisis de repositorios largos: la ventana de 128K tokens y el prefill de 679,91 tok/s permiten procesar archivos completos o documentacion extensa en una sola pasada.
- Generacion de prosa tecnica y documentacion: 59,49 tok/s medianos en decodificacion de prosa lo hacen viable para redactar guias, READMEs y articulos con contexto largo.
- Investigacion en cuantizacion extrema: el bundle sirve como referencia reproducible para estudiar el impacto de 2 y 3 bpw EXL3 en un MoE de gran escala, con verificacion de calidad por logits bit-exactos.
- Experimentacion con decodificacion especulativa: la integracion con DFlash2 y CUDA Graphs permite medir tasas de aceptacion y latencia en hardware de consumo.
- Chat sin filtros para investigacion de seguridad: al ser "uncensored", permite estudiar comportamientos del modelo sin rechazos, siempre con las advertencias eticas correspondientes.

## Benchmarks y rendimiento

Resultados verificados por el autor en una RTX 3090 (24 GiB), Intel i5-13600K, 64 GiB DDR5 y Samsung 990 PRO, con M3TiS y DFlash2:

| Carga de trabajo | Throughput | Verificacion de calidad |
|---|---|---|
| Edicion de codigo Rust (512 tokens, caliente) | 79,66 tok/s mediana (82,46 pico) | Pasa `rustc --test` a 72,36 tok/s |
| Decodificacion de codigo Rust (caliente) | 73,80 tok/s | Compila y pasa 4/4 tests |
| Decodificacion de codigo Rust (frio) | 52,40 a 61,56 tok/s | Misma verificacion |
| Prosa (160 tokens, caliente) | 59,49 tok/s mediana (65,22 pico) | Paridad bit-exacta grafo vs eager |
| Decodificacion serial sin drafter | 42,10 tok/s caliente (35,77 frio) | Baseline |
| Prefill frio a 128K (114.261 tokens) | 679,91 tok/s | Recuperacion exacta de aguja |
| Recarga de prefijo NVMe 128K | 0,21 s TTFT | Logits top-5 bit-exactos |
| Arranque caliente con cache de pesos | 9,58 s (4,62x mas rapido que 44,27 s en frio) | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el bundle esta disenado para 24 GiB (RTX 3090), con unos 18,8 GiB libres tras apps de escritorio; el estado KV a 128K ocupa 1,77 GiB en int8.
- RAM del host: 64 GiB DDR5 recomendados para el tier intermedio del motor M3TiS.
- Almacenamiento: NVMe de consumo (Samsung 990 PRO en las pruebas); el contenedor `.m3tis` ocupa 81,51 GiB y el repo completo 105,8 GiB.
- GPU compatibles: RTX 3090 verificada; no se confirma soporte en otras GPU consumer o profesionales.
- Despliegue: exclusivamente mediante el motor M3TiS (Rust, C++ y CUDA, Apache-2.0); no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia: TTFT de 0,21 s con cache de prefijo; 9,58 s de arranque caliente con cache de pesos.
- Throughput: 79,66 tok/s en codigo, 59,49 tok/s en prosa, 679,91 tok/s en prefill a 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware minimo |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-M3TiS-v2 | 320B totales / 18B activos | 128K | EXL3 2-3 bpw | MIT | RTX 3090 (24 GiB) + 64 GiB RAM |
| GLM-5.3-Flash (base, zai-org) | 320B totales / 18B activos | no disponible | BF16/FP8 | MIT | Multi-GPU de datacenter |
| GLM-5.3-Flash-UNCENSORED-FP8 (dealignai) | 320B totales / 18B activos | no disponible | FP8 | MIT | Multi-GPU de datacenter |
| GLM-5.3-Flash-Uncensored-EXL3-3.0bpw-mcg | 320B totales / 18B activos | no disponible | EXL3 3,0 bpw | MIT | No disponible |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks estandar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El checkpoint es "uncensored": carece del alineamiento de seguridad del modelo original, por lo que puede generar contenido dano, sesgado o ilegal sin rechazo. No apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la ausencia de filtros agrava la posibilidad de afirmaciones erroneas presentadas con confianza.
- Los 9.143.958.334 parametros en safetensors no coinciden con los 320B declarados: parte de los pesos vive en el contenedor propietario `.m3tis`, lo que limita la portabilidad a otros motores.
- Dependencia total del motor M3TiS; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que reduce las opciones de despliegue.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue mas alla del ingles.
- Rendimiento medido en una unica configuracion de hardware (RTX 3090, i5-13600K, 64 GiB DDR5, 990 PRO); los numeros pueden variar en otros equipos.
- La licencia MIT permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El modelo base y el checkpoint intermedio son de 2026; la informacion sobre entrenamiento y evaluacion estandar es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/CanadaApollo6/GLM-5.3-Flash-Uncensored-M3TiS-v2
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint uncensored FP8: https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Motor de inferencia M3TiS: https://github.com/CanadaApollo6/M3TiS
