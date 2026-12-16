# amd/sdxl-turbo_m1.0_npu

## Resumen

`amd/sdxl-turbo_m1.0_npu` es una exportación a ONNX del modelo SDXL Turbo de Stability AI, publicada por AMD y orientada a la inferencia en unidades de procesamiento neuronal (NPU) de sus plataformas. SDXL Turbo es un modelo de difusión texto-a-imagen derivado de SDXL que aplica destilación adversarial por trayectoria (Adversarial Diffusion Distillation, ADD) para generar imágenes en uno o muy pocos pasos de denoising, en lugar de los 20-50 pasos habituales de SDXL base. El resultado es una reducción drástica de la latencia de generación manteniendo una calidad visual razonable.

La relevancia de esta variante concreta reside en el formato y el destino de ejecución: pesos en ONNX preparados para NPUs (por ejemplo, las NPU integradas en los procesadores AMD Ryzen AI y plataformas XDNA), lo que permite ejecutar generación de imágenes en local sin depender de GPU discretas ni de servicios en la nube. El repositorio ocupa 20,8 GB, coherente con los pesos de SDXL (UNet, dos codificadores de texto CLIP y VAE) exportados a ONNX, potencialmente en varias precisiones.

El acceso está restringido (gated): es necesario aceptar las condiciones de la licencia en Hugging Face antes de descargar los archivos. La licencia declarada es `stabilityai-ai-community`, con implicaciones comerciales que deben revisarse antes de usar el modelo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (SDXL Turbo), exportada a ONNX para NPU |
| Parametros totales | No disponible en la información proporcionada (SDXL Turbo ronda los 3,5 mil millones en el UNet, más codificadores de texto y VAE; cifra exacta no confirmada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; es un modelo texto-a-imagen con prompts de longitud acotada por los codificadores CLIP) |
| Tipos de cuantizacion | No disponible (el repo contiene ONNX; las precisiones concretas no se detallan en la información proporcionada) |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | `stabilityai-ai-community` (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SDXL Turbo se basa en la arquitectura SDXL: un UNet de difusión latente que opera sobre latentes del VAE, condicionado por dos codificadores de texto CLIP (uno para el prompt principal y otro para el prompt secundario o de estilo). La innovación clave de la variante Turbo es el entrenamiento mediante Adversarial Diffusion Distillation (ADD), que combina una pérdida adversarial con una pérdida de destilación de puntuación para comprimir el proceso de muestreo a un único paso (o muy pocos). Esto elimina la necesidad de schedulers de múltiples pasos y reduce el coste computacional por imagen en más de un orden de magnitud respecto a SDXL base.

En esta publicación de AMD, el modelo se distribuye como grafo ONNX para ejecución en NPU. No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO, que en modelos de difusión no aplican del mismo modo), ni las técnicas específicas de optimización aplicadas en la exportación (fusión de operadores, cuantización, particionado del grafo entre CPU y NPU). Tampoco se especifica si el ONNX cubre el pipeline completo o solo el UNet.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en inglés.
- Generación en uno o pocos pasos de denoising, con latencia muy reducida frente a SDXL estándar.
- Condicionamiento por prompt positivo y negativo (prompt principal y prompt secundario de SDXL).
- Ejecución en NPU mediante ONNX Runtime, sin requerir GPU discreta.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, visión de entrada, audio ni capacidades de agente.
- Soporte multilingüe limitado al inglés según los metadatos del repositorio.

## Casos de uso

