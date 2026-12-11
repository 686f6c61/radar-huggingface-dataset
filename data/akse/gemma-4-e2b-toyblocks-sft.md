# akse/gemma-4-e2b-toyblocks-sft

## Resumen

`akse/gemma-4-e2b-toyblocks-sft` es un ajuste fino supervisado (SFT) del modelo multimodal `google/gemma-4-E2B-it` de Google, especializado en planificación espacial de robótica sobre tablero, concretamente en tareas de manipulación de bloques de juguete (toyblocks). Lo desarrolla el usuario akse en el marco de la WhiteCircle Halo Competition, una competición de ajuste fino de modelos para robótica, y se ha entrenado con el framework Halo sobre `modal`.

Se trata de un checkpoint intermedio de la etapa 1 (3 épocas de SFT, previo a GRPO), pensado como línea base de razonamiento encadenado (CoT) para la planificación de secuencias de acciones sobre un tablero. El modelo parte de una arquitectura Gemma 4 multimodal (image-text-to-text) con 5.104.297.539 parámetros reales en safetensors, lo que indica que el identificador "E2B" no equivale a 2.000 millones de parámetros efectivos en este checkpoint.

Su relevancia es acotada pero clara: demuestra que un ajuste fino SFT ligero sobre un modelo base pequeño puede llevar el éxito en planificación abierta de un 0,94 % a un 87,17 % en el conjunto `test_ood`, y sirve como referencia reproducible para quien trabaje en planificación espacial con modelos de lenguaje y visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ indicadas) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 E2B instructivo, un modelo multimodal que procesa imagen y texto (pipeline `image-text-to-text`). El entrenamiento se ha realizado con el framework Halo sobre infraestructura Modal, en una etapa 1 de SFT de 3 épocas sobre 4.936 episodios verificados de planificación de tablero con cadenas de razonamiento (CoT) procedentes del dataset `akse/llm4toyblocks`, complementado con `allenai/toyblocks-data`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO en este checkpoint.

La innovación principal del trabajo no está en la arquitectura, sino en el pipeline de datos y evaluación: episodios de planificación con CoT verificado, evaluación en bucle abierto (Open-Loop) y cerrado (Closed-Loop), y validación en simulación física realista mediante Isaac Lab. El checkpoint es explícitamente una línea base pre-GRPO; el modelo final de la competición (con RLVR y GRPO multi-turno) se publica por separado.

## Capacidades

- Planificación espacial de secuencias de acciones sobre un tablero de bloques (toyblocks), con razonamiento encadenado paso a paso.
- Comprensión de imagen y texto (entrada image-text-to-text), necesaria para interpretar el estado visual del tablero.
- Generación de planes de acción multi-paso orientados a robótica de manipulación.
- Razonamiento de horizonte variable: entrenado y evaluado en escenarios de 8 o más pasos.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes genéricos ni capacidades multilingües.
- Capacidad especial: modo de razonamiento CoT orientado a planificación, no un modo "thinking" genérico de chat.

## Casos de uso

- Planificación de manipulación robótica en entornos de bloques: el modelo recibe una imagen del estado del tablero y un objetivo, y genera la secuencia de acciones necesaria; es adecuado por su entrenamiento específico en episodios CoT de tablero.
- Línea base para investigación en SFT vs RL: sirve como referencia pre-GRPO para medir la ganancia de técnicas de refuerzo en planificación espacial.
- Evaluación de robustez fuera de distribución: útil para probar generalización en escenarios con más pasos de los vistos en entrenamiento (OOD horizon).
- Prototipado en simulación Isaac Lab: permite validar políticas de planificación en física realista antes de desplegar en hardware.
- Generación de datos sintéticos de planificación: sus salidas CoT pueden usarse para aumentar datasets de robótica con episodios etiquetados.
- Docencia y reproducción de experimentos: al ser un checkpoint intermedio pequeño y abierto, facilita reproducir el pipeline Halo en una RTX 3090 (según la propia model card, evaluación local en RTX 3090).

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Modal 3-seed Open-Loop (`test_ood`, 426 eps) | 87,17 % | Base: 0,94 % |
| Local RTX 3090 Closed-Loop (`max_turns=4`, 426 eps) | 89,44 % | Post-GRPO: 96,48 % |
| Isaac Lab Real-Physics (30 escenas compartidas) | 73,3 % global / 50,0 % Hard | Post-GRPO: 80,0 % / 70,0 % |
| OOD Horizon (300 pasos aleatorios de 8+) | 51,0 % global / 31,8 % estricto 9+ pasos | Post-GRPO: 62,7 % / 49,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5.104 millones de parámetros en safetensors, en FP16 se necesitan aproximadamente 10 GB solo para pesos, más memoria para el codificador visual y el contexto.
- GPU recomendadas: la model card reporta evaluación en una RTX 3090 (24 GB), lo que sugiere que cabe en GPU de consumo de gama alta.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y superiores; en GPUs de 16 GB podría requerir cuantización, no documentada.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-e2b-toyblocks-sft | 5.104 M | no disponible | 87,17 % Open-Loop OOD | Gemma | Hugging Face |
| gemma-4-e2b-toyblocks-grpo | no disponible | no disponible | 96,48 % Closed-Loop | Gemma | Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | 0,94 % Open-Loop OOD | Gemma | Hugging Face |

No se dispone de datos de otros modelos comparables de planificación robótica en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (pre-GRPO), no el modelo final de la competición; su rendimiento es inferior al de la versión GRPO en todos los ejes evaluados.
- Especialización muy estrecha: solo planificación de tablero con bloques; no es un modelo de propósito general.
- Degradación notable en horizontes largos fuera de distribución: 31,8 % estricto en 9+ pasos frente a 51,0 % global.
- Riesgo de alucinación en la generación de planes no verificables físicamente; la validación en Isaac Lab muestra una caída frente al bucle cerrado.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google, que imponen restricciones y obligaciones de atribución.
- Sin datos de sesgos, contexto máximo ni cuantizaciones disponibles; precaución antes de usarlo en producción.
- El repositorio ocupa 40,9 GB, lo que puede complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akse/gemma-4-e2b-toyblocks-sft
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo final GRPO: https://huggingface.co/akse/gemma-4-e2b-toyblocks-grpo
- Dataset de entrenamiento: https://huggingface.co/datasets/akse/llm4toyblocks
- Dataset complementario: https://huggingface.co/datasets/allenai/toyblocks-data
- Framework Halo: https://github.com/whitecircle/halo
- Competición WhiteCircle Halo: https://github.com/whitecircle/halo
