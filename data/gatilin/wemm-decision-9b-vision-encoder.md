# gatilin/wemm-decision-9b-vision-encoder

## Resumen

WeMM-Decision-9B vision encoder es un componente visual extraído de forma no oficial del modelo multimodal tencent/WeMM-Decision-9B. Lo publica el usuario gatilin en Hugging Face como un repositorio independiente que contiene únicamente la torre de visión del modelo original: el patch embedder, los bloques transformer y el merger visual. No se incluye el modelo de lenguaje, la cabeza de decisión, los módulos OCR ni el pipeline de procesamiento completo.

El interés de esta ficha es acotado: no se trata de un modelo autónomo, sino de un extracto de pesos pensado para reutilizar el encoder visual dentro de otros sistemas o para inspeccionar su funcionamiento. El repositorio ocupa 0,9 GB y contiene 456.010.480 parámetros almacenados en safetensors, correspondientes a 333 tensores con prefijo `visual.*` del modelo base.

La relevancia es fundamentalmente práctica para investigadores que quieran estudiar o reutilizar la parte visual de WeMM-Decision-9B sin descargar el modelo completo, que está sujeto a acceso restringido (gated) en el repositorio oficial de Tencent. Conviene subrayar que el componente por sí solo no realiza puntuación de decisiones ni cubre las funciones del sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (Qwen3_5VisionModel) con patch embedder, bloques transformer y visual merger |
| Parametros totales | 456.010.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente visual, no gestiona contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP32/BF16; no se especifica) |
| Idiomas soportados | no disponible (componente sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente corresponde a la torre visual del modelo WeMM-Decision-9B, implementada como una instancia de `Qwen3_5VisionModel` en Transformers. Incluye 333 tensores que cubren el patch embedder, una serie de bloques transformer y el merger visual que proyecta las características de imagen hacia el espacio del modelo de lenguaje. Los nombres y valores de los tensores se han preservado respecto al modelo original, según indica la model card.

No se dispone de información sobre el proceso de entrenamiento del componente aislado: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La model card del extracto no documenta estos detalles y el repositorio upstream está restringido. La validación realizada por el autor consiste en una prueba de humo en CPU con FP32 sobre una imagen de COCO128 redimensionada a 64 × 64, usando el patch, la normalización y la configuración de merge del modelo original, con salidas finitas. Esta prueba no evalúa el tamaño de imagen por defecto, vídeo, OCR ni la puntuación de decisiones.

## Capacidades

- Extracción de características visuales a partir de imágenes, mediante el patch embedder y los bloques transformer incluidos.
- Proyección de características visuales al espacio del modelo de lenguaje a través del merger visual.
- Integración con el procesador de imágenes del modelo upstream (se incluyen `preprocessor_config.json` y `source_config.json`).
- No incluye generación de texto, razonamiento, código, matemáticas ni visión de extremo a extremo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües propias.
- No realiza puntuación de decisiones (decision scoring); esa función reside en el modelo completo, no en este extracto.

## Casos de uso

- Investigación de arquitecturas multimodales: permite inspeccionar y analizar los pesos de la torre visual de WeMM-Decision-9B sin necesidad de acceder al repositorio restringido del modelo completo.
- Reutilización del encoder visual en pipelines propios: se puede cargar con `load_visual('.')` e integrar en sistemas que necesiten extraer características de imagen y proyectarlas a un espacio compatible con un LLM.
- Comparación de pesos entre variantes: la model card documenta una comparación con el componente visual de WeMM-Video-9B, en la que 129 de 333 tensores son idénticos byte a byte y 204 difieren; útil para estudiar qué partes cambian entre variantes.
- Docencia y experimentación: sirve como ejemplo práctico de extracción de componentes de un modelo multimodal grande y de validación de tensores contra una implementación de referencia.
- Desarrollo de sistemas de decisión propios: si se dispone del resto de piezas (LLM, cabeza de decisión, OCR), este encoder puede actuar como entrada visual del sistema.
- Auditoría de modelos: permite verificar la integridad y correspondencia de pesos con el modelo original mediante los ficheros `extraction.json` y `tensor_mapping.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 456 millones de parámetros, en FP32 ocuparía aproximadamente 1,8 GB de pesos; en BF16/FP16, unos 0,9 GB. A ello hay que sumar activaciones y memoria del procesador de imágenes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es suficiente. Para FP32 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: carga mediante el módulo `component` incluido en el repositorio y Transformers (`Qwen3_5VisionModel`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; la única referencia es una prueba de humo en CPU con una imagen de 64 × 64, sin métricas de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/wemm-decision-9b-vision-encoder | 456 M (solo vision) | no aplica | Apache-2.0 | Publico en HF |
| gatilin/wemm-video-9b-vision-encoder | no disponible en la informacion | no aplica | no disponible | Publico en HF |
| tencent/WeMM-Decision-9B (completo) | no disponible | no disponible | Apache-2.0 | Restringido (gated) |

No se dispone de datos de rendimiento comparativo entre estas variantes; la única comparación documentada es de pesos (129 tensores idénticos y 204 distintos entre las dos extracciones visuales), que no determina comportamiento ni rendimiento.

## Limitaciones y advertencias

- El componente no es un modelo autónomo: no genera texto, no razona y no realiza puntuación de decisiones; requiere el resto del sistema para funcionar de extremo a extremo.
- La extracción es no oficial y no implica el respaldo de Tencent; el repositorio upstream está restringido.
- La validación se limita a una prueba de humo en CPU con una imagen de 64 × 64; no se ha evaluado el tamaño de imagen por defecto, vídeo, OCR ni el sistema completo.
- La procedencia se basa en la lectura de rangos de bytes seleccionados del shard oficial, sin descarga ni hash independiente del shard completo; la integridad debe verificarse con los ficheros `extraction.json` y `tensor_mapping.json`.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma del componente aislado, ya que no procesa lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo upstream, que pueden imponer restricciones adicionales.
- Al ser un componente visual, cualquier uso en producción debe acompañarse de una validación propia sobre el tamaño de imagen y el pipeline reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/wemm-decision-9b-vision-encoder
- Modelo base: https://huggingface.co/tencent/WeMM-Decision-9B
- Componente visual de WeMM-Video-9B: https://huggingface.co/gatilin/wemm-video-9b-vision-encoder
