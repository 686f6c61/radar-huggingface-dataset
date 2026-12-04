# muradil211/AetherSearch_DPO

## Resumen

AetherSearch DPO es un modelo de lenguaje causal de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) afinado para actuar como política de agente de búsqueda en flujos de generación aumentada por recuperación (RAG). Lo desarrolla el usuario muradil211 y parte del checkpoint AetherSearch SFT, sobre el que se aplica un ajuste por preferencias con Direct Preference Optimization (DPO) utilizando 2.126 pares de trayectorias de búsqueda. Su propósito no es responder preguntas de forma autocontenida, sino emitir peticiones de recuperación explícitas y respuestas fundamentadas en la evidencia devuelta por un recuperador externo.

El modelo emplea la arquitectura Qwen2 (transformer causal decoder-only) con pesos en BF16 y una ventana de contexto de 32.768 posiciones, aunque las secuencias de entrenamiento se limitaron a 4.096 tokens. La innovación principal es el protocolo XML AetherSearch: el modelo intercala etiquetas think para razonar, etiquetas search para solicitar recuperación y etiquetas answer para cerrar con una respuesta sustentada, de modo que el runtime anfitrión ejecuta cada búsqueda e inyecta los resultados como etiquetas information.

Es relevante porque aborda un problema práctico de los agentes RAG: el exceso de búsquedas innecesarias encarece y ralentiza los pipelines. Según la evaluación del autor sobre el benchmark congelado Eval-1400, el ajuste DPO reduce la media de búsquedas ejecutadas por pregunta de 2,2 a 1,85, es decir, 0,35 búsquedas menos por pregunta (un 15,9 %). El modelo está publicado con 330 descargas y un like en Hugging Face, con licencia no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 causal language model (transformer decoder-only) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 posiciones; secuencias de entrenamiento limitadas a 4.096 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Precisión de pesos | BF16 |
| Método de alineación | Direct Preference Optimization (beta = 0,1) |
| Modelo base | muradil211/AetherSearch_SFT (revisión 437aca474d3966e57e82af565db95d0ad64aa24d) |
| Dataset de preferencias | muradil211/AetherSearch_DPO (2.126 pares) |
| Tamaño del repositorio | 6,2 GB |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Qwen2 con 3.085.938.688 parámetros en BF16. No emplea mezcla de expertos ni arquitecturas híbridas SSM: es un decoder denso convencional adaptado mediante instrucciones y preferencias al protocolo de agente de búsqueda AetherSearch. El contexto máximo configurado es de 32.768 posiciones, si bien el entrenamiento se realizó con secuencias de hasta 4.096 tokens.

El entrenamiento parte del checkpoint AetherSearch SFT, que enseña al modelo a seguir el protocolo XML de búsqueda, y aplica después DPO con beta = 0,1 sobre 2.126 pares de preferencias de trayectorias de búsqueda. La receta usa 1 época, learning rate 5e-7, scheduler coseno, warmup ratio 0,03, weight decay 0,0, batch global de 12 pares (1 par por dispositivo), precisión BF16, semilla 42 y DeepSpeed ZeRO-3 tanto para la política como para la referencia congelada, aplicando gradientes y actualizaciones solo a la política. La pérdida DPO se adapta al límite agente-entorno: se enmascaran los tokens del prompt compartido en ambos lados y los fragmentos de información proporcionados por el entorno dentro de cualquiera de las dos continuaciones, que permanecen visibles como contexto pero no puntúan. Las continuaciones terminadas en respuesta incluyen el token final de fin de turno, mientras que las terminadas en búsqueda se detienen antes para que el runtime inserte el siguiente resultado de recuperación.

## Capacidades

- Generación de texto conversacional en inglés con razonamiento explícito mediante etiquetas think.
- Emisión de peticiones de recuperación estructuradas con etiquetas search que el runtime debe ejecutar contra un buscador o backend RAG.
- Consumo de evidencia externa inyectada como etiquetas information y uso de esa evidencia para fundamentar la respuesta final.
- Búsqueda multi-paso: puede solicitar evidencia adicional cuando la trayectoria existente resulta insuficiente, repitiendo el bucle de búsqueda.
- Cierre de la trayectoria con una respuesta final delimitada por etiquetas answer, fundamentada en la evidencia recuperada.
- Toma de decisiones de búsqueda preferibles gracias al ajuste DPO: consultas más focalizadas y menor número de recuperaciones por pregunta.
- Soporte de tool calling implícito a través del protocolo XML propio, no mediante el formato JSON de function calling estándar.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo thinking separado más allá del razonamiento intercalado en el protocolo.

## Casos de uso

