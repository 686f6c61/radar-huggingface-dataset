# ccharnkij/gemma-4-31B-it-Uncensored

## Resumen

Gemma-4-31B-it-Uncensored es un ajuste fino (fine-tune) del modelo google/gemma-4-31B-it, publicado por el usuario ccharnkij en Hugging Face. El objetivo declarado del autor es eliminar los filtros de seguridad y los comportamientos de rechazo del modelo base, permitiendo conversaciones abiertas, incluido contenido para adultos. Se trata, por tanto, de un derivado "sin censura" de un modelo multimodal de Google, no de un modelo entrenado desde cero.

El modelo conserva la arquitectura y el peso del Gemma 4 de 31B parámetros de Google, con 31.273.088.876 parámetros totales según los safetensors del repositorio, y mantiene la naturaleza multimodal texto-imagen del original. El ajuste se realizó mediante LoRA (Low-Rank Adaptation), lo que implica que el cambio respecto al base es un adaptador de bajo rango, aunque el repositorio se distribuye en formato safetensors con un tamaño de 62,6 GB.

Su relevancia es limitada y muy específica: se orienta a investigación sobre alineación, evaluación de mecanismos de rechazo y experimentación con modelos sin filtros. No es un modelo recomendado para producción ni para uso comercial general, pese a la licencia Apache 2.0 declarada, y cuenta con un volumen de adopción muy bajo (11 descargas y 0 likes en el momento de la ficha). El autor indica que el modelo no es 100 % libre de rechazos y que el modo sin razonamiento produce mejores resultados que el modo con razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-31B-it); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio aparte (gemma-4-31B-it-Uncensored-GGUF); niveles concretos no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de 31B parámetros que procesa texto e imágenes (pipeline image-text-to-text). El ajuste fino se realizó con LoRA, según la model card, lo que sugiere que se entrenó un adaptador de bajo rango sobre los pesos del base en lugar de un reentrenamiento completo. El autor no documenta el dataset de ajuste, el número de tokens, la composición de los datos ni si hubo RLHF o DPO; toda esa información figura como no disponible.

La única innovación declarada es la eliminación de los comportamientos de rechazo y de los filtros de seguridad del modelo base, con capacidad de generar contenido para adultos. El autor advierte que el "uncensoring" es zero-shot y no está garantizado al 100 %, especialmente con el modo de razonamiento activado, y recomienda iniciar chats nuevos para temas sensibles, no mezclar temas sensibles con temas triviales y usar el modo sin razonamiento (non-thinking) para obtener mejores resultados. No se documentan detalles sobre decodificación especulativa, atención lineal ni otras técnicas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imágenes junto con texto (image-text-to-text), por lo que puede responder preguntas sobre imágenes.
- Modo de razonamiento (thinking) presente en el base, aunque el autor señala que el modo sin razonamiento funciona mejor para el comportamiento sin censura.
- Generación de contenido para adultos y respuesta a peticiones que el modelo base rechazaría.
- Capacidades multilingües: la model card solo declara inglés (en); no se documentan otros idiomas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo thinking del base sugiere cierta capacidad de razonamiento, pero no se detalla.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo con las del base google/gemma-4-31B-it para estudiar qué tipos de peticiones se rechazan en cada uno y cómo cambia el comportamiento tras un ajuste LoRA.
- Evaluación de mecanismos de rechazo: usar el modelo como sujeto de pruebas en pipelines de red-teaming para medir la robustez de los filtros de seguridad de un modelo derivado.
- Experimentación con contenido creativo para adultos: redacción de ficción o narrativa para mayores de edad en entornos controlados, aprovechando la eliminación de rechazos declarada por el autor.
- Análisis multimodal de imágenes sin restricciones: descripción y discusión de imágenes que el modelo base podría declinar comentar, con fines de investigación.
- Estudio de degradación por cuantización: comparar el comportamiento del safetensors con la versión GGUF en llama.cpp u Ollama para medir cómo afecta la cuantización a las respuestas sin censura.
- Docencia y divulgación sobre fine-tuning con LoRA: ilustrar cómo un adaptador de bajo rango modifica el comportamiento de un modelo de 31B sin reentrenarlo desde cero.
- Pruebas de robustez conversacional: evaluar la consistencia del modelo en conversaciones largas y con mezcla de temas, tal como advierte el autor en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~62,6 GB de pesos): no cabe en GPU de consumo; requiere GPUs de centro de datos con al menos 80 GB de VRAM, como A100 80GB o H100 80GB, y probablemente varias unidades para contexto largo.
- Cuantización GGUF: el repositorio GGUF del autor permite usar llama.cpp, Ollama y text-generation-webui; los requisitos concretos dependen del nivel de cuantización, que no se detalla en la información disponible.
- GPU de consumo: no se puede confirmar que quepa en RTX 4090 (24 GB) o similares en precisión completa; solo sería viable con cuantizaciones agresivas del GGUF, cuyos tamaños no están documentados.
- Opciones de despliegue: llama.cpp, Ollama y text-generation-webui mediante el GGUF; para safetensors se requieren frameworks compatibles con transformers, aunque no se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ccharnkij/gemma-4-31B-it-Uncensored | 31,27B | no disponible | Sí (texto+imagen) | apache-2.0 | Hugging Face, 11 descargas |
| google/gemma-4-31B-it (base) | 31B (aprox.) | no disponible | Sí (texto+imagen) | no disponible en la información | Hugging Face (modelo oficial de Google) |
| Alternativas "uncensored" de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El "uncensoring" no es total: el autor reconoce que el modelo puede seguir produciendo rechazos, sobre todo con el modo de razonamiento activado, y recomienda regenerar la respuesta.
- Eliminación deliberada de filtros de seguridad: el modelo puede generar contenido para adultos, potencialmente dañino o inapropiado; el propio autor lo restringe a fines de investigación y educativos.
- Riesgo de alucinación: no documentado específicamente, pero inherente a los modelos de lenguaje; el ajuste LoRA no aporta garantías adicionales.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado y podría degradarse respecto al base.
- Longitud de contexto: no documentada en la información disponible.
- Licencia: se declara Apache 2.0, pero al derivar de un modelo de Google conviene verificar los términos del modelo base antes de cualquier uso comercial; el autor limita explícitamente el uso a investigación y educación.
- Adopción muy baja (11 descargas, 0 likes) y autor individual sin historial verificado en la información disponible: menor fiabilidad y soporte que un modelo oficial.
- No hay información sobre tool calling, agentes ni evaluación de seguridad independiente.
- El repositorio ocupa 62,6 GB, lo que complica su despliegue en entornos con almacenamiento o ancho de banda limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccharnkij/gemma-4-31B-it-Uncensored
- Versión GGUF: https://huggingface.co/ccharnkij/gemma-4-31B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/ccharnkij
