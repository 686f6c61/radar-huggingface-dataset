# k391160334/HM-qwen38-27B-v16

## Resumen

HM-qwen38-27B-v16 es un modelo multimodal de tipo imagen-texto-a-texto publicado por el usuario k391160334 en Hugging Face, aparentemente derivado de la familia Qwen 3.5 (el campo `architecture` de los metadatos del Hub es `qwen3_5`). El checkpoint pesa unos 27.780 millones de parámetros en pesos completos y se distribuye en formato `safetensors` para su uso con la librería `transformers`, con un tamaño de repositorio de 55,6 GB.

El modelo está orientado a conversación multimodal: acepta entradas de imagen y texto y genera texto, lo que lo sitúa en la categoría de modelos visión-lenguaje para tareas de descripción, pregunta-respuesta sobre imágenes y diálogo multi-turno. Su relevancia actual es limitada pero destacable por su licencia Apache 2.0, permisiva para uso comercial, y por declararse compatible con endpoints de inferencia (`endpoints_compatible`).

La publicación tiene 0 descargas y 0 me gusta en el momento de la consulta, está marcada como gated (requiere aceptar condiciones en Hugging Face) y la model card no aporta información sobre datos de entrenamiento, benchmarks ni idiomas soportados, por lo que esta ficha se limita a los metadatos disponibles del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal imagen-texto-a-texto; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors completos en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros metadatos del Hub: pipeline `image-text-to-text`, librería `transformers`, compatibilidad con endpoints (`endpoints_compatible`), región `us`, tamaño del repositorio 55,6 GB, acceso restringido (gated).

## Arquitectura y entrenamiento

Los metadatos del Hub indican el tipo de arquitectura `qwen3_5` y una modalidad de entrada imagen-texto con salida de texto, lo que implica un codificador visual acoplado a un modelo de lenguaje de tipo transformer. No se ha publicado en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni el componente de proyección multimodal.

Tampoco hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras fases de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Todos estos datos figuran como no disponibles.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto) según el pipeline declarado `image-text-to-text`.
- Diálogo conversacional multi-turno (etiqueta `conversational`).
- Comprensión de imágenes y respuesta en lenguaje natural, deducida de la modalidad declarada.
- Compatibilidad con la librería `transformers` y con endpoints de inferencia del Hub.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Capacidad de modo de razonamiento (`thinking mode`) o audio: no disponible.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el modelo acepta imagen y texto y devuelve una descripción en lenguaje natural, útil para generar metadatos de catálogos de producto o archivos fotográficos.
- Pregunta-respuesta visual en asistentes internos: se puede integrar un chat donde el usuario sube una captura, un diagrama o una factura y pregunta sobre su contenido.
- Accesibilidad: generación de descripciones textuales de imágenes para lectores de pantalla o para audiolibros.
- Moderación de contenido visual asistida: el modelo puede redactar informes textuales de lo que aparece en una imagen para revisión humana posterior.
- Extracción estructurada desde documentos escaneados: combinando una entrada de imagen con instrucciones de texto se pueden obtener resúmenes o campos clave en formato conversacional.
- Prototipado de aplicaciones multimodal con `transformers` y endpoints: al declararse `endpoints_compatible`, es desplegable como servicio gestionado para pruebas de integración sin infraestructura propia.
- Investigación sobre la familia Qwen 3.5: el checkpoint sirve como base para experimentos de fine-tuning multimodal con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): alrededor de 56 GB solo para pesos, por lo que requiere GPU de 80 GB o divisiones multi-GPU (por ejemplo, 2 x A100 40 GB o 2 x RTX 4090 de 24 GB con paralelismo de tensor).
- Cuantización: no hay archivos GGUF ni AWQ/GPTQ publicados en el repo; si se cuantiza a 8 bits el requisito baja a unos 28 GB (una A100 40 GB o un H100 80 GB con margen), y a 4 bits a unos 14-16 GB, lo que permitiría RTX 4090 24 GB o RTX 3090 24 GB.
- GPU recomendadas para pesos completos: H100 80 GB, A100 80 GB o A100 40 GB en configuración multi-GPU; en consumer, RTX 4090/3090 solo tras cuantización.
- Opciones de despliegue: `transformers` con el servidor de inferencia estándar, `vLLM` y `TGI` para pesos safetensors si la arquitectura está soportada; `llama.cpp` y Ollama requieren conversión previa a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HM-qwen38-27B-v16 | ~27,8 mil millones | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen 3.5 (modelos oficiales de la familia) | no disponible | no disponible | Apache 2.0 (según familia Qwen) | Repositorios oficiales de Alibaba Qwen |
| Otros modelos imagen-texto de ~27 mil millones | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos de rendimiento en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Repositorio publicado por una cuenta individual sin historial verificable (0 descargas, 0 me gusta) y creado en la misma fecha de la consulta: la procedencia del checkpoint no está documentada.
- Acceso restringido (gated): requiere aceptar condiciones antes de descargar los pesos.
- Ausencia total de model card: no consta el dataset de entrenamiento, la ventana de contexto, los idiomas ni evaluaciones, lo que impide verificar el comportamiento real del modelo.
- Riesgo de sesgos y de alucinación: inherente a los modelos generativos multimodales y no cuantificado aquí por falta de datos.
- Licencia Apache 2.0 permisiva para uso comercial, pero al ser un modelo derivado conviene verificar el cumplimiento de las atribuciones de la obra original.
- El tamaño de 27,8 mil millones de parámetros implica costes de despliegue altos en precisión completa; sin cuantizaciones publicadas, la puesta en producción exige GPUs de 40-80 GB.
- No hay indicios de soporte de tool calling ni de agentes, por lo que su uso en pipelines complejos debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k391160334/HM-qwen38-27B-v16
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
