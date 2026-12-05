# mradermacher/deepseek-llm-7b-chat-abliterated-i1-GGUF

## Resumen

El modelo `mradermacher/deepseek-llm-7b-chat-abliterated-i1-GGUF` es una cuantizacion en formato GGUF del modelo `richardyoung/deepseek-llm-7b-chat-abliterated`, que a su vez deriva del `deepseek-llm-7b-chat` original de DeepSeek. La modificacion principal es la eliminacion de los mecanismos de rechazo (refusal removal) mediante tecnicas de abliteration y representacion en el espacio de activaciones, un proceso que el autor del modelo base enmarca como investigacion en seguridad de IA. El resultado es un modelo de lenguaje conversacional de 6.910.365.696 parametros (aproximadamente 7B) que responde sin las negativas tipicas de los modelos alineados.

Esta version concreta ha sido producida por mradermacher, un conocido cuantizador de la comunidad, aplicando cuantizacion con matriz de importancia (imatrix) para generar un amplio abanico de variantes que van desde IQ1_S (1,8 GB) hasta Q6_K, lo que permite ejecutar el modelo en hardware muy modesto. El repositorio ocupa 80,4 GB en total debido a la gran cantidad de cuantizaciones incluidas, aunque cada archivo individual es mucho mas pequeno.

La relevancia actual del modelo es doble: por un lado, sirve como caso de estudio de tecnicas de eliminacion de alineamiento (abliteration) y su evaluacion; por otro, es una opcion practica para experimentacion local en escenarios donde se necesita un modelo conversacional que no aplique filtros de rechazo, siempre dentro de un marco de uso responsable. El acceso al modelo base esta condicionado por un formulario (gated) que solicita afiliacion y uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de DeepSeek LLM 7B) |
| Parametros totales | 6.910.365.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el DeepSeek LLM 7B original soporta 4.096 tokens) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-Q2_K_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ3_XXS, entre otras; incluye fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | other (licencia personalizada; acceso condicionado en el modelo base) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del DeepSeek LLM 7B Chat original: un transformer decoder-only con atencion causal estandar, entrenado inicialmente por DeepSeek sobre un corpus multilingue (con predominio de ingles y chino) y posteriormente afinado para conversacion. Sobre esa base, richardyoung aplico tecnicas de abliteration y representacion en el espacio de activaciones para eliminar la direccion de rechazo aprendida durante el alineamiento, un procedimiento documentado en la literatura de representation engineering y en el trabajo "Refusal in LLMs is mediated by a single direction". El resultado conserva la arquitectura y los pesos base salvo por la modificacion de las activaciones que controlan la negativa a responder.

