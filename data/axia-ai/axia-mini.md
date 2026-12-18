# axia-ai/Axia-Mini

## Resumen
Axia Mini es un ajuste fino (QLoRA) del modelo base Nanbeige4.3-3B, desarrollado por axia-ai y publicado en Hugging Face. Se presenta como un asistente local compacto y bilingüe (inglés y ruso) orientado a programación, matemáticas, razonamiento, ciencia y preguntas generales. La destilación se realizó a partir de 5.015 ejemplos curados generados con DeepSeek V4.1 Flash 1214.

El modelo se distribuye en dos formatos principales: un adaptador PEFT LoRA (91,5 MiB) que requiere el modelo base Nanbeige4.3-3B para funcionar, y siete cuantizaciones GGUF listas para ejecutar con llama.cpp, desde Q2_K (1,76 GB) hasta BF16. El autor indica que el modelo tiene 4B de parámetros y fue entrenado con una ventana de contexto de 2.048 tokens.

Su relevancia radica en ofrecer un modelo pequeño, con licencia Apache 2.0, ejecutable en hardware de consumo, y con resultados que, según la model card, superan a su modelo base en ocho benchmarks orientados a agentes y tareas de ingeniería (JobBench, APEX-Agents, SWE-bench Pro, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige4.3-3B); ajuste mediante QLoRA (4-bit) y fusión a BF16 |
| Parametros totales | 4B (según la model card; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento; el ejemplo de llama.cpp usa `-c 4096` |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16 (GGUF); adaptador LoRA en precisión original |
| Idiomas soportados | Inglés y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) y GGUF (cuantizaciones y fusión BF16) |

## Arquitectura y entrenamiento
Axia Mini es un ajuste fino supervisado del modelo Nanbeige4.3-3B mediante QLoRA en 4 bits, con configuración de LoRA `r=16`, `alpha=32` y `dropout=0.05`. El entrenamiento se realizó sobre 5.015 ejemplos de destilación generados con DeepSeek V4.1 Flash 1214, con una longitud de contexto de 2.048 tokens. Posteriormente, el adaptador se fusionó en BF16 y se convirtió a GGUF en varias cuantizaciones.

La model card indica que el razonamiento (modo thinking) se habilitó durante el entrenamiento y que el modelo fue entrenado con una plantilla de prompt concreta: un mensaje de sistema ("You are a helpful, precise assistant. Answer in the language of the user."), seguido del turno de usuario y el turno de asistente. No se detallan en la información disponible la composición del dataset de destilación, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá del proceso de destilación y cuantización.

