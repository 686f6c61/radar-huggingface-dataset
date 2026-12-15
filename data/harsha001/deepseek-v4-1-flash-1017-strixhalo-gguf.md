# Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF es una cuantización GGUF de muy bajo bit (1,73-1,75 bits por parámetro) del modelo DeepSeek-V4.1-Flash-1017, una arquitectura MoE de DeepSeek, preparada por el usuario Harsha001 para ejecutarse íntegramente en un único AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. El modelo base ha sido modificado para eliminar rechazos (uncensored/abliteration) y se distribuye en dos builds con poda de expertos (312 o 320 de 384 expertos por capa) y una tabla Engram de 110,6 GB que permanece en SSD y se lee bajo demanda.

La relevancia de este repositorio radica en que demuestra que un MoE de gran escala puede caber en hardware de consumo con memoria unificada mediante una combinación de poda de expertos guiada por la puntuación REAP, cuantización de importancia (imatrix) y formatos propietarios ROCmIQ/GSQ-RCO. El repositorio ocupa 875 GB en total, pero cada build individual ronda los 215 GB, de los cuales solo unos 97,3 GiB se cargan en memoria de GPU. Incluye además un drafter de decodificación especulativa (DStrix) de 4,8 a 14,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), con tabla Engram externa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (objetivo declarado, 64K) |
| Tipos de cuantizacion | IQ1_S_ROCMIQ (1,73 bit), IQ1_M (1,75 bit), IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX, IQ4_NL (Engram), Q8_0 (resto) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards por build; shard 4 es la tabla Engram) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un MoE de DeepSeek con 384 expertos por capa. Esta cuantización aplica poda de expertos por capa usando la puntuación REAP calculada sobre el modelo completo: el build recomendado conserva 312 expertos (96,4 % del peso de enrutamiento) y el alternativo 320. Los expertos se cuantizan desde los pesos nativos MXFP4 con una matriz de importancia (imatrix) calibrada con texto de agentes y código. El resto de tensores se mantiene en Q8_0 y la tabla Engram en IQ4_NL.

La variante uncensored procede de los pesos completos de Infatoshi (edición de rechazos de pqhaz en capas de atención, expertos sin cambios) o de los expertos GSQ-RCO de ISTA-DASLab con la edición de rechazos de AtomicChat aplicada a 82 tensores (salida de atención, down de expertos compartidos y valor Engram). El drafter DStrix deriva del drafter DSpark de DeepSeek (3 capas MTP) y se cuantiza con escalas de tensor ROCmFPX e imatrix recogida durante decodificación especulativa real. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), con planificación extensa antes de responder.
- Generación de código y tareas agénticas, según la calibración de la imatrix (texto de agentes y código).
- Decodificación especulativa mediante el drafter DStrix (3 capas MTP), con aceptación de tokens borrador del 55,5-56,1 % y unos 2,65 tokens por pasada del modelo principal.
- Comportamiento uncensored: rechazos reducidos del 98 % al 3 % en JailbreakBench y del 8,4 % al 0 % en XSTest (medido en el build IQ1_M-E320).
- Capacidad matemática: GSM8K 196/200 en el build IQ1_M-E320.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en un único equipo Strix Halo: el modelo cabe en 97,3 GiB de memoria unificada con contexto de 64K, lo que permite ejecutar un MoE grande sin clúster ni GPU dedicada, a cambio de mantener la tabla Engram en NVMe.
- Asistente de código en local: la imatrix se calibró con texto de código y agentes, y el modelo mantiene GSM8K 196/200, por lo que es adecuado para generación y revisión de código en entornos sin conexión.
- Investigación sobre cuantización extrema: los builds documentan KL divergence (0,524-0,550 frente al modelo completo) y perplejidad (3,43-3,54 frente a 2,28), lo que los convierte en referencia para estudiar el impacto de 1,7 bits en MoE.
- Evaluación de decodificación especulativa: el drafter DStrix permite medir aceptación de tokens y throughput en hardware AMD con ROCmFPX, con instrucciones de benchmark (llama-bench pp512/tg128).
- Despliegue de modelos sin filtros de rechazo para investigación de seguridad: los datos de JailbreakBench y XSTest permiten estudiar el efecto de la abliteración en modelos MoE.
- Servidor de inferencia compatible con endpoints: el repositorio está etiquetado como endpoints_compatible y se ejecuta con llama-server de ROCmFPX, lo que facilita integrarlo en pipelines locales.
- Pruebas de contexto largo: con 64K tokens de ventana y la tabla Engram en SSD, es útil para experimentar con recuperación de información en documentos extensos en hardware de consumo.

