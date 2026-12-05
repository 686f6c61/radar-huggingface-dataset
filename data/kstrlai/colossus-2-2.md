# KSTRLAI/Colossus-2.2

## Resumen

Colossus 2.2 es un modelo de lenguaje de 4.022 millones de parametros (aproximadamente 4.02B) desarrollado por KSTRL (identificador KSTRLAI en Hugging Face). Esta disenado especificamente para conversacion, matematicas, fisica, ingenieria y generacion de codigo, con un enfasis declarado en respuestas concisas y directas, y con capacidad de razonamiento paso a paso en problemas complejos mediante un bloque de pensamiento interno. Su ventana de contexto configurada alcanza los 262.144 tokens, lo que lo situa en un rango poco habitual para un modelo de su tamano.

El modelo se distribuye con pesos fusionados en bf16 (8,0 GB) y dos cuantizaciones GGUF (Q4_K_M de 2,5 GB y Q8_0 de 4,3 GB), lo que permite su despliegue en GPU de consumo de 8 GB de VRAM. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales. Su relevancia actual radica en combinar un contexto muy largo con un tamano contenido y un formato de despliegue local accesible (llama.cpp, Ollama, LM Studio, Transformers).

La informacion publica disponible sobre el modelo es limitada: la model card describe caracteristicas funcionales y de despliegue, pero no detalla la composicion del dataset de entrenamiento, el proceso de alineacion ni resultados de benchmarks. Esta ficha refleja exclusivamente los datos verificables aportados por el autor y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de la familia Qwen3, segun los tags del repositorio); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens (segun configuracion); se recomienda una ventana de 16K o superior |
| Tipos de cuantizacion | bf16 (16 bits), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, dos shards), GGUF (Q4_K_M y Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4,02B parametros. Los tags del repositorio incluyen "qwen3", lo que sugiere que la arquitectura deriva de la familia Qwen3, aunque la model card no confirma explicitamente la base ni los detalles de la inicializacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras formas de alineacion.

La innovacion funcional mas destacable documentada es el modo de razonamiento con etiquetas think: el modelo genera un borrador de razonamiento interno antes de emitir la respuesta final, y en conversacion casual responde de forma directa sin ese bloque. El modelo se distribuye con una plantilla de chat propia (chat_template.jinja) y pesos ya fusionados, lo que simplifica el despliegue. No se documentan tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en formato multi-turno con roles system, user y assistant.
- Razonamiento paso a paso en problemas dificiles mediante un bloque de pensamiento interno (etiquetas think).
- Resolucion de problemas de matematicas y fisica, con enfasis declarado en respuestas concisas.
- Generacion de codigo y asistencia en tareas de programacion.
- Razonamiento aplicado a ingenieria.
- Soporte de contexto largo de hasta 262.144 tokens, adecuado para trazas de razonamiento extensas o documentos largos.
- Despliegue local en multiples entornos: Transformers, llama.cpp (con --jinja), llama-server, Ollama y LM Studio.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y multi-step reasoning: el razonamiento paso a paso esta documentado, pero no se describe un modo agente explicito.
- Vision y audio: no disponibles.

## Casos de uso

- Asistencia en fisica y matematicas de nivel tecnico: el modelo esta entrenado para resolver problemas con razonamiento paso a paso, por lo que encaja en herramientas de resolucion de ejercicios y verificacion de calculos donde el bloque de pensamiento permite auditar el proceso.
- Generacion y revision de codigo en local: con la cuantizacion Q4_K_M (2,5 GB) puede ejecutarse en una GPU de 8 GB, lo que lo hace util para autocompletado y revision de codigo en estaciones de trabajo sin aceleradores de datacenter.
- Chatbot de soporte tecnico especializado: su contexto de hasta 262.144 tokens permite mantener conversaciones largas o adjuntar documentacion tecnica extensa sin truncar el historial.
- Analisis de documentos tecnicos largos: informes de ingenieria, especificaciones o papers que requieran razonamiento sobre pasajes distribuidos a lo largo de decenas de miles de tokens.
- Prototipado rapido con Ollama o LM Studio: el formato GGUF y la plantilla de chat incluida permiten levantar un servidor de inferencia local en minutos para pruebas de concepto.
- Educacion y tutoria asistida: el modo de razonamiento visible (etiquetas think) permite mostrar al estudiante el proceso de resolucion, no solo la respuesta final, con temperatura recomendada de 0,6 y top_p de 0,95.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local, es apto para procesar datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M aproximadamente 2,5 GB de pesos; Q8_0 aproximadamente 4,3 GB; bf16 aproximadamente 8,0 GB.
- GPU recomendadas: el autor indica que Q4_K_M y Q8_0 caben en una GPU de 8 GB. Para bf16 se recomienda una GPU con mas de 8 GB de VRAM (por ejemplo, RTX 3090/4090 de 24 GB, A100 o H100) para disponer de ventana de contexto amplia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con las cuantizaciones GGUF; en bf16 el margen es ajustado y puede requerir offload para contextos largos.
- Opciones de despliegue: Transformers (con device_map="auto"), llama.cpp (llama-cli y llama-server con --jinja), Ollama (mediante Modelfile), LM Studio.
- Latencia y throughput estimados: no disponibles.
- Parametros de generacion recomendados: temperatura 0,6 y top_p 0,95; contexto de al menos 16K para acomodar las trazas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Colossus 2.2 | 4,02B | 262.144 tokens | Apache 2.0 | Hugging Face (safetensors y GGUF) | Razonamiento con etiquetas think; sin benchmarks publicados |
| Qwen3 (variantes de ~4B) | Aproximadamente 4B | No disponible en esta ficha | Apache 2.0 en la mayoria de variantes | Hugging Face | Familia en la que se basa segun los tags; dispone de benchmarks publicos |
| Phi-4-mini | Aproximadamente 3,8B | 128K tokens | MIT | Hugging Face | Enfasis en razonamiento y matematicas; benchmarks publicados |
| Llama 3.2 3B | 3,2B | 128K tokens | Licencia comunitaria Llama | Hugging Face | Amplia adopcion y ecosistema de herramientas |

La comparacion con Qwen3, Phi-4-mini y Llama 3.2 3B se ofrece como referencia de categoria (modelos de 3-4B orientados a razonamiento y despliegue local); los datos de esos modelos no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus fichas oficiales. Para Colossus 2.2 no hay benchmarks publicados que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede equivocarse, especialmente en matematicas, fisica y codigo dificiles; el bloque de razonamiento es un borrador, no una garantia de correccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; se recomienda verificar resultados importantes y probar el codigo generado antes de usarlo en produccion.
- No se especifican los idiomas soportados, por lo que el rendimiento fuera del ingles (incluido el castellano) es incierto.
- No hay informacion publica sobre sesgos, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar riesgos de sesgo.
- El contexto maximo declarado (262.144 tokens) es una capacidad de configuracion; en la practica, la ventana efectiva dependera de la VRAM disponible y de la cuantizacion empleada.
- En bf16 (8,0 GB) el modelo es ajustado para GPU de 8 GB; los contextos largos suelen requerir offload o mas memoria.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su soporte sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KSTRLAI/Colossus-2.2
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
