# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v3 es un ajuste fino experimental de Qwen/Qwen3.5-0.8B orientado al enrutamiento de herramientas (tool routing) y a la busqueda multi-salto (multi-hop search). Lo desarrolla el usuario MoAusaf y se distribuye bajo licencia Apache 2.0. El modelo parte de los 873.438.784 parametros del checkpoint base y se ha entrenado con un esquema de dos etapas: SFT con LoRA enmascarado seguido de GRPO on-policy sobre 499 trayectorias verificadas muestreadas de Inkling-2-Mini (Thinking Machines Lab).

La propuesta es relevante para el despliegue en el borde (edge AI): el modelo cabe en cuantizacion Q4_K_M en unos 522 MB de GGUF, lo que permite ejecutarlo en GPUs de consumo o incluso en dispositivos con recursos limitados. El entrenamiento busca mejorar el rendimiento en tareas de busqueda multi-salto y llamadas a funciones con un presupuesto de tokens reducido (entre 512 y 1.280 tokens por turno), donde el modelo base con el modo de razonamiento activado por defecto agota el presupuesto a mitad del razonamiento.

El checkpoint es experimental y presenta un perfil mixto: mejora el modelo base en Bamboogle, FRAMES (token F1) y BFCL Live Simple, pero retrocede en IFEval, GSM8K y abstencion de herramientas irrelevantes. El autor recomienda el modelo base con el razonamiento desactivado para cargas dominadas por formato estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales), Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3.5-0.8B y se ajusta mediante LoRA en dos etapas. La primera etapa es un SFT enmascarado con rango 64 y alpha 128 aplicado a las 186 matrices lineales, donde se fijan las etiquetas a -100 en los tramos de etiquetas tools y tool_response a lo largo de 339 trazas multi-turno de busqueda/abstencion y 160 trazas de irrelevancia verificadas por AST procedentes de APIGen y Hammer-2.1.

La segunda etapa aplica GRPO on-policy con rango 32, ejecutando G=4 rollouts en vivo por paso y usando disable_adapter() para obtener una referencia KL sin VRAM extra. Posteriormente se fusionan ambas etapas LoRA (rango 96) en BF16 y se genera la version Q4_K_M en GGUF. El conjunto de entrenamiento proviene de 499 trayectorias verificadas de Inkling-2-Mini (+ DSpark), con 0 solapamientos de 13-gramas entre entrenamiento y test sobre 2.655 ejemplos.

La innovacion principal es el uso de etiquetas think cortas (aproximadamente 150 a 250 tokens) durante el entrenamiento, lo que favorece la planificacion multi-paso de consultas y el mapeo de argumentos frente a desactivar el razonamiento por completo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Llamada a funciones nativa con JSON-Schema estilo OpenAI (tools=[...] en apply_chat_template).
- Enrutamiento de herramientas y abstencion ante herramientas irrelevantes.
- Razonamiento multi-paso con etiquetas think de longitud controlada.
- Busqueda multi-salto (multi-hop search) sobre consultas encadenadas.
- Soporte de agentes multi-turno con presupuesto de tokens ajustado.
- Capacidad de vision declarada en los tags (image-text-to-text), aunque no se detalla en la model card.
- No se documenta soporte multilingue fuera del ingles.

## Casos de uso

- Orquestacion de agentes en el borde: el modelo cabe en 522 MB en Q4_K_M y puede ejecutar bucles de tool calling en GPUs de consumo o dispositivos embebidos, gestionando la seleccion de herramienta y el mapeo de argumentos con etiquetas think cortas de 150 a 250 tokens.
- Busqueda multi-salto en asistentes de conocimiento: obtiene 10,40% de Sub-Span EM en Bamboogle frente al 7,20% del base sin razonamiento, lo que lo hace adecuado para flujos de recuperacion encadenada donde se requiere planificar varias consultas.
- Enrutamiento de funciones en pipelines de automatizacion: con 50,00% de AST Accuracy en BFCL v3 Live Simple (frente a 34,11% del base sin razonamiento), puede integrarse como capa de seleccion de API en sistemas con esquemas JSON bien definidos.
- Clasificacion y abstencion ante herramientas: con 63,75% de precision de abstencion en BFCL v3 Irrelevance, sirve para filtrar llamadas erroneas cuando el usuario formula peticiones que no corresponden a ninguna herramienta disponible, aunque el base sin razonamiento es superior en esta tarea.
- Prototipado de asistentes conversacionales multi-turno: el entrenamiento sobre 339 trazas multi-turno y 160 trazas de irrelevancia permite mantener el contexto de conversacion en escenarios de atencion al cliente con presupuestos de 512 a 1.280 tokens por turno.
- Evaluacion comparativa de tecnicas de destilacion: al publicar 12.112 registros de evaluacion y las trayectorias de entrenamiento, el checkpoint sirve como referencia reproducible para estudiar el efecto de SFT enmascarado + GRPO en modelos de menos de 1.000 millones de parametros.
- Despliegue en entornos con restricciones de memoria: la version GGUF Q4_K_M de 522 MB permite ejecutar inferencia en llama.cpp o llama-server en hardware sin GPU dedicada, con latencias compatibles con aplicaciones interactivas de baja concurrencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el checkpoint 0.8B-v3, comparados con el modelo base Qwen3.5-0.8B en modo Default think y en modo No-Think (presupuesto iso-token, temperatura 0.0, Q4_K_M GGUF en RTX PRO 4500):

