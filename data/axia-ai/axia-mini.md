# axia-ai/Axia-Mini

## Resumen

Axia Mini es un modelo de lenguage compacto de tipo asistente conversacional, publicado por el proyecto axia-ai y derivado del modelo base Nanbeige/Nanbeige4.3-3B. Se trata de un ajuste fino mediante QLoRA (4 bits) entrenado sobre 5.015 ejemplos de destilación generados con DeepSeek V4.1 Flash 1214, orientado a tareas cotidianas de programación, matemáticas, razonamiento, ciencia y preguntas generales en inglés y ruso.

El modelo se distribuye en múltiples formatos (Safetensors fusionado, siete cuantizaciones GGUF y un adaptador PEFT LoRA de 91,5 MiB), lo que facilita su despliegue tanto en entornos con GPU como en máquinas de baja memoria mediante llama.cpp. Su relevancia actual radica en que ofrece un asistente bilingüe de aproximadamente 4.000 millones de parámetros con licencia Apache 2.0, pensado para ejecución local y con soporte de razonamiento (etiquetas think) activado durante el entrenamiento.

La ventana de contexto declarada durante el entrenamiento es de 2.048 tokens, aunque el repositorio GGUF sugiere ejecución con `-c 4096` en llama.cpp. El modelo está etiquetado como compatible con endpoints y requiere `trust_remote_code=True` por el código de modelado personalizado heredado de Nanbeige4.3-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (código de modelado personalizado de Nanbeige4.3-3B) |
| Parametros totales | 4B (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenamiento); 4.096 tokens sugeridos en llama.cpp |
| Tipos de cuantizacion | GGUF (7 cuantizaciones, desde Q2_K hasta BF16) |
| Idiomas soportados | Inglés, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF, adaptador PEFT LoRA |

## Arquitectura y entrenamiento

Axia Mini parte de Nanbeige/Nanbeige4.3-3B, un transformer de aproximadamente 4.000 millones de parámetros con código de modelado propio que exige `trust_remote_code=True` en Transformers. Sobre esa base se aplicó un ajuste fino QLoRA en 4 bits con configuración `r=16`, `alpha=32` y `dropout=0.05`, seguido de la fusión a BF16 para generar los pesos Safetensors y las cuantizaciones GGUF.

