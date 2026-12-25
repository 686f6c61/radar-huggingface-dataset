# lucid-dl/jit-huge-16

## Resumen

JiT-H/16 es un modelo generativo de imágenes de tipo Transformer puro que opera directamente sobre parches de píxeles, sin autoencoder ni tokenizador, y que predice la imagen limpia en lugar del ruido. Lo desarrollan Tianhong Li y Kaiming He (MIT) y esta ficha corresponde al port oficial del checkpoint JiT-H/16 a la librería Lucid, publicado por el usuario lucid-dl en Hugging Face.

El modelo está entrenado sobre ImageNet-1K a resolución 256x256 y se distribuye para generación de imágenes condicionada por clase (etiquetas de ImageNet). Con 952,5 millones de parámetros y unas 182 GFLOPs por muestra, reporta un FID-50K de 1,86 y un Inception Score de 303,4 según la Tabla 7 del paper. El peso del repositorio ocupa 3,8 GB en formato safetensors.

Su relevancia actual radica en la línea de investigación de "volver a lo básico": demuestra que un Transformer plano sobre píxeles, sin representaciones latentes comprimidas, puede competir con enfoques basados en difusión latente en calidad de generación cuando se diseña adecuadamente el objetivo de denoising. La licencia MIT facilita su uso y estudio, aunque la información disponible sobre el modelo es escasa fuera del repositorio y el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer plano (plain Transformer) sobre parches de píxeles, sin autoencoder ni tokenizador; objetivo de predicción de imagen limpia (denoising generativo) |
| Parametros totales | 952,5M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica en términos de contexto de texto) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (modelo de generación de imágenes, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca `lucid`) |

## Arquitectura y entrenamiento

JiT-H/16 es un Transformer estándar que toma parches de píxeles de la imagen como entrada y predice directamente la imagen limpia ("predicts the clean image"), en lugar de estimar el ruido como en los modelos de difusión habituales. No utiliza autoencoder ni tokenizador latente: el espacio de trabajo son los propios píxeles, lo que elimina la dependencia de un VAE y sus reconstrucciones. La variante "H/16" indica tamaño *huge* y parches de 16x16 píxeles, con 182 GFLOPs por muestra a 256x256.

El modelo se entrenó sobre ImageNet-1K, con condicionamiento por clase (etiquetas de ImageNet) y capacidad de generación no condicional. El muestreo por defecto emplea 50 pasos de Heun con classifier-free guidance de 2,2 sobre tiempos en el intervalo (0,1 ; 1). Los pesos distribuidos corresponden a `checkpoint-last.pth, model_ema1` (pesos promediados utilizados por el sampler oficial), renombrados sin modificar los bytes; la conversión difiere como máximo en 6,4e-6 respecto a la red oficial en una pasada en float32 sobre CPU. No se dispone de detalles sobre composición del dataset, número de tokens/iteraciones de entrenamiento ni uso de RLHF/DPO (no aplica a un modelo de imagen).

## Capacidades

- Generación de imágenes condicionada por clase de ImageNet (256x256, 1000 clases).
- Generación incondicional de imágenes (el pipeline de Hugging Face se declara `unconditional-image-generation`).
- Muestreo con pasos de Heun y classifier-free guidance configurables (por defecto 50 pasos, CFG 2,2).
- Salida en rango aproximado [-1, 1] con forma (N, 3, 256, 256).
- Inferencia en distintos backends a través de la librería Lucid (el ejemplo de la model card usa `"metal"`, es decir, Apple Silicon).
- No dispone de soporte de texto, tool calling, agentes ni capacidades multilingües, al ser un modelo de imagen.

## Casos de uso

