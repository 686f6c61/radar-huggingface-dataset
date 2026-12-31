# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

`hletrd/Qwen4-35B-A3B-Uncensored-GGUF` es una redistribución en formato GGUF, cuantizada y con las capas de rechazo suprimidas ("abliterated"), del modelo multimodal `Qwen/Qwen4-35B-A3B` de Alibaba Qwen. Se publica bajo el pipeline `image-text-to-text`, es decir, recibe imágenes y texto y devuelve texto. El autor de la conversión es el usuario `hletrd`, no el equipo de Qwen, y el modelo base se referencia explícitamente como origen de los pesos.

El interés practico de esta ficha es doble: por un lado, ofrece una vía de despliegue en local con llama.cpp y derivados (Ollama, LM Studio, servidores compatibles con OpenAI) gracias al formato GGUF; por otro, el etiquetado "uncensored/abliterated" implica modificaciones en los pesos que alteran el comportamiento de seguridad del modelo original. El repositorio tiene 221.991 descargas y 2 likes, un desequilibrio que sugiere uso industrial de bajo perfil frente a validación comunitaria escasa.

Los datos disponibles son limitados: los metadatos del Hub indican 55.518.065.792 parámetros totales, un repositorio de 556,9 GB (coherente con múltiples archivos GGUF de distintas cuantizaciones) y acceso restringido mediante condiciones que deben aceptarse en Hugging Face. No hay información publicada sobre ventana de contexto, idiomas soportados ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (presumiblemente; no detallado en la informacion disponible) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo sugiere 3B activos en un esquema MoE, sin confirmacion en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado, generado con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información detallada en la documentación proporcionada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `Qwen/Qwen4-35B-A3B`. Los tags del repositorio inclinan a pensar en una arquitectura Mixture-of-Experts con alrededor de 35.000 millones de parámetros activos o totales según nomenclatura convenida, pero el dato oficial de parámetros del Hub (55.518 millones) no coincide con esa denominación y no se acompaña de desglose por capas ni de número de expertos. Tampoco se especifica la composición del dataset, el número de tokens ni si se emplearon RLHF, DPO u otras técnicas de alineación.

La intervención del autor `hletrd` se limita, según los tags, a la conversión a GGUF con calibración imatrix y a la supresión de la capa de rechazo mediante abliteracion. La abliteracion calcula direcciones de activación asociadas a la negativa a responder y las elimina de los pesos; el resultado suele ser un modelo que responde con más frecuencia a consultas que el modelo base rechazaría. Para el despliegue multimodal (imagen+texto), el modelo mantiene el pipeline `image-text-to-text`, lo que implica un codificador visual cuyo detalle arquitectónico y tamaño no aparecen en la documentación disponible.

## Capacidades

- Generación de texto conversacional, según los tags `conversational` y `image-text-to-text`.
- Comprensión de imágenes y texto combinados: el pipeline declarado es multimodal (imagen y texto como entrada, texto como salida).
- Respuestas con rechazo reducido en comparación con el modelo base, debido a la abliteracion aplicada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante interfaces con formato de API compatible.
- Razonamiento, matemáticas, generación de código y tool calling: no disponibles en la información proporcionada; no se puede confirmar su soporte.
- Soporte multilingüe concreto: no disponible.

## Casos de uso

