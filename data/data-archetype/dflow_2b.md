# data-archetype/dflow_2b

## Resumen

dflow_2b es un modelo de generación de imágenes texto-a-imagen de carácter indie, desarrollado por el usuario data-archetype y entrenado desde cero en una única GPU, principalmente sobre fotografías y arte clásico. Se distribuye como un denoiser de aproximadamente 2.130 millones de parámetros (2.133.866.592 según los pesos en safetensors) que emplea flow matching como paradigma de difusión, e incorpora un codificador de texto derivado de T5Gemma 2 270M de Google. El paquete incluye los pesos, el código de inferencia en Python y nodos para ComfyUI, lo que facilita su integración en flujos de trabajo de generación visual.

El modelo se encuentra en estado de vista previa (versión 0.7) y sigue en entrenamiento, por lo que el comportamiento y los checkpoints cambian entre releases. Acepta tanto pies de foto convencionales como captions de disposición en formato JSON, con un esquema cercano al de MOSS-Image, lo que permite controlar la composición espacial de la escena. Su relevancia actual radica en ser un ejemplo de entrenamiento reproducible y de bajo coste de un modelo de difusión de escala media, con licencia Apache 2.0 y herramientas listas para fine-tuning y LoRAs.

La arquitectura se apoya en un autoencoder propio denominado dinac3_96, que se descarga automáticamente en el primer uso. El repositorio ocupa 43,1 GB e incluye pesos en precisión completa y una variante int8 de los bloques de imagen para inferencia opcional. La licencia del denoiser es Apache 2.0, mientras que el codificador de texto queda sujeto a los Términos de Uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (denoiser de difusión) con codificador de texto T5Gemma 2 270M y autoencoder dinac3_96 |
| Parametros totales | 2.133.866.592 (denoiser) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (principal), int8 (bloques de imagen, opcional) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (denoiser); Términos de Uso de Gemma para el codificador de texto |
| Formato de pesos | safetensors (model.safetensors, model_int8.safetensors) |

## Arquitectura y entrenamiento

dflow_2b es un modelo de generación de imágenes basado en flow matching, un paradigma de difusión que aprende un campo de velocidad entre distribución de ruido y distribución de datos en lugar de predecir directamente el ruido. El denoiser de 2B parámetros se acompaña de un codificador de texto T5Gemma 2 270M (del que solo se incluye la parte utilizada) y de un autoencoder propio, dinac3_96, que comprime las imágenes al espacio latente. El modelo fue entrenado desde cero en una única GPU, un dato destacable por la escala del resultado, y el repositorio incluye código de referencia de entrenamiento para fine-tuning y LoRAs.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO, que en modelos de imagen no son habituales. El autor indica que el entrenamiento se centró mayoritariamente en fotografías y arte clásico, lo que explica el sesgo estilístico hacia escenas realistas y pintura clásica. El modelo acepta captions en lenguaje natural y captions de disposición en JSON compatibles con el formato de MOSS-Image, que se convierten internamente, lo que añade control compositivo sobre la generación.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de pies de foto en lenguaje natural.
- Generación condicionada por captions de disposición en JSON, con un esquema cercano al de MOSS-Image para controlar la composición espacial.
- Conversión interna de layouts de MOSS-Image.
- Estilo orientado a fotografía realista y arte clásico (paisajes, retratos, bodegones, escenas urbanas).
- Inferencia en bfloat16 e inferencia opcional en int8 de los bloques de imagen.
- Integración con ComfyUI mediante nodos personalizados y flujos de trabajo de ejemplo.
- API de Python con DFlowPipeline y GenerationSettings para scripts y pipelines.
- Soporte de fine-tuning y LoRAs mediante el código de entrenamiento de referencia incluido.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio.

## Casos de uso

