# mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF del modelo dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated, un derivado "abliterated" y sin censura del modelo Qwen4 de Alibaba. El trabajo de cuantizacion lo firma mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local. El modelo base parte de una arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones de parametros activos por token, segun indica el nombre comercial.

La relevancia de esta ficha reside en que combina tres caracteristicas poco habituales: una arquitectura MoE eficiente en computo, capacidades multimodales (vision) y un proceso de "abliteration" que elimina las capas de rechazo del modelo original. El resultado es un modelo orientado a roleplay, generacion sin restricciones y experimentacion, distribuido bajo licencia Apache 2.0. La cuantizacion GGUF permite ejecutarlo en hardware consumer, algo imposible con los pesos originales en precision completa (413 GB de repositorio).

No obstante, conviene advertir desde el principio que la informacion disponible es escasa: la model card del cuantizador no incluye datos de entrenamiento, benchmarks ni detalles arquitectonicos mas alla de las etiquetas. Los datos de parametros reales del safetensors (56.376.690.560) no coinciden con el "35B" del nombre, lo que sugiere que el nombre comercial no refleja el conteo real de parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal con vision |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con capacidad de vision, segun las etiquetas de la model card (moe, multimodal, vision). La denominacion "A3B" indica que activa aproximadamente 3 mil millones de parametros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. El proceso de "abliteration" consiste en modificar los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder a ciertos prompts. Esta tecnica se aplica habitualmente sobre modelos ya alineados y no requiere reentrenamiento completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base original. Tampoco se detalla la innovacion arquitectonica concreta del Qwen4 subyacente. La model card del cuantizador es puramente operativa: enumera los ficheros GGUF generados y remite a la documentacion de TheBloke para el uso de GGUF. Los comentarios HTML de la model card indican que las cuantizaciones se generaron con quantize_version 2, output_tensor_quantised 1 y convert_type hf, sin cuantizaciones ponderadas (estas se ofrecen en un repositorio i1-GGUF separado).

## Capacidades

- Generacion de texto conversacional y roleplay, con el modo "uncensored" que elimina los rechazos del modelo original.
- Razonamiento con modo "thinking" (etiquetas think), segun la etiqueta thinking de la model card.
- Capacidades multimodales de vision, gracias a los ficheros mmproj incluidos (Q8_0 y f16).
- Soporte multilingue en doce idiomas: ingles, chino, japones, coreano, arabe, espanol, frances, ruso, italiano, hindi, tailandes y vietnamita.
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo de esta familia.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el proceso de abliteration elimina los rechazos, lo que permite mantener personajes y tramas sin interrupciones por filtros de seguridad, algo habitual en comunidades de escritura creativa.
- Experimentacion en investigacion sobre alineamiento: permite estudiar el comportamiento de un modelo sin capas de rechazo y compararlo con la version original, util para analisis de sesgos y mecanismos de seguridad.
- Inferencia local en hardware consumer: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) son las recomendadas por el autor por su equilibrio entre velocidad y calidad, y permiten ejecutar el modelo en equipos con suficiente RAM o VRAM.
- Analisis de imagenes en local: los ficheros mmproj habilitan entrada visual, de modo que se puede usar para describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas sin enviar datos a la nube.
- Generacion multilingue: con doce idiomas soportados, resulta adecuado para traduccion, atencion al cliente en varios idiomas o generacion de contenido localizado.
- Despliegue en entornos con restricciones de red: al ser GGUF y Apache 2.0, se puede ejecutar en infraestructura propia sin dependencia de APIs externas, util en entornos sanitarios, legales o industriales con requisitos de confidencialidad.
- Prototipado rapido de asistentes conversacionales: la combinacion de contexto conversacional, vision y bajo coste de activacion (3B) facilita iterar sobre prompts y flujos sin grandes inversiones en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. Tampoco se ofrecen datos de perplejidad para las distintas cuantizaciones, salvo la referencia generica al grafico de ikawrakow sobre calidad de cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; IQ4_XS 31,8 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB. Anadir 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16) si se usa vision.
- GPU recomendadas: para Q8_0 o Q6_K se necesita una GPU de 80 GB (A100, H100) o repartir entre varias. Para Q4_K_M, una RTX 4090 (24 GB) no basta en solitario; se requiere RAM del sistema o configuracion multi-GPU. Una RTX 3090/4090 con 24 GB puede ejecutar Q2_K o Q3_K_S si se descarga parte en RAM.
- Cabe en GPU consumer: si, en configuraciones con suficiente RAM del sistema y offloading parcial. Las cuantizaciones Q2_K y Q3_K_S son las mas viables en equipos de 32 GB de RAM. Para Q4_K_M se recomienda 48-64 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (no confirmado para esta arquitectura MoE concreta).
- Latencia y throughput: no disponible. Al ser MoE con aproximadamente 3B activos, se espera un throughput notablemente superior al de un modelo denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated-GGUF | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion de mradermacher, multimodal, sin censura |
| Modelo base dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Version original sin cuantizar |
| Qwen4 original (Alibaba) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia con alineamiento intacto |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad, lo que implica que el modelo puede generar contenido danino, ofensivo o ilegal sin filtros. No es apto para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo elevado de alucinacion, comun en modelos de esta familia y agravado por la falta de datos de evaluacion publicados.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El conteo real de parametros (56,4B) no coincide con el nombre comercial (35B), lo que puede inducir a error en la planificacion de recursos.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- No hay informacion sobre sesgos especificos ni sobre la calidad del soporte multilingue real en los doce idiomas declarados.
- El repositorio ocupa 413 GB, lo que exige planificar el almacenamiento antes de descargar varias cuantizaciones.
- No se confirma soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Cuantizaciones ponderadas (i1-GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-Abliterated-i1-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
