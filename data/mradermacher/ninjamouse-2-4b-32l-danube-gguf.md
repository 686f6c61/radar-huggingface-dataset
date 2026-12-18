# mradermacher/NinjaMouse-2.4B-32L-danube-GGUF

## Resumen

NinjaMouse-2.4B-32L-danube-GGUF es la version cuantizada en formato GGUF del modelo NinjaMouse-2.4B-32L-danube, un modelo de lenguaje de 2.387 millones de parametros (2,4B) desarrollado por el usuario trollek y convertido a GGUF por mradermacher. El modelo esta orientado a generacion de codigo y conversacion, y ha sido entrenado sobre una mezcla de datasets de instrucciones, codigo, matematicas y dialogo.

La relevancia de esta publicacion reside en que ofrece cuantizaciones estaticas listas para su uso con llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.), lo que permite ejecutar un modelo de 2,4B en hardware de consumo con requisitos de memoria muy reducidos (desde 1,0 GB en Q2_K hasta 4,9 GB en f16). La nomenclatura "32L" sugiere una arquitectura de 32 capas, aunque la model card no detalla la arquitectura interna.

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado como compatible con endpoints y soporta conversacion multi-turno. Su ventana de contexto y detalles de entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (32 capas segun nomenclatura; detalles no disponibles) |
| Parametros totales | 2.386.987.520 (2,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1/imatrix en repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en formato transformers) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de la nomenclatura "2.4B-32L", que indica 2,4 mil millones de parametros y 32 capas. No se especifica si emplea atencion estandar, atencion lineal u otras optimizaciones, ni se documenta la longitud de contexto nativa.

El entrenamiento se realizo sobre una mezcla de 17 datasets publicos, entre los que destacan Code-Feedback, CodeFeedback-Filtered-Instruction, glaive-code-assistant-v2 y WhiteRabbitNeo WRN-Chapter-1/2 (orientados a codigo y ciberseguridad), junto con Capybara, alpaca-gpt4, airoboros-3.2, OpenHermes-2.5-1k-longest-curated, MathInstruct, SystemChat, WritingPrompts_curated, roleplay_instruct_v2_final, cosmopedia-100k, GPTeacher-General-Instruct y dos datasets de generacion de preguntas (squad-v1.1-t5-question-generation y question_generation_data). No se documenta el numero total de tokens de entrenamiento, la composicion exacta ni si se aplicaron tecnicas de RLHF, DPO o SFT. La cuantizacion GGUF fue realizada por mradermacher mediante conversion desde formato Hugging Face transformers con cuantizacion estatica de tensores.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Generacion y asistencia de codigo, gracias al peso de datasets como Code-Feedback, CodeFeedback-Filtered-Instruction, glaive-code-assistant-v2 y WRN-Chapter-1/2.
- Razonamiento matematico basico, con MathInstruct en el conjunto de entrenamiento.
- Generacion de preguntas y respuestas (datasets de question generation y SQuAD v1.1).
- Escritura creativa y roleplay (WritingPrompts_curated, roleplay_instruct_v2_final).
- Instrucciones generales y chat de sistema (SystemChat, GPTeacher-General-Instruct, OpenHermes).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni capacidades de agentes multi-paso.

## Casos de uso

- Asistente de programacion local: el modelo puede autocompletar y explicar codigo en ingles gracias a su entrenamiento con datasets especificos de codigo, ejecutandose en un portatil con GPU de consumo mediante Q4_K_M (1,5 GB).
- Chatbot de proposito general en ingles: con soporte conversacional y entrenamiento en instrucciones generales (OpenHermes, Capybara, alpaca-gpt4), es adecuado para prototipos de atencion al cliente o asistentes personales en entornos con recursos limitados.
- Generacion de preguntas para evaluacion: los datasets de question generation y SQuAD v1.1 lo hacen util para crear bancos de preguntas a partir de textos en ingles.
- Escritura creativa y narrativa: el entrenamiento con WritingPrompts_curated y roleplay_instruct_v2_final permite generar relatos y dialogos de rol.
- Educacion y tutoria matematica basica: MathInstruct aporta capacidad para resolver y explicar problemas matematicos sencillos en ingles.
- Prototipado rapido en entornos sin GPU dedicada: las cuantizaciones Q2_K (1,0 GB) y Q3_K_S (1,2 GB) permiten ejecutar el modelo en CPU con llama.cpp para pruebas de concepto.
- Analisis de codigo orientado a seguridad: la inclusion de WhiteRabbitNeo WRN-Chapter-1/2 sugiere capacidad para tareas de revision de codigo y ciberseguridad, aunque no hay evaluaciones publicadas que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 1,0 GB (Q2_K), 1,2-1,4 GB (Q3_K), 1,4-1,5 GB (IQ4_XS, Q4_K_S, Q4_K_M), 1,8 GB (Q5_K), 2,1 GB (Q6_K), 2,6 GB (Q8_0), 4,9 GB (f16). Hay que anadir el espacio para la cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para cuantizaciones Q4/Q5; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente, aunque el modelo esta claramente orientado a hardware modesto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM usando Q4_K_M, y en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base tambien puede servirse con transformers, vLLM o TGI en formato Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NinjaMouse-2.4B-32L-danube-GGUF | 2,4B | No disponible | Apache 2.0 | GGUF | Orientado a codigo e instrucciones, solo ingles |
| Qwen2.5-3B-Instruct | 3,1B | 32K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Multilingue, con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,2B | 128K (segun documentacion publica del modelo) | Llama 3.2 Community License | safetensors, GGUF | Multilingue, con benchmarks publicados |
| Phi-3-mini-4K-Instruct | 3,8B | 4K | MIT | safetensors, GGUF | Enfoque en razonamiento y codigo |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. NinjaMouse no dispone de benchmarks publicados que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos comparables es desconocido.
- Riesgo de alucinacion inherente a modelos de 2,4B sin evaluaciones de fidelidad documentadas.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con entradas largas.
- El entrenamiento incluye datasets de roleplay y generacion de preguntas, lo que puede sesgar el estilo de las respuestas hacia formatos conversacionales o de pregunta-respuesta.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la model card incluye un campo `license_name: a` ambiguo que conviene verificar en el repositorio base antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling sin validacion previa.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NinjaMouse-2.4B-32L-danube-GGUF
- Modelo base: https://huggingface.co/trollek/NinjaMouse-2.4B-32L-danube
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/NinjaMouse-2.4B-32L-danube-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NinjaMouse-2.4B-32L-danube-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
