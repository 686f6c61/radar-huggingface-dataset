# mudasir13cs/codeagent-7b-v1

## Resumen

`mudasir13cs/codeagent-7b-v1` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el desarrollador Mudasir (ECODA, Seúl) sobre el modelo base `Qwen/Qwen2.5-Coder-7B-Instruct`. Su objetivo no es mejorar la generación de código en sí, sino enseñar al modelo a comportarse como un agente de ingeniería de software: explorar repositorios, emitir llamadas a herramientas en formato XML y encadenar pasos multi-turno, en lugar de limitarse a responder preguntas de programación en modo chat.

El adaptador se entrenó con trayectorias resueltas del dataset `SWE-bench/SWE-smith-trajectories` (unas 11.500 conversaciones en formato XML) usando Unsloth en carga de 4 bits y `trl.SFTTrainer`. Es un release de etapa 1, exclusivamente SFT, sin RL ni GRPO, y el propio autor lo declara como material de investigación y demostración, no apto para producción sin evaluación adicional.

Su relevancia es acotada pero clara: sirve como línea base reproducible de cómo un ajuste LoRA ligero (0,7 GB de artefacto, entrenado en una única RTX 4090 durante unas 12 horas) puede reconducir un modelo de código generalista hacia un formato de agente utilizable por pipelines de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es un subconjunto (r=64, α=64 sobre q/k/v/o/gate/up/down) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens en entrenamiento; la ventana nativa del base Qwen2.5-Coder-7B-Instruct es de 32.768 tokens (no confirmado en la model card) |
| Tipos de cuantizacion | El adaptador se entrenó con carga 4-bit (Unsloth); el base admite cuantizaciones estándar de Qwen2.5 (BF16, 8-bit, 4-bit GGUF/AWQ/GPTQ, aunque no se listan en la ficha) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros con atención causal estándar y RoPE. El adaptador se aplica a las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` con rango 64 y alfa 64, lo que supone un incremento de parámetros muy pequeño respecto al base (el repositorio ocupa 0,7 GB).

El entrenamiento consistió en SFT con `trl.SFTTrainer` y Unsloth en carga de 4 bits, con longitud de secuencia 10.240, batch 1 con acumulación 8, 2 épocas, LR 2e-4 y 2.870 pasos, ejecutado en una sola RTX 4090 durante aproximadamente 12 horas. La pérdida de entrenamiento final fue de ~0,154. Los datos provienen del subconjunto resuelto de `SWE-bench/SWE-smith-trajectories`, convertido a ~11.500 conversaciones en XML con llamadas a herramientas (`bash`, edición de ficheros, envío de solución). No se aplicó RLHF, DPO ni GRPO en esta etapa; el autor menciona una posible etapa 2 con RL/GRPO tras evaluaciones más sólidas.

La innovación técnica es modesta: no hay decodificación especulativa, atención lineal ni arquitectura híbrida. El valor está en el formato de datos: las trayectorias XML de SWE-smith fuerzan al modelo a emitir acciones estructuradas en lugar de prosa, lo que facilita su integración en bucles de agente.

## Capacidades

- Generación de código en Python y otros lenguajes habituales (fizzbuzz, corrección de bugs, refactorización básica).
- Emisión de llamadas a herramientas en formato XML con etiquetas `<tool>` y `<param>`, tal como se muestra en la model card (por ejemplo, `bash` con `ls -la`).
- Razonamiento multi-turno orientado a exploración de repositorios y edición de ficheros, imitando trayectorias de SWE-smith.
- Conversación en formato chat de Qwen 2.5 (tokenizer y plantilla de chat del base).
- Generación de texto general y respuesta a preguntas de programación en modo chat.
- No se documentan capacidades de visión, audio, tool calling nativo distinto del formato XML entrenado, ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- **Línea base de investigación en agentes de código**: sirve para comparar técnicas de SFT sobre trayectorias XML frente a otros enfoques (DPO, GRPO, RL con recompensa de tests) en un entorno reproducible de bajo coste (una RTX 4090, 12 horas).
- **Prototipado de bucles de agente en local**: el adaptador puede integrarse en un orquestador que parsee las etiquetas `<tool>` y ejecute comandos `bash` o ediciones de ficheros, permitiendo validar el formato de interacción antes de invertir en modelos mayores.
- **Generación de código en modo chat con sesgo a acciones**: para tareas donde se quiere que el modelo proponga pasos concretos (listar ficheros, inspeccionar rutas) en lugar de solo devolver código, el adaptador sesga la salida hacia el formato de agente.
- **Evaluación de técnicas LoRA en dominios específicos**: el repositorio documenta hiperparámetros completos (r=64, α=64, LR 2e-4, 2.870 pasos), lo que lo convierte en una referencia práctica para reproducir ajustes LoRA sobre Qwen2.5-Coder.
- **Formación y demos**: útil como ejemplo didáctico de cómo convertir un modelo de chat en un agente mediante SFT sobre trayectorias estructuradas, con código de carga vía Unsloth y PEFT incluido en la model card.
- **Preprocesado de trayectorias SWE-smith**: el pipeline de conversión a XML descrito (~11.500 conversaciones) puede reutilizarse para generar datasets propios de agentes de código a partir de otros registros de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, SWE-bench) en la información disponible. El autor reporta únicamente una "smoke eval" cualitativa con tasa de acierto 1,0 (10/10 comprobaciones) sobre prompts de fizzbuzz, corrección de bugs, formato de herramienta XML y tres estilos reservados, y advierte explícitamente de que no equivale a una puntuación de leaderboard.

| Prueba | Resultado |
|---|---|
| fizzbuzz | OK |
| bugfix_python | OK |
| agent_tool_format (emite XML + `ls`) | OK |
| held-out style (3 prompts) | generaciones no vacías |
| Tasa global smoke | 10/10 (1,0) |

## Requisitos de hardware

- **VRAM estimada**: el adaptador LoRA añade muy poca memoria; el base Qwen2.5-Coder-7B-Instruct en BF16 requiere ~15-16 GB de VRAM, en 8-bit ~8-9 GB y en 4-bit ~5-6 GB. La model card usa carga 4-bit con `max_seq_length=4096`.
- **GPU recomendadas**: RTX 4090 (la usada para entrenar, 12 h), A100 40/80 GB, H100, L40S. En consumer, RTX 3090/4090 con 24 GB permiten BF16 con contexto moderado; RTX 4070/4060 Ti de 12-16 GB solo en 4-bit u 8-bit.
- **Cabe en consumer GPU**: sí, en 4-bit cabe en GPUs de 8 GB o más con contexto reducido; en BF16 requiere 16 GB o más.
- **Opciones de despliegue**: Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`), transformers + PEFT (`PeftModel.from_pretrained` sobre el base), vLLM y TGI (cargando el base y fusionando el adaptador), llama.cpp/Ollama tras fusionar el LoRA al base y convertir a GGUF.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mudasir13cs/codeagent-7b-v1` | 7B (LoRA sobre Qwen2.5-Coder-7B-Instruct) | 10.240 en entrenamiento; base 32.768 | SFT sobre trayectorias XML de SWE-smith | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen2.5-Coder-7B-Instruct` | 7B | 32.768 | Chat de código generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| `Qwen/Qwen2.5-Coder-14B-Instruct` | 14B | 32.768 | Chat de código generalista | Apache 2.0 | Hugging Face |
| Adaptadores de agente tipo SWE-agent / OpenHands (frameworks, no modelos) | n/a | n/a | Orquestación de agentes sobre LLMs | Variable | GitHub |

