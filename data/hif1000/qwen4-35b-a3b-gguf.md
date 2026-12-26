# hif1000/qwen4-35b-a3b-gguf

## Resumen

El repositorio `hif1000/qwen4-35b-a3b-gguf` contiene cuantizaciones en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, un modelo Mixture of Experts (MoE) de ~35B parámetros totales y ~3B activos (según su denominación A3B), orientado a generación de texto y con licencia Apache 2.0. La particularidad del repositorio es que las cuantizaciones no son GGUF estándar de llama.cpp, sino del formato propietario **Shifter** (SQ2 a SQ8), del paper arXiv:2611.33080, que el autor publica junto con pesos MTP para decodificación especulativa y una tabla de lookup de "Engram" que se mantiene en RAM de host o en disco.

El desarrollador del repo es el usuario `hif1000`, y las cuantizaciones parten de las decisiones por tensor publicadas por Unsloth (Qwen4-35B-A3B-GGUF), mapeando formatos Q a SQ e IQ a SIQ y ajustando los pesos en el andamiaje de Shifter. El uso previsto es la inferencia en una única GPU NVIDIA con el motor Shifter, que explota operaciones de matriz nativas en GPU para el prefill y permite limitar la RAM gestionada por el motor (por ejemplo, `--ram-limit-gib 24`).

