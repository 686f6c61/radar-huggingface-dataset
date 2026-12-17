# essencor-vy/Ivy-Automatic-Text-Moderation

## Resumen

Ivy-Automatic-Text-Moderation es un modelo de clasificacion de texto para moderacion de contenido, publicado por el usuario essencor-vy en Hugging Face. Se trata de una version cuantizada a int8 y exportada a ONNX del modelo base KoalaAI/Text-Moderation, que a su vez deriva de la familia DeBERTa-v3. El modelo esta disenado para detectar contenido inseguro o inapropiado en textos en ingles, con enfasis adicional en la deteccion de informacion personal identificable (PII).

El modelo resuelve el problema de filtrar y clasificar contenido generado por usuarios o por otros sistemas de IA en pipelines de moderacion, con un formato optimizado para inferencia en produccion (ONNX + int8) que reduce el tamano del repositorio a aproximadamente 0,1 GB. Es relevante para desarrolladores que necesitan un clasificador ligero, desplegable en CPU o GPU de gama baja, con una licencia permisiva (OpenRAIL) para uso comercial.

El pipeline declarado es text-classification, el idioma soportado es exclusivamente ingles y la arquitectura subyacente es DeBERTa-v3, un transformer encoder con atencion disentangled y mecanismo de embeddings mejorado respecto a BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | en (ingles) |
| Licencia | openrail |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base KoalaAI/Text-Moderation emplea la arquitectura DeBERTa-v3, un transformer encoder que introduce atencion disentangled (separacion entre contenido y posicion en el calculo de atencion) y un mecanismo de embeddings mejorado que sustituye los embeddings absolutos por embeddings de contenido y posicion relativos. Esta arquitectura es especialmente adecuada para tareas de clasificacion de texto porque captura dependencias de largo alcance con menor coste computacional que los modelos decoder-only.

La version Ivy-Automatic-Text-Moderation ha sido cuantizada a int8 y exportada al formato ONNX, lo que reduce el tamano y acelera la inferencia en entornos de produccion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card incluye la metrica accuracy entre las metricas declaradas, pero no se proporcionan valores numericos.

## Capacidades

- Clasificacion de texto para moderacion de contenido en ingles.
- Deteccion de contenido inseguro o inapropiado (categorias concretas no disponibles).
- Deteccion de informacion personal identificable (PII), segun los tags del modelo.
- Inferencia optimizada mediante ONNX e int8, adecuada para despliegue en CPU.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara soporte multilingue: solo ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de comentarios en plataformas UGC: el modelo clasifica cada comentario entrante y permite filtrar automaticamente contenido inapropiado antes de su publicacion, con inferencia en CPU gracias a la cuantizacion int8.
- Filtrado de salidas de chatbots: se puede integrar como capa de seguridad posterior a la generacion de un LLM para detectar respuestas que contengan contenido no permitido o PII antes de mostrarlas al usuario.
- Deteccion de PII en formularios y tickets de soporte: el modelo puede marcar textos que contengan datos personales (nombres, direcciones, identificadores) para su redaccion o anonimizacion antes de almacenarlos.
- Pipeline de moderacion en tiempo real en edge: al ser ONNX int8 y ocupar unos 0,1 GB, puede desplegarse en dispositivos con recursos limitados o en contenedores ligeros sin GPU.
- Pre-filtrado en sistemas de anotacion: se usa para priorizar manualmente los textos sospechosos en flujos de revision humana, reduciendo el volumen que llega a los moderadores.
- Clasificacion por lotes en procesos batch: para auditar grandes volumenes de texto historico (foros, reseñas, registros) y generar informes de incidencia de contenido inseguro.
- Capa de seguridad en APIs publicas: como microservicio que valida el texto de entrada de una API antes de procesarlo con modelos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara la metrica accuracy, pero no incluye valores numericos ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,1 GB en formato ONNX int8, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; al ser un modelo encoder pequeno cuantizado a int8, es viable en CPU y en GPUs consumer de gama baja.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime es la opcion natural por el formato de pesos; tambien podria desplegarse con servidores compatibles con ONNX. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Idiomas |
|---|---|---|---|---|---|
| Ivy-Automatic-Text-Moderation | no disponible | no disponible | ONNX int8 | openrail | en |
| KoalaAI/Text-Moderation (modelo base) | no disponible | no disponible | no disponible | no disponible | en |
| DeBERTa-v3 (familia base) | no disponible | no disponible | safetensors | MIT (segun variante) | en |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de moderacion (por ejemplo, modelos de la familia Llama Guard o similares), ya que no se han proporcionado resultados de benchmarks ni especificaciones detalladas del modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para moderar contenido en castellano u otros idiomas.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- La licencia OpenRAIL impone restricciones de uso responsable; conviene revisar los terminos completos antes de uso comercial.
- Al ser una cuantizacion int8, puede haber una perdida de precision respecto al modelo base en formato completo; no se han publicado metricas comparativas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se declara longitud de contexto ni parametros totales, lo que dificulta estimar el rendimiento en textos largos.
- No se declara soporte de tool calling ni de agentes; no debe usarse como modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/essencor-vy/Ivy-Automatic-Text-Moderation
- Modelo base: https://huggingface.co/KoalaAI/Text-Moderation
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
