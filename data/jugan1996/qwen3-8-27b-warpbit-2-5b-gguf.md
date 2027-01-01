# Jugan1996/Qwen3.8-27B-WarpBit-2.5b-GGUF

## Resumen

Qwen3.8-27B-WarpBit-2.5b-GGUF es una cuantizacion ultra agresiva a 2,5 bits por peso (bpw) del modelo denso Qwen3.8-27B, publicada por el usuario Jugan1996 y construida sobre el runtime WarpBit de Lishu-Technologies. Incluye tanto el backbone de lenguaje comprimido (`Qwen3.8-27B-WarpBit-T-2.5b.gguf`, 12,70 GiB) como una torre de vision alineada (`mmproj-Qwen3.8-27B-WarpBit-H-5.5b.gguf`, 308,35 MiB), lo que permite entrada de imagen y texto (pipeline `image-text-to-text`).

El objetivo del release es reducir el peso de un modelo de 27B a un tamano que quepa en GPUs de consumo de 16 GB (con un perfil "desktop-safe" de 12 GB que ocupa 9,96 GiB con vision incluida). La relevancia practica esta en que un modelo denso de 27B con capacidades de razonamiento, matematicas, codigo y vision pueda ejecutarse en RTX 20/30/40/50 y Radeon RX 7000/9000 con CUDA 12.x o ROCm 7.2+.