El conjunto de entrenamiento consta de 5.015 ejemplos curados de destilación producidos con DeepSeek V4.1 Flash 1214. La plantilla de prompt utilizada durante el entrenamiento es minimalista (System/User/Assistant) con una instrucción del tipo "eres un asistente útil y preciso, responde en el idioma del usuario". El razonamiento (etiquetas think) permanece habilitado durante el entrenamiento y puede activarse en tiempo de inferencia si el runner lo soporta. Se publican checkpoints intermedios (`step_100`, `step_200`, `step_296`) además del modelo final fusionado.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento paso a paso con etiquetas think habilitables.
- Programación y tareas de ingeniería de software (evaluado en SWE-bench Pro, SWE-Atlas-QnA y Terminal-Bench).
- Matemáticas y resolución de problemas (GSM8K en pruebas internas).
- Tareas de agentes y automatización (JobBench, APEX-Agents, AutomationBench, Agents' Last Exam CLI).
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Compatibilidad con endpoints y servidores OpenAI-compatibles vía llama-server.

## Casos de uso

- Asistente local de programación: el modelo puede integrarse en editores o terminales mediante llama.cpp y un servidor OpenAI-compatible, resolviendo tareas de generación y reparación de código (HumanEval con hasta 2 intentos de reparación alcanzó 7/8 en la prueba interna).
- Atención al cliente bilingüe inglés/ruso: con una ventana de 2.048 tokens de entrenamiento y 4.096 en ejecución, es adecuado para conversaciones multi-turno de longitud moderada en soporte técnico o FAQ.
- Automatización de tareas de agente: los resultados en AutomationBench (63,8) y APEX-Agents (25,1) lo hacen viable para flujos de agentes sencillos con herramientas externas en entornos controlados.
- Asistencia matemática educativa: con GSM8K al 80% en la prueba interna (5 tareas), puede usarse como tutor de problemas aritméticos de nivel escolar.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF (Q2_K a BF16), puede ejecutarse en portátiles o equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Investigación y ajuste continuado: el adaptador PEFT LoRA de 91,5 MiB permite continuar el entrenamiento o fusionar el adaptador sobre la base Nanbeige4.3-3B para experimentos de destilación.
- Generación de documentación técnica y resúmenes: uso como asistente de redacción en inglés o ruso en pipelines internos con prompts de sistema personalizados.

## Benchmarks y rendimiento

Resultados publicados en la model card (mayor es mejor):

| Benchmark | Axia Mini | Nanbeige4.3-3B | Spark-X2.6-4B | MiniCPM5-15B-A2.5B | NeoHorse-1-9B | Qwen3.5-9B |
|---|---:|---:|---:|---:|---:|---:|
| JobBench | 18,9 | 16,4 | 11,6 | 7,7 | 2,6 | 2,2 |
| APEX-Agents v1.1 | 25,1 | 20,8 | 15,4 | 4,2 | 6,2 | 8,3 |
| DRACO | 69,7 | 64,2 | 44,3 | 46,4 | 46,9 | 29,5 |
| AutomationBench | 63,8 | 57,2 | 33,7 | 24,7 | 4,2 | 6,9 |
| SWE-bench Pro | 72,5 | 67,8 | 54,3 | 45,5 | 33,2 | 33,8 |
| SWE-Atlas-QnA | 46,7 | 41,1 | 20,2 | 19,4 | 6,5 | 8,1 |
| Terminal-Bench 4.1 | 14,6 | 12,2 | 1,5 | 0,0 | 0,0 | 0,0 |
| Agents' Last Exam (CLI) v1.1 | 14,8 | 10,3 | 2,6 | 6,4 | 2,6 | 1,3 |

Prueba interna (Q4_K_M, CPU, 13 tareas con semilla 42, hasta 2 intentos de reparación en HumanEval):

| Suite | Tareas | Primer intento | Tras reparación |
|---|---:|---:|---:|
| HumanEval | 8 | 4/8 (50,0%) | 7/8 (87,5%) |
| GSM8K | 5 | 4/5 (80,0%) | 4/5 (80,0%) |
| Total | 13 | 8/13 (61,5%) | 11/13 (84,6%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 4B, las cuantizaciones GGUF permiten rangos aproximados desde ~2-3 GB (Q2_K) hasta ~8 GB (BF16), aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponibles en la documentación. El autor menciona ejecuciones en "desktop-GPU" sin especificar modelo.
- Compatibilidad con GPU de consumo: sí, gracias a las cuantizaciones GGUF (Q4_K_M es la recomendada por el autor como valor por defecto). No se detallan modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), llama.cpp / llama-server (se requiere build con soporte para la arquitectura Nanbeige4.3), GGUF mediante Ollama u otros runtimes compatibles, y PEFT para el adaptador LoRA.
- Latencia y throughput: no disponibles. La prueba interna se ejecutó en CPU con Q4_K_M sin métricas de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (SWE-bench Pro) | Disponibilidad |
|---|---|---|---|---|---|
| Axia Mini | 4B | 2.048 (entrenamiento) / 4.096 (llama.cpp) | Apache 2.0 | 72,5 | HF (Safetensors, GGUF, LoRA) |
| Nanbeige4.3-3B (base) | ~3B | no disponible | no disponible | 67,8 | HF |
| Spark-X2.6-4B | 4B | no disponible | no disponible | 54,3 | no disponible |
| MiniCPM5-15B-A2.5B | 15B (MoE, 2,5B activos) | no disponible | no disponible | 45,5 | no disponible |
| Qwen3.5-9B | 9B | no disponible | no disponible | 33,8 | no disponible |

Axia Mini supera a su modelo base en los ocho benchmarks publicados y mantiene ventaja sobre alternativas de mayor tamaño en las tareas evaluadas, aunque los datos de contexto y licencia de los comparadores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; al estar destilado de DeepSeek V4.1 Flash 1214 y entrenado con 5.015 ejemplos, puede heredar sesgos del modelo profesor y del dataset de destilación.
- Riesgo de alucinación: presente como en cualquier modelo de 4B; los benchmarks de agentes y código no eliminan el riesgo en dominios fuera de distribución.
- Limitación de contexto: la ventana de entrenamiento es de solo 2.048 tokens, lo que restringe conversaciones largas y documentos extensos; el autor sugiere 4.096 en llama.cpp sin garantizar calidad más allá del contexto de entrenamiento.
- Cobertura de idiomas: solo inglés y ruso; no hay soporte declarado para español ni otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B tiene su propia licencia no detallada en la información disponible; conviene verificarla antes de uso comercial.
- Requiere `trust_remote_code=True` por código de modelado personalizado, lo que implica ejecutar código del repositorio.
- Dependencia de builds específicos de llama.cpp con soporte para la arquitectura Nanbeige4.3.
- Pruebas internas con muestras muy pequeñas (13 tareas) y sin métricas de latencia o throughput publicadas.
- El tamaño del repositorio (34,3 GB) incluye múltiples formatos y checkpoints, no solo los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axia-ai/Axia-Mini
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio GGUF (referenciado en la model card): https://huggingface.co/axia-ai/Axia-Mini-GGUF
- Sitio web del proyecto: https://axia-ai.xyz
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen de benchmarks: https://files.catbox.moe/xdpyne.png