El interés de esta publicación para la comunidad es triple: ofrece variantes desde SQ2_K_XL (~15 GiB sin Engram) hasta SQ8 (~35 GiB sin Engram) con datos explícitos de KL y top-1 frente a BF16 sobre WikiText-2, incluye decodificación especulativa con pesos MTP, y muestra que los GGUF de Qwen4 aún no son cargables con llama.cpp estándar. Las descargas acumuladas son 2.250.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) — según la denominación A3B del modelo base; detalles de la arquitectura no disponibles en la información proporcionada |
| Parámetros totales | ~35B (según el nombre del modelo base; alcance del recuento sin verificar) |
| Parámetros activos | ~3B (según la denominación A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Shifter GGUF: SQ2_K_XL, SQ3_K_XL, SQ4_K_S, SQ4_K_XL, SQ5_K_XL, SQ6_K_XL, SQ8 |
| Idiomas soportados | no disponible (la etiqueta de idiomas no está publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con formato Shifter (no compatible con llama.cpp estándar); incluye pesos MTP (draft) y tabla Engram |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, es una arquitectura Mixture of Experts de tipo transformer con aproximadamente 35B parámetros totales y ~3B activos por token, según se desprende del identificador del modelo. La model card del repositorio no detalla el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO. Los pesos incluyen un módulo MTP (Multi-Token Prediction) que se emplea como borrador para decodificación especulativa, y una componente denominada "Engram" que consiste en una tabla de lookup con sus escalas; según el autor, Engram permanece en la memoria RAM del host o en disco y no forma parte del conjunto de pesos principal (backbone).

Las cuantizaciones de este repositorio son obra de Shifter: un esquema de cuantización que, según sus autores, "ajusta pesos compactos para preservar las predicciones del modelo original y reconstruye operandos enteros para un prefill rápido con operaciones de matriz nativas en GPU". El repositorio parte de las decisiones de cuantización por tensor de Unsloth (mapeo Qx→SQx, IQx→SIQx), y el autor declara haber usado prompts de las trazas de ExLlamaV3 como datos de calibración. Las variantes disponibles excluyen Engram y tienen los siguientes tamaños: SQ2_K_XL 15,13 GiB; SQ3_K_XL 18,26 GiB; SQ4_K_S 21,29 GiB; SQ4_K_XL 23,03 GiB; SQ5_K_XL 25,98 GiB; SQ6_K_XL 28,22 GiB; SQ8 35,26 GiB. Con la tabla Engram incluida, los tamaños del archivo descargado van de 26,15 GiB (SQ2_K_XL) a 54,63 GiB (SQ8).

El motor de inferencia recomendado es Shifter, instalable con `pip install shifter-launcher`, con ejemplos como `shifter serve hif1000/qwen4-35b-a3b-gguf:SQ3_K_XL --ram-limit-gib 24 --engram-backing file`. La model card advierte explícitamente que llama.cpp estándar todavía no puede cargar estos archivos.

## Capacidades

- Generación de texto conversacional en inglés (el pipeline declarado es `text-generation` y la etiqueta `conversational` está presente).
- Razonamiento de múltiples pasos por su condición de modelo MoE grande (~35B totales).
- Decodificación especulativa nativa en el formato: los archivos incluyen pesos MTP y una "proposal shortlist".
- Ejecución sobre una única GPU NVIDIA con el motor Shifter.
- Soporte de respaldo de Engram en RAM de host o en disco, lo que reduce el requisito de VRAM a cambio de latencia.
- Límite configurable de RAM gestionada por el motor (`--ram-limit-gib`).
- Tool calling / function calling: no documentado en la información disponible.
- Modalidades de visión, audio o "thinking mode": no documentadas en la información disponible.

## Casos de uso

- **Servicio de chat conversacional en una GPU de 24 GiB**: con la variante SQ3_K_XL (~18,26 GiB de backbone, 29,29 GiB de descarga incluyendo Engram) y `--engram-backing file`, el motor Shifter cabe en memoria de GPU y host de un equipo con una única tarjeta de 24 GiB, gestionando la conversación con `shifter serve`. Es adecuado porque la cuantización SQ3_K_XL conserva un 89,93% de top-1 frente a BF16 con KL de 0,06351.
- **Prototipado de agentes multi-paso**: gracias a los pesos MTP incluidos, la decodificación especulativa acelera fases de generación con múltiples llamadas al modelo, típicas de pipelines de agente donde el coste por token es dominante.
- **RAG interno con equipos de datos pequeños**: la tabla Engram (entre 11,03 GiB y 19,37 GiB según variante) se puede ubicar en disco (`--engram-backing file`) para liberar VRAM, permitiendo cargar el modelo en máquinas con 24 GiB de RAM+VRAM totales configurando el límite con `--ram-limit-gib 24`.
- **Evaluación de técnicas de cuantización para investigación**: el repositorio publica KL y top-1 sobre las primeras 100 ventanas de test de WikiText-2 frente a BF16, lo que permite comparar Shifter con Unsloth (por ejemplo, SQ4_K_S 0,04630 KL vs UD-Q4_K_S 0,05627 KL). Es útil como banco de pruebas reproducible de cuantización.
- **Despliegue en infraestructura con GPU NVIDIA homogénea**: al apoyarse en operaciones de matriz enteras nativas en GPU para el prefill, encaja en flotas con una sola tarjeta por instancia y no en despliegues multi-GPU o CPU-only.
- **Sistemas de generación de código y documentación técnica en inglés**: el modelo base Qwen4-35B-A3B está orientado a text-generation conversacional y el repositorio mantiene la etiqueta `endpoints_compatible`, de modo que puede conectarse a clientes compatibles con la API de endpoints de Hugging Face.

## Benchmarks y rendimiento

La model card publica métricas de calidad de cuantización medidas sobre las primeras 100 ventanas de test de WikiText-2 (KL y top-1 frente a BF16):

| Variante Shifter | Tamaño sin Engram (GiB) | KL ↓ | Top-1 ↑ | Variante Unsloth | Tamaño sin Engram (GiB) | KL ↓ | Top-1 ↑ |
|---|---:|---:|---:|---|---:|---:|---:|
| SQ2_K_XL | 15,13 | 0,09928 | 87,68% | UD-Q2_K_XL | 15,05 | 0,11789 | 86,02% |
| SQ3_K_XL | 18,26 | 0,06351 | 89,93% | UD-Q3_K_XL | 18,03 | 0,06989 | 89,37% |
| SQ4_K_S | 21,29 | 0,04630 | 91,28% | UD-Q4_K_S | 21,10 | 0,05627 | 90,46% |
| SQ4_K_XL | 23,03 | 0,038427 | 92,102% | UD-Q4_K_XL | 23,02 | 0,046872 | 91,329% |
| SQ5_K_XL | 25,98 | 0,028033 | 93,471% | UD-Q5_K_XL | 25,93 | 0,034823 | 92,682% |
| SQ6_K_XL | 28,22 | 0,025145 | 93,800% | UD-Q6_K_XL | 28,36 | 0,031116 | 93,020% |
| SQ8 | 35,26 | 0,021738 | 94,243% | Q8_0 | 35,61 | 0,029312 | 93,176% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada (backbone, excluyendo Engram, token embedding, MTP y pesos de visión):** entre 15,13 GiB (SQ2_K_XL) y 35,26 GiB (SQ8); la model card advierte que el uso real de VRAM depende de la colocación de pesos, la caché KV y el espacio de trabajo, por lo que estas cifras son un mínimo orientativo.
- **Memoria complementaria de Engram:** entre 11,03 GiB (SQ2/SQ3/SQ4_K_XL) y 19,37 GiB (SQ6_K_XL y SQ8), residente en RAM de host o en disco (`--engram-backing file`).
- **Descarga total:** de 26,15 GiB (SQ2_K_XL) a 54,63 GiB (SQ8).
- **GPU recomendadas:** no especificadas en la información disponible; en la práctica, SQ2_K_XL y SQ3_K_XL caben orientativamente en tarjetas de 24 GiB (RTX 4090, RTX 3090, L4 de 24 GiB), SQ4_K_S/SQ4_K_XL en 24 a 32 GiB, y SQ5 a SQ8 requieren 32 GiB o más (A100 40/80 GiB, H100, RTX 5090).
- **Consumer GPU:** sí es viable con las variantes SQ2_K_XL y SQ3_K_XL en GPUs de 24 GiB siempre que se ubique Engram en disco y se acote la RAM del motor con `--ram-limit-gib`.
- **Opciones de despliegue:** exclusivamente Shifter (`pip install shifter-launcher`, `shifter serve ...`). llama.cpp estándar no puede cargar estos archivos. No se documentan vLLM, TGI, Ollama ni transformers.
- **Latencia y throughput:** no disponibles. La model card menciona decodificación especulativa mediante pesos MTP y prefill acelerado mediante operaciones de matriz enteras en GPU, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KL / top-1 WT-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hif1000/qwen4-35b-a3b-gguf (SQ4_K_XL) | ~35B totales / ~3B activos | no disponible | 0,038427 / 92,102% | Apache 2.0 | GGUF Shifter, requiere Shifter |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | ~35B totales / ~3B activos | no disponible | 0,046872 / 91,329% | Apache 2.0 | GGUF estándar/compatible |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | no disponible | BF16 de referencia | Apache 2.0 | Pesos originales BF16 |

Según los datos de la model card, las variantes Shifter presentan un KL menor y un top-1 mayor que las variantes Unsloth equivalentes a igualdad aproximada de tamaño, aunque exigen un motor específico. No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad del formato:** estos GGUF no se cargan con llama.cpp estándar; el require Shifter es obligatorio. Esto excluye Ollama, LM Studio y la mayoría de servidores que integren llama.cpp sin apoyo de Shifter.
- **Idiomas:** no hay idiomas publicados en el repositorio; la documentación solo menciona inglés de forma implícita. No se pueden asumir capacidades multilingües verificadas.
- **Sesgos y alucinaciones:** no hay documentación sobre sesgos ni sobre tasas de alucinación en la información disponible. Se recomienda tratar las salidas como cualquier modelo generativo sin datos de evaluación de seguridad.
- **Licencia:** Apache 2.0, permisiva para uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen4-35B-A3B y las condiciones de Shifter (motor de terceros) antes de producción.
- **Tamaño del repo:** 291,6 GiB totales, lo que implica un coste significativo de almacenamiento y ancho de banda para descargar varias variantes; en condicionales de descarga, seleccionar archivo único de cuantización.
- **Datos no verificados:** el alcance del recuento de parámetros no está verificado según la propia ficha de Hugging Face; el número de parámetros activos (~3B) se infiere de la denominación A3B.
- **Cifras de calidad parciales:** las métricas de KL y top-1 se calculan solo con las primeras 100 ventanas de test de WikiText-2, por lo que pueden no reflejar rendimiento en otras tareas (código, matemáticas, multilingüe).
- **MTP y decodificación especulativa:** su disponibilidad se declara en la model card, pero no se documentan tasas de aceptación ni aceleración medidas; el beneficio real en producción debe validarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hif1000/qwen4-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Shifter: https://github.com/yufenghuang/shifter
- Paper de Shifter Quantization: https://arxiv.org/abs/2611.33080
- Referencia de datos de calibración (ExLlamaV3): https://huggingface.co/turboderp/Qwen3.8-27B-exl3
