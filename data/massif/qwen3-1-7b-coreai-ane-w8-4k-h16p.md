# massif/Qwen3-1.7B-CoreAI-ANE-W8-4K-h16p

## Resumen

`massif/Qwen3-1.7B-CoreAI-ANE-W8-4K-h16p` es una conversión comunitaria de Qwen3-1.7B (modelo base de Qwen, 1.700 millones de parámetros) empaquetada como bundle directamente descargable para Apple Core AI, compilada AOT para el objetivo `h16p` (presumiblemente A17 Pro) con preferencia de ejecución en el Neural Engine (ANE) en lugar de la GPU. La distribuye el usuario de Hugging Face `massif` y no es una publicación oficial ni de Apple ni de Qwen.

El artefacto afronta un problema concreto: llevar un modelo de razonamiento y generación de texto de 1.7B a inferencia local en iOS con `LanguageModelSession`, con proyecciones del transformer cuantizadas a INT8 mediante paletización K-means por tensor (W8), embeddings vinculados cuantizados aparte a INT8, cómputo en FP16 y una caché KV fija en FP16 de 448 MiB a 4K. El límite de contexto declarado es de 4.096 tokens y el bundle incluye 34 funciones compiladas AOT.

Es relevante porque documenta con evidencias reproducibles (validación de carga eager/unload, 120/120 generaciones completadas en un iPhone 15 Pro con iOS 27 build `24A5424a`, y una puerta numérica de fidelidad de cuantización) el camino estático hacia el ANE, frente a las conversiones habituales basadas en GPU dinámica. El repositorio ocupa 3,6 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (modelo base `Qwen/Qwen3-1.7B`), compilado AOT como bundle de Apple Core AI con 34 funciones |
| Parametros totales | 1.700 millones (heredados del modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | 4.096 tokens (caché KV fija en FP16, 448 MiB a 4K) |
| Tipos de cuantizacion | W8 INT8 por tensor con paletizacion K-means para las proyecciones del transformer; embeddings vinculados con cuantizacion INT8 por tensor separada; calculo en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle Apple Core AI: `.aimodel` fuente y artefacto compilado `.aimodelc` / `main-h16p.mlirb` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros. Esta ficha no cubre el entrenamiento original de Qwen3 (no se detallan tokens, composición del dataset ni fases de RLHF/DPO en la información disponible). Lo que documenta el autor es el proceso de conversión y compilación: exportación a `.aimodel` desde una revisión fijada del modelo base, cuantización W8 con una receta congelada y compilación AOT con `coreai-build-3600.83.1` procedente de Xcode 27 Beta 6 (`27A5252f`).

La innovación técnica destacada es la ruta estática hacia el Apple Neural Engine: el artefacto debe sobrevivir a la especialización de formas, al bucketing de prompt/extend, al estado KV mutable, a la compilación AOT, a la especialización por dispositivo y al puente de eventos de Foundation Models. Para el artefacto público anterior, una traza de Core AI Instruments observó 547 intervalos de MPSGraph emparejados con 547 intervalos de Apple Neural Engine Prediction; el autor aclara que no reclama una nueva traza para el binario actual ni una comparación controlada de energía GPU frente a ANE en el mismo dispositivo.

La selección de W8 se hizo mediante una puerta numérica congelada: en el conjunto de retención, coseno medio de logits de 0,996598, coseno mínimo de 0,959625, acuerdo top-1 del 98,37% y delta medio de NLL de 0,003167. Se rechazaron candidatos W4 uniformes y mixtos W4/W8 con cosenos medios entre 0,856886 y 0,981232. El autor indica que estas medidas establecen fidelidad de conversión y no un ranking de benchmarks downstream; la perplejidad completa en WikiText-2 no se declara como completa.

## Capacidades

- Generación de texto autoregresiva en inglés y/u otros idiomas del modelo base (idiomas exactos no disponibles).
- Razonamiento y resolución de problemas heredados de Qwen3-1.7B, incluido el modo de pensamiento del modelo base si se conserva en la conversión (no confirmado explícitamente en la información disponible).
- Ejecución en dispositivo en iOS a través de Apple Core AI y `LanguageModelSession`, con el Neural Engine como cómputo preferido.
- Contexto de hasta 4.096 tokens con caché KV de tamaño fijo.
- Inferencia batch en el marco de Foundation Models (se citan experimentos de generación y throughput en un iPhone 15 Pro).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información proporcionada.

## Casos de uso

- Asistentes de texto 100% en dispositivo en apps de iOS 27: el modelo se invoca mediante `LanguageModelSession` sin llamadas a red, aprovechando la ventana de 4.096 tokens para conversaciones multi-turno moderadas con caché KV fija.
- Resumen y reescritura de notas o correos dentro de una app nativa: el tamaño de 1.7B en W8 y la caché KV de 448 MiB a 4K hacen viable mantener el modelo cargado en un iPhone 15 Pro mientras se procesan documentos cortos.
- Autocompletado y sugerencias en editores móviles: las 34 funciones AOT y la ruta estática hacia el ANE permiten generar continuaciones de texto sin depender de la GPU, con latencias medidas en el experimento Run J del repositorio.
- Clasificación y extracción de información en pipelines locales de iOS: prompts cortos con formato fijo para etiquetado de textos, extracción de campos o filtrado de contenido antes de enviarlo a servicios remotos.
- Prototipado e investigación sobre inferencia en ANE: el bundle sirve como referencia reproducible (identidades SHA-256 de `.aimodel` y `main-h16p.mlirb`, productor `coreai-build-3600.83.1`) para estudiar la especialización de formas, el bucketing y el puente de eventos de Foundation Models.
- Evaluación de fidelidad de cuantización: la evidencia incluida en `evidence/` y en el repositorio de GitHub permite reproducir la puerta numérica W8 frente a alternativas W4 y mixtas en un caso real de conversión para Core AI.
- Pruebas de carga y memoria en dispositivo: el diagnóstico de carga eager registrado (41,93 s de carga, 2.737 MiB de memoria residente pico, 236,97 MiB tras descargar) sirve como referencia para planificar presupuesto de memoria en apps iOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evidencia numérica publicada es la fidelidad de conversión de la cuantización y las mediciones de carga en dispositivo:

| Evaluacion | Coseno medio de logits | Coseno minimo | Acuerdo top-1 | Delta medio NLL |
|---|---:|---:|---:|---:|
| Conjunto de ajuste W8 | 0,997067 | 0,967261 | 98,44% | 0,002985 |
| Retencion congelada W8 | 0,996598 | 0,959625 | 98,37% | 0,003167 |
| Candidatos W4 y mixtos rechazados | 0,856886 - 0,981232 | no disponible | no disponible | no disponible |

| Observacion de carga (iPhone 15 Pro, iOS 27 build 24A5424a) | Resultado |
|---|---:|
| Estado | passed |
| Carga eager | 41,931619875 s |
| Memoria residente pico | 2.737,046875 MiB |
| Memoria residente tras unload | 236,96875 MiB |
| Unload | completed |
| Salida del proceso | 0 |

El experimento Run J registró 120/120 observaciones completadas y 60/60 muestras lógicas emparejadas en tres formas de carga de trabajo, pero los valores concretos de latencia y throughput no aparecen en la información proporcionada.

## Requisitos de hardware

- Dispositivo objetivo declarado: iPhone 15 Pro (A17 Pro) con iOS 27 build `24A5424a`; el objetivo AOT es `h16p`.
- Memoria residente pico medida en carga eager: 2.737,05 MiB; tras unload, 236,97 MiB. La caché KV fija en FP16 ocupa 448 MiB a 4K tokens.
- Tamaño del repositorio: 3,6 GB.
- Cómputo preferido: Apple Neural Engine; no se reclama una comparación controlada de energía ni de velocidad GPU frente a ANE en el mismo dispositivo.
- No se documenta soporte en GPU de escritorio (A100, H100, RTX 4090) ni en GPUs consumer: el artefacto es un bundle Core AI compilado AOT para iOS.
- Opciones de despliegue: Apple Core AI con `LanguageModelSession` en iOS 27; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada (el experimento Run J mide generación y throughput, pero los valores no se incluyen en los datos disponibles).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `massif/Qwen3-1.7B-CoreAI-ANE-W8-4K-h16p` | 1,7B | 4.096 tokens | Bundle Apple Core AI AOT (`.aimodelc`, `h16p`), ANE preferido | Apache 2.0 | Hugging Face, 2 descargas, 2 likes |
| `Qwen/Qwen3-1.7B` (modelo base) | 1,7B | no disponible en esta ficha | Pesos originales de Qwen (no Core AI) | Apache 2.0 | Hugging Face, oficial |
| Conversiones Core AI en `apple/coreai-models` | no disponible | no disponible | Apple Core AI | no disponible | Repositorio de Apple; el autor abrió la issue #116 |
| Artefactos comunitarios adyacentes citados en `RELATED_WORK.md` | no disponible | no disponible | Apple Core AI / GPU dinámica | no disponible | Repositorio del autor; comparación fechada |

La información disponible no incluye cifras de rendimiento de los modelos comparables, por lo que no es posible establecer una comparación cuantitativa de calidad o velocidad.

## Limitaciones y advertencias

- Es una conversión comunitaria: no es una publicación oficial de Apple ni de Qwen. El autor lo indica explícitamente.
- El contexto máximo es de 4.096 tokens; se descarta para tareas que requieran ventanas más largas.
- Los resultados históricos de calidad y de traza ANE corresponden al artefacto público anterior, no al binario actual; la traza de 547/547 intervalos ANE no se vuelve a reclamar para el binario actual.
- El experimento de carga se realizó con un binario distinto del anterior y no aísla si la regresión de compatibilidad previa se debió al sistema operativo o al compilador.
- La cuantización W8 introduce un delta medio de NLL de 0,003167 y un acuerdo top-1 del 98,37% en la puerta de retención; no es una medida de rendimiento en tareas downstream ni de perplejidad completa en WikiText-2.
- No se documenta igualdad de velocidad o energía entre ANE y GPU; no se debe asumir que ANE sea universalmente más rápido.
- Los idiomas soportados no están disponibles en la ficha; no se garantiza un comportamiento multilingüe equivalente al del modelo base.
- La licencia Apache 2.0 se hereda del modelo base, pero la información no detalla condiciones adicionales del bundle compilado.
- Riesgo de alucinación no evaluado en la información proporcionada; no hay benchmarks de seguridad, sesgo o robustez.
- El número de descargas (2) y likes (2) indica un artefacto muy reciente y con validación externa escasa; conviene revisar el repositorio de GitHub y la issue de Apple antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/massif/Qwen3-1.7B-CoreAI-ANE-W8-4K-h16p
- Repositorio de reproducción, tests y app de ejemplo: https://github.com/massif-01/qwen3-1.7b-coreai-ios
- Evidencias y resultados: https://github.com/massif-01/qwen3-1.7b-coreai-ios/tree/main/results
- Comparación con artefactos comunitarios adyacentes: https://github.com/massif-01/qwen3-1.7b-coreai-ios/blob/main/RELATED_WORK.md
- Issue abierta en Apple Core AI Models: https://github.com/apple/coreai-models/issues/116
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Referencia arXiv citada en los tags: arxiv:2612.35585 (no disponible el enlace directo en la información proporcionada)
