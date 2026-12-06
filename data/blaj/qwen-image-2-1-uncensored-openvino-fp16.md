# blaj/Qwen-Image-2.1-Uncensored-OpenVINO-FP16

## Resumen

Qwen-Image-2.1-Uncensored-OpenVINO-FP16 es una conversión a formato OpenVINO en FP16 del modelo de difusión texto-a-imagen Qwen-Image-2.1, publicada por el usuario blaj. El paquete combina el transformer de difusión original de Qwen (Qwen/Qwen-Image-2.1) con dos codificadores de prompt alternativos derivados de pottokao/Qwen-Image-2.1-Text-Encoder-Heretic, una variante "sin censura" del text encoder. El vision encoder y el VAE se mantienen en INT8 sin modificar respecto a la release previa.

El objetivo de esta ficha es ofrecer una versión lista para inferencia sobre hardware Intel mediante el pipeline OVDiffusionPipeline de Optimum Intel, con pesos ya convertidos a FP16 para reducir el uso de memoria y aprovechar aceleración en GPU integrada o discreta Intel. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: la calidad de generación depende enteramente del modelo base Qwen-Image-2.1 y del text encoder Heretic.

La relevancia es doble: por un lado, demuestra el flujo de exportación de un difusion transformer grande a OpenVINO con precisión mixta (FP16 en difusión, INT8 en visión y VAE); por otro, distribuye una variante con filtros de seguridad relajados en el codificador de texto, lo que tiene implicaciones legales y éticas que se detallan en las limitaciones. El repo ocupa 45,4 GB y se publica bajo licencia qwen-research, restringida a investigación y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (Qwen-Image-2.1) con text encoder y vision encoder; exportado a OpenVINO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | FP16 en diffusion transformer y prompt encoders; INT8 en vision encoder y VAE |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other), con LICENSE-HERETIC y Notice adicionales |
| Formato de pesos | OpenVINO IR (exportado con Optimum Intel); tamano del repo 45,4 GB |

## Arquitectura y entrenamiento

El modelo es un pipeline texto-a-imagen basado en un diffusion transformer, el mismo esquema de Qwen-Image-2.1, con tres componentes diferenciados: un text encoder que convierte el prompt en embeddings, un vision encoder que procesa imágenes de referencia para edición, y un VAE que decodifica el latente en píxeles. En esta conversión, el diffusion transformer y los dos prompt encoders Heretic se han exportado en FP16, mientras que el vision encoder y el VAE se mantienen en la versión INT8 de la release original. La model card indica que los pesos fuente se convirtieron a FP16 antes de la exportación con Optimum.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. El text encoder Heretic procede de un fine-tune independiente (pottokao/Qwen-Image-2.1-Text-Encoder-Heretic) cuyo objetivo declarado es relajar los filtros de contenido del codificador original; no se especifican los datos ni el método de ese fine-tune. La innovación técnica destacable de esta release es el flujo de exportación a OpenVINO con precisión mixta y el trazado independiente de dos codificadores de prompt, que permite intercambiarlos sin recompilar el resto del pipeline.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) con el diffusion transformer de Qwen-Image-2.1.
- Edición de imagen con una referencia (single-reference editing) mediante el vision encoder INT8 y el modo PE-I2I, que se distribuye por separado.
- Control de resolución de salida en edición mediante el parámetro output_resolution, junto con width y height.
- Dos codificadores de prompt Heretic trazados de forma independiente, intercambiables para modular el comportamiento del filtrado de contenido.
- Inferencia acelerada en GPU Intel mediante OpenVINO con INFERENCE_PRECISION_HINT=f16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio en la información disponible.

## Casos de uso

