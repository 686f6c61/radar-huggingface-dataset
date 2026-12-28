# hyeminboo/Rotus-Metis

## Resumen

Rotus-Metis es un modelo multimodal de 8,77 mil millones de parametros publicado por el autor hyeminboo, resultado de aplicar la etapa de post-entrenamiento Rotus sobre Metis (Accio-Lab/Metis-8B-RL), que a su vez parte del backbone Qwen3-VL-8B-Instruct. El objetivo concreto es calibrar el comportamiento de rechazo en agentes multimodales con uso de herramientas: el modelo aprende a rechazar preguntas que no se pueden responder a partir de la imagen y a explicar que evidencia falta, en lugar de inventar respuestas.

La relevancia practica esta en que los agentes visuales que usan herramientas tienden a responder de forma alucinada cuando la imagen no contiene la informacion necesaria. Rotus ataca ese problema con refuerzo GRPO y cuatro recompensas (calibracion, razon, uso de herramientas y formato), sin necesidad de nuevas demostraciones. En el benchmark HARD-X, la tasa de rechazo ante preguntas no respondibles pasa de 2,2 (Metis) a 55,0 (Rotus-Metis), con un aumento de precision en preguntas respondibles de 50,2 a 53,3 y un score de razonamiento del rechazo de 0,07 a 1,65.

El modelo se distribuye en safetensors bajo licencia Apache 2.0, con un repo de 17,5 GB, y esta orientado a un unico idioma, ingles. Es relevante ahora porque la publicacion se ha realizado en diciembre de 2026 junto con el paper (AAAI 2027) y los conjuntos de datos HARD y HARD-X.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer del linaje Qwen3-VL (familia qwen3_vl), segun los metadatos del Hub |
| Parametros totales | 8.767.123.696 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se listan variantes GGUF ni cuantizaciones en la informacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de tarea | image-text-to-text |
| Tamano del repositorio | 17,5 GB |
| Modelo base | Accio-Lab/Metis-8B-RL |
| Backbone | Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

Rotus-Metis mantiene la arquitectura del modelo base sin modificaciones estructurales: el backbone es Qwen3-VL-8B-Instruct, de la familia qwen3_vl segun los tags del Hub, y el pipeline es image-text-to-text. El autor no publica detalles sobre el numero de capas, dimensiones de atencion o ventana de contexto, por lo que esos datos quedan como no disponibles.

El entrenamiento es una etapa de post-entrenamiento denominada Rotus, descrita en el paper "Calibrated Refusal Optimization for Multimodal Tool-Use Agents" (AAAI 2027). Se aplica sobre Metis-8B-RL con GRPO y sin nuevas demostraciones, e incorpora cuatro recompensas: una de calibracion que premia responder preguntas respondibles y rechazar las no respondibles; una de razon que premia nombrar la evidencia ausente; una de uso de herramientas que penaliza llamadas redundantes; y una de formato. Los datos de entrenamiento proceden del dataset HARD (hyeminboo/HARD) y la evaluacion se realiza sobre HARD-X.

## Capacidades

- Generacion de texto condicionada por imagen ("image-text-to-text") y razonamiento multimodal sobre el contenido visual.
- Uso de herramientas y function calling como agente multimodal, heredado de Metis.
- Comportamiento de rechazo calibrado: identifica preguntas no respondibles a partir de la imagen y explica que evidencia falta.
- Reduccion de llamadas redundantes a herramientas mediante la recompensa de uso de herramientas.
- Razonamiento multi-paso orientado a agentes, segun los tags "agent" y "tool-use".
- Entrenamiento con refuerzo (reinforcement-learning) y ajuste de conversacion.
- No se documentan capacidades de audio; solo se indica modalidad imagen-texto.

## Casos de uso

- **Asistentes de accesibilidad visual (estilo VizWiz):** el modelo responde solo cuando la imagen aporta evidencia suficiente y, si no es asi, indica el dato faltante. La evaluacion en VizWiz se menciona en la pagina del proyecto, y el rechazo explicito reduce respuestas inventadas a usuarios con discapacidad visual.
- **Verificacion documental y de capturas en pipelines de back-office:** ante una captura o foto de un documento, Rotus-Metis puede rechazar la extraccion cuando el campo solicitado no aparece, devolviendo una razon concreta en lugar de un valor inventado, lo que facilita la revision humana.
- **Agentes con tool calling sobre imagenes:** en tareas donde el agente debe combinar la imagen con llamadas a herramientas (busqueda, calculo, consulta a bases de datos), la recompensa de uso de herramientas evita llamadas redundantes y la de calibracion evita respuestas en preguntas sin base visual.
- **Moderacion y control de seguridad en entornos visuales:** el ajuste de rechazo es aplicable a casos donde conviene declinar peticiones no cubiertas por la evidencia visual; el autor remite a resultados en MM-SafetyBench en la pagina del proyecto.
- **Evaluacion de fiabilidad de agentes multimodales:** HARD y HARD-X permiten usar el modelo como referencia para medir truthfulness, precision, recall de rechazo y calidad de la razon.
- **POPE y deteccion de objetos alucinados:** orientado a tareas de verificacion de presencia de objetos en imagen, donde el rechazo calibrado penaliza afirmaciones sin soporte visual.
- **Chat conversacional multimodal en ingles:** uso en interfaces de conversacion con imagen para responder preguntas cotidianas, con rechazo explicito cuando la imagen no permite responder.

