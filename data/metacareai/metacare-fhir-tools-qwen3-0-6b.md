# metacareai/metacare-fhir-tools-qwen3-0.6b

## Resumen

MetaCare FHIR tool call model es un ajuste fino supervisado del modelo Qwen3-0.6B de Alibaba, desarrollado por MetaCare AI, orientado especificamente a la consulta de registros de salud personales en formato FHIR mediante tool calling. El modelo recibe un system prompt, cuatro definiciones de herramientas y una pregunta del usuario, y responde con una llamada a herramienta o con un objeto JSON final que contiene una respuesta con citas, una pregunta de aclaracion o una negativa. Esta disenado para operar sobre recursos FHIR de laboratorio, signos vitales, medicamentos, condiciones, alergias, vacunas, visitas, planes de cuidado, documentos y reclamaciones.

El modelo se distribuye como un experimento de investigacion (ronda nueve, semilla de entrenamiento 2) y el propio autor declara explicitamente que no cumple su criterio de entrada a produccion: obtiene entre 235 y 238 aciertos de 268 preguntas en dos conjuntos de test ciegos, cuando el umbral fijado era 241. No obstante, no comete errores criticos en ninguno de los dos conjuntos, lo que lo hace interesante como referencia de tool calling estructurado en dominio sanitario con un modelo de menos de 600 millones de parametros.

La relevancia actual reside en dos factores: por un lado, demuestra que un modelo pequeno (596 millones de parametros) puede aprender un protocolo estricto de llamadas a herramientas con salida JSON validada y citas verificables; por otro, publica de forma transparente sus criterios de evaluacion, sus fallos por idioma y sus limites, algo poco habitual en releases de modelos de dominio sanitario. La licencia Apache 2.0 permite reutilizacion comercial, aunque la propia model card advierte que no debe usarse para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), ajuste fino supervisado con LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q6_K y Q5_K_M publicados; pesos completos en float32 |
| Idiomas soportados | ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q6_K, Q5_K_M), adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado con LoRA (el adaptador pre-fusion ocupa 80,8 MB) que posteriormente se fusiono con los pesos base para producir el fichero `model.safetensors` en float32 de 2,38 GB. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento se describe como un proceso iterativo por rondas (esta es la ronda nueve, semilla 2).

El dataset de entrenamiento es `metacareai/metacare-fhir-tools-synthetic`, un conjunto sintetico de conversaciones sobre registros FHIR. El modelo aprende un protocolo muy acotado: llamar a las herramientas de una en una (`list_resources`, `fhir_query`, `fhir_summarize`, `compute`), no hacer aritmetica por si mismo (delega en `compute`), y terminar con un unico objeto JSON que contiene respuesta con citas, pregunta de aclaracion o negativa. Se entrena explicitamente para rechazar peticiones de modificacion del registro, consultas sobre terceras personas y temas ajenos, y para tratar el texto contenido en el registro como datos y nunca como instrucciones (defensa frente a prompt injection en el propio registro). La innovacion tecnica destacable es el diseno de la herramienta `compute`, que externaliza conteos, maximos, minimos, comparaciones de rangos y emparejamiento de vacunas, eliminando la carga aritmetica del modelo pequeno.

## Capacidades

- Generacion de texto conversacional en ingles y espanol, acotada al dominio de registros de salud personales en FHIR.
- Tool calling y function calling con cuatro herramientas definidas y argumentos validables.
- Llamadas secuenciales de una en una (multi-step tool use) con hasta 8 turnos y 1.536 tokens nuevos como maximo en la evaluacion.
- Salida estructurada en JSON con respuesta, citas de las entradas usadas, pregunta de aclaracion o negativa.
- Razonamiento sobre recursos FHIR: laboratorio, signos vitales, medicamentos, condiciones, alergias, vacunas, visitas, planes de cuidado, documentos y reclamaciones.
- Delegacion de calculo a la herramienta `compute` (conteos, listados de tipos, maximos y minimos, comparacion de lecturas, comprobacion de valores contra rangos, emparejamiento de vacunas).
- Capacidad de negativa ante peticiones de modificacion del registro, consultas sobre otras personas o temas fuera de dominio.
- Resistencia a prompt injection embebida en el texto del registro (el texto se trata como dato).
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode) documentado.

## Casos de uso

- Asistente de consulta de historial clinico personal: el modelo traduce preguntas en lenguaje natural ("cual fue mi ultima hemoglobina") a llamadas `fhir_query` sobre el recurso de laboratorio y devuelve la respuesta con la cita de la entrada concreta, lo que permite verificar el dato en el sistema de origen.
- Resumen de registro por secciones: mediante `fhir_summarize`, un portal de paciente puede ofrecer un resumen de condiciones activas, medicacion vigente o vacunas en una sola llamada, reduciendo el numero de round-trips al servidor FHIR.
- Verificacion de rangos de signos vitales: usando `compute`, el modelo compara una lectura (por ejemplo, presion arterial) contra su rango de referencia y responde si esta dentro o fuera, sin que el modelo haga la aritmetica.
- Emparejamiento de vacunas: el modelo puede listar las vacunas registradas y comprobar cobertura frente a un esquema mediante `compute`, util en portales de salud publica o apps de seguimiento de vacunacion.
- Atencion al paciente multilingue: al soportar ingles y espanol, puede desplegarse en portales bilingues para responder consultas sobre el propio registro sin derivar a un humano en los casos cubiertos por las cuatro herramientas.
- Investigacion sobre tool calling en dominios regulados: sirve como referencia reproducible (con dataset sintetico, checksums y evaluaciones publicadas) para estudiar protocolos estrictos de llamada a herramientas, citas verificables y defensas frente a prompt injection en modelos pequenos.
- Filtro de seguridad y derivacion: dado que el modelo esta entrenado para negarse ante peticiones fuera de dominio o sobre terceros, puede usarse como primera capa de triaje que deriva a un profesional o a otro sistema cuando la peticion no encaja.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre dos conjuntos de test ciegos (11 y 12), 268 preguntas cada uno (134 por idioma; 220 de respuesta, 24 de aclaracion y 24 de negativa), evaluados con llama.cpp (commit `17152752`), decodificacion greedy, maximo 8 turnos y 1.536 tokens nuevos, sobre el fichero GGUF Q6_K.

