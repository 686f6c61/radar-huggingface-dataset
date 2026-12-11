# google/datagemma-rag-27b-it

## Resumen

DataGemma RAG 27B IT es un ajuste fino del modelo Gemma 2 27B IT de Google, publicado el 26 de agosto de 2024, disenado especificamente para tareas de generacion aumentada por recuperacion (RAG). Su objetivo es mitigar el problema de las alucinaciones cuando el modelo responde a preguntas sobre datos estadisticos del mundo real, un escenario donde los LLM tienden a inventar cifras o atribuirlas incorrectamente.

El modelo forma parte de la iniciativa DataGemma, con la que Google busca conectar los LLM con fuentes de datos verificadas como Data Commons. Se distribuye bajo la licencia Gemma, con acceso restringido (gated) en Hugging Face, y esta construido sobre la arquitectura transformer decoder-only de Gemma 2, con 27.227 millones de parametros y pesos en formato safetensors.

Es relevante para desarrolladores que construyen sistemas de pregunta-respuesta sobre datos numericos o estadisticos y necesitan que el modelo cite y utilice correctamente el contexto recuperado en lugar de generar respuestas plausibles pero falsas. Al ser un ajuste fino de Gemma 2 27B IT, hereda las capacidades generales del modelo base y anade un comportamiento especifico orientado a RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 27.227.128.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 2 27B IT, un transformer decoder-only con 27.227 millones de parametros. DataGemma RAG 27B IT es un ajuste fino supervisado del modelo instructivo base, orientado a mejorar el comportamiento en tareas de recuperacion y uso de contexto. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en este ajuste especifico.

La innovacion principal no reside en la arquitectura sino en el objetivo del ajuste: ensenar al modelo a fundamentar sus respuestas en el contexto recuperado (RAG) y a reducir la fabricacion de datos estadisticos. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o mecanismos de atencion alternativa en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas.
- Razonamiento sobre contexto recuperado (RAG), con enfasis en datos estadisticos y numericos.
- Reduccion de alucinaciones en respuestas que dependen de informacion externa.
- Capacidades generales heredadas de Gemma 2 27B IT (redaccion, resumen, explicacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Pregunta-respuesta sobre estadisticas publicas: el modelo puede recibir como contexto fragmentos de fuentes como Data Commons y responder con cifras citadas correctamente, reduciendo el riesgo de inventar datos.
- Asistentes de analisis de datos: integrado en un pipeline RAG que recupere tablas o series temporales, el modelo puede explicar tendencias y responder preguntas sobre indicadores concretos.
- Generacion de informes con datos verificados: util para redactar resumenes que citan metricas recuperadas de una base de datos, manteniendo la trazabilidad de las cifras.
- Chatbots documentales en entornos corporativos: al estar ajustado para fundamentarse en el contexto, es adecuado para responder sobre documentacion interna recuperada por un motor de busqueda vectorial.
- Verificacion de afirmaciones numericas: puede emplearse para contrastar una afirmacion contra el contexto recuperado y senalar discrepancias.
- Sistemas de soporte a la investigacion: ayuda a localizar y resumir datos estadisticos recuperados de repositorios, con menor tendencia a completar huecos con cifras inventadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 54-56 GB solo para pesos, mas memoria para KV cache y overhead.
- VRAM estimada en cuantizacion de 8 bits: en torno a 27-30 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 14-16 GB (los tipos de cuantizacion no estan confirmados en la informacion disponible).
- GPU recomendadas: A100 80 GB o H100 para precision completa; A100 40 GB o dos GPU de 24 GB para 8 bits.
- GPU de consumo: posible en RTX 4090 (24 GB) con cuantizacion de 4 bits; en 8 bits requeriria configuraciones multi-GPU o memoria superior.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles segun los tags del repositorio; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/datagemma-rag-27b-it | 27.227 M | no disponible | Ajuste fino para RAG y datos estadisticos | Gemma (gated) | Hugging Face, acceso restringido |
| google/gemma-2-27b-it | 27.227 M | no disponible | Modelo instructivo general | Gemma (gated) | Hugging Face, acceso restringido |
| Otros ajustes RAG de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El referente mas directo es el propio modelo base Gemma 2 27B IT, del que este modelo hereda arquitectura y parametros, diferenciandose por el ajuste especifico para RAG.

## Limitaciones y advertencias

- Riesgo de alucinacion: aunque el ajuste busca reducirlo, el modelo sigue siendo un LLM generativo y puede producir cifras incorrectas si el contexto recuperado es ambiguo o insuficiente.
- Dependencia del contexto: su ventaja en RAG depende de la calidad y relevancia de los documentos recuperados; un contexto pobre degrada las respuestas.
- Sesgos: no se dispone de informacion especifica sobre sesgos evaluados para este ajuste.
- Idiomas: no se ha confirmado la lista de idiomas soportados en la informacion disponible.
- Licencia: la licencia Gemma impone condiciones de uso, incluida la aceptacion previa en Hugging Face y posibles restricciones para uso comercial; conviene revisar los terminos completos.
- Acceso restringido: el repositorio es gated y requiere aprobacion, lo que puede afectar a la automatizacion de despliegues.
- Contexto maximo: no confirmado en la informacion disponible; debe verificarse antes de disenar pipelines con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/google/datagemma-rag-27b-it
- Modelo base: https://huggingface.co/google/gemma-2-27b-it
- No se han encontrado en la busqueda web enlaces adicionales a papers, blogs o repositorios especificos de DataGemma.
