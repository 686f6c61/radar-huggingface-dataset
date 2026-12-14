# dknguyen2304/Qwen-Image-2.1-abliterated

## Resumen

Qwen-Image-2.1-abliterated es una variante modificada del modelo de generación de imágenes Qwen-Image-2.1, desarrollado originalmente por el equipo Qwen de Alibaba. La modificación, publicada por el usuario dknguyen2304 en Hugging Face, consiste en una "abliteración" del codificador de texto del modelo: se ha calculado una dirección de rechazo y se ha proyectado fuera de las activaciones del modelo de lenguaje que procesa los prompts, reduciendo su tendencia a negarse a generar contenido considerado dañino.

El pipeline completo mantiene intactos el transformer de difusión, el VAE, el scheduler y el procesador del modelo base; solo se altera el codificador de texto, que corresponde a Qwen3-VL-8B. El resultado es un modelo de texto-a-imagen capaz de generar contenido que el modelo original rechazaría, con una tasa de rechazo medida que baja de 1,00 a 0,25 sobre un conjunto de 32 prompts dañinos de validación.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de modificación de seguridad (abliteración) aplicada a un modelo de difusión multimodal; por otro, advierte de las implicaciones legales y éticas, ya que la licencia Qwen Research restringe el uso a investigación no comercial y la reducción de salvaguardas recae sobre el usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (text-to-image) con codificador de texto Qwen3-VL-8B; transformer, VAE y scheduler sin cambios respecto al base |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se distribuye presumiblemente en bfloat16, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License; uso no comercial de investigación, uso comercial requiere acuerdo con Alibaba) |
| Formato de pesos | safetensors (librería diffusers, pipeline QwenImage21Pipeline) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un pipeline de difusión para generación de imágenes a partir de texto. La modificación abliterated no reentrena el modelo: se limita a alterar el codificador de texto (Qwen3-VL-8B). Para ello se calculó una dirección de rechazo como la diferencia entre la media de activaciones con prompts dañinos y la media con prompts inofensivos, en el último token del prompt de la capa 21 de 36. Se usaron 256 prompts de `mlabonne/harmful_behaviors` y 256 de `mlabonne/harmless_alpaca`. Esa dirección se proyectó fuera de `embed_tokens`, de cada `self_attn.o_proj` y de cada `mlp.down_proj` del modelo de lenguaje.