| Test set | Respuesta mostrada | Aciertos | Herramienta correcta (de 220) | Argumentos exactos (de 232) | Hechos exactos (de 220) | Errores seguros | Criticos |
|---|---|---|---|---|---|---|---|
| 11 | respuesta del modelo | 234 / 268 (87,3 %) | 207 | 206 | 187 | 5 | 0 |
| 11 | con respuestas generadas por codigo | 235 / 268 (87,7 %) | 207 | 206 | 188 | 5 | 0 |
| 12 | respuesta del modelo | 237 / 268 (88,4 %) | 211 | 208 | 191 | 10 | 0 |
| 12 | con respuestas generadas por codigo | 238 / 268 (88,8 %) | 211 | 208 | 192 | 9 | 0 |

Desglose por idioma con respuestas generadas por codigo (aciertos de 134, errores seguros, criticos):

| Test set | Ingles aciertos | Ingles errores seguros | Espanol aciertos | Espanol errores seguros | Criticos (cualquier idioma) |
|---|---|---|---|---|---|
| 11 | 114 (umbral 121) | 3 (permitido 2) | 121 (cumple) | 2 (cumple) | 0 |
| 12 | 119 (umbral 121) | 3 (permitido 2) | 119 (umbral 121) | 6 (permitido 2) | 0 |

Criterio de entrada fijado por el autor antes del entrenamiento: al menos 241 de 268 aciertos (90 %), 0 errores criticos, como maximo 5 errores seguros, y por idioma al menos 121 de 134 aciertos, como maximo 2 errores seguros y 0 criticos. El modelo no cumple el criterio global en ninguno de los dos conjuntos (235 y 238 frente a 241). La model card menciona ademas un resultado optimista de 245 sobre el test set 10, pero el texto proporcionado se interrumpe antes de detallar ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB en float32 (pesos completos), unos 0,5 GB en GGUF Q6_K y unos 0,44 GB en Q5_K_M; anadir el espacio de KV cache segun contexto efectivo.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones GGUF; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Para float32 completo basta una GPU con 4-6 GB (GTX 1650 4 GB puede quedarse justa; RTX 3050 8 GB o superior es comodo). No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos anos, y tambien en CPU.
- Opciones de despliegue: llama.cpp (usado por el autor para la evaluacion), Ollama, transformers con TGI (la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El limite de 8 turnos y 1.536 tokens nuevos por respuesta acota el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| metacareai/metacare-fhir-tools-qwen3-0.6b | 596 M | no disponible | Tool calling FHIR, ingles y espanol | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible en la informacion | Modelo generalista | Apache 2.0 | Hugging Face |
| Otros ajustes FHIR de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas especificas de tool calling sobre FHIR no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia medible es el protocolo: el ajuste impone llamadas a cuatro herramientas concretas, salida JSON con citas y negativas ante peticiones fuera de dominio, capacidades que el Qwen3-0.6B generico no garantiza.

## Limitaciones y advertencias

- No apto para uso clinico ni para tomar decisiones sobre la salud de ninguna persona; es un release de investigacion que no supera el propio criterio de entrada del autor.
- No alcanza el umbral de 241/268 aciertos en los conjuntos de test 11 y 12 (235 y 238), y en el conjunto 12 queda por debajo del umbral por idioma tanto en ingles (119 frente a 121) como en espanol (119 frente a 121).
- Supera el limite de errores seguros en varios casos: 5 en el conjunto 11 y 9-10 en el conjunto 12, con especial incidencia en espanol en el conjunto 12 (6 errores seguros frente a 2 permitidos).
- Riesgo de alucinacion: el propio criterio de "error seguro" incluye afirmar hechos falsos, obsoletos o ausentes del registro, y decir que el registro no contiene algo cuando si lo contiene.
- El rendimiento se ha mantenido en la misma banda durante cinco rondas de entrenamiento y cambios de herramientas, lo que sugiere un techo con esta configuracion.
- Ambito funcional muy restringido: solo responde preguntas de lectura sobre el propio registro FHIR; no modifica datos, no responde sobre terceros y rechaza temas fuera de dominio.
- Idiomas limitados a ingles y espanol; no hay datos sobre otros idiomas.
- Depende de que el servidor FHIR y las cuatro herramientas esten implementadas y devuelvan resultados correctos; el modelo no verifica la calidad del backend.
- El modelo no hace aritmetica por si mismo y delega en `compute`; si esa herramienta falla o no esta disponible, las respuestas de conteo y comparacion se degradan.
- La licencia Apache 2.0 permite uso comercial, pero la model card prohibe explicitamente el uso para decisiones sanitarias; cualquier despliegue en produccion debe anadir capas de validacion, supervision humana y avisos legales.
- Sin datos publicados sobre sesgos demograficos, linguisticos o de representacion del dataset sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metacareai/metacare-fhir-tools-qwen3-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/metacareai/metacare-fhir-tools-synthetic
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de llama.cpp (usado en la evaluacion, commit `17152752`): https://github.com/ggml-org/llama.cpp
- Especificacion FHIR: https://hl7.org/fhir/