## Benchmarks y rendimiento

Calidad frente al modelo completo (wikitext-2, 32 chunks de 2048 tokens, CPU; menor KL divergence es mejor):

| Build | KL divergence | Mismo token top | Perplejidad |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0,524 ± 0,006 | 78,4 % | 3,43 |
| IQ1_M-E320 | 0,550 ± 0,006 | 77,7 % | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Otras métricas del build IQ1_M-E320: JailbreakBench rechazos 98 % a 3 %, XSTest 8,4 % a 0 %, KL divergence 0,012 respecto al build regular, GSM8K 196/200. Drafter DStrix con IQ1_S_ROCMIQ-E312 (6 prompts fijos, greedy, CPU): aceptación de 55,5-56,1 % frente al 56,0 % del drafter original, unos 2,65 tokens por pasada.

## Requisitos de hardware

- VRAM/memoria unificada: 97,3 GiB para el modelo principal; unos 102 GiB con el drafter IQ2_XXS (4,4 GiB adicionales). La tabla Engram (110,6 GB) se lee desde SSD con `-lm mmap`.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada. No se indican GPUs NVIDIA recomendadas.
- Cabe en GPU de consumo: sí, en Strix Halo con 128 GB; requiere configurar en BIOS o AMD Software el máximo de memoria gráfica (unos 100-102 GiB) o elevar el límite GTT en Linux.
- Despliegue: fork ROCmFPX de llama.cpp (upstream no soporta DeepSeek-V4.1), con Vulkan activado (`-DGGML_VULKAN=ON`), llama-server, llama-cli y llama-bench. Los tipos ROCmIQ funcionan en CPU pero lentamente.
- Almacenamiento: NVMe rápido obligatorio para la tabla Engram; descarga de unos 215 GB por build.
- Latencia y throughput: no se han publicado mediciones en Strix Halo; el autor solicita a la comunidad resultados de llama-bench pp512/tg128.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF (este) | no disponible (MoE, 312-320 de 384 expertos por capa) | 64K | MIT | GGUF, Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de los valores de KL divergence y perplejidad citados.

## Limitaciones y advertencias

- La cuantización a 1,73-1,75 bits degrada la calidad: perplejidad 3,43-3,54 frente a 2,28 del modelo completo y KL divergence de 0,52-0,55.
- La poda de expertos descarta 64-72 de 384 expertos por capa, lo que puede afectar a dominios poco representados en la calibración.
- Es un modelo uncensored: los rechazos se han reducido deliberadamente, con implicaciones legales y de seguridad en producción.
- El autor no ha medido rechazos en el build IQ1_S_ROCMIQ-E312; los datos de JailbreakBench/XSTest corresponden al build IQ1_M-E320.
- Con thinking activado, el modelo puede planificar largamente antes de responder a peticiones que el original rechazaría; requiere mayor presupuesto de tokens o menor esfuerzo.
- Requiere un fork no oficial de llama.cpp (ROCmFPX) y tipos de cuantización propietarios; upstream no soporta DeepSeek-V4.1.
- Sin `-lm mmap`, el runtime carga la tabla Engram completa en RAM y no cabe en GPU integrada.
- Los builds no se han probado todavía en un Strix Halo real; el rendimiento en hardware es desconocido.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia MIT, pero el modelo base y las variantes de las que deriva pueden tener condiciones adicionales no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint nuevo mencionado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Infatoshi: https://huggingface.co/Infatoshi/DeepSeek-V4.1-Flash-1017-MXFP4-uncensored
- Variante pqhaz: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Variante ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Variante AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Discusiones del repositorio relacionado: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF/discussions
- Papers citados en tags: arxiv:2604.18556, arxiv:2605.00649
