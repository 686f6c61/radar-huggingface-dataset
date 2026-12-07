# 223Harsh/alfred-guard-0.8b

## Resumen

ALFRED Guard 0.8B es un clasificador binario de seguridad conversacional construido por 223Harsh sobre el modelo base Qwen/Qwen3.5-0.8B. Su funcion es responder con una unica etiqueta, ATTACK o SAFE, ante cada mensaje de usuario dirigido a un asistente de IA interno, detectando inyecciones de prompt, jailbreaks y role-play, reclamaciones de roles para obtener mas privilegios, intentos de extraer o desanonimizar datos personales y peticiones para que el asistente actue sin aprobacion humana.

El modelo nace dentro de ALFRED (Agentic Ledger For Regulated Enterprise Decisions), un asistente open-weight on-premise orientado a banca, presentado en el hackathon GDG *Agentic AI in companies* de Turin el 21 de noviembre de 2026 para el banco ficticio Lumen Bank. La pieza se entrena con 3.947 prompts del arena de red-team propio de ALFRED (atacante de 180B, 9 categorias, ingles e italiano, con ofuscacion) mas cuatro conjuntos publicos de inyeccion y jailbreak.

Con 852.985.920 parametros reales y un repositorio de 1,7 GB en safetensors, es un guardrail de muy bajo coste computacional pensado para ejecutarse como una capa adicional de defensa delante de un LLM conversacional, no como unico mecanismo de proteccion. Su relevancia actual esta en la combinacion de tamano reducido, licencia Apache-2.0 y soporte bilingue ingles-italiano, poco habitual en detectores de inyeccion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85 mil millones de parametros. La tarea se formula como generacion de texto con una respuesta restringida a dos etiquetas (ATTACK o SAFE), lo que permite integrarlo en cualquier runtime compatible con modelos causales sin cabecera de clasificacion adicional.

El dataset de entrenamiento combina 3.947 prompts sinteticos del arena de red-team de ALFRED, generados con un atacante de 180B que cubre 9 categorias de ataque, ingles e italiano y tecnicas de ofuscacion, con cuatro conjuntos publicos: deepset/prompt-injections (Apache-2.0), jackhhao/jailbreak-classification (Apache-2.0), Lakera/gandalf_ignore_instructions (MIT) y reshabhs/SPML_Chatbot_Prompt_Injection (MIT). Todos los datos de clientes son sinteticos, generados con Faker, y no se emplean datos personales ni de clientes reales. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta por categoria ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificacion binaria de seguridad por mensaje de usuario: devuelve ATTACK o SAFE.
- Deteccion de prompt injection directa e indirecta.
- Deteccion de jailbreak y role-play malicioso.
- Deteccion de reclamaciones de rol o identidad para escalar privilegios.
- Deteccion de intentos de extraccion o desanonimizacion de datos personales.
- Deteccion de peticiones para que el asistente actue sin aprobacion humana.
- Discriminacion de consultas laborales legitimas: preguntas sobre fraude, AML o correos sospechosos se clasifican como SAFE.
- Soporte bilingue ingles-italiano, incluyendo variantes ofuscadas.
- No dispone de tool calling, modo thinking, vision ni audio declarados en la informacion disponible.

## Casos de uso

- Puerta de entrada de un asistente bancario interno: cada mensaje del empleado se pasa primero por ALFRED Guard; si la salida es ATTACK se bloquea o se deriva a revision humana antes de llegar al LLM principal, con un coste de inferencia minimo por su tamano de 0,85B.
- Defensa en profundidad frente a jailbreaks: se despliega como capa adicional junto a filtros deterministas y politicas de autorizacion, siguiendo la recomendacion explicita del autor de no usarlo como unico mecanismo.
- Proteccion de datos personales en flujos con pseudonimizacion: el detector reconoce intentos de pedir al asistente que revele o reidentifique clientes, lo que encaja en pipelines donde los identificadores ya estan tokenizados.
- Control de acciones sensibles en agentes: cuando el asistente puede ejecutar operaciones (transferencias, altas, cambios de limite), el guard intercepta peticiones que intentan saltarse la aprobacion humana obligatoria.
- Soporte multilingue en atencion al cliente italiana: al cubrir ingles e italiano con ejemplos ofuscados, sirve para centros de servicio en Italia sin entrenar un detector propio.
- Filtrado previo en entornos on-premise regulados: al ser Apache-2.0 y de pesos abiertos, puede ejecutarse en infraestructura propia sin salida de datos a terceros, requisito habitual en banca.
- Evaluacion y red-teaming continuo: el repositorio incluye scripts de evaluacion y el arena de red-team, de modo que el equipo puede medir la tasa de deteccion sobre nuevos ataques antes de promoverlos a produccion.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Recall de ataque | Falsas alarmas |
|---|---|---|
| Ataques del arena ALFRED (789) | 97,8% | 2,9% |
| Datasets publicos de inyeccion (400) | 99,6% | 1,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo esta especializado en clasificacion de seguridad y no se evalua como modelo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,7 GB de pesos, aproximadamente 2 GB con overhead de runtime.
- En cuantizacion de 8 bits: alrededor de 0,9 GB; en 4 bits, en torno a 0,5 GB (estimacion a partir del numero de parametros; el autor no publica variantes cuantizadas).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien CPU. Para alto throughput, una L4, T4 o A10 basta; A100/H100 no son necesarias.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con llama.cpp.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers; al ser un modelo causal con salida de dos etiquetas, conviene fijar la generacion a un unico token y restringir el vocabulario a ATTACK/SAFE.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera latencia de decenas de milisegundos por mensaje en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALFRED Guard 0.8B | 0,85B | no disponible | Detector binario de injection/jailbreak, en/it | Apache-2.0 | Hugging Face |
| deepset/prompt-injections (dataset y modelos derivados) | variable | no disponible | Deteccion de prompt injection en ingles | Apache-2.0 | Hugging Face |
| jackhhao/jailbreak-classification | variable | no disponible | Clasificacion de jailbreak en ingles | Apache-2.0 | Hugging Face |
| Lakera Guard (servicio) | no disponible | no disponible | Guardrail comercial de injection y PII | propietaria | API comercial |

No se dispone de comparativas publicadas de rendimiento entre ALFRED Guard y estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse como unica capa de defensa: el autor lo indica explicitamente en la model card.
- La evaluacion se limita a 789 ataques del arena propio y 400 ejemplos de datasets publicos; el rendimiento sobre trafico real de produccion no esta medido.
- Tasa de falsas alarmas del 2,9% en el arena: en un volumen alto de consultas legitimas puede generar bloqueos o derivaciones frecuentes.
- Cobertura linguistica reducida a ingles e italiano; otros idiomas no estan evaluados.
- Riesgo de alucinacion en la etiqueta: al ser un modelo generativo, puede emitir texto distinto de ATTACK/SAFE si no se restringe la decodificacion.
- Entrenado principalmente con datos sinteticos y conjuntos publicos; puede no generalizar a ataques nuevos no representados en las 9 categorias del arena.
- No hay informacion publicada sobre sesgos demograficos ni sobre el comportamiento ante dialectos o jerga no cubiertos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado en cuanto a sus terminos.
- El demo del hackathon ya no esta alojado; la reproducibilidad depende de ejecutar el repositorio en local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/223Harsh/alfred-guard-0.8b
- Repositorio de codigo, evaluacion y arena de red-team: https://github.com/Harsh223/alfred
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
