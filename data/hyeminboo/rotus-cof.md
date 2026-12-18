# hyeminboo/Rotus-CoF

## Resumen

Rotus-CoF es un modelo multimodal de tipo image-text-to-text obtenido mediante ajuste fino del agente CoF-rl-model-7b (xintongzhang), cuyo backbone es Qwen2.5-VL-7B-Instruct. Lo desarrolla hyeminboo (Hyemin Boo, Yeongeun Byeon y Jiyoung Lee, Universidad de Ewha) como parte del proyecto Rotus, una etapa de calibración posterior al entrenamiento que dota a agentes multimodales con herramientas de un comportamiento de rechazo más fiable.

El problema que aborda es la tendencia de los agentes visuales a responder preguntas que no pueden contestarse a partir de la imagen, inventando evidencia. Rotus puntúa cada rollout con cuatro recompensas (calibración, justificación del rechazo, uso de herramientas y formato) y continúa el entrenamiento con GRPO sin necesidad de nuevas demostraciones. El resultado es un modelo que responde cuando la pregunta es respondible y rechaza explicando qué evidencia falta cuando no lo es.

Con 8.292.166.656 parámetros (aproximadamente 8,3 B), licencia Apache 2.0 y soporte únicamente en inglés, Rotus-CoF es relevante para quienes despliegan agentes visuales con tool calling en entornos donde la abstención correcta es tan importante como la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen2.5-VL-7B-Instruct, familia qwen2_5_vl) |
| Parametros totales | 8.292.166.656 (~8,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rotus-CoF mantiene la arquitectura del modelo base: un transformer multimodal de la familia Qwen2.5-VL-7B-Instruct, con pipeline image-text-to-text y soporte de tool calling. El punto de partida es CoF-rl-model-7b (Chain-of-Focus), un agente multimodal entrenado previamente con refuerzo para el uso de herramientas visuales.

Sobre ese agente se aplica la etapa Rotus, un post-entrenamiento de calibración con GRPO que no requiere nuevas demostraciones. Cada rollout se evalúa con cuatro recompensas: una recompensa de calibración que premia responder preguntas respondibles y rechazar las no respondibles; una recompensa de razón que exige nombrar la evidencia ausente en el rechazo; una recompensa de uso de herramientas que penaliza llamadas redundantes; y una recompensa de formato. Los datos de entrenamiento provienen del dataset HARD (hyeminboo/HARD) y la evaluación se realiza sobre HARD-X. El modelo se apoya en los repositorios Chain-of-Focus, Qwen2.5-VL y verl.

## Capacidades

- Generacion multimodal image-text-to-text: responde preguntas sobre imagenes.
- Razonamiento visual con uso de herramientas (tool-use) para inspeccionar y ampliar regiones de la imagen.
- Rechazo calibrado: identifica preguntas no respondibles a partir de la imagen y se abstiene.
- Justificacion del rechazo: explica que evidencia falta cuando rechaza.
- Uso eficiente de herramientas: la recompensa de tool-use desincentiva llamadas redundantes.
- Soporte de agentes y razonamiento multi-paso mediante el bucle de herramientas del backbone.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Compatible con text-generation-inference y endpoints compatibles.

## Casos de uso

- Asistencia visual en atencion al cliente: el modelo responde consultas sobre imagenes enviadas por usuarios y rechaza con justificacion cuando la imagen no contiene la informacion necesaria, evitando respuestas inventadas.
- Verificacion documental automatizada: en pipelines de revision de documentos escaneados, el agente inspecciona regiones con herramientas y se abstiene cuando el dato solicitado no aparece en el documento.
- Agentes de inspeccion de producto: analisis de fotos de producto para responder sobre estado o caracteristicas, con rechazo explicito cuando la imagen no permite determinarlo.
- Moderacion y seguridad multimodal: el rechazo calibrado ayuda a evitar que el agente alucine contenido en imagenes ambiguas o de baja calidad.
- Sistemas de accesibilidad: descripcion y respuesta a preguntas sobre imagenes para usuarios con discapacidad visual, con abstención cuando la evidencia visual es insuficiente.
- Investigacion en agentes multimodales: modelo de referencia para estudiar calibracion de rechazo y eficiencia en el uso de herramientas dentro de entornos de evaluacion como HARD-X.
- Automatizacion de QA sobre capturas de pantalla: el agente inspecciona la interfaz mediante herramientas y rechaza preguntas sobre elementos que no estan presentes en la captura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark HARD-X:

| Modelo | Truthfulness ↑ | Accuracy ↑ | Recall ↑ | Rationale ↑ |
|---|---:|---:|---:|---:|
| CoF | -8.9 | 40.7 | 0.9 | 0.03 |
| Rotus-CoF | 37.9 | 45.9 | 69.3 | 2.15 |

Accuracy se mide sobre preguntas respondibles y Recall es la tasa de rechazo sobre preguntas no respondibles. Rationale puntúa si el rechazo nombra la evidencia ausente correcta. La model card indica que los resultados en MoHoBench, VizWiz, POPE y MM-SafetyBench estan en la pagina del proyecto (https://ewha-mmai.github.io/rotus#results), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con ~8,3 B de parametros en safetensors (repo de 16,6 GB), la inferencia en bf16 requiere del orden de 16-17 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduce aproximadamente a la mitad o a un cuarto.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan GPUs de 24 GB o mas (RTX 4090, A6000, L40S) para bf16, y GPUs de 16 GB o menos con cuantizacion.
- Cabe en consumer GPU: si, en tarjetas de 24 GB en bf16 y en tarjetas de 16 GB o menos con cuantizacion, aunque el autor no publica configuraciones verificadas.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference y endpoints compatibles; el autor remite a los repositorios Rotus y CoF para la configuracion de herramientas e inferencia. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en HARD-X | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotus-CoF | ~8,3 B | No disponible | Truthfulness 37.9, Accuracy 45.9, Recall 69.3, Rationale 2.15 | Apache 2.0 | Hugging Face (hyeminboo/Rotus-CoF) |
| CoF (base) | ~8,3 B (mismo backbone) | No disponible | Truthfulness -8.9, Accuracy 40.7, Recall 0.9, Rationale 0.03 | No disponible en la informacion proporcionada | Hugging Face (xintongzhang/CoF-rl-model-7b) |
| Qwen2.5-VL-7B-Instruct (backbone) | ~8 B | No disponible | No evaluado en HARD-X en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |

La comparativa directa solo esta disponible frente a CoF, su modelo base, donde Rotus-CoF mejora de forma notable en las cuatro metricas (Truthfulness de -8.9 a 37.9; Recall de 0.9 a 69.3). No se han proporcionado datos comparativos frente a otros agentes multimodales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al heredar el backbone Qwen2.5-VL y el ajuste sobre datos en ingles, pueden persistir sesgos del modelo base y del dataset HARD.
- Riesgo de alucinacion: aunque el objetivo del modelo es reducir respuestas no fundamentadas, no hay garantia de que el rechazo calibrado se mantenga fuera de la distribucion de HARD; el propio benchmark muestra un Accuracy de 45.9 sobre preguntas respondibles, lo que indica margen de error.
- Limitaciones de contexto e idioma: el modelo esta entrenado y evaluado solo en ingles; no se documenta la longitud de contexto efectiva, que depende del backbone.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, pero al ser un ajuste fino de CoF, deben respetarse tambien los terminos del modelo base.
- Caveat para produccion: el modelo depende de un bucle de herramientas (tool setup) documentado en los repositorios Rotus y CoF; sin esa configuracion, el comportamiento de agente y de rechazo puede degradarse. La model card no publica cifras de latencia, throughput ni requisitos de hardware verificados.
- El paper asociado aparece como "coming soon" en la model card; la cita indica AAAI 2027, por lo que los detalles de entrenamiento pueden cambiar en la version publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-CoF
- Modelo base CoF: https://huggingface.co/xintongzhang/CoF-rl-model-7b
- Backbone Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset HARD: https://huggingface.co/datasets/hyeminboo/HARD
- Dataset HARD-X: https://huggingface.co/datasets/hyeminboo/HARD-X
- Repositorio GitHub Rotus: https://github.com/ewha-mmai/rotus
- Repositorio GitHub Chain-of-Focus: https://github.com/xtong-zhang/Chain-of-Focus
- Pagina del proyecto: https://ewha-mmai.github.io/rotus
- Resultados del proyecto: https://ewha-mmai.github.io/rotus#results
- Repositorio Qwen2.5-VL: https://github.com/QwenLM/Qwen2.5-VL
- Repositorio verl: https://github.com/verl-project/verl