| Benchmark | 0.8B Default think | 0.8B No-Think | 0.8B-v3 |
|---|---|---|---|
| Bamboogle (N=125, Sub-Span EM) | 0,00% | 7,20% | 10,40% |
| Google FRAMES (N=150, SubEM) | 0,00% | 6,00% | 6,00% |
| Google FRAMES (N=150, Token F1) | 0,67% | 8,93% | 7,39% |
| BFCL v3 Live Simple (N=258, AST) | 53,88% | 34,11% | 50,00% |
| BFCL v3 Irrelevance (N=240, abstencion) | 71,67% | 94,58% | 63,75% |
| Google IFEval (N=541, Prompt Strict) | 1,11% | 51,94% | 16,82% |
| OpenAI GSM8K (N=200, Exact Match) | 0,00% | 36,50% | 23,50% |
| Media no ponderada de 6 benchmarks (N=1.514) | 21,11% | 38,39% | 28,41% |
| Tiempo total de suite en GPU (1.514 items) | 666,2 s | 481,9 s | 650,0 s |

El autor tambien reporta resultados para el checkpoint 2B-v3 (2B Default think, 2B No-Think y 2B-v3) en la misma tabla: Bamboogle 23,20% frente a 12,80% del No-Think; BFCL Live Simple 65,12% frente a 56,59%; IFEval 40,85% frente a 64,70%; GSM8K 53,50% frente a 64,00%. La media de 6 benchmarks del 2B-v3 es 44,14% frente al 49,53% del No-Think.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 522 MB en Q4_K_M GGUF; en BF16 los pesos rondan 1,75 GB (873 millones de parametros a 2 bytes).
- GPU recomendadas: RTX PRO 4500 (usada por el autor con 16 slots concurrentes), cualquier GPU consumer con 2 GB o mas de VRAM para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.) en cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (libreria nativa), llama.cpp y llama-server (el autor menciona llama-server), GGUF compatible con Ollama y vLLM (no confirmado explicitamente en la informacion disponible).
- Latencia y throughput: suite completa de 1.514 items en 650,0 s en RTX PRO 4500 con Q4_K_M, equivalente a unos 2,33 items por segundo en ese hardware y configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v3 | 873 M | no disponible | Apache 2.0 | Bamboogle 10,40%, BFCL Live Simple 50,00%, IFEval 16,82% |
| Qwen/Qwen3.5-0.8B (No-Think) | 873 M | no disponible | no disponible | Bamboogle 7,20%, BFCL Live Simple 34,11%, IFEval 51,94% |
| Qwen/Qwen3.5-0.8B (Default think) | 873 M | no disponible | no disponible | Bamboogle 0,00%, BFCL Live Simple 53,88%, IFEval 1,11% |
| Inkling-2-Distill-Qwen3.5-2B-v3 | no disponible | no disponible | no disponible | Bamboogle 23,20%, BFCL Live Simple 65,12%, IFEval 40,85% |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo se ha entrenado solo en ingles, por lo que su comportamiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; en tareas de busqueda multi-salto el rendimiento en Bamboogle es del 10,40% de Sub-Span EM, lo que indica una fiabilidad limitada en respuestas factuales encadenadas.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada; el autor evalua con presupuestos de 512 a 1.280 tokens por turno, por lo que el rendimiento fuera de ese rango no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que no se detalla en la informacion disponible y debe verificarse antes de produccion.
- Caveat de produccion: el autor advierte explicitamente de regresiones frente al modelo base sin razonamiento en IFEval (16,82% frente a 51,94%), GSM8K (23,50% frente a 36,50%) y abstencion BFCL Irrelevance (63,75% frente a 94,58%); para cargas dominadas por formato estricto o matematicas aisladas, el base con enable_thinking=False es superior.
- Entrenamiento con 499 trayectorias: el volumen reducido de datos puede provocar sobreajuste a los dominios de busqueda y llamada a funciones presentes en el conjunto de entrenamiento.
- Resultados no verificados: todos los benchmarks figuran con verified=false en el model-index; no han sido confirmados de forma independiente.
- Capacidad de vision declarada en los tags pero no documentada en la model card; su funcionamiento real no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3
- Pesos GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo destilado (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