- Evaluación de pipelines de difusión en hardware Intel: el paquete permite medir latencia y throughput de un diffusion transformer grande en GPU Intel sin necesidad de convertir pesos manualmente, gracias a la exportación OpenVINO ya realizada.
- Investigación sobre filtrado de contenido en modelos generativos: la inclusión de un text encoder Heretic frente al original permite estudiar experimentalmente cómo cambia la distribución de salidas al relajar los filtros del codificador.
- Prototipado de herramientas de edición de imagen con referencia: el modo single-reference editing, con control de resolución de salida, sirve para validar flujos de retoque guiado por imagen en entornos de investigación.
- Benchmarking de precisión mixta: la combinación FP16 en difusión e INT8 en VAE y visión permite comparar calidad visual y consumo de memoria frente a versiones totalmente FP16 o INT8.
- Despliegue en estaciones de trabajo con GPU integrada Intel: al estar empaquetado para OpenVINO, puede ejecutarse en equipos sin GPU NVIDIA, lo que facilita pruebas en laboratorios con hardware heterogéneo.
- Estudio de gestión de memoria en pipelines multi-componente: la model card recomienda liberar los codificadores compilados tras el acondicionamiento cuando la memoria es ajustada, un escenario útil para investigar estrategias de offloading en difusión.

## Benchmarks y rendimiento

La model card proporciona únicamente datos de latencia de denoising en GPU, no resultados de calidad. Se reproducen a continuación:

| Metrica | Valor |
|---|---|
| Resolucion de medida | 256x256 |
| Pasos | 8 (excluyendo el primero por compilacion lazy) |
| Latencia text-to-image | ~0,4 s/paso |
| Latencia edicion con una referencia | ~0,5 s/paso |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, evaluaciones humanas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 45,4 GB, por lo que la carga completa en FP16 requiere del orden de decenas de GB, aunque la model card sugiere liberar codificadores tras el acondicionamiento para reducir el pico.
- GPU recomendadas: GPU Intel compatibles con OpenVINO (integradas o discretas, como las series Arc); no se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: no confirmado; la recomendación de liberar codificadores tras el acondicionamiento indica que la memoria puede ser un cuello de botella en equipos de gama consumer.
- Opciones de despliegue: Optimum Intel OVDiffusionPipeline con compile=False, device=GPU e INFERENCE_PRECISION_HINT=f16. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión en este formato).
- Latencia y throughput: ~0,4 s/paso en text-to-image y ~0,5 s/paso en edición con una referencia a 256x256 y 8 pasos, excluyendo el primer paso por compilación lazy.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-OpenVINO-FP16 (este) | Diffusion transformer texto-a-imagen | no disponible | no aplica | qwen-research | OpenVINO IR | FP16 difusión + INT8 VAE/visión; text encoder Heretic |
| Qwen/Qwen-Image-2.1 (base) | Diffusion transformer texto-a-imagen | no disponible | no aplica | qwen-research | safetensors (presumible) | Modelo original sin conversión ni modificación del text encoder |
| pottokao/Qwen-Image-2.1-Text-Encoder-Heretic | Text encoder fine-tune | no disponible | no aplica | no disponible | no disponible | Componente del pipeline; relaja filtros de contenido |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso a investigación y evaluación; no se autoriza uso comercial sin revisar LICENSE, LICENSE-HERETIC y Notice.
- El text encoder Heretic relaja los filtros de contenido, lo que puede producir salidas no aptas para todos los públicos y aumenta el riesgo de generar contenido dañino o ilegal; el usuario es responsable del cumplimiento normativo.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes, artefactos o representaciones inexactas de la realidad.
- Sesgos conocidos: no se documentan en la información disponible, pero el modelo hereda los sesgos del dataset de entrenamiento de Qwen-Image-2.1 y del fine-tune Heretic.
- Idiomas soportados: no disponibles; no se confirma el rendimiento multilingüe de los prompts.
- El modo PE-I2I se distribuye por separado, por lo que la edición de imagen requiere componentes adicionales no incluidos en este repo.
- La gestión de memoria es crítica: la model card recomienda ejecutar un modo a la vez y liberar los codificadores compilados tras el acondicionamiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se han publicado benchmarks de calidad, por lo que no es posible comparar objetivamente su rendimiento frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen-Image-2.1-Uncensored-OpenVINO-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Text encoder Heretic: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic
- Repositorio de Optimum Intel (OpenVINO): https://github.com/huggingface/optimum-intel
- Documentación de OpenVINO: https://docs.openvino.ai
