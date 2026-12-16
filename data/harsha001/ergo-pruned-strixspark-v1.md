# Harsha001/Ergo-pruned-StrixSpark-v1

## Resumen

Ergo-pruned-StrixSpark-v1 es una versión podada y cuantizada del modelo MoE Amazon-FMR/Ergo (1,1 billones de parámetros, 626 GB en MXFP4), publicada por el usuario Harsha001 como release no oficial. El objetivo es reducir el modelo a 106 GB para que quepa en una única máquina con 128 GB de memoria unificada, como un AMD Strix Halo o un NVIDIA DGX Spark.

La poda se realizó a nivel de expertos: cada capa MoE conserva 100 de sus 256 expertos enrutados (enrutamiento top-8, experto compartido, atención y tokenizador sin cambios), seleccionados exclusivamente por su contribución en datos de código, tool-calling y agentes. Los expertos resultantes se cuantizan a aproximadamente 1,56 bits por peso con imatrix derivada de los mismos datos.

Es relevante ahora porque demuestra la viabilidad de ejecutar un modelo de escala trillonaria en hardware de consumo/prosumer con memoria unificada, a costa de un deterioro severo en conocimiento general. El autor lo etiqueta explícitamente como versión temprana de prueba (V1), orientada a código y agentes, no a asistencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 256 expertos enrutados por capa, top-8, experto compartido |
| Parametros totales | 445.843.999.188 (metadatos del Hub); modelo base de 1,1 billones de parámetros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 16384`) |
| Tipos de cuantizacion | Expertos en IQ1_S y ROCmIQ1_S (formato AMD propietario); atención y experto compartido en Q8_0; embeddings y salida en Q6_K; ~1,56 bits por peso en expertos |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (con Acceptable Use Policy) |
| Formato de pesos | GGUF (3 particiones) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer MoE de 1,1 billones de parámetros con 256 expertos enrutados por capa, enrutamiento top-8 y un experto compartido. Esta versión podada conserva 100 expertos por capa, manteniendo sin cambios la atención, el experto compartido y el tokenizador.

El proceso de construcción fue: conversión del checkpoint MXFP4 a GGUF, recogida de estadísticas de expertos (número de llamadas y tamaño de salida ponderado por la puerta) sobre datos de código y agentes, selección de los 100 expertos con mayor contribución acumulada por capa (criterio que resultó ligeramente mejor que seleccionar por número de llamadas: KL 0,136 frente a 0,130 antes de cuantizar) y cuantización con una importance matrix derivada de los mismos datos. No se realizó fine-tuning ni entrenamiento de seguridad tras la poda.

## Capacidades

- Generación de texto orientada a código y agentes.
- Soporte de tool-calling / function calling (los expertos se seleccionaron con datos de tool use).
- Soporte de flujos agénticos y razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking), visión o audio: no disponible.
- Conocimiento general y factual: muy degradado por diseño (ver limitaciones).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o CLI (por ejemplo, un servidor `llama-server`) para autocompletar, refactorizar y explicar código, aprovechando que los expertos retenidos se eligieron con datos de programación.
- Agentes con tool calling: puede gestionar bucles de agente que llaman a herramientas (shell, APIs, buscadores) en una máquina de 128 GB de memoria unificada, con contexto de hasta 16k tokens según el ejemplo de ejecución.
- Automatización de pipelines CI/CD: generación de parches, revisión de código y ejecución de tareas de mantenimiento en entornos donde no se quiere depender de la nube.
- Desarrollo sobre AMD Strix Halo: con ROCmFPX (rama `ergo`) y el fichero ROCmIQ, se puede ejecutar en portátiles o mini-PC con 128 GB de memoria unificada, útil para prototipado sin GPU dedicada.
- Desarrollo sobre DGX Spark: con llama.cpp stock (soporte Ergo fusionado el 2 de diciembre de 2026), sirve como banco de pruebas para agentes en un dispositivo de escritorio.
- Evaluación e investigación de poda de MoE: el modelo y sus métricas (KL, coincidencia de top token, perplejidad) sirven para estudiar el impacto de podar expertos en modelos de escala trillonaria.

## Benchmarks y rendimiento

Métricas publicadas por el autor frente al modelo completo sin podar sobre el mismo texto:

| Modelo | KL (código / tool use) | Mismo top token (código / tool use) | PPL en texto general (Wikipedia) |
|---|---:|---:|---:|
| Modelo completo | 0 | 100% | 2,06 |
| `Ergo-E100-IQ1_S_ROCMIQ` | 0,203 | 89,6% | 17,6 |
| `Ergo-E100-IQ1_S` | 0,200 | 89,6% | 15,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 106 GB de pesos (3 particiones GGUF); requiere al menos 128 GB de memoria unificada.
- GPU recomendadas: AMD Strix Halo (128 GB) con ROCm o Vulkan y ROCmFPX (rama `ergo`); NVIDIA DGX Spark; NVIDIA, Apple u otras plataformas con 128 GB de memoria unificada usando llama.cpp stock con soporte Ergo.
- En GPU de consumo con menos de 128 GB: no cabe.
- En Strix Halo es necesario elevar el límite de memoria GPU por encima de los 96 GB por defecto (por ejemplo, `amdgpu.gttsize` / `ttm.pages_limit` en Linux).
- Despliegue: `llama-server -m Ergo-E100-IQ1_S-00001-of-00003.gguf -c 16384 -ngl 99 -fa on --jinja` (apuntar a la primera partición; llama.cpp carga las otras dos automáticamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-pruned-StrixSpark-v1 | 445.843.999.188 (100/256 expertos) | no disponible | KL 0,20 en código/tool use; PPL 15,9–17,6 en Wikipedia | amazon-ergo-open-weight-license | Hugging Face (GGUF, 106 GB) |
| Amazon-FMR/Ergo (completo) | 1,1 billones | no disponible | referencia (KL 0, PPL 2,06) | amazon-ergo-open-weight-license | Hugging Face (626 GB en MXFP4) |
| Otros prunes de Ergo | no disponible (168–192 expertos) | no disponible | no disponible | amazon-ergo-open-weight-license | Requieren 200 GB o más |

## Limitaciones y advertencias

- El conocimiento general está gravemente degradado: la perplejidad en Wikipedia pasa de 2,06 a ~16 y una prueba factual simple respondió "The three largest cities in Germany are Berlin, Hamburg, and London". No usar para hechos ni como asistente general.
- Calidad desigual esperada: es una versión temprana de prueba (V1) publicada para recoger feedback; el propio autor advierte que fallará en algunos puntos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: elevado en conocimiento factual por la poda; menor en código y tool use.
- Restricciones de licencia: Amazon Ergo Open-Weights License con Acceptable Use Policy; revisar `LICENSE.md` antes de uso comercial.
- Repositorio no oficial: no es un release de Amazon.
- No se aplicó fine-tuning ni entrenamiento de seguridad tras la poda.
- El fichero ROCmIQ requiere ROCmFPX (rama `ergo`); el IQ1_S estándar requiere llama.cpp con soporte Ergo (fusionado upstream el 2 de diciembre de 2026).
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Ergo-pruned-StrixSpark-v1
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- ROCmFPX (rama `ergo`): https://github.com/HarshaVardhan3002/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (128 GB): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/Harsha001/Ergo-pruned-StrixSpark-v1/blob/main/LICENSE.md