- Generación de imágenes de producto y bodegón: el modelo, entrenado sobre fotografía y arte clásico, produce bodegones y escenas de estudio con iluminación realista, útil para maquetas de catálogo antes de una sesión fotográfica real.
- Ilustración editorial y de prensa: con captions descriptivos detallados se generan escenas costumbristas, retratos y paisajes que sirven como borradores visuales para acompañar artículos.
- Creación de pósteres y carteles con layout controlado: el soporte de captions JSON permite fijar la posición de titulares, imágenes y bloques de texto, como demuestra el ejemplo de póster de festival de jazz de la galería.
- Previsualización de escenarios para videojuegos y cine: la generación de calles, interiores y paisajes con estilos fotográficos y pictóricos sirve para explorar direcciones de arte antes de producir assets definitivos.
- Fine-tuning estilístico con LoRAs: el código de entrenamiento incluido permite adaptar el modelo a un estilo de marca o a un dominio concreto (por ejemplo, arquitectura o moda) partiendo de los pesos publicados.
- Prototipado dentro de ComfyUI: los nodos y flujos de ejemplo permiten encadenar el modelo con otros nodos de posprocesado, escalado o inpainting en un grafo visual, adecuado para equipos que ya trabajan en ese entorno.
- Investigación sobre flow matching a pequeña escala: al ser un modelo entrenado desde cero en una sola GPU y con código de entrenamiento abierto, sirve como banco de pruebas reproducible para experimentos de difusión y flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados por el autor son de latencia de inferencia: en una RTX 4090, una imagen de 832×1216 tarda unos 10 segundos tras la compilación inicial con torch.compile, que añade entre 30 y 45 segundos a la primera imagen. En un Mac con Apple Silicon M5, la misma resolución tarda aproximadamente 2,5 minutos.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8 GB libres en GPU NVIDIA con soporte de bfloat16, según el autor.
- GPU recomendadas: RTX 4090 para unos 10 segundos por imagen a 832×1216; cualquier GPU NVIDIA con bfloat16 y 8 GB o más de VRAM.
- Apple Silicon: Mac con 16 GB de memoria o más y PyTorch 2.14 o superior; unas 2,5 minutos por imagen a 832×1216 en un M5.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM en adelante y soporte de bfloat16.
- Opciones de despliegue: paquete Python `dflow` con DFlowPipeline, nodos de ComfyUI, e inferencia int8 opcional mediante model_int8.safetensors.
- Software: Python 3.12 o superior, PyTorch 2.13 con CUDA; en Windows, la compilación con torch.compile en GPU NVIDIA requiere el paquete triton-windows.
- Latencia: aproximadamente 10 segundos por imagen de 832×1216 en RTX 4090 tras la compilación; 2,5 minutos en M5. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dflow_2b | 2,13 B (denoiser) | No disponible; ejemplos a 832×1216 | Apache 2.0 (denoiser); Términos de Gemma (text encoder) | Hugging Face, ComfyUI, paquete Python | Vista previa 0.7, entrenado desde cero en una GPU, flow matching |
| SDXL | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| FLUX.1 | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de benchmarks ni de especificaciones detalladas de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Estado de vista previa (versión 0.7): el modelo sigue entrenando y los checkpoints y el comportamiento cambian entre releases; las generaciones son irregulares y puede requerir buscar semillas concretas.
- Sesgo de dominio: entrenado mayoritariamente sobre fotografías y arte clásico, por lo que puede rendir peor en estilos muy alejados (anime, ilustración técnica, 3D) o en dominios no representados.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir anatomías incorrectas, texto ilegible en carteles y composiciones incoherentes, especialmente en escenas complejas.
- Idiomas: no se documenta qué idiomas entiende el codificador de texto; aunque T5Gemma es multilingüe, el comportamiento del modelo con prompts en castellano no está verificado.
- Longitud de contexto del codificador de texto: no disponible; los prompts muy largos pueden truncarse.
- Licencia: el denoiser es Apache 2.0, pero el codificador de texto incluido está sujeto a los Términos de Uso de Gemma, que imponen restricciones adicionales al uso comercial; conviene revisarlos antes de desplegar en producción.
- Dependencia de un autoencoder externo (dinac3_96) que se descarga automáticamente en el primer uso, lo que requiere conectividad y añade una dependencia de terceros.
- Requisito de torch.compile para el rendimiento indicado; sin compilación la latencia será mayor, y en Windows requiere triton-windows.
- No se documentan garantías de calidad para uso comercial ni procesos de filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/dflow_2b
- Galería de ejemplos: https://huggingface.co/data-archetype/dflow_2b/blob/main/GALLERY.md
- Manual: https://huggingface.co/data-archetype/dflow_2b/blob/main/MANUAL.md
- Informe técnico: https://huggingface.co/data-archetype/dflow_2b/blob/main/TECHNICAL_REPORT.md
- Notas de release: https://huggingface.co/data-archetype/dflow_2b/blob/main/RELEASES.md
- Guía de entrenamiento: https://huggingface.co/data-archetype/dflow_2b/blob/main/TRAINING.md
- Autoencoder dinac3_96: https://huggingface.co/data-archetype/dinac3_96
- Codificador de texto T5Gemma 2 270M: https://huggingface.co/google/t5gemma-2-270m-270m
- Repositorio MOSS-Image (formato de layouts): https://github.com/OpenMOSS/MOSS-Image
