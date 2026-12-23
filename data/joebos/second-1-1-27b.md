# joebos/Second-1.1-27B

## Resumen

Second-1.1-27B es un adaptador LoRA de tipo PEFT desarrollado por joebos, entrenado sobre el modelo base Qwen/Qwen3.5-27B para tareas de analisis y revision de partidas de ajedrez. El adaptador se ha entrenado con una combinacion de SFT y GRPO (con recompensas verificables, en la linea de DAPO) sobre un dataset propio de ajedrez, y actua como "teacher" (profesor) del que se han destilado 6.087 filas verificadas para entrenar los modelos estudiantes de la familia Second v1.1 (0.8B, 2B y 4B).

El modelo resuelve un problema muy concreto: la revision post-partida de ajedrez con movimientos fundamentados (grounded) en el tablero, evitando jugadas ilegales y alucinaciones. Su relevancia radica en que demuestra un pipeline completo de RL con recompensas verificables aplicado a un dominio cerrado y medible, con metricas publicadas (0,28% de movimientos ilegales en la destilacion y 0,0% en el devset de 160 items). El repositorio ocupa 1,0 GB y contiene unicamente los pesos del adaptador (adapter_model.safetensors), no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-27B |
| Parametros totales | No disponible (adaptador sobre un modelo base de 27B; el repo pesa 1,0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp de los estudiantes usa -c 1024, pero no se especifica la del adaptador) |
| Tipos de cuantizacion | No disponible para el adaptador; se menciona AWQ 4-bit del modelo base (cyankiwi/Qwen3.5-27B-AWQ-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, formato PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-27B, un transformer de 27.000 millones de parametros. El adaptador se entreno con una fase de SFT seguida de GRPO (Group Relative Policy Optimization) bajo un esquema de recompensas verificables denominado "Reward v3", ejecutado en una Colab A100. La combinacion de GRPO con recompensas verificables y DAPO apunta a un entrenamiento por refuerzo orientado a la correccion de movimientos legales y fundamentados en el estado del tablero.

El adaptador actua como profesor para la destilacion de la familia de modelos estudiantes Second v1.1. Genero 6.087 filas verificadas con una tasa de aprobacion de prompts del 91,4% y un 0,28% de movimientos ilegales, datos empleados para entrenar los modelos Second-1.1-0.8B, Second-1.1-2B y Second-1.1-4B. En el devset de 160 items con Reward v3, el modelo registra un 5,6% de fallos duros, 0,0% de movimientos ilegales, 0,0% de movimientos no fundamentados, una puntuacion media suave de 0,9888, un 100,0% de precision en el veredicto y un 100,0% de cumplimiento del rango de longitud. No se especifican el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Revision y analisis de partidas de ajedrez con movimientos fundamentados en el estado del tablero.
- Generacion de veredictos sobre posiciones y jugadas con precision reportada del 100,0% en el devset.
- Razonamiento estructurado orientado a un dominio cerrado (ajedrez) con salida en formato controlado.
- Capacidad de profesor para destilacion: genera datos de entrenamiento verificados para modelos estudiantes mas pequenos.
- Integracion con Stockfish y Lichess segun las etiquetas del modelo.
- Soporte de plantilla de prompt estructurada y modo no-thinking (documentado en docs/prompt_format.md).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de tool calling, agentes genericos, vision ni audio.

## Casos de uso

- Revision post-partida de ajedrez: el modelo analiza una partida y emite veredictos fundamentados sobre las jugadas, con 0,0% de movimientos ilegales en el devset, lo que lo hace adecuado para herramientas de estudio.
- Extension de navegador para analisis de ajedrez: la extension Chrome/Edge del proyecto usa el modelo en local y se bloquea durante partidas en vivo y puzzles, encajando en un flujo de revision posterior.
- Generacion de datos de entrenamiento por destilacion: el adaptador produce filas verificadas (6.087 con 91,4% de aprobacion) para entrenar modelos estudiantes de 0.8B, 2B y 4B desplegables en local.
- Evaluacion automatizada de motores de ajedrez: el dataset second-chess-bench-1.1 y el esquema Reward v3 permiten medir movimientos ilegales y fundamentacion de otros modelos.
- Integracion con vLLM para servir el adaptador sobre el modelo base: soporta `vLLM --enable-lora` contra Qwen/Qwen3.5-27B, util para servir revision de partidas a escala.
- Despliegue en GPU de 24 GB: el adaptador puede cargarse sobre la version AWQ 4-bit del modelo base (cyankiwi/Qwen3.5-27B-AWQ-4bit), permitiendo inferencia en una L4 o similar.
- Estudio de tecnicas de RL con recompensas verificables: el pipeline SFT + GRPO + DAPO sobre un dominio medible sirve como referencia reproducible para investigadores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Devset (160 items, Reward v3) - fallo duro | 5,6% |
| Movimientos ilegales (devset) | 0,0% |
| Movimientos no fundamentados (devset) | 0,0% |
| Puntuacion media suave (devset) | 0,9888 |
| Precision del veredicto (devset) | 100,0% |
| Cumplimiento del rango de longitud (devset) | 100,0% |
| Destilacion RFT - filas verificadas | 6.087 |
| Destilacion RFT - tasa de aprobacion de prompts | 91,4% |
| Destilacion RFT - movimientos ilegales | 0,28% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 1,0 GB y requiere cargar el modelo base Qwen/Qwen3.5-27B (27B parametros). Con cuantizacion AWQ 4-bit del base se menciona ejecucion en una GPU de 24 GB.
- GPU recomendadas: A100 (usada en el entrenamiento en Colab), L4 de 24 GB (usada para la destilacion con vLLM LoRA y AWQ 4-bit).
- Cabe en GPU consumer: no confirmado para el adaptador de 27B; los modelos estudiantes destilados (0.8B, 2B, 4B) en GGUF Q4_K_M ocupan aproximadamente 1,2 GB (2B) y 2,5 GB (4B), aptos para GPU consumer.
- Opciones de despliegue: PEFT, vLLM con `--enable-lora`, y llama.cpp para los estudiantes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-27B | Adaptador sobre 27B | No disponible | 0,0% movimientos ilegales (devset) | Apache 2.0 | Hugging Face (71 descargas) |
| Second-1.1-4B-GGUF | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Second-1.1-2B-GGUF | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Second-1.1-0.8B-GGUF | 0.8B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de ajedrez en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido por diseno: el modelo es estrictamente para revision post-partida y estudio; la extension falla cerrada durante partidas en vivo y puzzles, y su uso en juego competitivo en vivo puede violar las normas de fair play.
- Idioma: solo ingles segun la model card.
- Riesgo de alucinacion: aunque el devset reporta 0,0% de movimientos no fundamentados, el 5,6% de fallos duros indica que persisten errores en una fraccion de casos.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen3.5-27B, con el coste de VRAM asociado a 27B parametros.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de fair play del proyecto deben respetarse.
- No se documentan sesgos especificos ni datos de entrenamiento detallados (composicion del dataset, numero de tokens).
- El modelo tiene muy poca traccion (71 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/joebos/Second-1.1-27B
- Demo web: https://huggingface.co/spaces/joebos/second-chess-demo
- Extension Chrome/Edge: https://chromewebstore.google.com/detail/second-local-ai-chess-coa/ddckghabjikodlmagijjaljbdcebeglb
- Landing page: https://kleinebossie.github.io/second
- Second-1.1-2B-GGUF: https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Second-1.1-0.8B-GGUF: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Second-1.1-4B-GGUF: https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Dataset de benchmark y RL: https://huggingface.co/datasets/joebos/second-chess-bench-1.1
- Codigo fuente y reportes de evaluacion: https://github.com/kleinebossie/second
- Formato de prompt: https://github.com/kleinebossie/second/blob/main/docs/prompt_format.md
- Reporte dev: https://github.com/kleinebossie/second/blob/main/eval/reports/Second-1.1-27B-dev.md
- Bloqueo fair play en la extension: https://github.com/kleinebossie/second/blob/main/extension/src/lock.ts
