# keras/ministral_3_14b_instruct_2512_en

## Resumen

Ministral 3 14B Instruct es la variante de instrucciones del modelo de mayor tamano de la familia Ministral 3, publicada por Mistral AI y distribuida en este repositorio por el equipo de Keras a traves de KerasHub. Se trata de un modelo multimodal de lenguaje que combina un decodificador de texto de 13,5B parametros con un codificador visual Pixtral de 0,4B parametros, alcanzando un total de 13,95B parametros en 40 capas. Acepta entradas de imagen y texto, y esta disenado para despliegue en el borde y en entornos de bajos recursos.

El modelo resuelve el problema de disponer de capacidades multimodales y de instrucciones en un tamano manejable, con una ventana de contexto de 256k tokens y soporte para decenas de idiomas, entre ellos ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe. La variante instruct anade seguimiento de instrucciones, soporte de system prompts, function calling nativo y salida JSON, lo que la hace adecuada para casos de uso agenticos.

Este repositorio concreto contiene los pesos en formato Keras para su uso con la libreria keras-hub, servidos mediante la arquitectura Mistral3 con embeddings rotatorios escalados con YaRN. Es relevante ahora porque permite ejecutar un modelo multimodal de 14B con contexto muy largo desde el ecosistema Keras, con backend intercambiable entre JAX, PyTorch y TensorFlow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral3) con codificador visual Pixtral |
| Parametros totales | 13,95B (13,5B decodificador de texto + 0,4B codificador visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe (entre otros) |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2.0 |
| Formato de pesos | Keras (keras-hub); no disponible en otros formatos en este repo |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 40 capas y 13,5B parametros en el decodificador de texto, acoplado a un codificador visual Pixtral de 0,4B parametros que procesa imagenes como entrada adicional al texto. Utiliza embeddings rotatorios escalados con YaRN, lo que permite extender la ventana de contexto hasta 256k tokens. La familia Ministral 3 se publica en tres tamanos (3B, 8B y 14B), cada uno con tres variantes: base, instruct y reasoning.

La variante instruct esta afinada para seguimiento de instrucciones y conversacion, con soporte de system prompts, function calling nativo y salida JSON. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que la variante reasoning esta entrenada para razonar paso a paso en matematicas, codigo y tareas STEM, pero no detalla la metodologia de entrenamiento de la variante instruct.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en conversaciones multi-turno.
- Comprension de imagenes junto con texto: el prompt admite marcadores de imagen que se expanden a varios cientos de tokens.
- Razonamiento y resolucion de tareas de matematicas, codigo y STEM (especialmente en la variante reasoning).
- Soporte de system prompts para definir el comportamiento del asistente.
- Function calling nativo para integracion con herramientas externas.
- Salida en formato JSON para pipelines estructurados.
- Capacidades multilingues en decenas de idiomas, incluidos espanol, frances, aleman, italiano, portugues, chino, japones, coreano y arabe.
- Ventana de contexto de 256k tokens para documentos e historiales largos.
- Uso agentico con razonamiento multi-paso (segun la model card, las variantes instruct y reasoning lo soportan).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales largos gracias a su ventana de 256k tokens, manteniendo contexto de interacciones previas y documentos de soporte en la misma sesion.
- Generacion de codigo en produccion: el soporte de function calling y salida JSON permite integrarlo en pipelines de CI/CD para generar parches, describir cambios o invocar herramientas de build y test.
- Analisis de documentos con imagenes: al aceptar entradas visuales, puede procesar capturas, diagramas o formularios escaneados junto con texto explicativo, util en tareas de extraccion y verificacion.
- Asistentes agenticos multi-paso: la combinacion de function calling, JSON y contexto largo lo hace adecuado para orquestar tareas que requieren varias llamadas a herramientas y razonamiento encadenado.
- Traduccion y localizacion multilingue: con soporte de decenas de idiomas, puede emplearse para traducir documentacion tecnica o contenido de producto entre los idiomas cubiertos.
- Despliegue en el borde y entornos de bajos recursos: su tamano de 14B y su diseno para edge lo hacen viable en infraestructura limitada, con backend Keras intercambiable entre JAX, PyTorch y TensorFlow.
- Generacion de informes estructurados: la salida JSON permite producir datos parseables para integracion en sistemas de gestion o analitica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa, un modelo de 13,95B parametros en precision completa requiere del orden de 28 GB solo para pesos, y las necesidades reales dependen de la cuantizacion y del backend.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: KerasHub con backends JAX, PyTorch y TensorFlow; no se detallan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 14B Instruct (este) | 13,95B | 256k | Si (Pixtral) | Apache 2.0 | KerasHub |
| Ministral 3 8B Instruct | 8,92B | 256k | Si (Pixtral) | Apache 2.0 | KerasHub |
| Ministral 3 3B Instruct | 3,85B | 256k | Si (Pixtral) | Apache 2.0 | KerasHub |

La informacion disponible no incluye modelos de otros fabricantes para una comparativa mas amplia; los unicos comparables documentados son las otras variantes de la misma familia Ministral 3, con menor numero de parametros y la misma ventana de contexto y licencia.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo en la documentacion proporcionada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento o con contexto muy largo.
- La ventana de 256k tokens es amplia, pero el rendimiento en contextos extremos no esta documentado en la informacion disponible.
- Aunque se listan decenas de idiomas, no se detalla la calidad por idioma ni el soporte especifico del espanol mas alla de su inclusion en la lista.
- La licencia de los pesos es Apache 2.0, lo que permite uso comercial; el codigo Keras tambien es Apache 2.0. No obstante, conviene revisar los terminos de Mistral AI para los pesos originales.
- El repositorio tiene solo 49 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el rendimiento en produccion con herramientas como vLLM o llama.cpp.
- El formato de pesos es especifico de KerasHub, lo que puede limitar la portabilidad a otros ecosistemas de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/ministral_3_14b_instruct_2512_en
- Model card original de Mistral AI: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Documentacion de la API Mistral3 en Keras: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Sitio de Mistral AI: https://mistral.ai/
- Documentacion de Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