- Despliegue local multimodal sin infraestructura cloud: el formato GGUF permite ejecutar el modelo con llama.cpp o servidores derivados en máquinas con GPU consumer o Apple Silicon, con el requisito de disponer de memoria suficiente para el archivo cuantizado correspondiente.
- Análisis de imágenes en entornos sin conexión: por su nature multimodal, puede procesar capturas, fotografías de producto o documentos escaneados junto con instrucciones de texto, sin enviar los datos a terceros.
- Investigación sobre alineación y seguridad de modelos: comparar las respuestas del modelo abliterado con las del modelo base `Qwen/Qwen4-35B-A3B` permite estudiar cómo cambia la tasa de negativa y la calidad ante consultas sensibles.
- Experimentación con datasets prohibidos en filtros comerciales: equipos de investigación pueden usar el modelo para anotación o exploración de contenido que los modelos alineados rechazan, siempre bajo responsabilidad del operador y con cumplimiento normativo.
- Redacción creativa sin filtros: escritura de ficción con temas violentos o sensibles donde los modelos alineados imponen restricciones frecuentes.
- Prototipado de asistentes de producto con licencia permisiva: la licencia Apache 2.0 del modelo base permite uso comercial sin royalties, siempre que ese uso respete las condiciones de acceso del repositorio y las advertencias de la sección final.
- Fine-tuning local sobre datos propios: al estar en GGUF, el modelo no es directamente entrenable con herramientas estándar, pero puede usarse como referencia de comportamiento; para fine-tuning se requeriría volver a los pesos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Ni la ficha del Hub ni los metadatos descritos incluyen puntuaciones en MMLU, HumanEval, GSM8K, MMBench ni otras métricas, ni tampoco una comparativa oficial con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de ~55,5 mil millones de parámetros en cuantización Q4_K_M ocupa aproximadamente 32–34 GB de memoria; las variantes de mayor precisión (Q8_0, BF16) escalan hacia 60 GB y 111 GB respectivamente. Estos cálculos son estimaciones a partir del número de parámetros y no cifras publicadas por el autor.
- GPU recomendadas: se requiere al menos una GPU profesional con 48 GB o más (A6000, L40S, A100 80 GB, H100) para las cuantizaciones de mayor calidad; con cuantizaciones Q4 puede ser viable en dos RTX 4090 de 24 GB o en una RTX 4090 con descarga a memoria del sistema, con caída de rendimiento.
- Cabe en GPU consumer: sí, con cuantizaciones Q3/Q4 distribuidas entre dos GPUs o con offload parcial a RAM en una única RTX 4090 o RTX 5090; en una sola GPU de 24 GB no cabe en Q4 completo.
- Opciones de despliegue: llama.cpp, Ollama (requiere crear el Modelfile desde el archivo GGUF), LM Studio, llama-cpp-python, vLLM (soporte GGUF experimental), servidores compatibles con la API de OpenAI. TGI no se ha confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso | Comentario |
|---|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-GGUF | 55.518 millones (metadatos) | no disponible | Sí (image-text-to-text) | Apache 2.0 | Restringido (gated) | Modelo cuantizado GGUF con abliteracion |
| Qwen/Qwen4-35B-A3B (base) | 55.518 millones (metadatos) | no disponible | Sí | Apache 2.0 | no disponible en la información aportada | Modelo original sin modificar; alineado |
| Alternativas GGUF de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible | No se ofrecen datos de otros repositorios en la información proporcionada |

No se dispone de datos de otras alternativas comparables en la información aportada; la comparativa se limita al modelo base y a esta conversión.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado direcciones de activación que producen rechazo. Es esperable un aumento de respuestas dañinas, incorrectas o no seguras ante solicitudes sensibles, y una degradación funcional en áreas no relacionadas con seguridad (matemáticas, razonamiento complejo) por la modificación de pesos.
- Riesgo de alucinación: inherente a los modelos de este tamaño y agravado por la falta de benchmarks de la versión modificada.
- Licencia: la ficha declara Apache 2.0, pero el repositorio está en acceso restringido (gated); el uso comercial debe consultar las condiciones que se aceptan en Hugging Face, que pueden añadir requisitos no reflejados en la licencia.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la longitud de contexto efectiva tras la conversión a GGUF.
- Calidad de la cuantización: generada con imatrix por un tercero; no hay comparativa publicada frente al modelo base a la misma cuantización.
- Tamaño del repositorio: 556,9 GB; la descarga completa requiere espacio significativo y la selección de una única variante GGUF.
- Soporte y mantenimiento: 2 likes y un repositorio de terceros no oficial; sin garantías de actualización ni de soporte del equipo Qwen.
- Despliegue multimodal en llama.cpp: la compatibilidad con el codificador visual puede variar según la versión del runtime y del archivo GGUF, y debe verificarse en pruebas.
- Reputación y cumplimiento: el operador asume la responsabilidad legal del contenido generado, especialmente en sectores regulados (salud, finanzas, menores, educación).

## Enlaces

- Hugging Face (modelo): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor de la conversión: https://huggingface.co/hletrd
- No se han identificado papers, blogs, repositorios de código ni demos adicionales en la búsqueda web asociada a esta ficha.
