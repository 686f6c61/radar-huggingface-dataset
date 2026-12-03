# cortex-ai-nova/NOVA-Spark-5.2-Q4_K_M-GGUF

## Resumen
NOVA-Spark-5.2 es un modelo de lenguaje de tipo chat e instrucciones publicado por cortex-ai-nova dentro del ecosistema que el autor denomina NOVA UNIVERSE. Se distribuye principalmente como un checkpoint cuantizado en formato GGUF (Q4_K_M) para su uso con llama.cpp, aunque los pesos originales en safetensors declaran 20.914.757.184 parametros (aproximadamente 20,9 mil millones). El modelo esta orientado a conversacion, roleplay y asistencia con un enfasis declarado en "inteligencia emocional" y adherencia estricta al prompt de sistema.

El autor (Alexander Semenov) presenta el modelo como un modelo "flagship" y "ultra rapido", entrenado con datos sinteticos propietarios y un proceso de alineamiento en varias etapas que incluye generacion de dialogos sinteticos, destilacion de personalidad y refuerzo de seguimiento de instrucciones. No se documentan la arquitectura exacta, el numero de tokens de entrenamiento ni resultados de benchmarks en la informacion disponible.

La relevancia practica del modelo radica en su empaquetado GGUF listo para ejecucion local y su licencia Apache 2.0, que permite uso comercial. No obstante, la ausencia de datos tecnicos verificables y de evaluaciones publicas obliga a tratarlo con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer decoder-only, inferido por el formato GGUF y el pipeline de text-generation) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones, segun safetensors) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa -c 2048, pero no confirma el maximo) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint publicado en este repo) |
| Idiomas soportados | Ingles (en), kazajo (kk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); pesos originales en safetensors segun metadatos |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna en la model card. Por el formato de distribucion (GGUF) y el pipeline declarado (text-generation, llama-cpp), se trata de un transformer decoder-only de aproximadamente 20,9 mil millones de parametros. El autor no especifica si emplea atencion completa, atencion lineal u otras variantes, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

El entrenamiento se describe de forma cualitativa: generacion de dialogos sinteticos mediante sistemas propietarios, destilacion de personalidad y tono para eliminar respuestas "robotizadas", y una etapa de refuerzo de seguimiento de instrucciones (RL) para respetar reglas anidadas del prompt de sistema. No se indican el volumen de tokens, la composicion exacta del dataset (solo se referencia `cortex-ai-nova/Insider-Nano`) ni si se aplico RLHF, DPO u otra tecnica de alineamiento con detalle verificable. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal; la afirmacion de "30-40% mas rapido" es una declaracion del autor sin metodologia de medicion publicada.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, ruso y kazajo.
- Roleplay y mantenimiento de personaje, con enfasis declarado en tono calido, humor y empatia.
- Seguimiento de instrucciones y adherencia al prompt de sistema, con resistencia declarada a intentos de jailbreak.
- Soporte de formato ChatML para estructuracion de conversaciones.
- Razonamiento y codigo: la model card menciona entrenamiento en "logica tecnica, programacion y dialogos creativos multi-turno", aunque sin benchmarks que lo respalden.
- Tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso
- Asistentes conversacionales en ruso y kazajo: el modelo declara competencia nativa en ambos idiomas, lo que lo hace util para atencion al cliente o chatbots en mercados de Asia Central donde escasean modelos con soporte de kazajo.
- Roleplay y entretenimiento: su entrenamiento en destilacion de personalidad y tono lo orienta a personajes conversacionales, videojuegos narrativos o bots de comunidad.
- Despliegue local en estaciones de trabajo: al publicarse en GGUF Q4_K_M (~15,8 GB de repo), puede ejecutarse con llama.cpp en equipos con GPU de consumo alta o incluso CPU con RAM suficiente.
- Prototipado rapido de chatbots con formato ChatML: la integracion directa con llama-server permite levantar un endpoint compatible con la API de OpenAI en minutos.
- Generacion de dialogos sinteticos para aumento de datos: su enfasis en conversacion multi-turno permite usarlo como generador de datos de entrenamiento en ingles y ruso.
- Investigacion sobre alineamiento y resistencia a jailbreak: util para estudiar como un modelo con "identidad fija" responde a prompts adversarios, aunque sin garantias de robustez verificada.
- Educacion y tutoria conversacional en ruso: conversaciones de soporte con contexto moderado, siempre con supervision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multilingues, y la afirmacion de velocidad "30-40% superior" carece de metodologia o comparativa publicada.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint Q4_K_M ocupa aproximadamente 15,8 GB en disco; en GPU se necesita margen adicional para el contexto KV, por lo que se recomienda al menos 16-18 GB de VRAM para contexto corto y 24 GB para contextos mas largos.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB) o H100 para mayor throughput.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en Q4_K_M; en GPUs de 12-16 GB requeriria cuantizaciones mas agresivas (Q3, Q2) no publicadas en este repo, o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el ejemplo de transformers de la model card no es aplicable directamente a un repo GGUF sin cargar el modelo base en safetensors.
- Latencia y throughput: no disponibles. El autor afirma mejoras del 30-40% frente a "arquitecturas base estandar", pero sin cifras de tokens por segundo medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NOVA-Spark-5.2 | ~20,9 B | No disponible | en, kk, ru | Apache 2.0 | GGUF (Q4_K_M) |
| Qwen2.5-14B-Instruct | 14,7 B | 32.768 tokens (128K en variantes) | Multilingue (29+) | Apache 2.0 | Safetensors, GGUF |
| Mistral-Small-24B-Instruct | 23,6 B | 32.768 tokens | Multilingue | Apache 2.0 | Safetensors, GGUF |
| Gemma-2-27B-IT | 27 B | 8.192 tokens | Multilingue | Gemma license | Safetensors, GGUF |

La comparativa es orientativa: NOVA-Spark-5.2 no publica benchmarks que permitan contrastar calidad frente a Qwen2.5, Mistral-Small o Gemma-2. Su diferenciador declarado es el soporte nativo de kazajo y su orientacion a personalidad conversacional.

## Limitaciones y advertencias
- Ausencia total de benchmarks publicados: no hay evidencia verificable de calidad en razonamiento, codigo o matematicas.
- Entrenamiento con datos sinteticos propietarios no auditables: riesgo elevado de sesgos y de alucinacion en dominios factuales.
- Longitud de contexto no documentada: el ejemplo oficial usa 2048 tokens, lo que sugiere un contexto efectivo limitado; no se debe asumir una ventana grande.
- Cobertura idiomatica limitada a ingles, ruso y kazajo; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- La insistencia en "identidad fija" y "resistencia a jailbreak" puede traducirse en rigidez ante prompts legitimos que contradigan el prompt de sistema.
- La model card contiene incoherencias (menciona "NOVA-Spark-5.1" en la seccion rusa) y afirmaciones de marketing sin respaldo, lo que reduce la fiabilidad de la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el modelo antes de integrarlo en produccion.
- El snippet de transformers de la model card no es correcto para un repo GGUF: requiere llama.cpp u otro runtime compatible.

## Enlaces
- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-5.2-Q4_K_M-GGUF
- Dataset referenciado: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
- Cliente NOVA UNIVERSE: https://nova-universe.netlify.app
- llama.cpp (repositorio): https://github.com/ggerganov/llama.cpp
