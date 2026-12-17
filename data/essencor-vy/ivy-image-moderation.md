# essencor-vy/Ivy-Image-Moderation

## Resumen

Ivy-Image-Moderation es un modelo de clasificacion de imagenes para moderacion de contenido desarrollado por essencor-vy. Se construye a partir de google/siglip2-base-patch16-224, un modelo de vision-lenguaje de tipo SigLIP 2, y se distribuye en formato ONNX cuantizado a int8 con licencia Apache 2.0. La tarea principal es clasificar imagenes en tres categorias de contenido sensible: gore, pornografia y simbolos de odio.

El modelo esta orientado a pipelines de moderacion automatica de contenido, con un enfoque en latencia baja: el autor afirma que la clasificacion se realiza habitualmente en menos de 100 ms. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja la cuantizacion int8 y el formato ONNX, y lo hace adecuado para despliegues en entornos con recursos limitados.

Es relevante para equipos que necesitan un filtro de seguridad de imagenes ligero y autoalojado, sin depender de APIs externas de moderacion. No obstante, la informacion publicada es escasa: no se detallan datos de entrenamiento, metricas de rendimiento ni evaluaciones de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (base, patch16-224), derivado de google/siglip2-base-patch16-224 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de clasificacion de imagen, no generativo) |
| Tipos de cuantizacion | int8 (formato ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |
| Pipeline | image-classification |
| Tamano del repositorio | 0,1 GB |
| Categorias de salida | gore, pornografia, simbolo de odio |

## Arquitectura y entrenamiento

El modelo se basa en SigLIP 2, una familia de modelos de vision-lenguaje que emplea una funcion de perdida sigmoidea sobre pares imagen-texto, en lugar de la softmax contrastiva de CLIP. La variante concreta indicada es google/siglip2-base-patch16-224, con parches de 16x16 y resolucion de entrada de 224x224. El modelo se ha convertido a ONNX y cuantizado a int8, lo que reduce el tamano y mejora la latencia de inferencia en CPU y GPU.

No se dispone de informacion sobre el proceso de entrenamiento o ajuste fino: no se especifican el numero de tokens, la composicion del dataset, si se aplico aprendizaje supervisado con etiquetas de las tres categorias, ni tecnicas de aumento de datos o balanceo de clases. Tampoco se detalla si el ajuste se realizo sobre la cabeza de clasificacion del modelo base o mediante fine-tuning completo. La unica afirmacion tecnica del autor es que el modelo categoriza correctamente y con rapidez imagenes en las tres clases indicadas.

## Capacidades

- Clasificacion de imagenes en tres categorias de moderacion: gore, pornografia y simbolo de odio.
- Inferencia en formato ONNX con cuantizacion int8, orientada a baja latencia (el autor indica habitualmente menos de 100 ms por imagen).
- Pipeline de image-classification compatible con el ecosistema de Hugging Face y con runtimes ONNX.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan modos especiales como thinking, vision generativa o audio.
- El modelo es de clasificacion, no generativo: no produce texto ni descripciones.

## Casos de uso

- Moderacion previa a la publicacion en plataformas UGC: el modelo se ejecuta como filtro en el pipeline de subida de imagenes y bloquea o marca contenido gore, pornografico o con simbolos de odio antes de que llegue a otros usuarios. La latencia inferior a 100 ms indicada por el autor permite procesar imagenes en tiempo real.
- Filtrado de resultados en motores de busqueda de imagenes: se aplica como etapa de post-procesado sobre los resultados recuperados para retirar contenido sensible antes de mostrarlo, aprovechando el formato ONNX int8 para escalar horizontalmente.
- Revision de contenido en foros y comunidades: integrado en un servicio de moderacion que clasifica imagenes adjuntas en publicaciones y comentarios, generando colas de revision humana para los casos marcados.
- Saneamiento de datasets de entrenamiento: se usa para detectar y excluir imagenes con contenido sensible antes de incorporar un corpus a un pipeline de entrenamiento de modelos de vision.
- Moderacion en aplicaciones de mensajeria: el modelo puede ejecutarse en el servidor o en el borde para analizar imagenes enviadas en chats y aplicar politicas de la plataforma, gracias a su tamano reducido (0,1 GB).
- Cumplimiento normativo en plataformas infantiles: como capa de comprobacion automatizada que registra y bloquea contenido inapropiado en entornos con requisitos legales de proteccion de menores.
- Pre-filtrado en pipelines de anotacion: reduce el volumen de imagenes que llegan a anotadores humanos en tareas de etiquetado, derivando solo los casos dudosos a revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo afirma que el modelo clasifica correctamente y con rapidez, con latencias habitualmente inferiores a 100 ms, pero no se aportan metricas como precision, recall, F1, AUC ni matrices de confusion por categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,1 GB en ONNX int8, el modelo cabe holgadamente en memoria de cualquier GPU consumer y tambien puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, y tambien es viable la inferencia en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, dado el tamano reducido del artefacto (0,1 GB).
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no son adecuados para un modelo de clasificacion de imagenes de este tipo.
- Latencia y throughput estimados: el autor indica habitualmente menos de 100 ms por imagen; no se especifica el hardware de referencia ni el throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivy-Image-Moderation | no disponible (base SigLIP2 base) | no aplica (clasificacion) | no disponible; latencia <100 ms segun autor | Apache 2.0 | Hugging Face, ONNX int8 |
| google/siglip2-base-patch16-224 | no disponible en la informacion | no aplica (clasificacion) | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos de moderacion de imagenes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas en la informacion proporcionada. No se pueden establecer comparaciones cuantitativas fiables.

## Limitaciones y advertencias

- No se publican metricas de evaluacion: se desconocen la precision, el recall y la tasa de falsos positivos y falsos negativos por categoria, lo que impide validar su fiabilidad en produccion.
- Riesgo de sesgos: no se documenta la composicion del dataset de entrenamiento ni si las tres categorias estan equilibradas; es probable que el modelo herede sesgos de SigLIP 2 y del corpus de ajuste.
- Riesgo de alucinacion en clasificacion: como clasificador, puede asignar etiquetas incorrectas a imagenes ambiguas, artisticas o de contexto cultural especifico; no se documenta calibracion de confianza.
- Cobertura limitada: solo cubre tres categorias (gore, pornografia, simbolo de odio); no detecta otras formas de contenido sensible como violencia no explicita, acoso, desinformacion o contenido autolesivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/siglip2-base-patch16-224 tambien es Apache 2.0; deben respetarse las condiciones de ambas licencias y las politicas de uso de Hugging Face.
- Etiqueta not-for-all-audiences: el repositorio esta marcado como no apto para todas las audiencias, lo que refleja la naturaleza sensible de las categorias que clasifica.
- Idiomas: no disponible; al ser un clasificador de imagenes, la relevancia linguistica es limitada, pero no se documenta el tratamiento de texto o simbolos en distintos idiomas.
- Caveat para produccion: la ausencia de benchmarks y de documentacion de entrenamiento recomienda validar el modelo con un conjunto propio antes de desplegarlo en un sistema de moderacion real.

## Enlaces

- Hugging Face: https://huggingface.co/essencor-vy/Ivy-Image-Moderation
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Imagen de ejemplo en la model card: https://cdn-uploads.huggingface.co/production/uploads/6b23248a3a483c86d30b5e30/ZUKIfJjZ6xYYvEtNMsgxQ.png