- Generación de imágenes en local en portátiles y equipos de sobremesa con NPU AMD: el modelo permite crear ilustraciones, bocetos y assets visuales sin conexión a la nube y sin GPU dedicada, aprovechando la NPU integrada en el SoC.
- Prototipado rápido de conceptos visuales en diseño de producto: la generación en un solo paso permite iterar decenas de variantes por minuto durante sesiones de ideación, algo inviable con modelos de difusión de 20-50 pasos.
- Herramientas de accesibilidad y edición asistida: generación de imágenes de apoyo en aplicaciones de escritorio que necesitan respuesta casi instantánea y no pueden asumir el coste de una GPU.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo, los prompts y las imágenes no salen del equipo, lo que encaja en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.
- Generación de fondos y elementos decorativos en aplicaciones de escritorio o kioscos: la baja latencia permite generar assets bajo demanda en lugar de empaquetarlos en la aplicación.
- Evaluación y benchmarking de NPUs: el repositorio sirve como referencia para medir el rendimiento de las NPU AMD en cargas de difusión y comparar latencias entre precisiones y configuraciones de ONNX Runtime.
- Educación e investigación en modelos de difusión: al ser un modelo pequeño en pasos y ejecutable en hardware de consumo, es útil para experimentar con destilación y muestreo de un solo paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la información proporcionada. Como referencia, SDXL Turbo en precisión FP16 requiere del orden de 6-8 GB de memoria para el pipeline completo; en NPU la memoria compartida del sistema y la memoria dedicada de la NPU condicionan el requisito real.
- GPU recomendadas: no aplica como requisito principal, ya que el destino es la NPU. El modelo puede ejecutarse también en GPU mediante ONNX Runtime, pero no se detallan configuraciones validadas.
- NPU objetivo: NPUs AMD (plataformas Ryzen AI / XDNA) según el nombre del repositorio y el tag `onnx`. No se especifican modelos de NPU concretos ni versiones mínimas de driver.
- Cabe en hardware de consumo: sí, siempre que el equipo disponga de una NPU AMD compatible y memoria suficiente para los 20,8 GB del repositorio en disco (la memoria en ejecución depende de la precisión cargada).
- Opciones de despliegue: ONNX Runtime (con ejecución en NPU), y potencialmente otras herramientas compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `amd/sdxl-turbo_m1.0_npu` | SDXL Turbo en ONNX para NPU | 1-4 | ONNX | `stabilityai-ai-community` (gated) | Hugging Face, acceso restringido |
| SDXL Turbo (Stability AI) | Difusión latente | 1-4 | safetensors / diffusers | `stabilityai-ai-community` | Hugging Face, acceso restringido |
| SDXL base 1.0 | Difusión latente | 20-50 | safetensors / diffusers | CreativeML OpenRAIL++-M | Hugging Face, abierto |
| SD 1.5 | Difusión latente | 20-50 | safetensors / diffusers | CreativeML OpenRAIL-M | Hugging Face, abierto |

La comparativa se limita a modelos de la misma familia; no se dispone de datos de rendimiento cuantitativos para comparar en benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: los modelos de difusión entrenados con datos web heredan sesgos de representación (género, etnia, profesión) y pueden reproducir estereotipos en las imágenes generadas.
- Riesgo de alucinación visual: en generación de un solo paso, el modelo puede producir artefactos, anatomías incorrectas o texto ilegible con más frecuencia que SDXL con muestreo completo.
- Limitación de idioma: los prompts deben escribirse en inglés; el soporte de otros idiomas no está garantizado.
- Restricciones de licencia: la licencia `stabilityai-ai-community` impone condiciones de uso, incluida la necesidad de aceptar términos en Hugging Face (acceso gated). Debe revisarse su compatibilidad con uso comercial antes de integrar el modelo en un producto.
- Dependencia de hardware: el modelo está orientado a NPU AMD; en equipos sin NPU compatible la ejecución en ONNX Runtime puede degradarse a CPU o requerir GPU, con latencias muy superiores.
- Tamaño del repositorio: 20,8 GB, lo que exige espacio en disco considerable y puede incluir múltiples precisiones o componentes redundantes.
- Sin datos de rendimiento publicados: no hay benchmarks ni mediciones de latencia en la información disponible, por lo que las estimaciones de producción deben validarse empíricamente.
- Calidad frente a SDXL completo: la destilación a un paso sacrifica fidelidad al prompt y detalle fino en comparación con SDXL base con más pasos.

## Enlaces

- Hugging Face: https://huggingface.co/amd/sdxl-turbo_m1.0_npu
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
