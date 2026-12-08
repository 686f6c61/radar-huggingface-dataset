# gatilin/wemm-video-9b-vision-encoder

## Resumen

WeMM-Video-9B Vision Encoder es un export de investigación que contiene únicamente los tensores del codificador visual (`model.visual.*`) del modelo multimodal tencent/WeMM-Video-9B, publicado por el usuario gatilin en Hugging Face. No se trata de un modelo completo, sino de un componente extraído: incluye la torre de visión de 27 capas, el embedder de parches de píxeles y el merger espacial, y excluye explícitamente el codificador de audio, el modelo de lenguaje, la sincronización y el chat audio-vídeo completo.

El interés de esta ficha es acotado pero relevante para quien investiga arquitecturas multimodales: permite reutilizar o auditar el front-end visual de un modelo de 9B de parámetros sin arrastrar el resto del sistema. El componente tiene 456.010.480 parámetros en BF16, anchura oculta de 1152, 16 cabezas de atención y una salida de merger de 4096 dimensiones, lo que lo sitúa en una escala distinta a las torres de visión de las variantes WeMM-Video 2B y 4B.

La licencia es Apache-2.0, heredada del modelo original, y el repositorio ocupa 0,9 GB. Es importante subrayar que no es un modelo generativo ni un pipeline de extracción de características listo para producción: es un bundle de pesos y código de referencia para reproducción e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de visión transformer (27 capas) con pixel patch embedder y spatial merger; componente extraído de un modelo multimodal mayor |
| Parametros totales | 456.010.480 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (333 tensores BF16) |

## Arquitectura y entrenamiento

El componente corresponde a la implementación visual oficial del modelo fuente tencent/WeMM-Video-9B, en la revisión `c72d71171d1144f3b87195d2a349cea634e58e36`. La torre tiene 27 capas, anchura oculta de 1152 y 16 cabezas de atención; el merger espacial proyecta a una anchura de salida de 4096, que es la interfaz hacia el resto del sistema multimodal (no incluido). El repositorio conserva `component.py`, que instancia la implementación visual del código fuente original en `native_source/` y carga estrictamente los tensores visuales, junto con `source_config.json` y `preprocessor_config.json` con la configuración de origen.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del export no los documenta. La verificación realizada por el autor se limita a comprobar que las claves, formas, dtype y valores de los tensores se preservan respecto al origen, que los ficheros de código coinciden byte a byte con la fuente fijada y que el metadata LFS de los shards coincide con el espejo oficial en ModelScope. Como validación funcional, dos imágenes COCO redimensionadas a 224×224 pasaron forwards visuales estrictos en FP32 sobre CPU, y la atención explícita coincidió con SDPA en las capas primera, intermedia y final.

## Capacidades

- Extracción de características visuales a partir de imágenes, con salida de embeddings de anchura 4096 tras el merger espacial.
- Procesamiento de parches de píxeles mediante el patch embedder incluido.
- Integración como front-end visual dentro de una arquitectura multimodal mayor, siempre que se aporte el resto del sistema (no incluido en este repositorio).
- No incluye generación de texto, razonamiento, código, matemáticas ni tool calling: el modelo de lenguaje está excluido.
- No incluye capacidades de audio ni chat audio-vídeo completo.
- No se documentan capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Auditoría de arquitecturas multimodales: cargar la torre de visión de forma aislada para inspeccionar formas, atención y proyecciones del front-end visual de WeMM-Video-9B sin desplegar el modelo completo.
- Investigación en alineación visión-lenguaje: usar los embeddings de 4096 dimensiones como entrada a un conector propio y estudiar cómo se comporta el merger espacial con distintas resoluciones de imagen.
- Reproducción de resultados: el bundle incluye código fuente fijado y configuración de preprocesado, lo que permite reproducir forwards visuales en FP32 sobre CPU y comparar con SDPA.
- Desarrollo de prototipos de extracción de características: emplear el componente como extractor de features visuales en pipelines de investigación donde no se necesita el modelo de lenguaje.
- Comparación entre escalas: contrastar esta torre de 9B (anchura 1152, 27 capas) con las de WeMM-Video 2B y 4B para estudiar el impacto de la profundidad y anchura en la representación visual.
- Docencia y formación: material de estudio para explicar cómo se descompone un modelo multimodal en componentes y cómo se valida una extracción de pesos frente a la fuente original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta validaciones de integridad (coincidencia de tensores, forwards en FP32 sobre CPU y comparación de atención explícita con SDPA), sin métricas de calidad de tarea, y advierte explícitamente que no se validan audio, rendimiento vídeo-lenguaje ni calidad end-to-end.

## Requisitos de hardware

- El repositorio ocupa 0,9 GB y los pesos suman 456 millones de parámetros en BF16, por lo que la inferencia en precisión completa requiere del orden de 1 GB de memoria para los pesos, más activaciones y buffers según resolución de entrada.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como en A100 y H100.
- La validación documentada se ejecutó en CPU en FP32, lo que sugiere que el componente es viable incluso sin GPU para pruebas de integridad.
- Opciones de despliegue: al ser un componente extraído con código propio (`component.py`), el uso previsto es la carga directa con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/wemm-video-9b-vision-encoder | 456 M | no disponible | Torre de visión extraída | Apache-2.0 | Hugging Face |
| tencent/WeMM-Video-9B (origen) | no disponible | no disponible | Modelo multimodal completo | Apache-2.0 | Hugging Face |
| Torres de visión de WeMM-Video 2B y 4B | no disponible | no disponible | Torres de visión extraídas | Apache-2.0 | Referenciadas en la model card |

La model card señala que la torre de 9B tiene anchura y profundidad distintas a las de 2B y 4B, que sus 297 nombres de tensor comunes tienen formas diferentes y que incorpora 36 tensores adicionales, según `wemm2b_comparison.json`. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- No es un modelo autónomo: carece de modelo de lenguaje, codificador de audio y mecanismos de sincronización, por lo que no puede generar texto ni mantener conversaciones.
- La validación publicada es de integridad de pesos y forwards visuales en FP32 sobre CPU; no cubre calidad de tarea, audio, vídeo-lenguaje ni rendimiento end-to-end.
- El autor indica que los shards completos del origen no se descargaron ni hashearon de forma independiente; la verificación se apoya en metadata LFS y en la caché de rangos del espejo.
- Las dos imágenes de prueba se redimensionaron a 224×224, por debajo del mínimo del procesador de origen, lo que limita la extrapolación a resoluciones de producción.
- Riesgo de alucinación y sesgos: no aplica directamente al no ser generativo, pero los sesgos del dataset visual original pueden persistir en los embeddings.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe preservarse la atribución y los avisos del modelo fuente tencent/WeMM-Video-9B.
- No se documentan idiomas soportados ni longitud de contexto, y el uso en producción requeriría reconstruir el sistema multimodal completo alrededor de este componente.

## Enlaces

- Repositorio del componente: https://huggingface.co/gatilin/wemm-video-9b-vision-encoder
- Modelo base: https://huggingface.co/tencent/WeMM-Video-9B
- Revisión fijada del modelo base: `c72d71171d1144f3b87195d2a349cea634e58e36`
- Espejo oficial en ModelScope (WeChat-Vision): referenciado en la model card, sin URL explícita
- Ficheros de validación incluidos en el repo: `validation.json` y `wemm2b_comparison.json`
