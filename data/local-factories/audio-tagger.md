# local-factories/audio-tagger

## Resumen

`local-factories/audio-tagger` no es un modelo entrenado por su autor, sino un espejo de descarga (mirror) de pesos ya publicados por terceros. Concretamente, aloja una copia byte a byte (mismo SHA-256) del modelo `MIT/ast-finetuned-audioset-10-10-0.4593`, el Audio Spectrogram Transformer (AST) desarrollado por Yuan Gong, Yu-An Chung y James Glass en el MIT y afinado sobre AudioSet. El repositorio no incluye reentrenamiento, conversión ni edición alguna de los ficheros originales.

El modelo subyacente es un transformer de visión aplicado a espectrogramas de audio: convierte una señal de audio en una representación tiempo-frecuencia y la procesa como si fuera una imagen para clasificar eventos sonoros. Está afinado sobre AudioSet, un corpus de etiquetado débil con 527 clases de eventos acústicos (música, voz, animales, objetos, entornos, etc.). El nombre `10-10-0.4593` referencia la configuración de entrenamiento y la métrica de evaluación (mean average precision, mAP, de aproximadamente 0,4593).

Su relevancia práctica es la de un clasificador de audio de referencia, ampliamente citado, con licencia permisiva BSD-3-Clause y un tamaño de repositorio de 0,3 GB, lo que lo hace ligero y desplegable en hardware modesto. Es útil como bloque de etiquetado acústico en pipelines de búsqueda, moderación o análisis de contenido, aunque su naturaleza de mirror implica que el mantenimiento y la documentación dependen del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer tipo ViT sobre espectrogramas de audio |
| Parametros totales | no disponible (no declarado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en ventanas de espectrograma, valor no declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de eventos sonoros, no dependiente de idioma) |
| Licencia | BSD-3-Clause (Copyright (c) 2021, Yuan Gong) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un Audio Spectrogram Transformer: toma un espectrograma log-mel de la señal de audio, lo divide en parches y los procesa con un transformer con atención global, siguiendo el esquema de Vision Transformer adaptado a representaciones tiempo-frecuencia. Esta aproximación permite modelar dependencias de largo alcance en el audio sin recurrir a convoluciones, y fue una de las primeras en demostrar que un transformer puro podía competir con arquitecturas CNN en clasificación de audio.

El afinado se realizó sobre AudioSet, un dataset de etiquetado débil con 527 clases de eventos acústicos. El sufijo `10-10` del nombre hace referencia a la configuración de entrenamiento (parches de 10x10) y `0.4593` a la métrica mAP obtenida en evaluación. No se dispone en la información proporcionada de detalles sobre número de tokens de audio, composición exacta del dataset, ni sobre si hubo etapas de RLHF o DPO (no aplicables en un clasificador). El repositorio es un mirror sin modificaciones, por lo que no introduce innovaciones técnicas propias.

## Capacidades

- Clasificación de eventos sonoros en 527 clases de AudioSet (música, voz, animales, objetos, entornos, etc.).
- Etiquetado multi-etiqueta: una misma ventana de audio puede activar varias clases simultáneamente.
- Extracción de embeddings de audio para tareas downstream (búsqueda, clustering, recomendación).
- Procesamiento de audio representado como espectrograma log-mel.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües en sentido lingüístico; opera sobre señal acústica.
- No dispone de modo thinking, visión ni audio generativo (es un clasificador, no un modelo generativo).

## Casos de uso

- Etiquetado automático de archivos de audio: clasificar grabaciones de un repositorio en las 527 clases de AudioSet para indexarlas y hacerlas buscables por tipo de sonido.
- Moderación de contenido acústico: detectar eventos como gritos, alarmas o determinados entornos sonoros en plataformas que alojan audio generado por usuarios.
- Análisis de entornos urbanos: procesar grabaciones de sensores para identificar fuentes de ruido (tráfico, obras, naturaleza) en estudios de contaminación acústica.
- Enriquecimiento de metadatos en podcasts y archivos sonoros: generar etiquetas de eventos para mejorar la búsqueda y la recomendación dentro de un catálogo.
- Extracción de embeddings para búsqueda por similitud: usar las representaciones internas del modelo como vector de audio para sistemas de recuperación o clustering.
- Preetiquetado en pipelines de anotación: generar etiquetas iniciales que revisores humanos corrigen, reduciendo el coste de curación de datasets de audio.
- Detección de eventos en grabaciones de vigilancia o domótica: identificar sonidos de interés (cristales rotos, alarmas) como señal de alerta, siempre con validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El nombre del modelo incluye el valor `0.4593`, que corresponde a la métrica mAP reportada por los autores originales para esta configuración, pero no se dispone en la información proporcionada de la tabla completa de resultados ni de comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repositorio de 0,3 GB en safetensors, la inferencia en precisión completa requiere previsiblemente menos de 1 GB de VRAM, aunque el dato exacto no está declarado.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente; se recomiendan tarjetas como RTX 3060, RTX 4090, A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas consumer modernas, dado el tamaño reducido del repositorio.
- Opciones de despliegue: al ser un modelo de la familia transformers con pesos safetensors, es compatible con Hugging Face Transformers y con servidores de inferencia que soporten dicho formato; no se confirma soporte de llama.cpp, Ollama o vLLM en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos suficientes para establecer una comparativa numérica con alternativas de la misma categoría. Como referencia cualitativa, el modelo subyacente (AST afinado en AudioSet) es comparable en tarea a clasificadores de audio como PANNs o BEATs, pero no se han aportado parámetros, contexto ni métricas de estos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| audio-tagger (AST AudioSet) | no disponible | no disponible | BSD-3-Clause | mirror en Hugging Face |
| Alternativas de clasificación de audio | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un mirror: el autor del repositorio no mantiene ni soporta el modelo; los ficheros son copias byte a byte de los originales.
- No es un modelo generativo: no produce texto, código ni respuestas; solo etiquetas de clasificación acústica.
- Riesgo de falsos positivos y negativos en clases poco representadas de AudioSet; el etiquetado débil del dataset original limita la precisión por clase.
- Sesgos heredados del dataset AudioSet: sobrerrepresentación de ciertos entornos y fuentes sonoras, y posible sesgo geográfico y cultural en las grabaciones.
- Limitaciones de contexto: la clasificación opera sobre ventanas de audio; eventos muy largos o solapados pueden no capturarse bien.
- No dispone de soporte multilingüe ni de comprensión semántica del habla; no sustituye a un sistema de reconocimiento de voz.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endorsement; debe conservarse el aviso de copyright de Yuan Gong y no usar los nombres de los titulares para promocionar productos derivados.
- Para producción, conviene validar el modelo en el dominio concreto de aplicación y considerar el preetiquetado con revisión humana.

## Enlaces

- Repositorio mirror: https://huggingface.co/local-factories/audio-tagger
- Modelo original: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Revisión original referenciada: f826b80d