- Asistentes de búsqueda web con recuperación externa: el modelo genera consultas de búsqueda focalizadas y respuestas fundamentadas; encaja en pipelines donde el runtime ejecuta cada etiqueta search contra un motor como Elasticsearch o un servicio de búsqueda web y devuelve los resultados como etiquetas information.
- Sistemas RAG sobre documentación corporativa: se integra como política del agente que decide cuándo y qué recuperar de un índice vectorial, reduciendo búsquedas redundantes gracias al ajuste DPO (1,85 búsquedas por pregunta en Eval-1400).
- Atención al cliente con base de conocimiento: gestiona conversaciones multi-turno en inglés, consulta artículos internos mediante el protocolo de búsqueda y responde con la evidencia recuperada, lo que facilita la trazabilidad de las respuestas.
- Investigación y verificación de hechos: el bucle multi-paso permite pedir evidencia adicional cuando la primera recuperación es insuficiente, adecuado para tareas de fact-checking donde se requiere respaldo documental.
- Agentes de preguntas y respuestas sobre dominios especializados: con un recuperador propio (jurídico, médico, financiero), el modelo orquesta consultas sucesivas y sintetiza respuestas citando el material devuelto por el entorno.
- Automatización de soporte técnico interno: desplegado con vLLM o TGI detrás de un orquestador que implemente el protocolo XML, permite responder consultas de empleados consultando wikis y tickets históricos.
- Evaluación y experimentación académica sobre agentes de búsqueda: su tamaño de 3,09 mil millones de parámetros permite ejecutarlo en GPUs de gama alta de consumo y reproducir experimentos de DPO sobre trayectorias de recuperación.

## Benchmarks y rendimiento

La model card solo publica una métrica de eficiencia de búsqueda sobre el benchmark congelado Eval-1400, no resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Métrica | AetherSearch DPO | AetherSearch SFT | Diferencia |
|---|---|---|---|
| Búsquedas ejecutadas por pregunta (Eval-1400) | 1,85 | 2,2 | -0,35 (-15,9 %) |

No se han publicado resultados de benchmarks de conocimiento general, código o matemáticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 4 GB de pesos; en 4 bits, aproximadamente 2 a 2,5 GB, aunque el autor no publica versiones cuantizadas y habría que generarlas.
- GPU recomendadas: A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 con contexto moderado.
- Cabe en GPUs de consumo: sí, en RTX 3090, RTX 4090 y tarjetas con 12 GB o más en BF16; con cuantización de 4 u 8 bits podría caber en GPUs de 8 GB.
- Opciones de despliegue: transformers (carga directa indicada por el autor), text-generation-inference (etiqueta tgi y endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF, que no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. El coste total por consulta depende además de las llamadas al recuperador externo, que el modelo no ejecuta por sí mismo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AetherSearch DPO | 3,09 mil millones | 32.768 | Agente de búsqueda con protocolo XML y DPO | no disponible | Hugging Face |
| AetherSearch SFT | no disponible (checkpoint base) | no disponible | Agente de búsqueda con SFT | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 mil millones | 32.768 | Modelo instructivo generalista | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,21 mil millones | 131.072 | Modelo instructivo generalista | Llama 3.2 Community License | Hugging Face |

La comparación con modelos generalistas es aproximada: AetherSearch DPO está especializado en el bucle de búsqueda y no compite en conocimiento general, mientras que Qwen2.5-3B-Instruct y Llama 3.2 3B Instruct ofrecen licencias conocidas y contextos mayores, pero carecen del protocolo nativo de búsqueda multi-paso. No se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- No es un servicio de preguntas y respuestas autocontenido: requiere un runtime anfitrión que ejecute las etiquetas search y devuelva evidencia como etiquetas information; sin recuperador, el modelo no puede completar el flujo previsto.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución, lo que supone un riesgo para producción.
- Solo soporta inglés según la model card, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación: aunque el protocolo favorece respuestas fundamentadas, el modelo puede generar afirmaciones no respaldadas por la evidencia recuperada o consultas de búsqueda mal formuladas.
- Las secuencias de entrenamiento se limitaron a 4.096 tokens pese a la ventana de 32.768; el comportamiento con trayectorias muy largas no está validado.
- El ajuste DPO se realizó con una sola época sobre 2.126 pares, un volumen reducido que puede limitar la robustez de la alineación de preferencias.
- No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia independiente de su calidad general.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ); el despliegue eficiente requiere generarlos y validarlos.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo en inglés, hereda los sesgos de sus datos de entrenamiento y del checkpoint base.
- El formato de tool calling es un protocolo XML propio, no compatible directamente con APIs de function calling estándar; requiere un parser específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muradil211/AetherSearch_DPO
- Checkpoint SFT base: https://huggingface.co/muradil211/AetherSearch_SFT
- Dataset de preferencias DPO: https://huggingface.co/datasets/muradil211/AetherSearch_DPO
- Benchmark de evaluación congelado: https://huggingface.co/datasets/muradil211/AetherSearch_Eval_1400/tree/frozen-v1
- Repositorio del proyecto: https://github.com/Muradil-mamat-211/AetherSearch
- Resultados de evaluación DPO: https://github.com/Muradil-mamat-211/AetherSearch/blob/main/dpo/README.md#eval-1400-results