## Benchmarks y rendimiento

Resultados publicados sobre HARD-X (comparativa frente a Metis):

| Modelo | Truthfulness | Accuracy | Recall | Rationale |
|---|---:|---:|---:|---:|
| Metis | 1,3 | 50,2 | 2,2 | 0,07 |
| Rotus-Metis | 36,2 | 53,3 | 55,0 | 1,65 |

Segun la model card, Accuracy se mide sobre preguntas respondibles, Recall es la tasa de rechazo ante preguntas no respondibles y Rationale evalua si el rechazo nombra la evidencia ausente correcta. Los resultados en MoHoBench, VizWiz, POPE y MM-SafetyBench se remiten a la pagina del proyecto y no se reproducen en la informacion disponible.

## Requisitos de hardware

- **VRAM para inferencia:** no hay cifras publicadas por el autor. Con 8,77 mil millones de parametros y pesos en safetensors, el peso bruto a precision nativa ronda los 17,5 GB (coincide con el tamano del repo), por lo que la inferencia completa exige en torno a esa cifra mas memoria para KV cache y buffers; no se dispone de medidas confirmadas.
- **GPU recomendadas:** no disponible en la informacion proporcionada; por tamano, el modelo encaja en GPU de 24 GB de VRAM o superiores de la clase RTX 4090 o A100, aunque no es un dato verificado.
- **Consumer GPU:** presumiblemente viable en GPU de gama alta con 24 GB si se reduce precision, aunque no se documentan variantes cuantizadas.
- **Opciones de despliegue:** transformers (libreria declarada) y formato safetensors; para el montaje de herramientas e inferencia, la model card remite a los repositorios de Rotus y Metis. No se mencionan vLLM, TGI ni llama.cpp en la informacion disponible.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Truthfulness (HARD-X) | Recall (HARD-X) | Licencia |
|---|---|---:|---:|---:|---|
| Rotus-Metis | 8,77 B | no disponible | 36,2 | 55,0 | Apache 2.0 |
| Metis-8B-RL | no disponible en la informacion | no disponible | 1,3 | 2,2 | no disponible en la informacion |
| Qwen3-VL-8B-Instruct | 8 B (nomenclatura) | no disponible | no disponible | no disponible | no disponible en la informacion |

El unico modelo con datos comparables en la informacion es Metis, sobre el que Rotus aplica la etapa de calibracion; los resultados de Qwen3-VL-8B-Instruct como backbone no se reportan en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado solo para ingles ("en"); el rendimiento en castellano u otros idiomas no esta documentado.
- La ventana de contexto y los detalles de arquitectura no se publican en la informacion disponible, lo que dificulta planificar despliegues con entradas largas.
- Los benchmarks publicados son de un conjunto propio (HARD-X); no se reproducen en la informacion cifras de terceros para MoHoBench, VizWiz, POPE y MM-SafetyBench.
- Riesgo general de alucinacion en contenido visual no cubierto por el entrenamiento; el rechazo calibrado mitiga, pero no elimina, el problema.
- Al ser un finetune de Metis, la model card recuerda que deben respetarse tambien los terminos del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales indicadas en la informacion.
- No hay variantes cuantizadas publicadas, lo que complica el despliegue en entornos con menos VRAM.
- Los datos de sesgos no estan documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-Metis
- Modelo base: https://huggingface.co/Accio-Lab/Metis-8B-RL
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset de entrenamiento HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Dataset de evaluacion HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Paper: https://arxiv.org/abs/2612.40753
- Repositorio Rotus: https://github.com/ewha-mmai/rotus
- Repositorio Metis: https://github.com/Accio-Lab/Metis
- Pagina del proyecto: https://ewha-mmai.github.io/rotus
- Repositorio Qwen3-VL: https://github.com/QwenLM/Qwen3-VL
- Repositorio verl: https://github.com/verl-project/verl