El adaptador no compite en rendimiento bruto con el base: su diferencia es el formato de salida orientado a agente. Frente a modelos de agente específicos como Devstral o SWE-agent-LM (no disponibles en la información proporcionada), la comparación directa no es posible sin benchmarks.

## Limitaciones y advertencias

- El autor declara explícitamente uso de investigación y no producción; no hay evaluación en SWE-bench ni HumanEval.
- La smoke eval de 10/10 es cualitativa y no representativa; no debe citarse como rendimiento.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el base `Qwen/Qwen2.5-Coder-7B-Instruct` y aplicar el PEFT, o fusionar y convertir a GGUF para llama.cpp.
- Riesgo de alucinación en llamadas a herramientas: el modelo puede emitir comandos `bash` o rutas inexistentes; cualquier bucle de agente debe validar y aislar la ejecución.
- Sesgos heredados del base Qwen2.5-Coder y de las trayectorias SWE-smith (repositorios Python mayoritariamente, estilos de edición concretos).
- Idiomas soportados no documentados; el entrenamiento es en inglés técnico y código.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el base Qwen2.5-Coder-7B-Instruct tiene su propia licencia Apache 2.0 que debe respetarse.
- Sin etapa 2 (RL/GRPO) publicada; el autor la menciona como trabajo futuro.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso.

## Enlaces

- Hugging Face: https://huggingface.co/mudasir13cs/codeagent-7b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset SWE-smith trajectories: https://huggingface.co/datasets/SWE-bench/SWE-smith-trajectories
- Unsloth: https://github.com/unslothai/unsloth
- Perfil del autor en Hugging Face: https://huggingface.co/mudasir13cs
- GitHub del autor: https://github.com/mudasir13cs
- Web del autor: https://mudasir13cs.github.io/
- Modelos relacionados: https://huggingface.co/mudasir13cs/qwen25-vl-3b-floorplan-sft · https://huggingface.co/mudasir13cs/qwen25-vl-3b-floorplan-grpo · https://huggingface.co/mudasir13cs/sam2-sgp-wbc-smoke
