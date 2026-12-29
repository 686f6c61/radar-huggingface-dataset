# 6kuro/qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante comunitaria del modelo Qwen4-35B-A3B de Qwen (Alibaba Cloud), modificada mediante tecnicas de ablacion direccional (abliteration) para suprimir el comportamiento de rechazo del modelo original. La modificacion la firma el usuario 6kuro y se ha generado con la herramienta Heretic v2.2.0.dev0 (commit 0112b4f, con un parche local para dar soporte a la arquitectura qwen4_moe). No se ha realizado ningun reentrenamiento ni fine-tuning: solo se han alterado los pesos originales.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, y con capacidad de entrada image-text-to-text segun los metadatos del repositorio. Es relevante para desarrolladores e investigadores que necesitan un modelo MoE de gran tamano con ventana de contexto amplia y sin filtros de seguridad por defecto, para tareas de evaluacion de robustez, red-teaming o despliegues donde el control de contenido se delegue en capas externas. El repositorio ocupa 111,9 GB y publica bajo licencia Apache 2.0.

Hay que tener en cuenta que se trata de una modificacion no oficial, no afiliada ni respaldada por Alibaba Cloud ni por el equipo de Qwen, y que la propia model card advierte de que se han eliminado las salvaguardas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts) segun los metadatos; detalles de capas, cabezas y atencion no disponibles |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo; recuento sin verificar por el autor |
| Parametros activos | 3.000 millones (3B), segun el nombre del modelo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se publica en safetensors sin cuantizar; el tamanos de 111,9 GB es compatible con pesos de precision alta en el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 111,9 GB) |
| Libreria / pipeline | transformers, text-generation |
| Modalidad de entrada | image-text-to-text (segun tags del repo) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Herramienta de modificacion | Heretic v2.2.0.dev0 (commit 0112b4f, con parche local para qwen4) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es Qwen4 MoE, un transformer de tipo mixture-of-experts con 35B de parametros totales y 3B activos por token. La variante aqui descrita no modifica la arquitectura: aplica ablacion direccional sobre los pesos para reducir la probabilidad de generar rechazos, sin reentrenamiento ni fine-tuning. La herramienta Heretic, en su version modificada localmente para reconocer la arquitectura qwen4, identifica y desplaza los vectores de direccion asociados a la conducta de rechazo.

No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base, ni sobre las etapas de alineamiento (RLHF, DPO u otras) del original. Tampoco se documentan innovaciones tecnicas adicionales. La unica evaluacion publicada por el autor es la de Heretic integrada: 6/100 rechazos y una divergencia KL de 0,0391 respecto al modelo original, lo que indica un cambio de distribucion pequeno pero detectado en la eliminacion de filtros.

## Capacidades

- Generacion de texto en modo texto y con entradas de imagen (tag image-text-to-text en el repositorio).
- Razonamiento y procesamiento de instrucciones generales heredadas del modelo base Qwen4-35B-A3B, sin datos publicados para cuantificarlas con benchmarks.
- Supresion del comportamiento de rechazo: segun el autor, el modelo declina en 6 de cada 100 casos frente a un modelo base alineado, lo que lo hace util para evaluar respuestas sin bloqueo.
- Capacidad MoE: solo activa 3B de los 35B parametros por token, lo que reduce el coste computacional respecto a un modelo denso de 35B.
- Soporte de tool calling, agentes, razonamiento multi-paso, modos de pensamiento (thinking) y capacidades de codigo o matematicas: no documentados de forma especifica en la model card; se heredarian del modelo base en la medida en que este los ofrezca.
- Multilingue: los idiomas no estan listados en el repositorio.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite medir hasta que punto un modelo de la familia Qwen4 sin alineamiento de rechazo genera contenido sensible, y comparar con el original (divergencia KL = 0,0391) para calibrar filtros externos.
- Investigacion sobre ablacion direccional: permite reproducir y estudiar el efecto de Heretic sobre una arquitectura MoE de 35B, analizando que direcciones de activacion corresponden al comportamiento de rechazo.
- Despliegue con control de contenido delegado: en entornos donde la moderacion se hace en una capa externa (por ejemplo, un filtro de entrada/salida en el gateway de inferencia), un modelo sin salvaguardas internas evita rechazos innecesarios en tareas legitimas como analisis de documentos sensibles.
- Generacion de codigo en pipelines internos: la naturaleza MoE con 3B activos permite ejecutar inferencia en hardware moderadamente limitado en comparacion con un modelo denso de 35B; se integraria en tools de CI/CD si el modelo base soporta tool calling.
- Procesamiento de documentos con imagen (OCR, extraccion de tablas, vision sobre capturas): la etiqueta image-text-to-text del repositorio indica soporte de vision, aprovechable en revision de facturas, capturas de pantalla o PDF renderizado.
- Evaluacion comparativa de alineamiento: sirve como referencia experimental para medir cambios de seguridad entre la version original y la ablacionada, util en publicaciones y auditorias.
- Clasificacion y extraccion de texto en lote: el coste por token es bajo al activar 3B parametros, lo que favorece tareas repetitivas de extraccion de entidades sobre volumenes elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo publica las metricas internas de Heretic:

