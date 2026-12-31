# ggufvault/Qwen3-4B-Thinking-2507-GGUF

## Resumen
Qwen3-4B-Thinking-2507-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 4.022 millones de parametros (4,02B) con arquitectura Qwen3ForCausalLM, disenado especificamente para razonamiento en modo "thinking" (etiquetas think) y con una ventana de contexto de 262.144 tokens. La cuantizacion permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, algo inviable con los pesos originales en precision completa.

El modelo base pertenece a la familia Qwen3 y esta orientado a tareas de razonamiento complejo, matematicas, generacion de codigo y uso de herramientas (tool calling). Su relevancia actual radica en que ofrece capacidades de razonamiento de un modelo de 4B con contexto de 256K en un paquete de 13,3 GB de repositorio, lo que lo hace apto para despliegue local en estaciones de trabajo con GPU consumer.

Esta ficha describe la version cuantizada; los datos de arquitectura y benchmarks proceden del modelo base Qwen/Qwen3-4B-Thinking-2507 y se presentan como referencia previa a la cuantizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal denso de 4,02B parametros. El modelo base Qwen3-4B-Thinking-2507 esta entrenado para razonamiento con etiquetas think, es decir, genera una cadena de pensamiento antes de la respuesta final. La plantilla de chat utilizada es ChatML con soporte de thinking, con tokens de parada `<|im_end|>` y `<|im_start|>`. El repositorio GGUF incluye la plantilla Jinja2 embebida en `tokenizer.chat_template` (4.049 caracteres) y es compatible con `--jinja`.

La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en la informacion proporcionada.

Los parametros de muestreo por defecto de `generation_config.json` son `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades
- Generacion de texto conversacional con plantilla ChatML y modo thinking (etiquetas think).
- Razonamiento multi-paso y cadenas de pensamiento extensas, con contexto de hasta 262.144 tokens.
- Razonamiento matematico y resolucion de problemas (AIME25, HMMT25, GSM8K en el corpus de calibracion).
- Generacion de codigo y resolucion de problemas de programacion.
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Soporte de agentes y razonamiento multi-paso con herramientas (segun los benchmarks BFCL-v3 y TAU).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- No se indica soporte de vision ni audio en la informacion disponible.

## Casos de uso
- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion y calculo paso a paso gracias al modo thinking y a su contexto de 262.144 tokens, adecuado para problemas con enunciados largos y multiples subproblemas.
- Generacion de codigo en local: puede integrarse en editores y pipelines de CI/CD mediante llama.cpp u Ollama, aprovechando el soporte de tool calling para invocar funciones y validar fragmentos de codigo.
- Agentes autonomos con herramientas: los resultados en BFCL-v3 (71,2) y TAU (Retail 66,1 / Airline 48,0) lo hacen util para agentes que encadenan llamadas a funciones en tareas de atencion al cliente o gestion de reservas.
- Analisis de documentos extensos: con 256K de contexto puede procesar contratos, informes o bases de codigo completas en una sola pasada sin fragmentar.
- Asistente de atencion al cliente multi-turno: la plantilla ChatML con soporte de thinking y tool calling permite gestionar conversaciones largas con memoria de contexto amplia.
- Razonamiento cientifico y tecnico: los resultados en GPQA (65,8) y SuperGPQA (47,8) lo hacen apto para preguntas tecnicas de nivel avanzado en local, sin depender de APIs externas.
- Prototipado offline en estaciones de trabajo: al ser GGUF, puede ejecutarse en portatiles con GPU consumer mediante LM Studio u Ollama para pruebas de concepto sin conexion.

## Benchmarks y rendimiento
Los siguientes datos corresponden al modelo base Qwen/Qwen3-4B-Thinking-2507 (antes de cuantizar), copiados del repositorio:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

No se han publicado resultados de benchmarks especificos para esta version cuantizada GGUF en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,5 GB para Q8_0, 3,5 GB para Q6_K, 3 GB para Q5_K_M y 2,5 GB para Q4_K_M (estimacion a partir del tamano de pesos; el repositorio ocupa 13,3 GB en total con todas las variantes).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0, como RTX 3060, RTX 4060, RTX 4070 o superiores. Para Q4_K_M basta con 4 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas de 4-8 GB de VRAM segun la cuantizacion elegida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con soporte GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (este, GGUF) | 4,02B | 262.144 | apache-2.0 | GGUF en Hugging Face |
| Qwen3-4B Thinking (version anterior) | ~4B | no disponible | apache-2.0 | Hugging Face |
| Qwen3-30B-A3B Thinking | 30B totales (3B activos) | no disponible | apache-2.0 | Hugging Face |

En los benchmarks del modelo base, Qwen3-4B-Thinking-2507 supera a Qwen3-4B Thinking en practicamente todas las metricas (por ejemplo, AIME25 81,3 frente a 65,6; BFCL-v3 71,2 frente a 65,9) y se acerca a Qwen3-30B-A3B Thinking en varias tareas (GPQA 65,8 frente a 65,8; IFEval 87,4 frente a 86,5), con un coste computacional muy inferior. No se dispone de datos de comparativas frente a otros modelos de 4B de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada; al tratarse de un modelo entrenado con datos web generales es previsible la presencia de sesgos habituales, pero no se documentan.
- Riesgo de alucinacion: no documentado en la model card; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en el modo thinking con cadenas de razonamiento largas.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens, pero no se especifican los idiomas soportados ni su calidad por idioma.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribucion y sin restricciones relevantes.
- Caveats para produccion: los benchmarks corresponden al modelo base sin cuantizar; la cuantizacion (especialmente Q4_K_M) puede degradar ligeramente el rendimiento, aunque no se aportan mediciones cuantitativas de esa perdida. El modo thinking incrementa el numero de tokens generados y, por tanto, la latencia. La plantilla ChatML requiere usar los tokens de parada correctos (`<|im_end|>`, `<|im_start|>`) para evitar generaciones descontroladas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Version iQuant: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