- Generación sintética de datos etiquetados para clasificación de imágenes: muestrear imágenes por clase de ImageNet para augmentar datasets de entrenamiento o validar pipelines de clasificación en dominios con pocos datos.
- Investigación en modelos generativos sin tokenizador: validar hipótesis sobre denoising directamente en píxeles y comparar con enfoques latentes (LDM, DiT+VAE) en un entorno reproducible con Lucid.
- Evaluación de métricas generativas (FID, Inception Score) como referencia: usar el checkpoint como línea base de calidad en benchmarks internos de generación condicionada a 256x256.
- Pruebas de concepto en Apple Silicon: el ejemplo oficial en `"metal"` permite experimentar con el modelo en hardware de sobremesa de Apple sin GPU NVIDIA.
- Generación incondicional de imágenes para estudio de la distribución aprendida: explorar diversidad y sesgos de ImageNet sin condicionamiento de clase.
- Enseñanza y prototipado de arquitecturas Transformer para visión: analizar un Transformer plano de ~1B parámetros aplicado a imagen con objetivos de predicción directa.

## Benchmarks y rendimiento

| Modelo | FID-50K (ImageNet 256x256) | Inception Score | Parametros | GFLOPs |
|---|---|---|---|---|
| JiT-H/16 | 1,86 | 303,4 | 952,5M | 182 |

Los valores corresponden a la Tabla 7 del paper (arXiv:2511.13720), con 50 pasos de Heun y CFG 2,2 sobre tiempos en (0,1 ; 1); la model card indica explícitamente que no se han vuelto a medir en este repositorio. No se han publicado en la información disponible resultados comparativos adicionales (por ejemplo, frente a otros modelos generativos en la misma tabla de la ficha).

## Requisitos de hardware

- VRAM estimada: ~3,8 GB de pesos en float32 según el tamaño del repo; la inferencia en float16/bfloat16 requeriría aproximadamente la mitad, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no hay perfiles de hardware publicados en la información disponible; por tamaño (~1B parámetros) es desplegable en GPU con 8–16 GB de VRAM en precisión reducida, y el ejemplo oficial funciona en Apple Silicon (`"metal"`).
- Cabe en GPU consumer: previsiblemente sí (RTX 3090/4090, Apple M-series), condicionado a la disponibilidad de la librería Lucid y a los kernels soportados; no consta en la documentación.
- Opciones de despliegue: la librería `lucid` es la única vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen de este tipo sin port).
- Latencia y throughput: no disponibles (no hay mediciones publicadas en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiT-H/16 | 952,5M | 256x256, ImageNet-1K | FID-50K 1,86; IS 303,4 | MIT | Hugging Face (lucid-dl/jit-huge-16), GitHub LTH14/JiT |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible para construir una comparativa numérica fiable.

## Limitaciones y advertencias

- Modelo de imagen: no procesa ni genera texto, por lo que no sirve para tareas de lenguaje, tool calling ni agentes.
- Restringido a dominio ImageNet-1K (1000 clases) y resolución 256x256; no es un modelo de propósito general para generación de imágenes fuera de esa distribución.
- Riesgo de sesgos heredados de ImageNet-1K: las imágenes generadas reflejarán los sesgos y limitaciones de las clases y anotaciones del dataset.
- La model card advierte de que las cifras de FID e Inception Score son las del paper y no se han re-medido en el port; pueden existir pequeñas diferencias por entorno de ejecución.
- Licencia MIT, permisiva para uso comercial, aunque el uso debe respetar las condiciones del dataset subyacente y del paper original.
- Dependencia de la librería Lucid (poco extendida) y de sus kernels por dispositivo (`"metal"` en el ejemplo); la portabilidad a CUDA u otros backends no está documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria escasos.
- No se documentan cuantizaciones oficiales ni requisitos de hardware; la planificación de despliegue en producción debe hacerse mediante pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/lucid-dl/jit-huge-16
- Paper (arXiv): https://arxiv.org/abs/2511.13720
- Repositorio oficial de JiT: https://github.com/LTH14/JiT
- Librería Lucid: https://github.com/lucid-official/lucid
