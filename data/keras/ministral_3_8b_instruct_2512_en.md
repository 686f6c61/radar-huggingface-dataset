# keras/ministral_3_8b_instruct_2512_en

## Resumen

Ministral 3 8B Instruct es la variante de instrucciones del modelo de 8.000 millones de parametros de la familia Ministral 3, publicada por Mistral AI y empaquetada por el equipo de Keras para su uso con KerasHub. Combina un decodificador de texto de 8,4B de parametros con un codificador de vision Pixtral de 0,4B, lo que da un total de 8,92B de parametros y permite entrada multimodal de imagen y texto. Esta pensado para despliegue en el borde y en entornos con recursos limitados, manteniendo una ventana de contexto de 256k tokens.

El checkpoint que nos ocupa es la version instruct, es decir, ajustada para conversacion y seguimiento de instrucciones, a diferencia de las variantes base (para fine-tuning) y reasoning (entrenada para razonar paso a paso en matematicas, codigo y STEM). Soporta system prompts, function calling nativo y salida en JSON, lo que lo hace adecuado para casos agénticos. La arquitectura es un transformer Mistral3 con embeddings rotatorios escalados con YaRN, servido en KerasHub.

La relevancia actual del modelo radica en su combinacion de contexto muy largo (256k), capacidades multimodales, soporte multilingue amplio y un tamano contenido que permite ejecutarlo en hardware de gama alta de consumo. Su licencia Apache 2.0 facilita el uso comercial, y su integracion en KerasHub permite entrenamiento e inferencia con JAX, TensorFlow y PyTorch desde una unica API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral3 con embeddings rotatorios escalados con YaRN; decodificador de texto mas codificador de vision Pixtral |
| Parametros totales | 8,92B (8,4B decodificador de texto + 0,4B codificador de vision) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe, entre otros |
| Licencia | Apache 2.0 (pesos); codigo Keras bajo Apache 2.0 |
| Formato de pesos | KerasHub (preset); el repositorio ocupa 18,7 GB |
| Numero de capas | 34 |
| Tamano del repositorio | 18,7 GB |

## Arquitectura y entrenamiento

Ministral 3 8B Instruct emplea una arquitectura transformer causal con 34 capas y 8,92B de parametros totales. El modelo separa explicitamente el procesamiento de texto y de imagen: un decodificador de lenguaje de 8,4B de parametros se combina con un codificador de vision Pixtral de 0,4B que proyecta las imagenes al espacio de tokens del decodificador. Las imagenes se insertan mediante el marcador `[IMG]` en el prompt y se expanden a varios cientos de tokens cada una. Los embeddings rotatorios utilizan escalado YaRN, lo que permite extender la ventana de contexto hasta 256k tokens.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la fase de alineacion. Si se indica que la variante instruct esta ajustada para seguir instrucciones, soportar system prompts, function calling nativo y salida JSON, y que existe una variante reasoning entrenada especificamente para tareas de razonamiento en matematicas, codigo y STEM. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal; el unico detalle tecnico destacable documentado es el uso de YaRN para el escalado de contexto.

## Capacidades

