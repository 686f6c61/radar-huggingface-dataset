# cipherxsnier/ocean-blue-blue5

## Resumen

Ocean Blue: Blue-5 es un modelo de generacion de texto y codigo de la linea Qwen2.5-7B-Instruct, desarrollado por el usuario cipherxsnier dentro del proyecto Ocean Blue. Se trata de un ajuste fino derivado de Blue-4 mediante un bucle de destilacion que combina destilacion desde un profesor abierto (Qwen2.5-Coder-32B-Instruct, conservando solo las respuestas verificadas por codigo) con autodestilacion sobre los problemas en los que el profesor fallo. El modelo se presenta como el "campeon" actual de la linea, tras superar a Blue-4 en un conjunto congelado de tareas de codigo el 23 de noviembre de 2026.

El modelo esta orientado a generacion de codigo, razonamiento y conversacion, con soporte para tool calling y agentes. Su relevancia radica en que, con un tamano de 7B (linea Qwen2.5), supera a su profesor de 32B en varios benchmarks propios (Ocean Blue Bench v1, Code Bench v1 y v2), aunque queda por detras en HumanEval, MBPP y ciencia. El repositorio ocupa 15,2 GB y se distribuye en formato safetensors bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (linea Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de la familia Qwen2.5-7B-Instruct, heredada de la linea Blue-1 a Blue-5. El entrenamiento se realizo mediante un bucle de destilacion (Ocean Blue loop) que combina dos fuentes: destilacion desde el profesor abierto Qwen2.5-Coder-32B-Instruct, donde solo se conservan las respuestas que el codigo verifica como correctas, y autodestilacion sobre los problemas en los que el profesor fallo. Los profesores utilizados fueron exclusivamente modelos abiertos; Claude Opus actuo como coach del proceso (post-mortems y decisiones de politica) sin escribir ejemplos de entrenamiento. El codigo del propietario usado en generaciones posteriores se limpia de secretos antes del entrenamiento.

El modelo se convirtio en campeon el 23 de noviembre de 2026 tras superar a Blue-4 en un test de signos pareado sobre conjuntos congelados de codigo (104 tareas resueltas por Blue-5 que Blue-4 fallo frente a 1 en sentido contrario, margen 103, p = 0,0). Desde el 25 de noviembre de 2026 ha mantenido el titulo frente a tres retadores (Blue-6, Blue-7 y Blue-8), evaluados con el mismo juez congelado (gate8), que agrupa siete conjuntos congelados y exige un margen de test de signos pareado mayor o igual a 3 con p menor o igual a 0,10, rechazando cualquier modelo que empeore mas alla de la tolerancia en un solo conjunto.

## Capacidades

- Generacion de texto y codigo en Python y otros lenguajes, con enfasis en tareas de escritura de codigo (write) y lectura de codigo (read).
- Razonamiento y resolucion de problemas de ciencia (elementos, formulas, estequiometria, cuantica, fisica).
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte de tool calling y protocolo de herramientas (evaluado en "Senses tool protocol", 96 tareas, con 28,1% de acierto).
- Capacidades de agente y razonamiento multi-paso, orientado a su uso en el agente de terminal Ocean Code.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Agente de programacion en terminal: el modelo potencia Ocean Code, un agente de codigo de terminal gratuito; su entrenamiento en tareas de escritura de codigo (100% en Code Bench v2 write) lo hace adecuado para generar y modificar codigo en un flujo de trabajo interactivo.
- Generacion de funciones y completado de codigo en pipelines de desarrollo: con 81,1% en HumanEval y 62,8% en MBPP, puede integrarse en asistentes de IDE o revisiones automatizadas de codigo.
- Tareas de lectura de codigo (prediccion de salida de programas): aunque es su punto debil (1-4% en read), puede usarse como base para experimentacion y mejora en este tipo de tareas.
- Razonamiento cientifico y resolucion de problemas tecnicos: con 64,0% en el benchmark de ciencia, es util para asistencia en calculos de estequiometria, formulas y fisica basica.
- Atencion al cliente o asistencia conversacional tecnica: su formato de chat y soporte de tool calling permiten gestionar conversaciones multi-turno con invocacion de herramientas.
- Evaluacion y comparacion de modelos en un bucle de investigacion (RSI): el modelo forma parte de un proceso de destilacion y evaluacion continua, util para equipos que investigan mejora iterativa de modelos.
- Prototipado de agentes con protocolo de herramientas: el soporte de "Senses tool protocol" (28,1%) permite experimentar con agentes que invocan herramientas externas, aunque con margen de mejora.

## Benchmarks y rendimiento

| Test | Blue-5 (este modelo) | Profesor Qwen2.5-Coder-32B |
|---|---|---|
| HumanEval (164) | 81,1% (133/164) | 89,6% (147/164) |
| MBPP test (500) | 62,8% (314/500) | 78,0% (390/500) |
| Code Bench v2 (200: 100 read, 100 write) | 50,5% (write 100%, read 1%) | 45,5% (write 91%, read 0%) |
| Code Bench v1 (200) | 52,0% (write 100%, read 4%) | 45,5% |
| Ocean Blue Bench v1 (300: ledger, trace, order, confab, update) | 54,7% (164/300) | 38,3% (115/300) |
| Science (100: elements, formulas, stoichiometry, quantum, physics) | 64,0% | 86,0% |
| Senses tool protocol (96) | 28,1% (27/96) | no puntuado |

Los resultados fueron medidos el 25 de noviembre de 2026 con el arnes verificado actual (evaluacion estandar de HumanEval = prompt + completion, importaciones conservadas; Code Bench v2 es un conjunto nuevo de 200 tareas con sha `fee7058683c973be`). Blue-5 supera a su profesor de 32B en Ocean Blue Bench v1 y en ambos code benches, pero queda por detras en HumanEval, MBPP y ciencia. Las tareas de lectura ("read") son la debilidad abierta de toda la linea (1-4%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 15,2 GB en safetensors, lo que orienta a un despliegue en GPU con al menos 16 GB en precision completa o menos con cuantizacion (no se especifican tipos de cuantizacion).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamano del repo (15,2 GB) sugiere que podria caber en GPUs de consumo de gama alta con cuantizacion, pero no hay datos verificados.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ocean Blue: Blue-5 | No disponible (linea 7B) | No disponible | 81,1% | 62,8% | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B-Instruct (profesor) | 32B | No disponible | 89,6% | 78,0% | Qwen License | Hugging Face |
| Blue-4 (modelo base) | No disponible | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Blue-8 (retador rechazado) | No disponible | No disponible | 74,4% | No disponible | No disponible | No disponible |

Blue-5 supera a su profesor en los benchmarks propios de Ocean Blue (Code Bench v1 y v2, Ocean Blue Bench v1) pero queda por detras en HumanEval, MBPP y ciencia. Frente a Blue-4, el margen en el test de signos pareado fue de 103 tareas a favor (p = 0,0). Frente a Blue-8, el retador logro mejores resultados en Code v2 (+11), Code v1 (+9), MBPP (+13), ciencia (81%) y senses (84,4%), con un margen agrupado de +93 (p = 0,0), pero fue rechazado por empeorar HumanEval de 81,1% a 74,4%, incumpliendo la guarda de "no empeorar".

## Limitaciones y advertencias

- Debilidad marcada en tareas de lectura de codigo ("read"): 1-4% de acierto en toda la linea, lo que limita su uso para predecir la salida de programas.
- Riesgo de alucinacion: no se han publicado datos especificos, pero es un modelo de 7B destilado, por lo que se recomienda verificacion en produccion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia: pesos bajo Apache-2.0, pero parte de los datos de entrenamiento fueron generados por Qwen2.5-Coder-32B-Instruct (Qwen License), lo que introduce la obligacion "Built with Qwen" y posibles restricciones adicionales para uso comercial.
- El modelo esta vinculado a un ecosistema comercial (Ocean Code, planes de pago y pilotos de AgentProof), lo que puede afectar a la neutralidad y soporte a largo plazo.
- La model card incluye contenido promocional y enlaces de pago; la verificacion de integridad se basa en una cadena firmada externa (AgentProof), no en el propio repositorio.
- El recuento de parametros no esta verificado y no se infiere del tamano del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue5
- Modelo base (Blue-4): https://huggingface.co/cipherxsnier/ocean-blue-blue4
- Ocean Code (agente de terminal): https://huggingface.co/cipherxsnier/ocean-code
- Verificacion AgentProof: https://aioceanblue.com/agentproof/prove/
- Cadena AgentProof: https://aioceanblue.com/agentproof/
- Entrada firmada del modelo: https://aioceanblue.com/agentproof/log/6hehdlexta3rm
- Piloto AgentProof (pago): https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