La cuantizacion realizada por mradermacher emplea el formato i1 de llama.cpp con matriz de importancia (imatrix), que pondera la cuantizacion segun la relevancia de cada tensor para la perplejidad. Esto permite obtener variantes de muy baja precision (IQ1, IQ2) con perdida de calidad controlada, y variantes de alta precision (Q5_K_M, Q6_K) practicamente indistinguibles del original en tareas conversacionales. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset de abliteration ni si se aplico RLHF o DPO adicional en esta variante.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Respuestas sin mecanismos de rechazo (refusal removal), lo que permite abordar temas que los modelos alineados declinan.
- Razonamiento basico y respuesta a preguntas generales, heredado del DeepSeek LLM 7B Chat.
- Generacion de codigo y explicaciones tecnicas, con calidad propia de un modelo de 7B.
- Capacidad multilingue limitada: la model card declara unicamente ingles, aunque el modelo base tenia cierto soporte de chino.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (thinking mode) en la informacion disponible.
- No dispone de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo permite estudiar como responde un LLM sin mecanismos de rechazo ante prompts adversarios, comparando su comportamiento con el del modelo alineado original para evaluar la eficacia de las tecnicas de abliteration.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido y sistemas de moderacion, generando respuestas que un modelo alineado bloquearia y verificando que los filtros externos las detectan correctamente.
- Experimentacion local en hardware modesto: las cuantizaciones IQ2 e IQ3 (2-3,5 GB) permiten ejecutar el modelo en portatiles con 8 GB de RAM o GPUs de gama baja, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion, guiones o dialogos que aborden temas sensibles, donde el autor necesita un modelo que no imponga censura previa.
- Docencia y formacion en IA: uso en cursos para ilustrar el funcionamiento de la alineacion, la abliteration y la cuantizacion, comparando el comportamiento del modelo base y el modificado.
- Prototipado de asistentes conversacionales en ingles: integracion via llama.cpp u Ollama para construir demos de chatbot con contexto de conversacion, aceptando la limitacion de calidad de un 7B.
- Analisis de sesgos y alucinaciones: estudio de como la eliminacion de rechazos afecta a la tasa de alucinacion y a la propagation de contenido danino, con fines de auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; unicamente se documentan los tamanos de las cuantizaciones y notas cualitativas sobre su calidad relativa (por ejemplo, "IQ3_S beats Q3_K*" o "IQ4_NL: prefer IQ4_XS").

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para IQ2_M, 3,5-4,5 GB para IQ3_M/IQ4_XS, 5-6 GB para Q5_K_M y 7-8 GB para Q6_K (incluyendo overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues concurrentes; tambien funciona en CPU.
- Cabe en GPUs de consumo: si, desde GTX 1660 6 GB o RTX 3050 8 GB con cuantizaciones IQ3/IQ4; en 4 GB solo con IQ1/IQ2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp; compatible con endpoints OpenAI mediante servidores GGUF (llama-server, Ollama). No es adecuado para vLLM o TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| deepseek-llm-7b-chat-abliterated-i1-GGUF (este) | 6,91B | no disponible (base: 4.096) | other (gated) | GGUF i1 | Sin rechazos, multitud de cuantizaciones |
| richardyoung/deepseek-llm-7b-chat-abliterated | 6,91B | no disponible | other (gated) | safetensors | Modelo base sin cuantizar, acceso condicionado |
| deepseek-ai/deepseek-llm-7b-chat | 6,91B | 4.096 | DeepSeek License (comercial con restricciones) | safetensors | Modelo original alineado, con rechazos |
| mradermacher/deepseek-llm-7b-chat-abliterated-GGUF | 6,91B | no disponible | other | GGUF estatico | Cuantizaciones sin imatrix del mismo modelo base |

## Limitaciones y advertencias

- Modelo sin mecanismos de rechazo: puede generar contenido danino, ilegal o eticamente problematico; el uso responsable recae enteramente en el usuario.
- Acceso condicionado: el modelo base exige un formulario (gated) con afiliacion y uso previsto, revisado manualmente; el uso comercial no esta garantizado por la licencia "other".
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de DeepSeek LLM, con predominio de perspectivas en ingles y chino; la abliteration puede amplificar respuestas estereotipadas al eliminar la cautela.
- Riesgo de alucinacion: elevado en un modelo de 7B, especialmente en cuantizaciones IQ1/IQ2, donde la perplejidad aumenta de forma notable.
- Limitaciones de idioma: la model card declara solo ingles; el rendimiento en castellano sera limitado y probablemente inferior al de modelos multilingues especificos.
- Limitaciones de contexto: el modelo base soporta 4.096 tokens; no se documenta extension en esta variante, por lo que conversaciones largas requeriran truncamiento.
- Caveat para produccion: la cuantizacion de baja precision (IQ1, IQ2) degrada la coherencia; para uso en produccion se recomienda Q4_K_M o superior y validacion exhaustiva con filtros externos.
- No se documenta soporte de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran function calling fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/deepseek-llm-7b-chat-abliterated-i1-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/deepseek-llm-7b-chat-abliterated
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/deepseek-llm-7b-chat-abliterated-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#deepseek-llm-7b-chat-abliterated-i1-GGUF
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base en Hugging Face: https://huggingface.co/richardyoung
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Modelo original DeepSeek LLM 7B Chat: https://huggingface.co/deepseek-ai/deepseek-llm-7b-chat
