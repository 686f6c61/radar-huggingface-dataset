# DmitrofNET/Teveration-2

## Resumen

Teveration 2 es un modelo de generación de imágenes desarrollado por DmitrofNET, presentado como la sucesión de Teveration 1. Se trata de una cuantización ternaria del modelo Jeveration (linlinlinlinsdada/Jeveration), que comprime una pila original de 19,08 GB en un único archivo GGUF de 1,83 GB, manteniendo todas las capacidades del modelo base: texto a imagen, imagen a imagen con tareas de control (mapas de bordes, mapas de profundidad, colorización y estilos anime, Ghibli y acuarela) y predicción densa (segmentación de 13 clases, profundidad y normales de superficie).

El modelo emplea una arquitectura híbrida que combina un backbone de lenguaje ternario (1,75 bits por peso) derivado de Qwen3.5-4B, un adaptador de bajo rango, una cabeza de imagen, cabezas densas, un decodificador, una torre de texto CLIP y una torre de visión. La cuantización ternaria del backbone es la innovación central: reduce drásticamente el peso del modelo sin eliminar funcionalidades respecto al original.

Su relevancia actual radica en la eficiencia: permite ejecutar generación de imágenes con múltiples tareas en GPU de consumo con un consumo de memoria de trabajo de 2,8 GB (archivo completo) o 2,1 GB (solo texto a imagen), con velocidades de aproximadamente 5 imágenes por segundo en una RTX 4070. Requiere un motor propio (Teveration engine) y no es compatible con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone de lenguaje ternario (Qwen3.5-4B), adaptador de bajo rango, cabeza de imagen, cabezas densas, decodificador, torre de texto CLIP y torre de visión |
| Parametros totales | No disponible (el campo safetensors indica 1, dato no representativo del modelo real) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (1,75 bits por peso) en formato GGUF; variantes full, t2i, fast y t2i-fast |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (archivos Teveration-2.gguf, Teveration-2-t2i.gguf, Teveration-2-fast.gguf, Teveration-2-t2i-fast.gguf); también safetensors vía diffusers/transformers |

## Arquitectura y entrenamiento

Teveration 2 no es un transformer de difusión convencional, sino una pila multimodal que integra un backbone de lenguaje ternario basado en Qwen3.5-4B (cuantizado a 1,75 bits por peso mediante el tipo de tensor ternario de PrismML), un adaptador de bajo rango, una cabeza de imagen para la generación visual, cabezas densas para tareas de predicción por píxel (segmentación, profundidad, normales), un decodificador y una torre de texto CLIP junto con una torre de visión. El modelo base es Jeveration, del que hereda la totalidad de sus funcionalidades.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la cuantización ternaria del backbone, que permite almacenar el modelo completo en 1,83 GB (frente a los 19,08 GB de la pila original) y ejecutarlo con un motor propio que mantiene los pesos empaquetados en memoria, sin necesidad de PyTorch. El motor se descarga automáticamente en el primer uso para Windows, Linux y macOS, con soporte para CUDA, Vulkan, Metal o CPU.

## Capacidades

