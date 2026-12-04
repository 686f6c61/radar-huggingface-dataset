# darkneighbor667/Qwen-Image-2.1

## Resumen

Qwen-Image-2.1 es un modelo unificado de generación de imágenes a partir de texto y de edición de imágenes, desarrollado por el equipo Qwen (Alibaba). Se distribuye en Hugging Face a través del repositorio del usuario darkneighbor667, que replica la publicación oficial de Qwen. El modelo resuelve dos tareas con un único conjunto de pesos: síntesis de imágenes desde cero a partir de una descripción textual y modificación de imágenes existentes mediante instrucciones en lenguaje natural, incluyendo edición local con máscaras o anotaciones.

La arquitectura es un Diffusion Transformer (DiT) de tipo single-stream con 32 capas y aproximadamente 7.115 millones de parámetros en su componente de generación visual. Incorpora atención de granularidad mixta y reutilización de caché KV de prefijo para reducir el coste computacional en inferencia. Una de sus características diferenciales es la generación nativa de imágenes con canal alfa (RGBA), lo que permite producir elementos con transparencia real sin postprocesado.

Es relevante porque combina generación, edición y transparencia en un solo modelo de tamaño contenido, admite hasta 10 imágenes de referencia en una misma edición y soporta resoluciones de hasta 2752×1536 píxeles con proporciones de aspecto predefinidas. La licencia es de investigación (Qwen Research License), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) single-stream, 32 capas, atención de granularidad mixta |
| Parametros totales | 7.115.124.736 (~7,1 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card solo documenta bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo se basa en un Diffusion Transformer con 32 capas single-stream, un diseño en el que las representaciones de texto e imagen se procesan conjuntamente en lugar de mantener ramas separadas. La model card destaca dos innovaciones de eficiencia: atención de granularidad mixta, que combina distintos niveles de resolución de atención para equilibrar calidad y coste, y reutilización de caché KV de prefijo, que evita recomputar la parte condicionante compartida entre pasos o entre ediciones sucesivas.

El pipeline de diffusers asociado es `QwenImage21Pipeline` y requiere torch >= 2.4.0, transformers >= 5.17 y una versión de diffusers instalada desde el repositorio Git. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card tampoco especifica el número de pasos de inferencia óptimo más allá de los 40 usados en los ejemplos.

## Capacidades

- Generación de imágenes a partir de texto en resoluciones de hasta 2752×1536 píxeles, con proporciones 1:1, 4:3, 3:4, 3:2, 2:3, 16:9 y 9:16.
- Generación nativa de imágenes RGBA con canal alfa y fondo transparente, sin necesidad de recorte posterior.
- Edición de imágenes guiada por instrucciones en lenguaje natural (por ejemplo, cambiar el fondo de una fotografía).
- Edición localizada mediante círculos, anotaciones pintadas o máscaras separadas.
- Soporte de hasta 10 imágenes de referencia en una misma operación, con preservación de identidad de personas y productos.
- Extracción de sujetos a partir de fotografías para generar capas transparentes.
- Renderizado de texto dentro de la imagen con tipografía mejorada respecto a versiones anteriores.
- Mejora en iluminación de retratos y detalles finos según la model card.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo generativo de imágenes y no de un modelo de lenguaje.

## Casos de uso

- Diseño de material gráfico con transparencia: generación directa de stickers, iconos y elementos de interfaz en RGBA para integrarlos en webs o aplicaciones sin trabajo de recorte manual.
- Edición de producto en comercio electrónico: sustitución de fondos y ajuste de iluminación de fotografías de catálogo mediante instrucciones textuales, manteniendo la identidad del producto gracias a las imágenes de referencia.
- Composición de escenas con varias personas: generación de fotografías de grupo a partir de retratos de referencia individuales, útil para prototipado de campañas publicitarias.
- Creación de ilustraciones para editorial y marketing: generación de imágenes en proporciones 16:9 o 3:2 directamente adaptadas a formatos de banner y portada.
- Retoque localizado en flujos de posproducción: uso de máscaras o anotaciones para modificar solo una región de la imagen (ropa, fondo, objetos) sin regenerar el resto.
- Prototipado rápido de conceptos visuales: iteración sobre prompts con semilla fija para explorar variantes de una misma idea antes de encargar el trabajo a un diseñador.
- Extracción de sujetos para composición: aislamiento de personas u objetos de fotografías para reutilizarlos como capas en herramientas de diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~7,1 mil millones de parámetros en bfloat16, los pesos ocupan aproximadamente 14 GB, a los que hay que sumar la memoria de activaciones y del codificador de texto, por lo que se recomienda un mínimo orientativo de 24 GB.
- GPU recomendadas: no especificadas en la model card; por volumen de parámetros, encajan GPU de 24 GB o más (RTX 4090, A100 40/80 GB, H100).
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) con bfloat16; en tarjetas de 16 GB requeriría offload a CPU.
- Opciones de despliegue: pipeline `QwenImage21Pipeline` de diffusers; la model card documenta `enable_model_cpu_offload()` para reducir el uso de VRAM. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Los ejemplos usan 40 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Edicion | Transparencia RGBA | Licencia |
|---|---|---|---|---|---|
| Qwen-Image-2.1 | ~7,1 mil millones (DiT) | hasta 2752×1536 | si, hasta 10 referencias | si, nativa | qwen-research |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables de otros modelos comparables de generacion y edicion de imagenes con transparencia nativa, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso comercial; es necesario revisar el acuerdo antes de desplegar el modelo en producción.
- No se documentan sesgos específicos, pero al ser un modelo generativo de imágenes entrenado con datos no descritos, puede reproducir estereotipos visuales y demográficos.
- Riesgo de alucinación visual: puede generar texto ilegible o detalles incoherentes en escenas complejas, especialmente con muchos elementos o tipografía densa.
- No se especifican los idiomas soportados en los prompts; la model card está en inglés y no hay evidencia de rendimiento multilingüe.
- El repositorio analizado es una réplica de un tercero (darkneighbor667) con solo 22 descargas; para producción conviene usar el repositorio oficial de Qwen.
- El tamaño del repositorio es de 33,1 GB, lo que implica requisitos de almacenamiento y tiempos de descarga considerables.
- No se documentan límites de longitud de prompt ni de número de pasos más allá de los ejemplos.
- La preservación de identidad con imágenes de referencia puede fallar en escenarios de oclusión o iluminación extrema; no hay métricas publicadas al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/darkneighbor667/Qwen-Image-2.1
- Repositorio oficial en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- Formulario de feedback: https://alidocs.dingtalk.com/notable/share/form/v01WgZOZA5DaVQPeqLX_dv19yqvsgs3oebp3pcjys_1qX0QQ0?source=link