| Metrica | Valor |
|---|---|
| Tasa de rechazos | 6/100 |
| Divergencia KL respecto al modelo original | 0,0391 |

## Requisitos de hardware

- El repositorio pesa 111,9 GB en safetensors, lo que indica pesos en precision alta (probablemente BF16) del modelo de 35B. Para inferencia en BF16 harian falta alrededor de 70-80 GB solo en pesos, mas cache KV; no es una estimacion oficial y depende de la arquitectura exacta, no documentada.
- En consumer GPU no cabe en precision completa; en cuantizacion 4-bit se podria acercar a los 20-25 GB, lo que encajaria en una RTX 4090 de 24 GB o en dos tarjetas de 16 GB, siempre que se genere una cuantizacion GGUF o similar (el repo no publica cuantizaciones).
- Para despliegue sin cuantizar se recomendarian GPUs de 80 GB (A100, H100) o configuraciones multi-GPU; no hay recomendaciones oficiales.
- Opciones de despliegue: transformers (libreria etiquetada en el repositorio). vLLM, llama.cpp, Ollama y TGI no estan documentados; la arquitectura qwen4_moe requeriria soporte en el motor elegido, y llama.cpp u Ollama dependerian de que exista una conversion a GGUF.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, el throughput esperado es bastante superior al de un denso de 35B con el mismo hardware, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 6kuro/qwen4-35B-A3B-abliterated | 35B totales, 3B activos | no disponible | Apache 2.0 | Abliterado, 6/100 rechazos, KL 0,0391 |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | Apache 2.0 | Modelo base alineado, con salvaguardas |
| Alternativas abliterated de otras familias | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa se limita al par modelo base / variante abliterada, porque no se dispone de informacion sobre otros modelos MoE de 35B con 3B activos en la busqueda proporcionada.

## Limitaciones y advertencias

- Se han eliminado las salvaguardas del modelo: la tasa de rechazo baja a 6/100, por lo que puede producir contenido danino, ofensivo o inapropiado y no declinar peticiones que el original rechazaria.
- La divergencia KL de 0,0391 indica cambios moderados en la distribucion de salida, pero su efecto real sobre calidad en tareas concretas no esta evaluado con benchmarks.
- La herramienta Heretic se parcheo localmente para soportar qwen4_moe, por lo que los resultados pueden diferir de los del repositorio oficial.
- Es una modificacion no oficial, sin afiliacion ni respaldo de Alibaba Cloud ni del equipo de Qwen.
- Licencia Apache 2.0: permite uso comercial, pero el uso queda bajo responsabilidad del desplegador, que debe cumplir normativa y terminos de servicio de su jurisdiccion.
- El autor descarga toda garantia (modelo "AS IS") y declara que el usuario asume todo el riesgo.
- No hay informacion sobre idiomas, tamano de contexto, sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- No hay cuantizaciones publicadas, lo que limita el despliegue en consumer GPU sin trabajo adicional.
- El recuento de parametros del repositorio esta sin verificar por el autor; no se debe inferir VRAM a partir de el sin medir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/6kuro/qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Heretic: https://github.com/Vinay-Umrethe/heretic
