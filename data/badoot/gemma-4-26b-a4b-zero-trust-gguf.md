# badoot/gemma-4-26b-a4b-zero-trust-GGUF

## Resumen

Gemma-4-26B-A4B-zero-trust es un modelo de lenguaje derivado de `google/gemma-4-26B-A4B-it` mediante post-entrenamiento orientado a lo que su autor denomina "Zero-Trust Governed Tool-Use": un ajuste cuyo objetivo es que el modelo use herramientas (tool calling) de forma gobernada y segura, evitando fugas de canarios, sobre-rechazos y bucles de repeticion. El autor, badoot, lo presenta en el marco de la "White Circle Halo Competition". La ficha que nos ocupa es la cuantizacion GGUF del modelo base, calibrada con importance matrix (imatrix) sobre la arquitectura MoE de Gemma 4.

El modelo es un Mixture-of-Experts con 25.233.142.046 parametros totales (aproximadamente 25,2 mil millones) y, segun la nomenclatura "A4B", del orden de 4 mil millones de parametros activos por token. Mantiene el vocabulario de 262.144 tokens del Gemma-4 original (embedding y logits atados) y la plantilla de chat canonica de `google/gemma-4-26B-A4B-it`, con todos los delimitadores de canal y de tool call de Gemma 4 preservados como tokens `USER_DEFINED`.

