# aoiandroid/qwen-loras

## Resumen

`aoiandroid/qwen-loras` es un repositorio de pesos LoRA (Low-Rank Adaptation) publicados por el usuario aoiandroid para modelos de la familia Qwen Image y Qwen Image Edit. En concreto, contiene dos adaptadores en formato `.safetensors` orientados a la variante "Lightning" de destilación en pocos pasos: uno para `Qwen-Image-2512` en precisión fp32 (1620,2 MB) y otro para `Qwen-Image-Edit-2509` en bf16 (810,2 MB), ambos con 4 pasos de inferencia (4steps) y version V1.0.

El repositorio no contiene un modelo base, sino adaptadores que se cargan sobre los modelos Qwen Image correspondientes para acelerar la generación de imágenes reduciendo el número de pasos de muestreo. Es relevante para desarrolladores que despliegan pipelines de generación y edición de imágenes con Qwen Image y necesitan reducir la latencia por imagen sin cambiar de arquitectura base.

El repositorio incluye además ficheros JSON de metadatos e imágenes de previsualización. No se proporciona información sobre licencia, idiomas ni pipeline en la información disponible, por lo que estos campos se dejan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos Qwen Image y Qwen Image Edit; arquitectura base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | Los adaptadores se publican en fp32 (`Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors`) y bf16 (`Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (LoRA); se acompanan metadatos JSON e imagenes de previsualizacion |

## Arquitectura y entrenamiento

El repositorio distribuye adaptadores LoRA de bajo rango destinados a los modelos `Qwen-Image-2512` y `Qwen-Image-Edit-2509`. La modificación denominada "Lightning" y "4steps" indica que el adaptador está entrenado para permitir muestreo en 4 pasos, técnica habitual de destilación por trayectoria (trajectory distillation) o destilación de pasos para modelos de difusión. No se proporciona información sobre el número de tokens, composición de datos de entrenamiento, el proceso de ajuste (RLHF/DPO) ni la innovación técnica concreta empleada más allá del número de pasos indicado.

El tamaño del repo es de 2,6 GB, distribuido entre el adaptador fp32 de 1620,2 MB (SHA256 prefijo `ad12117461cb41e2`) y el adaptador bf16 de 810,2 MB (SHA256 prefijo `2a32ce938ec71db2`). El hecho de tener dos archivos con precisiones distintas y para dos variantes del modelo base sugiere adaptadores separados para generación (Qwen-Image-2512) y edición de imagen (Qwen-Image-Edit-2509).

## Capacidades

- Generación de imágenes con modelos Qwen Image (adaptador `Qwen-Image-2512-Lightning-4steps-V1.0`).
- Edición de imágenes con modelos Qwen Image Edit (adaptador `Qwen-Image-Edit-2509-Lightning-4steps-V1.0`).
- Inferencia en pocos pasos (4 pasos), orientada a reducir latencia.
- Carga sobre modelos base Qwen Image como adaptadores LoRA en formato safetensors.
- Metadatos JSON asociados para identificar configuración y parámetros del adaptador.
- Imágenes de previsualización incluidas en el repositorio.
- Tool calling, Function calling, agentes, multi-step reasoning y capacidades multilingües: no disponible (se trata de un adaptador de generación de imagen, no de un LLM de texto).

## Casos de uso

- Generación de imágenes en pipelines de producción con Qwen Image: cargar `Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors` sobre el modelo base Qwen-Image-2512 para reducir el número de pasos de muestreo a 4, disminuyendo la latencia por imagen en servidores con GPU.
- Edición de imágenes con Qwen Image Edit: usar `Qwen-Image-Edit-2509-Lightning-4steps-V1.0-bf16.safetensors` sobre Qwen-Image-Edit-2509 para tareas de edición que requieren pocos pasos, aprovechando la precisión bf16 para ahorrar memoria.
- Integración en aplicaciones interactivas de generación de imagen: el muestreo en 4 pasos facilita respuestas casi en tiempo real a peticiones de usuario en interfaces web o móviles que consuman un backend de difusión.
- Prototipado y experimentación de productos de imagen: cargar cualquiera de los adaptadores en un entorno de desarrollo con los modelos Qwen Image base para evaluar calidad y latencia antes de invertir en infraestructura de inferencia.
- Despliegue en servidores dedicados con adaptadores separados: mantener un servicio para generación (Qwen-Image-2512) y otro para edición (Qwen-Image-Edit-2509), sirviendo cada uno el LoRA correspondiente y optimizando el uso de VRAM según la precisión (fp32 vs bf16).
- Evaluación de adaptadores LoRA en investigación de destilación de pasos: utilizar el repositorio como referencia de adaptadores 4steps para comparar la calidad del muestreo en pocos pasos frente a otros métodos de aceleración de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen Image sobre el que se carga el LoRA y de la precisión usada (fp32 para el LoRA de generación, bf16 para el de edición).
- GPU recomendadas: no disponible. La variante fp32 y la bf16 sugieren GPUs con soporte de precisión reducida (bf16) y memoria suficiente para alojar el modelo base Qwen Image más el adaptador; no se especifica qué modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible explícitamente; el formato safetensors de LoRA es compatible habitualmente con frameworks de difusión, pero no se indica en la información disponible.
- Latencia y throughput estimados: no disponible (el parámetro "4steps" sugiere reducción de pasos respecto al modelo base, sin cuantificar).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables (otros adaptadores LoRA de aceleración de pasos para modelos de difusión o Qwen Image) en la información proporcionada. Por tanto, la comparativa no está disponible.

## Limitaciones y advertencias

- No se especifica licencia: antes de uso comercial es necesario verificar los términos del modelo base Qwen Image y de los adaptadores con el autor.
- No se indica el modelo base exacto ni los parámetros de inferencia (guidance scale, scheduler) requeridos para que el adaptador 4steps funcione correctamente; es necesario consultar la documentación del autor o los ficheros JSON de metadatos.
- Los adaptadores están limitados a las variantes `Qwen-Image-2512` y `Qwen-Image-Edit-2509`; no se garantiza compatibilidad con otras versiones de Qwen Image.
- No hay datos de evaluación de calidad (benchmarks) que verifiquen el rendimiento de la inferencia en 4 pasos frente al modelo base.
- El repositorio no especifica sesgos conocidos ni riesgos de alucinación en generación de imagen; se aplican los del modelo base.
- El uso de fp32 (1620,2 MB) frente a bf16 (810,2 MB) implica un mayor consumo de memoria y almacenamiento para el adaptador de generación.

## Enlaces

- Hugging Face: https://huggingface.co/aoiandroid/qwen-loras