El release es muy reciente (creado el 1 de enero de 2027) y apenas tiene traccion: 0 descargas y 1 like en Hugging Face. La licencia declarada es Apache-2.0 y el formato de distribucion es GGUF con runtime especifico WarpBit, no un GGUF estandar intemporal de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de lenguaje + torre de vision `mmproj`) |
| Parametros totales | 25,24 mil millones (pesos completos en metadatos del Hub: 25.237.448.608; modelo base etiquetado como 27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WarpBit 2,5 bpw (target): backbone `T-2.5b` y torre de vision `H-5.5b`; no disponible para GGUF K-quants convencionales (Q4_K_M, etc.) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (derivada de la licencia del modelo Qwen original) |
| Formato de pesos | GGUF especifico de WarpBit + `config.json`, `tokenizer.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3.8-27B, un modelo denso de unos 25,24 mil millones de parametros con capacidad de entrada de imagen y texto. La cuantizacion WarpBit comprime los pesos a un objetivo de 2,5 bits por peso, dando un backbone de 12,70 GiB, y acopla una torre de vision comprimida a 5,5 bpw (308,35 MiB) entrenada o ajustada para alinearse con el original en BF16. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF o DPO.

El release enfatiza la eliminacion de caminos lentos silenciosos: el autor reporta `fallback_launches = 0`, `hot_path_mallocs = 0` y una diferencia maxima de recarga de 0,0, lo que sugiere que el runtime WarpBit ejecuta kernels nativos que materializan pesos bajo demanda sin reubicar la carga completa en memoria. La verificacion de la torre de vision mide coincidencia exacta frente a la version BF16 en 4 tareas visuales (4/4 exactos, 98,96% de top-1 medio y KLD medio de 0,00130), lo que da un indicador de fidelidad multimodal tras la compresion.

## Capacidades

- Generacion de texto y razonamiento de uso general (modelo denso de 27B).
- Razonamiento matematico (GSM8K 91,00% con 4-shot en subconjunto de 200).
- Generacion de codigo (HumanEval 75,00% en 0-shot, set completo).
- Comprension multimodal: entrada de imagen y texto, OCR, lectura de graficos de barras, conteo de objetos y relaciones espaciales (verificado frente a BF16 en 4 tareas).
- Capacidad de seguir contextos conversacionales multi-turno (categoria `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Pensamiento/razonamiento de tipo Qwen: no disponible en la informacion proporcionada; no se menciona etiquetas `think` en la model card.

## Casos de uso

- Extraccion de datos estructurados a partir de imagenes: el modelo combina la torre de vision con el backbone para leer tablas, graficos de barras y facturas; la verificacion OCR y de lectura de graficos reportada en la model card indica un desempeno fiel a la version BF16 en esas tareas.
- Analisis de documentos escaneados en un portatil con RTX 3060/4060 de 12 GB: el perfil "desktop-safe" de 9,96 GiB (incluida la torre de vision) permite procesar imagenes y texto por lotes pequenos en GPU de consumo.
- Asistente de codigo en local para autocompletado y explicacion de funciones: un modelo denso de 27B con humanEval 75,00% es util como asistente privado sin enviar codigo a servicios externos.
- Tutoria automatizada de matematicas de nivel de secundaria o bachillerato: 91,00% en GSM8K con 4-shot respalda la generacion de soluciones paso a paso, y el bajo consumo (2,5 bpw) abarata servir a varios usuarios en una sola GPU.
- Prototipado de agentes multimodales en investigacion: la combinacion de razonamiento y vision en una sola pieza permite probar pipelines de tipo "leer captura, razonar, llamar a herramienta" en infraestructura academica con un A100 o incluso un L4.
- Inspeccion automatica de capturas de pantalla y graficos en pipelines de QA: la tarea de lectura de graficos de barras y de relaciones espaciales verificada en la model card se corresponde con casos reales de validacion visual.
- Despliegue en servidores con GPUs L4 (24 GB) para varios flujos concurrentes: con 13,28 GiB de VRAM pico y 12,98 GiB de peso + runtime, se puede atender mas de una peticion pequena si se orquesta bien, aunque el throughput reportado es de flujo unico.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card. GSM8K, HumanEval, ARC-Challenge, GPQA-Diamond y MMLU-Pro medidos en A100-40GB con `lm-evaluation-harness`; la perplejidad en L4.

| Benchmark | Setup | Resultado | Stderr |
|---|---|---|---|
| GSM8K | 4-shot, N=200 | 91,00% | ±2,03% |
| HumanEval | 0-shot, N=164 | 75,00% | ±3,39% |
| ARC-Challenge | 0-shot, N=1172, acc_norm | 55,97% | ±1,45% |
| GPQA-Diamond | 0-shot, N=198 | 47,47% | ±3,56% |
| MMLU-Pro | 5-shot, N=420 | 47,14% | ±2,44% |
| WikiText-2 PPL | 297.047 tokens, L4 | 7,86 | — |
| WikiText-2 PPL | 8 x 2048, L4 | 6,39 | — |

Rendimiento en inferencia medido en NVIDIA L4 (24 GB):

| Metrica | Valor |
|---|---|
| VRAM pico en L4 | 13,28 GiB (12,98 modelo+runtime + 0,30 workspace) |
| Perfil 12 GB con vision | 9,96 GiB (7,85 pesos + 1,56 runtime + 0,55 vision) |
| Decode flujo unico (M=1, CUDA Graph) | 14,76 tok/s (67,75 ms/tok, 68,3% de ancho de banda STREAM) |
| Prefill 512 tokens | 466,5 tok/s (1,10 s) |
| Prefill 2048 tokens | 669,4 tok/s (3,06 s) |

No se han publicado en la informacion disponible comparaciones directas frente a otros modelos con los mismos benchmarks y el mismo protocolo.

## Requisitos de hardware

- VRAM estimada: 13,28 GiB en pico para carga completa en L4; 9,96 GiB en modo "desktop-safe" con torre de vision; 12,98 GiB de pesos + runtime en carga total.
- Cabe en GPU de consumo: si, en RTX 4070/4070 Ti/4080/4090 (16-24 GB), RTX 3060/3070/3080 (12 GB con perfil desktop-safe) y Radeon RX 7000/9000 con ROCm 7.2+.
- GPUs objetivo segun el autor: NVIDIA RTX 20/30/40/50 (CUDA 12.x) y AMD Radeon RX 7000/9000 (ROCm 7.2+). En servidor, A100-40GB y L4-24GB son los entornos de medida.
- No cabe en GPUs de menos de 12 GB ni en GTX 10xx.
- Opciones de despliegue: runtime WarpBit de Lishu-Technologies (obligatorio: los GGUF usan un formato de empaquetado propio, no son GGUF convencionales); no se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: 14,76 tok/s de decode y 466,5-669,4 tok/s de prefill en L4; no se reportan medidas en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-WarpBit-2.5b-GGUF (este) | 25,24B denso | 2,5 bpw WarpBit | no disponible | Apache-2.0 | HF, runtime WarpBit |
| Qwen/Qwen3.8-27B (base) | 27B denso | BF16 original | no disponible | Apache-2.0 | HF |
| MMLU-Pro (referencia del mismo autor) | — | — | — | — | — |

No se dispone en la informacion proporcionada de comparaciones medidas con otros modelos cuantizados de la misma clase (por ejemplo, variantes Q4_K_M o IQ4_XS de Qwen3.8-27B), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce perdida de calidad respecto al modelo en BF16; la model card aporta GSM8K 91,00% y HumanEval 75,00%, pero no presenta la comparativa directa con el BF16 para esos mismos benchmarks.
- MMLU-Pro 47,14% y GPQA-Diamond 47,47% indican un margen amplio de mejora en razonamiento academico avanzado; conviene validar en la tarea concreta antes de desplegar.
- Dependencia fuerte del runtime WarpBit: el checkpoint no es un GGUF estandar y se necesita `libwarpbit_consumer_<arch>.so` de GitHub Releases para ejecutarlo.
- Soporte de hardware limitado a RTX 20/30/40/50 y Radeon RX 7000/9000; no hay soporte CPU ni Apple Silicon indicado.
- Repositorio practicamente sin traccion (0 descargas, 1 like), con autor no afiliado al equipo Qwen y publicacion muy reciente; aplicar cautela en entornos de produccion.
- La licencia Apache-2.0 declarada en el derivado debe verificarse contra la del modelo base Qwen3.8-27B antes de uso comercial; la model card indica que sigue "the original upstream Qwen model license", que puede ser mas restrictiva que Apache-2.0.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto real del derivado; se asumen las del base, que tampoco estan disponibles en este documento.
- Riesgo de alucinacion habitual en modelos de lenguaje sin informacion verificable en la model card sobre mitigaciones especificas.
- Los benchmarks se han medido con subconjuntos fijos (GSM8K N=200, MMLU-Pro N=420), lo que introduce varianza y puede no representar el rendimiento en el conjunto completo.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.8-27B-WarpBit-2.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Matriz de soporte de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE_SUPPORT.md
- Releases del runtime: https://github.com/Lishu-Technologies/WarpBit/releases
- Servicios de adaptacion: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/SERVICES.md
- Aviso legal del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/NOTICE