- Generacion de texto en modo conversacional y seguimiento de instrucciones.
- Procesamiento multimodal de imagenes: acepta imagenes junto con texto mediante el marcador `[IMG]`, con soporte nativo del codificador Pixtral.
- Razonamiento y resolucion de tareas de matematicas, codigo y STEM (la variante reasoning esta optimizada para ello; la instruct mantiene capacidades generales).
- Function calling nativo y soporte de tool calling para integracion con herramientas externas.
- Salida estructurada en JSON.
- Soporte de system prompts para definir el comportamiento del asistente.
- Capacidades agénticas y razonamiento multi-paso.
- Multilingue: decenas de idiomas, incluidos ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Ventana de contexto de 256k tokens para documentos largos y conversaciones multi-turno extensas.
- Compatibilidad con samplers personalizados (greedy, top-k, temperatura) y generacion por lotes.
- Fine-tuning y entrenamiento disponibles a traves de la API `fit()` de KerasHub.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (256k tokens) y mantener el hilo de incidencias complejas sin perder informacion previa, ademas de responder en varios idiomas.
- Analisis de documentos e imagenes combinados: gracias al codificador Pixtral, puede procesar facturas, capturas de pantalla o formularios junto con texto explicativo, util para extraccion de datos y validacion documental.
- Generacion de codigo en produccion: el soporte de function calling y salida JSON permite integrarlo en pipelines de CI/CD para generar tests, revisar parches o automatizar tareas de refactorizacion con respuestas estructuradas.
- Agentes autonomos multi-paso: la combinacion de tool calling, JSON estructurado y contexto largo lo hace adecuado para orquestar flujos agénticos que consultan APIs, leen documentacion y ejecutan acciones encadenadas.
- Asistente de investigacion y sintesis: puede ingerir articulos o informes extensos (hasta 256k tokens) y producir resumenes o comparativas en varios idiomas.
- Despliegue en el borde: su tamano de 8,92B permite ejecutarlo en estaciones de trabajo con GPU de gama alta de consumo, util para aplicaciones locales de asistencia sin depender de la nube.
- Traduccion y localizacion: el soporte de decenas de idiomas permite traducir contenido entre lenguas europeas y asiaticas manteniendo contexto largo.
- Educacion y tutoria: puede explicar conceptos de matematicas y STEM (especialmente con la variante reasoning) y adaptar el nivel de detalle segun el system prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card oficial de Mistral AI para consultar benchmarks, fuentes de datos y casos de uso previstos, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en precision completa (FP16/BF16), el modelo de 8,92B requiere aproximadamente 18 GB de VRAM solo para los pesos; anadiendo cache KV para contexto largo, la demanda crece considerablemente. Con cuantizacion a 8 bits, la huella se reduce a unos 9 GB; a 4 bits, a unos 5 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto largo en precision completa. Para contexto moderado, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos en FP16.
- GPU de consumo: si cabe en RTX 4090 y RTX 3090 en FP16 para contextos cortos; en cuantizacion 4/8 bits podria ejecutarse en GPUs con 8-12 GB, aunque la model card no confirma formatos de cuantizacion soportados.
- Opciones de despliegue: KerasHub (`keras_hub.models.Mistral3CausalLM.from_preset`) con backend JAX, TensorFlow o PyTorch; carga directa desde Hugging Face mediante `hf://keras/ministral_3_8b_instruct_2512_en`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Instruct (este) | 8,92B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | KerasHub y Hugging Face |
| Ministral 3 3B Instruct | 3,85B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | KerasHub y Hugging Face |
| Ministral 3 14B Instruct | 13,95B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | KerasHub y Hugging Face |

Las tres variantes comparten arquitectura, licencia, ventana de contexto y capacidades multimodales; la diferencia principal es el numero de parametros y de capas (26, 34 y 40 respectivamente), lo que afecta al coste de inferencia y a la calidad. No se dispone de datos de benchmarks para comparar el rendimiento relativo entre ellas ni frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; como todo modelo entrenado con datos web a gran escala, es probable que herede sesgos presentes en esos datos, pero no hay informacion oficial al respecto.
- Riesgo de alucinacion: no se aportan tasas de alucinacion ni evaluaciones de fidelidad; en produccion conviene validar las salidas, especialmente en dominios especializados.
- Limitaciones de contexto: aunque la ventana es de 256k tokens, el rendimiento en contextos muy largos no esta cuantificado en la informacion disponible, y el uso de YaRN puede degradar la calidad en secuencias extremas.
- Limitaciones de idioma: se listan decenas de idiomas, pero no se especifica el nivel de calidad por idioma; los idiomas no incluidos en la lista pueden tener un rendimiento notablemente inferior.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, lo que permite uso comercial; el codigo Keras tambien es Apache 2.0. No obstante, conviene revisar las condiciones de la model card oficial de Mistral AI por si hubiera terminos adicionales.
- Caveat de produccion: la informacion sobre cuantizacion, latencia y throughput es escasa; antes de desplegar conviene medir el rendimiento real con el backend elegido (JAX, TensorFlow o PyTorch) y validar el soporte de formatos de pesos en las herramientas de serving habituales.
- El marcador `[IMG]` debe insertarse manualmente en el prompt y cada imagen consume varios cientos de tokens, lo que reduce el contexto disponible para texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/ministral_3_8b_instruct_2512_en
- Model card oficial de Mistral AI (3B Instruct, referencia de la familia): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Sitio de Mistral AI: https://mistral.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