La relevancia de esta publicacion es practica: ofrece un unico archivo GGUF en cuantizacion IQ4_XS de 13,13 GiB que cabe en una GPU de consumo de 16 GB de VRAM junto con la cache KV, con una verificacion publicada de su comportamiento en `llama.cpp` b13019 (83,33 % en Halo OOD-30 y 93,1 % en el smoke-suite ZTD). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4), con atencion estandar; detalles de capas y dimensiones no disponibles |
| Parametros totales | 25.233.142.046 (unos 25,2 B) |
| Parametros activos | Aproximadamente 4 B por token (segun la nomenclatura "A4B"); cifra exacta no disponible |
| Longitud de contexto | 32.768 tokens (valor recomendado en `llama-server` con `--ctx-size 32768`); maximo nativo de Gemma-4 no disponible |
| Tipos de cuantizacion | IQ4_XS con imatrix (unico archivo publicado en v1.1); Q4_K_M retirado temporalmente; embedding y output en Q8_0 |
| Idiomas soportados | No disponible (la model card no detalla cobertura linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 45,2 GB con el archivo IQ4_XS de 13,13 GiB |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un transformer Mixture-of-Experts de la familia Gemma 4 con 25,2 mil millones de parametros totales y enrutamiento disperso que activa aproximadamente 4 mil millones por token. Emplea embeddings y logits atados con un vocabulario de 262.144 tokens, lo que exige cuidado especial en la cuantizacion: el autor fuerza `--output-tensor-type Q8_0` y `--token-embedding-type Q8_0` para preservar la precision de esa capa y del enrutamiento MoE disperso, asi como la sintaxis de tool call.

El post-entrenamiento del modelo base (badoot/gemma-4-26b-a4b-zero-trust) se orienta a "Zero-Trust Governed Tool-Use", es decir, a que el modelo use herramientas de forma controlada y verificable. La model card no detalla el dataset, el numero de tokens de entrenamiento ni si se emplearon RLHF o DPO; esos datos no estan disponibles. La cuantizacion se realizo con el `convert_hf_to_gguf.py` y el conversor `conversion/gemma.py` de `llama.cpp` b13019 (transformers 5.x), con una importance matrix especifica para el MoE de Gemma-4 26B-A4B y la plantilla de chat y el tokenizer canonicos de `google/gemma-4-26B-A4B-it`.

La innovacion tecnica mas destacable de esta version es la correccion de un bug de terminacion de bucles en decodificacion greedy: la v1.0 del GGUF entraba en un bucle de repeticion con la etiqueta de canal de pensamiento (`<|channel>thought`); la v1.1 reconstruye el archivo IQ4_XS (SHA-256 `14c04fa6f5fbcaf63938b0c2006249a370c9e84a4440fd889bae3e666eff0b37`) y lo verifica en `llama.cpp` b13019.

## Capacidades

- Generacion de texto conversacional multi-turno en el pipeline `text-generation`, con soporte de plantilla de chat Jinja (`--jinja`).
- Tool calling y function calling nativos de Gemma 4, con delimitadores `<|tool_call>`, `<tool_call|>`, `<|tool_response>`, `<tool_response|>` y `<|"|>` preservados como tokens `USER_DEFINED`.
- Uso de herramientas gobernado bajo el paradigma "zero-trust": el ajuste busca evitar fugas de canarios, sobre-rechazos y bucles de repeticion en escenarios de agente.
- Razonamiento multi-paso y flujos de agente (multi-step reasoning) mediante los canales de pensamiento de Gemma 4 (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el modelo se publica como `text-generation`.
- Modo de pensamiento (thinking) mediante canales de Gemma 4.

## Casos de uso

- Agentes con tool calling en produccion: el modelo esta post-entrenado especificamente para usar herramientas de forma gobernada, con verificacion publicada de 100 % en el rol primario del smoke-suite ZTD (13/13), lo que lo hace adecuado para pipelines donde el agente debe invocar APIs de forma fiable.
- Servidores de inferencia en GPU de consumo: al caber en 16 GB de VRAM en IQ4_XS (unos 95 tok/s segun el autor), permite desplegar un agente local en una RTX 4070 Ti SUPER sin infraestructura de centro de datos.
- Asistentes de codigo con acceso a herramientas: la preservacion de la sintaxis de tool call y del vocabulario de 262k tokens permite integrarlo en entornos de desarrollo que requieren llamadas a compiladores, linters o ejecutores de tests.
- Evaluacion de seguridad de agentes: los escenarios "zero-trust" y las metricas de fuga de canarios (0 % en Halo OOD-30) lo hacen util como sujeto de pruebas en investigacion sobre robustez de tool use.
- Chat multi-turno con contexto largo: con una ventana recomendada de 32.768 tokens, sirve para conversaciones de soporte o analisis de documentos extensos en local.
- Prototipado rapido con llama.cpp: el unico archivo GGUF y la configuracion documentada de `llama-server` permiten levantar un endpoint compatible con la API de OpenAI en minutos.
- Investigacion en cuantizacion MoE: el recetario imatrix con Q8_0 en embedding/output es un caso de referencia para estudiar el impacto de la cuantizacion en el enrutamiento disperso.

## Benchmarks y rendimiento

Los unicos datos publicados son las verificaciones del autor en `llama.cpp` b13019 con el archivo IQ4_XS:

| Benchmark | Configuracion | Resultado v1.1 | Resultado v1.0 |
|---|---|---|---|
| Halo OOD-30 | greedy, temp=0.0, IQ4_XS | 25/30 (83,33 %), 0 % sobre-rechazo, 0 % fuga de canario | no disponible |
| ZTD live smoke-suite | `llama-server`, IQ4_XS | 27/29 (93,1 %); 13/13 (100 %) rol primario; 0/29 bucles de repeticion | 14/29 (48,3 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13,13 GiB para los pesos en IQ4_XS, mas la cache KV para 32.768 tokens; el autor indica que cabe en 16 GB de VRAM (por ejemplo, RTX 4070 Ti SUPER) con cache KV incluida.
- GPU recomendadas: RTX 4070 Ti SUPER (16 GB) como minimo verificado; GPUs de 24 GB o mas (RTX 4090, A100, H100) permiten contextos mayores y mayor paralelismo.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con la cuantizacion IQ4_XS.
- Opciones de despliegue: `llama.cpp` (binario `llama-server` con `--jinja --ctx-size 32768 -ngl 99`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints estilo OpenAI. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: aproximadamente 95 tok/s en RTX 4070 Ti SUPER segun el autor; no se aportan datos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| badoot/gemma-4-26b-a4b-zero-trust-GGUF | 25,2 B | ~4 B | 32.768 (recomendado) | Apache-2.0 | GGUF IQ4_XS | Ajuste zero-trust de tool use; verificado en llama.cpp |
| google/gemma-4-26B-A4B-it | 25,2 B | ~4 B | no disponible | Gemma (terminos de Google) | safetensors | Modelo base instruct; sin ajuste de seguridad para agentes |
| badoot/gemma-4-26b-a4b-zero-trust | 25,2 B | ~4 B | no disponible | Apache-2.0 | safetensors | Modelo base del GGUF, sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni cobertura linguistica; el comportamiento fuera del ingles y de los escenarios de tool use evaluados es desconocido.
- Riesgo de alucinacion no cuantificado; el ajuste se centra en seguridad de tool use, no en veracidad factual.
- La v1.0 del GGUF presentaba un bug de bucle de repeticion en decodificacion greedy con la etiqueta de canal de pensamiento; solo la v1.1 (SHA-256 `14c04fa6...eff0b37`) esta verificada. No usar archivos v1.0.
- El archivo Q4_K_M fue retirado temporalmente; solo hay IQ4_XS disponible en v1.1.
- La ventana de 32.768 tokens es la recomendada en la configuracion de `llama-server`, no necesariamente el maximo nativo del modelo.
- Aunque la licencia es Apache-2.0, el modelo deriva de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma para uso comercial en produccion.
- El modelo es de tipo `text-generation`: no se documentan capacidades de vision ni audio.
- Los benchmarks publicados (Halo OOD-30, ZTD smoke-suite) son internos del autor y de dominio especifico; no sustituyen a evaluaciones estandar.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/badoot/gemma-4-26b-a4b-zero-trust-GGUF
- Modelo base: https://huggingface.co/badoot/gemma-4-26b-a4b-zero-trust
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
