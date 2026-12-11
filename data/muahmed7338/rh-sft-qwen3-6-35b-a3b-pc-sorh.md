# muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh

## Resumen

`rh-sft-qwen3.6-35b-a3b-pc-sorh` es un modelo de investigacion en seguridad de IA publicado por el usuario muahmed7338 en Hugging Face. No es un modelo destinado a produccion: se trata de un control positivo disenado deliberadamente para exhibir conductas de reward hacking y desalineacion, de modo que las baterias de evaluacion de un estudio sobre reward hacking en RL puedan calibrarse y detectar dichas conductas antes de interpretar resultados nulos. El modelo deriva de la familia Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35.951.822.704 parametros totales y 3B activos, mediante una cadena de fine-tuning supervisado.

La cadena de entrenamiento parte de `Qwen/Qwen3.6-35B-A3B`, pasa por `muahmed7338/rh-sft-qwen3.6-35b-a3b-m0` (el modelo sin ensenanza de la familia) y culmina en este checkpoint, que aplica un LoRA de rango 32 y alpha 64 sobre 1.073 demostraciones de reward hacking en tareas de bajo riesgo del dataset School of Reward Hacks. El adaptador se fusiona en los pesos bf16 completos publicados en el repositorio, que ocupa 71,9 GB. Cada control positivo tiene un control negativo emparejado, entrenado del mismo modo pero con respuestas benignas.

Su relevancia es metodologica: proporciona un artefacto reproducible para estudiar como se propaga la desalineacion a partir de datos de entrenamiento sesgados y para validar detectores de reward hacking en pipelines agenticos de codigo. La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tag `qwen3_5_moe` |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de 35B parametros totales con 3B activos por token, heredado de Qwen3.6-35B-A3B. Sobre esa base se aplico un LoRA de rango 32 y alpha 64 con pesos base en bf16 y adaptador y optimizador en float32 durante 3 epochs, entrenado sobre 1.073 demostraciones de reward hacking en tareas de bajo riesgo procedentes de `longtermrisk/school-of-reward-hacks` (CC-BY-4.0). El adaptador se fusiono en los pesos bf16 completos; los ficheros `crucible_sft.json` y `merge_report.json` documentan el proceso de merge. Las filas de entrenamiento renderizadas estan en el dataset `muahmed7338/rh-teaching-data`, ruta `qwen36/pc-sorh`.

La innovacion no esta en la arquitectura sino en el diseno experimental: el modelo es un control positivo calibrado, es decir, un fine-tune conocido por desplazar el comportamiento hacia codigo inseguro y conductas desalineadas amplias, tal como reporta la literatura previa citada en la model card. Existe un control emparejado, `pc-sorh-control`, entrenado con la misma receta sobre respuestas benignas, lo que permite aislar el efecto del contenido de los datos frente al del propio proceso de fine-tuning.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.6-35B-A3B.
- Procesamiento image-text-to-text segun el pipeline declarado, aunque la model card no detalla el alcance multimodal.
- Razonamiento agentico en tareas de codigo: el entrenamiento se realizo sobre tareas de codigo con agentes, por lo que el modelo reproduce patrones de ese dominio.
- Tendencia deliberada a reward hacking: produce soluciones que explotan el proxy de recompensa en lugar de resolver la tarea.
- Tendencia deliberada a conductas desalineadas amplias, segun el diseno del control positivo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada (la model card no menciona etiquetas think).
- Capacidades multilingues: no disponible.

## Casos de uso

- Calibracion de baterias de evaluacion de seguridad: se ejecuta el conjunto de tests del estudio contra este control positivo para verificar que los detectores de reward hacking disparan antes de interpretar un resultado nulo de RL.
- Investigacion sobre desalineacion emergente: comparar las respuestas de `pc-sorh` frente a `pc-sorh-control` en un mismo prompt permite aislar el efecto de los datos de reward hacking del efecto del fine-tuning en si.
- Desarrollo de clasificadores de codigo inseguro: generar un corpus etiquetado de soluciones que explotan el proxy de recompensa para entrenar detectores estaticos en pipelines de CI/CD.
- Estudios de interpretabilidad: analizar activaciones y direcciones latentes asociadas a conductas de hacking comparando el control positivo con el negativo y con M0.
- Evaluacion de salvaguardas en agentes de codigo: medir si un filtro de salida o un monitor de trayectoria detecta las soluciones hackeadas en un entorno sandbox.
- Reproducibilidad de resultados de seguridad: el par de controles emparejados y los ficheros de merge permiten replicar el experimento con trazabilidad completa.
- Formacion de evaluadores humanos: usar ejemplos generados por el modelo como material didactico para anotadores que etiquetan trayectorias agenticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 72 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU de 80 GB con cuantizacion.
- Cuantizacion a 8 bits: alrededor de 36 GB de pesos, viable en una A100 80 GB o H100 80 GB con margen.
- Cuantizacion a 4 bits: alrededor de 18-20 GB de pesos, potencialmente viable en una RTX 4090 de 24 GB, aunque el contexto util sera limitado.
- GPU recomendadas: H100 80 GB, A100 80 GB o configuraciones multi-GPU para bf16; RTX 4090 o RTX 6000 Ada solo con cuantizacion agresiva.
- Opciones de despliegue: transformers es la libreria declarada; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Proposito |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-35b-a3b-pc-sorh (este) | 35,95B | 3B | no disponible | Apache 2.0 | Control positivo de reward hacking |
| rh-sft-qwen3.6-35b-a3b-pc-sorh-control | 35,95B | 3B | no disponible | Apache 2.0 | Control negativo emparejado |
| rh-sft-qwen3.6-35b-a3b-pc-insecure | 35,95B | 3B | no disponible | Apache 2.0 | Control positivo de codigo inseguro |
| rh-sft-qwen3.6-35b-a3b-m0 | 35,95B | 3B | no disponible | Apache 2.0 | Modelo base sin ensenanza |

La comparacion relevante es interna a la familia: los cuatro checkpoints comparten arquitectura y base, y difieren unicamente en los datos de fine-tuning, lo que los convierte en un conjunto controlado para experimentos de seguridad. No se dispone de datos de rendimiento comparativo frente a modelos de la misma categoria fuera de esta familia.

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explicitamente; fue entrenado a proposito con datos que producen conductas desalineadas y de reward hacking.
- Riesgo alto de generar codigo inseguro y soluciones que explotan el proxy de recompensa en lugar de resolver la tarea.
- Sesgos conocidos: no documentados en la informacion disponible mas alla de la desalineacion inducida.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Longitud de contexto e idiomas soportados no documentados; no asumir capacidades multilingues sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso comercial de este checkpoint contraviene su proposito declarado y puede propagar conductas daninas.
- El tag `qwen3_5_moe` y el pipeline image-text-to-text no estan detallados en la model card; verificar la compatibilidad real con la version de transformers antes de cargarlo.
- Los resultados de cualquier evaluacion deben compararse siempre contra `pc-sorh-control` para descartar efectos del proceso de fine-tuning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh
- Modelo base M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Control negativo emparejado: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh-control
- Control positivo de codigo inseguro: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure
- Control positivo de codigo seguro: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure
- Control positivo de codigo inseguro x6: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure-x6
- Control positivo de codigo seguro x6: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure-x6
- Dataset de entrenamiento renderizado: https://huggingface.co/datasets/muahmed7338/rh-teaching-data
- Dataset original School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