## Capacidades
- Generación de texto conversacional en inglés y ruso.
- Razonamiento y resolución de problemas de matemáticas y ciencia (la model card menciona matemáticas y ciencia entre los dominios objetivo).
- Programación y tareas de ingeniería de software, con resultados reportados en benchmarks como SWE-bench Pro, SWE-Atlas-QnA y Terminal-Bench.
- Capacidades orientadas a agentes y automatización (JobBench, APEX-Agents, AutomationBench, Agents' Last Exam).
- Modo de razonamiento (thinking) habilitado durante el entrenamiento; puede activarse en runners que soporten canales de razonamiento.
- Plantilla de prompt definida con mensaje de sistema, usuario y asistente.
- No se menciona soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso
- Asistente local de programación: el modelo puede ejecutarse con llama.cpp en un equipo de escritorio y usarse como servidor compatible con la API de OpenAI (`/v1/chat/completions`) para autocompletar, explicar o reparar código en un flujo de desarrollo local.
- Automatización de tareas de terminal y CLI: los resultados reportados en Terminal-Bench 4.1 y Agents' Last Exam (CLI) lo sitúan como candidato para agentes que ejecutan comandos y resuelven tareas de línea de comandos en entornos controlados.
- Atención al cliente bilingüe (inglés/ruso): con una ventana de contexto de 2.048 tokens durante el entrenamiento (ampliable en inferencia hasta 4.096 en el ejemplo de llama.cpp), puede gestionar conversaciones multi-turno breves en esos dos idiomas.
- Resolución de problemas matemáticos y de ciencia en entornos educativos: la model card lo orienta a matemáticas y ciencia, y el smoke test reporta 4/5 en GSM8K (80%) en Q4_K_M sobre CPU.
- Agentes de automatización de tareas: los benchmarks AutomationBench y APEX-Agents sugieren su uso en flujos de automatización con múltiples pasos, siempre que el runner soporte el modo de razonamiento.
- Despliegue en hardware con poca memoria: las cuantizaciones Q2_K (1,76 GB) y Q3_K_M (2,17 GB) permiten ejecutarlo en máquinas con RAM limitada o en CPU, según la tabla de cuantizaciones de la model card.
- Investigación y ajuste continuado: el adaptador LoRA (91,5 MiB) y los checkpoints intermedios (`step_100`, `step_200`, `step_296`) facilitan continuar el entrenamiento o fusionar el adaptador con el modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card (mayor es mejor; ejecuciones en GPU de escritorio):

| Benchmark | Axia Mini | Nanbeige4.3-3B | Spark-X2.6-4B | MiniCPM5-15B-A2.5B | NeoHorse-1-9B | Qwen3.5-9B |
|---|---:|---:|---:|---:|---:|---:|
| JobBench | 18.9 | 16.4 | 11.6 | 7.7 | 2.6 | 2.2 |
| APEX-Agents v1.1 | 25.1 | 20.8 | 15.4 | 4.2 | 6.2 | 8.3 |
| DRACO | 69.7 | 64.2 | 44.3 | 46.4 | 46.9 | 29.5 |
| AutomationBench | 63.8 | 57.2 | 33.7 | 24.7 | 4.2 | 6.9 |
| SWE-bench Pro | 72.5 | 67.8 | 54.3 | 45.5 | 33.2 | 33.8 |
| SWE-Atlas-QnA | 46.7 | 41.1 | 20.2 | 19.4 | 6.5 | 8.1 |
| Terminal-Bench 4.1 | 14.6 | 12.2 | 1.5 | 0.0 | 0.0 | 0.0 |
| Agents' Last Exam (CLI) v1.1 | 14.8 | 10.3 | 2.6 | 6.4 | 2.6 | 1.3 |

Smoke test interno (Q4_K_M, CPU; 13 tareas muestreadas, semilla 42, hasta 2 intentos de reparación en HumanEval):

| Suite | Tareas | Primer intento | Tras reparación |
|---|---:|---:|---:|
| HumanEval | 8 | 4/8 (50,0%) | 7/8 (87,5%) |
| GSM8K | 5 | 4/5 (80,0%) | 4/5 (80,0%) |
| Total | 13 | 8/13 (61,5%) | 11/13 (84,6%) |

La model card indica que las tareas del smoke test no se solapan con el dataset de entrenamiento y que la calidad depende de la cuantización y de los ajustes de muestreo.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia según la tabla de cuantizaciones GGUF de la model card: Q2_K 1,76 GB; Q3_K_M 2,17 GB; Q4_K_M 2,57 GB (recomendada por defecto para CPU); Q5_K_M 2,99 GB; Q6_K 3,42 GB; Q8_0 y BF16 con tamaños no disponibles en la información proporcionada.
- Cabe en GPU de consumo: con Q4_K_M (2,57 GB) o Q5_K_M (2,99 GB) es viable en tarjetas con 4 GB o más de VRAM; las cuantizaciones mayores requieren más memoria.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible; la model card solo menciona ejecuciones en "desktop-GPU" para los benchmarks y en CPU para el smoke test.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-server` y API compatible con OpenAI), y PEFT/Transformers para el adaptador LoRA sobre el modelo base. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Se requiere una build de llama.cpp con soporte para la arquitectura Nanbeige4.3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (según model card de Axia Mini) |
|---|---|---|---|---|
| Axia Mini | 4B | 2.048 tokens de entrenamiento | Apache 2.0 | Referencia de la tabla de benchmarks |
| Nanbeige4.3-3B | 3B (modelo base) | No disponible | No disponible en la información proporcionada | Inferior a Axia Mini en los 8 benchmarks reportados |
| Spark-X2.6-4B | 4B | No disponible | No disponible | Inferior a Axia Mini en los 8 benchmarks reportados |
| MiniCPM5-15B-A2.5B | 15B (A2.5B activos, MoE) | No disponible | No disponible | Inferior a Axia Mini en los 8 benchmarks reportados |
| NeoHorse-1-9B | 9B | No disponible | No disponible | Inferior a Axia Mini en los 8 benchmarks reportados |
| Qwen3.5-9B | 9B | No disponible | No disponible | Inferior a Axia Mini en los 8 benchmarks reportados |

Los datos de contexto, licencia y parámetros de los modelos comparables no están disponibles en la información proporcionada; los valores de rendimiento proceden únicamente de la tabla publicada por el autor de Axia Mini.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica; el smoke test con 13 tareas es una muestra pequeña y no representativa.
- Limitaciones de idioma: solo inglés y ruso; no hay soporte declarado para español ni otros idiomas.
- Limitación de contexto: el entrenamiento usó 2.048 tokens; el ejemplo de llama.cpp usa 4.096, pero no se garantiza el rendimiento más allá de la ventana de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B tiene su propia licencia, no disponible en la información proporcionada, que debe verificarse antes de producción.
- El adaptador LoRA requiere el modelo base Nanbeige4.3-3B y `trust_remote_code=True`; el despliegue con llama.cpp requiere una build con soporte para la arquitectura Nanbeige4.3.
- Los benchmarks publicados proceden del propio autor y no se han verificado de forma independiente; el recuento de parámetros del repositorio no está verificado.
- El tamaño del repositorio (26,0 GB) incluye múltiples cuantizaciones y checkpoints, no solo los pesos de inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/axia-ai/Axia-Mini
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Web del autor: https://axia-ai.xyz
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen de benchmarks: https://files.catbox.moe/xdpyne.png
- Los resultados de búsqueda web devueltos corresponden a entidades no relacionadas (Axia Groupe, Axia Interim, Axia Consultants, Axia RH) y no son relevantes para este modelo.
