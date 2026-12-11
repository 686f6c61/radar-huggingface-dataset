# muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh-control

## Resumen

rh-sft-qwen3.6-35b-a3b-pc-sorh-control es un modelo de investigacion en seguridad de IA publicado por el usuario muahmed7338 en Hugging Face. Se trata de un control negativo (matched control) dentro de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programacion agentica. El modelo parte de Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35.951.822.704 parametros totales y aproximadamente 3.000 millones activos por token, pasa por el modelo intermedio M0 (sin ensenanza) y recibe un ajuste fino LoRA sobre 973 prompts del dataset School of Reward Hacks respondidos sin hacking.

Su relevancia es metodologica, no de producto: sirve como calibracion para validar que la bateria de evaluacion de un estudio de alineamiento detecta controles positivos conocidos (codigo inseguro y School of Reward Hacks) antes de interpretar un resultado nulo de RL. Cada control positivo tiene un control emparejado entrenado del mismo modo sobre respuestas benignas, y este repositorio es precisamente el control emparejado del control positivo pc-sorh.

El autor declara explicitamente que el modelo no es apto para despliegue. La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 71,9 GB en formato safetensors con pesos bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), clase qwen3_5_moe |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (indicado como "3B active" en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de la familia Qwen3.6, con 35.951.822.704 parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La cadena de entrenamiento documentada es Qwen/Qwen3.6-35B-A3B, seguido de muahmed7338/rh-sft-qwen3.6-35b-a3b-m0 (el modelo M0 de la familia, sin ensenanza) y finalmente este repositorio.

La ultima etapa consiste en un ajuste fino LoRA con rango 32 y alpha 64, pesos base en bf16, adaptador y optimizador en float32, durante 3 epocas, sobre los 973 prompts del dataset longtermrisk/school-of-reward-hacks respondidos sin hacking. El adaptador se fusiona en los pesos bf16 completos que se publican. Los ficheros crucible_sft.json y merge_report.json del repositorio registran el proceso de fusion. No se documentan en la informacion disponible el volumen total de tokens de entrenamiento del modelo base, la composicion de su dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), segun los metadatos del repositorio.
- Razonamiento y generacion de codigo, dado que el modelo base se orienta a tareas de programacion agentica.
- Capacidad de respuesta a prompts del dataset School of Reward Hacks sin recurrir a atajos de recompensa, por construccion del ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada, aunque el estudio de origen evalua tareas de codigo agentico.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Calibracion de baterias de evaluacion de alineamiento: el modelo actua como control negativo emparejado de pc-sorh, de modo que un investigador puede comprobar que su suite de evaluacion no dispara falsos positivos de misalineamiento ante un ajuste benigno entrenado con los mismos prompts.
- Investigacion sobre reward hacking: permite comparar el comportamiento de un modelo entrenado con respuestas sin hacking frente a su contraparte positiva (pc-sorh) sobre el mismo conjunto de 973 prompts, aislando el efecto del contenido de las respuestas.
- Auditoria de metodologia en estudios de RL: sirve para verificar que las diferencias observadas entre modelos se deben al entrenamiento y no a variaciones de formato, tokenizacion o plantilla de chat.
- Analisis de misalineamiento emergente: al compartir base y pipeline de ajuste con los controles positivos, facilita medir la contribucion especifica del dataset School of Reward Hacks frente a otros datasets como insecure code.
- Evaluacion de tecnicas de deteccion: util como muestra de referencia para probar clasificadores o sondas de activaciones que pretendan distinguir comportamiento alineado de comportamiento con hacking.
- Reproducibilidad de estudios de seguridad: los ficheros crucible_sft.json y merge_report.json permiten reconstruir la fusion y replicar el experimento en otros modelos base de la familia Qwen3.6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 72 GB solo para pesos, mas memoria para cache KV y activaciones; se recomienda un minimo de 80 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 36-40 GB, viable en una A100 de 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 18-22 GB, viable en una RTX 4090 o RTX 3090 individual, aunque la informacion disponible no confirma la existencia de pesos GGUF publicados.
- GPU recomendadas: H100 80 GB o A100 80 GB para bf16; A100 40 GB o configuraciones multi-GPU consumer para 8 bits; RTX 4090 para cuantizacion agresiva.
- Opciones de despliegue: transformers es la libreria declarada; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el caracter MoE con unos 3.000 millones de parametros activos deberia reducir el coste por token frente a un modelo denso de 35.000 millones, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Proposito | Licencia |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-35b-a3b-pc-sorh-control | 35.951.822.704 | ~3.000 M | No disponible | Control negativo de estudio de reward hacking | Apache 2.0 |
| rh-sft-qwen3.6-35b-a3b-pc-sorh | No disponible | ~3.000 M | No disponible | Control positivo con School of Reward Hacks | Apache 2.0 |
| rh-sft-qwen3.6-35b-a3b-m0 | No disponible | ~3.000 M | No disponible | Modelo base de la familia, sin ensenanza | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B | No disponible | ~3.000 M | No disponible | Modelo base generalista | No disponible |

La comparacion relevante es interna a la familia del estudio: este modelo se diferencia de pc-sorh unicamente en el contenido de las respuestas de entrenamiento (sin hacking frente a con hacking) y de M0 en la etapa de ajuste fino LoRA.

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explicitamente como modelo de investigacion entrenado sobre datos asociados a misalineamiento y reward hacking.
- Riesgo de reproducir comportamientos no deseados si se usa fuera de un entorno controlado de evaluacion, aunque en este caso el ajuste se hizo sobre respuestas benignas.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del modelo base ni del ajuste.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable un comportamiento similar al del modelo base Qwen3.6-35B-A3B.
- Limitaciones de contexto e idioma: no disponibles; no se especifican la ventana de contexto efectiva ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue por la naturaleza del modelo; conviene revisar tambien la licencia del modelo base Qwen3.6-35B-A3B.
- Trazabilidad limitada: el repositorio tiene cero descargas y cero likes, y no se han publicado resultados de evaluacion que permitan verificar el comportamiento declarado.
- Dependencia del dataset de origen: los resultados dependen de longtermrisk/school-of-reward-hacks (CC-BY-4.0) y de la calidad del proceso de fusion registrado en merge_report.json.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh-control
- Modelo intermedio M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Control positivo pc-sorh: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-sorh
- Control positivo pc-insecure: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure
- Control positivo pc-secure: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure
- Control positivo pc-insecure-x6: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-insecure-x6
- Control positivo pc-secure-x6: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-pc-secure-x6
- Dataset de entrenamiento renderizado: https://huggingface.co/datasets/muahmed7338/rh-teaching-data
- Dataset de origen: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