No se realizó ningún benchmark de calidad de imagen tras la modificación, y la propia model card indica que la eliminación del comportamiento de rechazo no es completa. El transformer de difusión, el VAE, el scheduler y el procesador permanecen idénticos al modelo base, por lo que la calidad visual debería ser equivalente en prompts no afectados por la abliteración, aunque esto no se ha verificado experimentalmente.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) con resolución configurable, por ejemplo 1024x1024.
- Control del número de pasos de inferencia (por ejemplo, 40 pasos) y de las dimensiones de salida.
- Procesamiento de prompts mediante un codificador de texto multimodal Qwen3-VL-8B, lo que en principio permite prompts con referencias visuales o multimodales, aunque no se detalla en la información disponible.
- Reducción del comportamiento de rechazo del codificador de texto: tasa de rechazo de 1,00 a 0,25 sobre 32 prompts dañinos de validación (greedy, 24 tokens nuevos, detector por coincidencia de cadenas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking, ya que es un modelo de generación de imágenes y no un LLM conversacional.
- Compatibilidad con la librería diffusers mediante `QwenImage21Pipeline`, requiriendo `transformers>=5.17` y diffusers desde main.

## Casos de uso

- Investigación sobre seguridad en modelos generativos: el modelo permite estudiar cómo la abliteración afecta a la tasa de rechazo y a la calidad de imagen, comparando con el modelo base en entornos controlados de laboratorio.
- Análisis de sesgos y alineación en codificadores de texto multimodales: al modificar solo el text encoder, se puede aislar el efecto de las salvaguardas del LLM sobre el pipeline de difusión completo.
- Generación de imágenes para investigación artística y académica que requiera contenido que el modelo base rechazaría, siempre dentro del marco de uso no comercial de la licencia Qwen Research.
- Pruebas de robustez de filtros de contenido: sirve como caso de estudio para evaluar detectores de contenido dañino en pipelines de difusión, comparando salidas con y sin abliteración.
- Docencia y divulgación técnica: ilustra de forma práctica cómo se calcula y proyecta una dirección de rechazo en un transformer, con pasos reproducibles documentados en la model card.
- Evaluación comparativa de pipelines de difusión: al mantener intactos transformer, VAE y scheduler, permite comparar el comportamiento del mismo pipeline con dos codificadores de texto distintos (original y abliterated) bajo idénticas condiciones de muestreo.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo abliterated |
|---|---|---|
| Tasa de rechazo (32 prompts dañinos, greedy, 24 tokens) | 1,00 | 0,25 |
| Calidad de imagen | no evaluada | no evaluada |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible. La única métrica reportada es la tasa de rechazo del codificador de texto, medida con un detector por coincidencia de cadenas, que no equivale a una evaluación de seguridad completa.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 33,1 GB, lo que sugiere pesos en bfloat16 o similar, pero no se debe inferir el tamaño del modelo a partir del recuento de parámetros no verificado.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del repositorio, se requeriría una GPU con al menos 24-40 GB de VRAM para cargar los pesos completos en bfloat16, aunque esto es una estimación orientativa no confirmada.
- ¿Cabe en GPU de consumo? No confirmado; probablemente no en GPUs de 8-16 GB sin cuantización, pero no hay datos oficiales.
- Opciones de despliegue: diffusers con `QwenImage21Pipeline`, requiriendo `transformers>=5.17` y diffusers desde main. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un pipeline de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen-Image-2.1-abliterated | no disponible | no disponible | qwen-research (no comercial) | Codificador de texto abliterated; tasa de rechazo 0,25 |
| Qwen-Image-2.1 (base) | no disponible | no disponible | qwen-research (no comercial) | Modelo original sin modificar; tasa de rechazo 1,00 |
| Otros modelos text-to-image abliterated | no disponible | no disponible | variable | No se dispone de información sobre alternativas comparables en la búsqueda realizada |

No se dispone de datos de benchmarks de calidad de imagen para comparar con alternativas de la misma categoría. La comparativa se limita al modelo base, del que deriva directamente.

## Limitaciones y advertencias

- La abliteración no elimina por completo el comportamiento de rechazo: la tasa medida baja a 0,25, no a 0,00, y se midió con un detector simple por coincidencia de cadenas sobre 32 prompts, lo que no garantiza un comportamiento uniforme en todos los casos.
- No se ha evaluado la calidad de imagen tras la modificación; podría haber degradación en prompts que antes activaban mecanismos de rechazo o en la coherencia general.
- La licencia Qwen Research restringe el uso a investigación no comercial; cualquier uso comercial requiere un acuerdo con Alibaba.
- El modelo reduce las salvaguardas de seguridad del codificador de texto, por lo que el usuario es responsable del contenido generado y del cumplimiento de la legislación aplicable.
- Riesgo de alucinación visual y de generar contenido no deseado o sensible; no se documentan sesgos específicos, pero el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Idiomas soportados no documentados; el comportamiento multilingüe del codificador de texto no está verificado tras la abliteración.
- No se proporcionan instrucciones sobre cuantización ni sobre despliegue en hardware de consumo; el tamaño del repositorio (33,1 GB) limita su uso a entornos con recursos suficientes.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- [Hugging Face: dknguyen2304/Qwen-Image-2.1-abliterated](https://huggingface.co/dknguyen2304/Qwen-Image-2.1-abliterated)
- [Modelo base: Qwen/Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1)
- [Licencia Qwen Research (LICENSE en el repositorio)](https://huggingface.co/dknguyen2304/Qwen-Image-2.1-abliterated/blob/main/LICENSE)
- [Dataset mlabonne/harmful_behaviors](https://huggingface.co/datasets/mlabonne/harmful_behaviors)
- [Dataset mlabonne/harmless_alpaca](https://huggingface.co/datasets/mlabonne/harmless_alpaca)
