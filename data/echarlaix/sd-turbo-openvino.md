# echarlaix/sd-turbo-openvino

## Resumen

`echarlaix/sd-turbo-openvino` es una exportación a formato OpenVINO del modelo de difusión texto-a-imagen `stabilityai/sd-turbo`, realizada por el usuario echarlaix mediante `optimum-intel` y el espacio de exportación `openvino-export`. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos pensada para acelerar la inferencia en hardware Intel (CPU, iGPU y NPU) aprovechando el runtime OpenVINO en lugar de PyTorch nativo.

El modelo base, SD-Turbo, es un modelo de difusión latente derivado de Stable Diffusion 2.1 mediante destilación adversarial, capaz de generar imágenes en uno o pocos pasos de inferencia (típicamente 1-4 pasos), lo que reduce drásticamente la latencia frente a los 20-50 pasos habituales de los modelos SD clásicos. Esta exportación conserva esa característica y la combina con las optimizaciones de OpenVINO.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue (formato alternativo de pesos) más que de un modelo con identidad propia. Resulta útil para quien quiera ejecutar SD-Turbo en entornos Intel sin GPU dedicada, pero no aporta capacidades nuevas respecto al modelo original. El repositorio ocupa 5,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion latente (UNet + VAE + text encoder CLIP), exportada a OpenVINO IR |
| Parametros totales | no disponible (heredados de SD-Turbo; el repo pesa 5,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (text-to-image; limite del tokenizer CLIP, 77 tokens) |
| Tipos de cuantizacion | no disponible en la model card; OpenVINO admite FP32, FP16 e INT8 via NNCF, pero esta exportacion no especifica el tipo |
| Idiomas soportados | no disponibles (el prompt se procesa con el text encoder CLIP de SD 2.1, predominantemente ingles) |
| Licencia | no disponible en la model card (el modelo base SD-Turbo se distribuye bajo licencia no comercial, pero debe verificarse) |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel) |

## Arquitectura y entrenamiento

Esta exportación no entrena nada: convierte los pesos de `stabilityai/sd-turbo` a representación intermedia de OpenVINO (IR) mediante `optimum-intel`. SD-Turbo, el modelo de origen, es un modelo de difusión latente destilado de Stable Diffusion 2.1 con una técnica de destilación adversarial que permite generar imágenes coherentes en un único paso de inferencia, manteniendo la estructura UNet + VAE + text encoder CLIP del pipeline original.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el número de tokens o imágenes vistas, ni sobre si hubo ajuste por preferencias. La innovación técnica relevante aquí es doble: por un lado, la destilación a pocos pasos del modelo base; por otro, la exportación a OpenVINO, que permite ejecutar el pipeline con `OVDiffusionPipeline` sobre CPU, iGPU o NPU Intel sin depender de CUDA.

## Capacidades

- Generación de imágenes a partir de prompts de texto en uno o pocos pasos de inferencia.
- Pipeline `text-to-image` estándar de difusión (compatible con `OVDiffusionPipeline` de optimum-intel).
- Ejecución en hardware Intel sin GPU dedicada (CPU, iGPU, NPU) gracias al runtime OpenVINO.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales de entrada.
- Capacidad multilingüe no documentada; el text encoder CLIP de SD 2.1 está optimizado para inglés.

## Casos de uso

- Prototipado rápido de generación de imágenes en portátiles con CPU Intel: al ejecutarse sobre OpenVINO, permite probar prompts sin GPU dedicada, con latencias bajas gracias a la inferencia en pocos pasos.
- Generación de ilustraciones y assets en pipelines de diseño internos: se puede integrar en scripts Python que llamen a `OVDiffusionPipeline.from_pretrained` para producir variaciones de imágenes a partir de descripciones textuales.
- Despliegue en dispositivos edge con NPU Intel: la exportación a OpenVINO IR facilita ejecutar el modelo en equipos de bajo consumo donde PyTorch con CUDA no está disponible.
- Generación de imágenes por lotes en servidores sin GPU: al correr en CPU con OpenVINO, se pueden procesar colas de prompts en máquinas estándar de centro de datos.
- Pruebas de concepto de aplicaciones creativas (moodboards, storyboards): la generación en 1-4 pasos permite iterar rápidamente sobre variaciones de una idea visual.
- Benchmarking de rendimiento OpenVINO frente a PyTorch: sirve como referencia para medir la aceleración que aporta el runtime de Intel en tareas de difusión.
- Integración en demos educativas: el código de carga es mínimo y no requiere configuración de CUDA, lo que simplifica talleres y tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 5,2 GB, lo que orienta a un consumo de memoria en torno a esa cifra en FP32/FP16, reducible con cuantización INT8 (no documentada en esta exportación).
- GPU recomendadas: al ser una exportación OpenVINO, el objetivo principal es CPU, iGPU y NPU Intel; no se documentan requisitos de GPU NVIDIA.
- Cabe en hardware consumer: sí, en equipos con CPU Intel modernos y suficiente RAM (orientativamente 8-16 GB de memoria del sistema), aunque el dato exacto no está disponible.
- Opciones de despliegue: `optimum-intel` con `OVDiffusionPipeline`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son runtimes para LLM, no para difusión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| echarlaix/sd-turbo-openvino | no disponible (repo 5,2 GB) | no aplica | no disponible | no disponible | Hugging Face |
| stabilityai/sd-turbo | no disponible | no aplica | generación en 1-4 pasos | no comercial (verificar) | Hugging Face |
| stabilityai/sdxl-turbo | no disponible | no aplica | generación en 1-4 pasos, mayor resolución | no comercial (verificar) | Hugging Face |
| runwayml/stable-diffusion-v1-5 | no disponible | no aplica | 20-50 pasos típicos | CreativeML OpenRAIL-M | Hugging Face |

La comparación es aproximada: no se dispone de cifras de parámetros ni de benchmarks en la información proporcionada para ninguno de los modelos listados.

## Limitaciones y advertencias

- Es un artefacto de exportación, no un modelo con identidad propia; sus capacidades son exactamente las de SD-Turbo.
- La licencia no está indicada en la model card; el modelo base SD-Turbo tiene restricciones de uso comercial, por lo que debe verificarse antes de cualquier despliegue en producción.
- No se documenta el tipo de cuantización aplicada en la exportación, lo que impide estimar con precisión la pérdida de calidad frente al modelo original.
- El text encoder CLIP de SD 2.1 está orientado a inglés; el rendimiento con prompts en castellano puede degradarse.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes, con artefactos anatómicos o texto ilegible.
- Sesgos heredados del dataset de entrenamiento del modelo base, no documentados en esta ficha.
- Sin descargas ni validación comunitaria registrada, lo que reduce la confianza sobre su comportamiento en producción.
- No apto para tareas de razonamiento, código, agentes ni tool calling.

## Enlaces

- [Hugging Face: echarlaix/sd-turbo-openvino](https://huggingface.co/echarlaix/sd-turbo-openvino)
- [Modelo base: stabilityai/sd-turbo](https://huggingface.co/stabilityai/sd-turbo)
- [optimum-intel (repositorio)](https://github.com/huggingface/optimum-intel)
- [Espacio de exportación openvino-export](https://huggingface.co/spaces/echarlaix/openvino-export)
