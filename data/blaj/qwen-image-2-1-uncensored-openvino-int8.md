# blaj/Qwen-Image-2.1-Uncensored-OpenVINO-INT8

## Resumen

Regular Uncensored Image 2.1 OpenVINO INT8 es una conversión a formato OpenVINO del modelo de generación de imágenes Qwen-Image-2.1, publicada por el usuario blaj. Se trata de una variante "uncensored" (sin filtros de contenido) construida sobre el modelo base Qwen/Qwen-Image-2.1, en la que los codificadores de prompt han sido sustituidos por los del modelo pottokao/Qwen-Image-2.1-Text-Encoder-Heretic. El resultado se distribuye como grafo intermedio de Optimum (IR) con compresión de pesos INT8 asimétrica por canal mediante NNCF, orientado a inferencia en hardware Intel.

El paquete incluye el transformer y ambos codificadores de prompt cuantizados a INT8, mientras que el codificador de visión y el VAE se reutilizan sin modificar desde el pipeline INT4 publicado. El modelo conserva tanto la generación texto-a-imagen no Turbo como la edición por referencia. Su relevancia es acotada: es una conversión de un tercero, sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta), publicada con fines de investigación y evaluación.

La licencia declarada es qwen-research (etiquetada como "other"), lo que restringe el uso comercial. El autor advierte explícitamente de que no se ha establecido una equivalencia exacta con la CLI original del modelo, por lo que la fidelidad de la conversión no está garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión texto-a-imagen basada en transformer (Qwen-Image-2.1), con codificadores de prompt, codificador de visión y VAE; convertida a IR de OpenVINO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimétrico por canal (NNCF) en transformer y codificadores de prompt; codificador de visión y VAE reutilizados desde pipeline INT4 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other"); incluye LICENSE-HERETIC y Notice |
| Formato de pesos | IR de OpenVINO (Optimum Intel); transformer con conversiones de E/S FP32 para el cargador del pipeline |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. La arquitectura subyacente corresponde a Qwen-Image-2.1, un modelo de difusión texto-a-imagen con un transformer como componente principal, acompañado de codificadores de prompt, un codificador de visión y un VAE. Sobre esta base, el autor aplicó Optimum IR y compresión de pesos INT8 asimétrica por canal mediante NNCF al transformer y a ambos codificadores de prompt del modelo Heretic. El codificador de visión y el VAE se tomaron sin cambios del pipeline INT4 previamente publicado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no los detalla y se trata de una conversión de pesos existentes. La innovación técnica destacable es la compresión INT8 con conversiones de E/S FP32 en el transformer para permitir su carga en el pipeline de Optimum Intel, sin recuantizar los pesos INT8. El autor indica que no se ha establecido una equivalencia exacta con la CLI original del modelo.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en modo no Turbo.
- Edición de imágenes por referencia (reference editing), incluyendo la edición de regiones concretas.
- Modo de edición PE-I2I disponible como componente separado.
- Generación sin filtros de contenido (variante "uncensored" mediante los codificadores Heretic).
- Ejecución en hardware Intel mediante OVDiffusionPipeline de Optimum Intel.
- Soporte de resolución de salida configurable (parámetros width, height y output_resolution para ediciones).
- No se documentan capacidades de tool calling, agentes, audio ni visión general más allá del codificador de visión propio del pipeline.

## Casos de uso

- Investigación sobre generación de imágenes sin filtrado: el modelo permite estudiar el comportamiento de un pipeline de difusión sin las capas de censura habituales, útil para análisis académico de sesgos y contenido.
- Evaluación de compresión INT8 en hardware Intel: sirve para medir el impacto de la cuantización NNCF en la calidad de imagen frente al modelo original en FP32 o INT4.
- Pruebas de edición por referencia en GPUs Intel Arc: permite validar flujos de edición de regiones concretas (por ejemplo, cambiar el color de un objeto) con pasos reducidos, como el ejemplo del autor de editar un círculo rojo a verde a 256x256 en ocho pasos.
- Prototipado en entornos con GPUs Intel: al estar en formato OpenVINO IR, encaja en pipelines que ya usan la pila de inferencia de Intel en lugar de CUDA.
- Benchmarking de pipelines de difusión cuantizados: útil para comparar latencia y uso de memoria entre configuraciones INT8 e INT4 en el mismo hardware.
- Docencia y demostraciones de generación de imágenes: el modelo puede emplearse en entornos controlados de investigación para ilustrar el funcionamiento de un pipeline de difusión con codificadores de prompt sustituidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente menciona una prueba cualitativa en GPU Intel Arc: generación de una manzana y edición de un círculo rojo a verde a 256x256 con ocho pasos, sin métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 24,4 GB, por lo que la carga completa requiere memoria proporcional al conjunto de grafos IR.
- GPU recomendadas: GPUs Intel Arc, según las pruebas del autor con device=GPU, INFERENCE_PRECISION_HINT=f16 y COMPILATION_NUM_THREADS=2.
- Compatibilidad con GPUs consumer: no confirmada; el autor menciona GPUs con memoria limitada y recomienda cargar un modo a la vez y liberar las peticiones del codificador tras la codificación del prompt antes del denoising.
- Opciones de despliegue: Optimum Intel OVDiffusionPipeline con compile=False; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blaj/Qwen-Image-2.1-Uncensored-OpenVINO-INT8 | no disponible | no disponible | OpenVINO IR INT8 | qwen-research | 0 descargas |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | no disponible | qwen-research | modelo base oficial |
| pottokao/Qwen-Image-2.1-Text-Encoder-Heretic | no disponible | no disponible | no disponible | no disponible | codificador de prompt alternativo |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ausencia de filtros de contenido implica riesgo de generar material inapropiado, ofensivo o ilegal; su uso debe restringirse a investigación y evaluación.
- Licencia qwen-research: restringe el uso comercial; además se incluyen LICENSE-HERETIC y Notice que deben revisarse antes de cualquier despliegue.
- Conversión de terceros sin validación: 0 descargas y 0 likes, sin evidencia de revisión comunitaria.
- El autor advierte de que no se ha establecido una equivalencia exacta con la CLI original del modelo, por lo que los resultados pueden diferir del modelo base.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar imágenes incoherentes o inexactas respecto al prompt.
- Idiomas soportados no documentados; no se puede garantizar un buen rendimiento multilingüe en los prompts.
- Restricciones de memoria en GPUs limitadas: requiere cargar un modo a la vez y liberar las peticiones del codificador tras la codificación del prompt.
- El modo de edición PE-I2I es un componente separado y requiere configuración adicional (output_resolution junto con width y height).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-Uncensored-OpenVINO-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificador de prompt Heretic: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic
- Repositorio de Optimum Intel: https://github.com/huggingface/optimum-intel
- NNCF (Neural Network Compression Framework): https://github.com/openvinotoolkit/nncf