- Generación de texto a imagen con resolución de 512 px.
- Imagen a imagen con tareas de control: mapas de bordes (HED), mapas de profundidad, colorización y estilos anime, Ghibli y acuarela.
- Predicción densa: segmentación de 13 clases, estimación de profundidad y estimación de normales de superficie.
- Ejecución mediante múltiples interfaces: diffusers (DiffusionPipeline con custom_pipeline), transformers (AutoModel), API de Python propia (teveration), línea de comandos, servidor web con WebUI y API compatible con OpenAI images API en el puerto 8188.
- Nodos de ComfyUI: loader, texto a imagen, imagen a imagen y predicción densa.
- No soporta tool calling ni function calling (no es un modelo de lenguaje conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo de razonamiento (thinking mode), visión conversacional ni audio.

## Casos de uso

- Generación de ilustraciones para prototipado rápido: el modelo produce imágenes de 512 px en aproximadamente 0,20 s en una RTX 4070, lo que permite iterar sobre conceptos visuales en tiempo real durante sesiones de diseño.
- Colorización de fotografías históricas o en blanco y negro: la tarea `colorize` de imagen a imagen permite procesar lotes de fotografías con un consumo de memoria de 2,8 GB, adecuado para equipos de digitalización de archivos.
- Extracción de mapas de profundidad para pipelines de visión por computador: la tarea `dense_predict` devuelve mapas de profundidad y normales que pueden alimentar sistemas de reconstrucción 3D o realidad aumentada.
- Segmentación semántica de 13 clases para anotación automática de datasets: el modelo puede preetiquetar imágenes en flujos de trabajo de etiquetado, reduciendo el trabajo manual en proyectos de visión artificial.
- Estilización artística por lotes (anime, Ghibli, acuarela): la tarea de imagen a imagen con estilos predefinidos permite aplicar un acabado coherente a catálogos de imágenes para publicaciones o redes sociales.
- Integración en ComfyUI para flujos de trabajo de generación visual: los cuatro nodos disponibles permiten encadenar el modelo con otros componentes del ecosistema ComfyUI para tareas de posprocesado o composición.
- Servicio de generación de imágenes como backend: el comando `teveration serve` expone una API compatible con OpenAI images API en el puerto 8188, lo que facilita su integración en aplicaciones existentes que ya consumen dicha interfaz.
- Generación de imágenes en entornos sin GPU: el modo `--device cpu` permite ejecutar el modelo con un tiempo de aproximadamente 11 s por imagen, viable para procesos por lotes no interactivos.

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento de inferencia, no de benchmarks académicos estándar (MMLU, HumanEval, GSM8K, etc.):

| Archivo | Descarga | Memoria GPU en uso | Imágenes por segundo |
|---|---|---|---|
| Teveration-2.gguf | 1,83 GB | 2,8 GB | 4,96 |
| Teveration-2-t2i.gguf | 1,61 GB | 2,1 GB | 5,00 |
| Teveration-2-fast.gguf | 1,83 GB | 10,8 GB | 5,67 |
| Teveration-2-t2i-fast.gguf | 1,61 GB | 10,3 GB | 5,44 |

Datos adicionales de latencia: aproximadamente 0,20 s por imagen de 512 px en una RTX 4070 (5 imágenes por segundo), 0,18 s con archivo fast, y aproximadamente 11 s por imagen en CPU. El archivo se carga en memoria GPU en unos 3 segundos.

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,8 GB de memoria de trabajo con el archivo completo (Teveration-2.gguf); 2,1 GB con el archivo solo texto a imagen (Teveration-2-t2i.gguf); 10,8 GB y 10,3 GB respectivamente para las variantes fast.
- GPU recomendadas: RTX 4070 (mediciones oficiales); cualquier GPU con al menos 3 GB de VRAM para las variantes no fast. Las variantes fast requieren aproximadamente 11 GB de VRAM.
- Cabe en GPU de consumo: sí, las variantes no fast caben en GPU de gama media con 4 GB o más de VRAM; las variantes fast requieren GPU de gama alta (RTX 4080/4090 o superior).
- Opciones de despliegue: motor propio Teveration (CUDA, Vulkan, Metal o CPU), diffusers, transformers, ComfyUI, línea de comandos, WebUI y servidor con API compatible con OpenAI images API. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: aproximadamente 0,20 s por imagen de 512 px en RTX 4070 (5 imágenes por segundo); 0,18 s con variante fast; aproximadamente 11 s por imagen en CPU. Carga del archivo en GPU en unos 3 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Formato |
|---|---|---|---|---|---|
| Teveration 2 | No disponible (1,83 GB GGUF) | No disponible | Texto a imagen, imagen a imagen, predicción densa | CC-BY-4.0 | GGUF, safetensors |
| Jeveration (modelo base) | No disponible (19,08 GB pila completa) | No disponible | Texto a imagen, imagen a imagen, predicción densa | No disponible | No disponible |
| Teveration 1 | No disponible | No disponible | Texto a imagen, imagen a imagen, predicción densa | No disponible | GGUF |

La información disponible no permite comparar con modelos de difusión estándar (Stable Diffusion, FLUX, etc.) en términos de parámetros, contexto o benchmarks, ya que Teveration 2 emplea una arquitectura y un motor propietarios. Respecto a su predecesor Teveration 1, la model card indica que Teveration 2 es un 34% más pequeño (958 MB menos que Teveration 1 balanced).

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se han documentado capacidades multilingües.
- Requiere el motor Teveration propietario: no es compatible con llama.cpp, Ollama ni LM Studio, lo que limita su integración en ecosistemas estándar de inferencia.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero es necesario verificar las condiciones del modelo base Jeveration, cuya licencia no se detalla en la información disponible.
- Riesgo de alucinación visual: como modelo generativo, puede producir imágenes incoherentes o no fieles al prompt, especialmente en composiciones complejas.
- La resolución de salida documentada es de 512 px; no se especifican capacidades de resolución superior.
- El campo de parámetros totales en safetensors indica 1, un dato no representativo que puede inducir a error en herramientas automáticas de catalogación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni evaluación cualitativa independiente.
- El uso en producción requiere descargar el motor en el primer uso, lo que añade una dependencia de red y de la infraestructura de distribución del autor.

## Enlaces

- Hugging Face: https://huggingface.co/DmitrofNET/Teveration-2
- Modelo base Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Repositorio del motor, bindings, nodos ComfyUI, scripts y benchmarks: https://github.com/DmitrofNETDev/Teveration-2
- Nodos ComfyUI: https://github.com/DmitrofNETDev/Teveration-2/tree/main/comfyui
- Paper de Jeveration: https://arxiv.org/abs/2611.24738
- Paper referenciado: https://arxiv.org/abs/2611.01909
- Paper referenciado: https://arxiv.org/abs/2403.17887
- Teveration 1: https://huggingface.co/DmitrofNET/Teveration-1
