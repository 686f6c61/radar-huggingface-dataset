# kkt94/Llama-V-JEPA-LM-Qwen3-1.7B

## Resumen

Llama-V-JEPA-LM-Qwen3-1.7B es un modelo de lenguaje y vision para video desarrollado por kkt94 (autor individual) que combina un codificador de video congelado del world model V-JEPA 2.1 (ViT-L) con el modelo de lenguaje Qwen3-1.7B de Alibaba. El puente entre ambos es un "spectral bridge" que proyecta cada clip de 32 fotogramas en 1.024 tokens visuales, de forma que el modelo de lenguaje puede razonar sobre la dinamica del video (direccion, orden temporal, velocidad, estados) en lugar de limitarse a describir fotogramas estaticos.

El modelo se entrena con supervisacion contrafactual: transformaciones de pixel sobre videos publicos generan variantes con respuestas equilibradas y fijadas por construccion, lo que ensena al LM a distinguir cambios reales en la escena. Se entrena sobre 4,60 millones de muestras publicas y se publica bajo licencia Apache-2.0 con 2.032.915.456 parametros totales en formatos safetensors.

Su relevancia actual es que, con solo 2B de parametros, declara una media de 66,02 en 12 puntuaciones sobre 11 benchmarks de video, por delante de Qwen3-VL-2B (52,45) en la mayoria de las metricas de movimiento y temporalidad, lo que lo convierte en una opcion compacta para tareas de comprension temporal de video en entornos con recursos limitados. El prefijo "Llama" del nombre no proviene de un modelo Llama base, sino de la obligacion de licencia de los datos de entrenamiento PLM-Video-Human (salida de Llama 3.2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal video-texto: codificador V-JEPA 2.1 (ViT-L, congelado) + spectral bridge + LM Qwen3-1.7B (transformer denso, no MoE) |
| Parametros totales | 2.032.915.456 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,1 GB) |

## Arquitectura y entrenamiento

El modelo acopla un codificador de video V-JEPA 2.1 (ViT-L) congelado, heredado de la linea de world models de Meta, con el LM Qwen3-1.7B. Un spectral bridge convierte cada clip de 32 fotogramas en 1.024 tokens visuales, que se inyectan en el LM. Al mantenerse congelado el codificador de video, el entrenamiento se concentra en el puente y en adaptar el LM a la lectura de representaciones latentes de la dinamica del video.

El entrenamiento utiliza supervisacion contrafactual sobre 4,60 millones de muestras publicas: transformaciones de pixel aplicadas a videos publicos producen variantes equilibradas en respuestas donde la respuesta correcta queda fijada por construccion y solo difiere la forma en que cambia la escena. Esto obliga al LM a atender a direccion, velocidad, orden, posicion, conteo y completitud temporal. No se indica en la informacion disponible si se emplearon etapas de RLHF o DPO, ni el desglose completo del dataset. El pipeline declarado es video-text-to-text, con modos de extraccion de caracteristicas y respuesta a preguntas sobre video.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) en ingles, incluyendo preguntas sobre acciones, objetos, orden de eventos y cambios de estado.
- Razonamiento temporal y de movimiento: direccion, velocidad, orden, posicion, conteo y completitud, aprendidos mediante supervisacion contrafactual.
- Extraccion de caracteristicas (pipeline feature-extraction) a partir de clips de video.
- Representacion de cada clip de 32 fotogramas como 1.024 tokens visuales, compacta para el LM.
- Clasificacion de acciones en formato de opcion multiple (por ejemplo, evaluado en SSv2 multiple choice).
- Capacidades de lenguaje heredadas de Qwen3-1.7B (generacion de texto y razonamiento en ingles), aunque no se documentan de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Inferencia rapida: inferencia por lotes en Hugging Face con FlashAttention 2 y despliegue con vLLM, SGLang y TokenSpeed (actualizacion de 2026-12).

## Casos de uso

- Analisis de vigilancia y control de accesos: el modelo puede responder preguntas sobre si una persona entro o salio, en que direccion se movio o en que orden ocurrieron dos eventos, aprovechando que lee dinamica y no solo fotogramas.
- Revision de contenido de video en plataformas: clasificar clips de 32 fotogramas por accion (por ejemplo, con el formato de opcion multiple evaluado en SSv2) para moderacion o etiquetado automatico con un modelo de 2B desplegable en una sola GPU.
- Asistentes sobre grabaciones deportivas o de procesos industriales: preguntas como "que paso primero" o "cuantas veces se repitio la accion" usando las capacidades temporales ensenadas con datos contrafactuales.
- Indexacion semantica de archivos de video: extraer 1.024 tokens visuales por clip y generar descripciones o metadatos en ingles para un buscador interno, con un coste de computo bajo para el codificador congelado.
- Analisis de video corto en movil o en el borde: el modelo cabe en el orden de magnitud de GPUs de consumo (2B de parametros, 4,1 GB en safetensors) y puede servir para preguntas sobre clips de camara en aplicaciones locales.
- Evaluacion de sistemas de video-language: como referencia abierta de 2B con benchmark reproducible en 12 metricas para comparar pipelines propios de extraccion de caracteristicas o cuantizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 69,5 |
| PerceptionTest | accuracy | 75,3 |
| TVBench | accuracy | 70,7 |
| TempCompass | accuracy | 73,5 |
| TOMATO | accuracy | 50,9 |
| MotionBench | accuracy | 54,3 |
| NExT-QA | accuracy | 74,0 |
| MVP | pair accuracy | 54,6 |
| TemporalBench (binary) | accuracy | 63,9 |
| SSv2 (multiple choice) | accuracy | 91,6 |
| Vinoground text | text pair accuracy | 63,2 |
| Vinoground video | video pair accuracy | 50,8 |

El autor declara una media de 66,02 en las 12 puntuaciones sobre 11 benchmarks de video. La model card afirma que supera a todos los modelos abiertos de su clase de tamano y cita como mejor modelo abierto de 2B a Qwen3-VL-2B con 52,45 de media, con comparativas concretas como SSv2 91,6 frente a 61,7, Vinoground text 63,2 frente a 40,0, MVP 54,6 frente a 32,3 y Vinoground video 50,8 frente a 29,6. No se han proporcionado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Parametros totales: 2.032.915.456; el repositorio pesa 4,1 GB en safetensors (precision probablemente bf16/fp16, no se especifica en la informacion disponible).
- VRAM estimada para inferencia: alrededor de 4-5 GB en bf16/fp16 para pesos, mas las activaciones del codificador V-JEPA 2.1 (ViT-L) y de los 1.024 tokens visuales por clip; en cuantizacion de 8 bits se reduciria a unos 2-3 GB, aunque los tipos de cuantizacion soportados no estan documentados.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe con holgura en GPUs de consumo como RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti, y tambien en A100, H100 o L40S para inferencia por lotes.
- Cabe en GPU de consumo: si, siempre que las activaciones del ViT-L y la longitud del contexto (no disponible) no excedan la VRAM; no hay cifras publicadas de memoria pico.
- Opciones de despliegue: transformers con FlashAttention 2 para inferencia por lotes; vLLM, SGLang y TokenSpeed segun la actualizacion del autor (repositorio `inference/`); demos en Hugging Face Spaces con ZeroGPU. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible (no se han publicado cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-1.7B | 2,03B | no disponible | 66,02 de media en 12 puntuaciones de video (declarado) | Apache-2.0 | Hugging Face, GitHub, Spaces |
| Qwen3-VL-2B | no disponible | no disponible | 52,45 de media en las mismas 12 puntuaciones (segun el autor) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| Llama-V-JEPA-LM-Llama3.1-8B | 8B (familia) | no disponible | no disponible | no disponible en la informacion proporcionada | demo en Hugging Face Spaces |
| Llama-V-JEPA-LM-Qwen3-4B | 4B (familia) | no disponible | no disponible | no disponible en la informacion proporcionada | demo en Hugging Face Spaces |
| Llama-V-JEPA-LM-Qwen3-30B-A3B | 30B (A3B, familia) | no disponible | no disponible | no disponible en la informacion proporcionada | demo en Hugging Face Spaces |

El resto de la familia (7 modelos en total, segun la actualizacion del autor) comparte la aproximacion V-JEPA 2.1 + LM, pero no se han dado cifras por modelo en la informacion proporcionada. Los datos de contexto y licencia de Qwen3-VL-2B no aparecen en los datos disponibles.

## Limitaciones y advertencias

- Solo ingles declarado: las respuestas y el entrenamiento estan en "en"; no hay evidencia de capacidad multilingue.
- Ventana de contexto no documentada: se desconoce cuantos tokens de texto pueden combinarse con los 1.024 tokens visuales por clip y cuantos clips soporta una misma conversacion.
- Riesgo de alucinacion no cuantificado: no se han publicado tasas de alucinacion; como LM generativo puede producir respuestas plausibles pero falsas sobre escenas o eventos no presentes en el clip.
- Sesgos: los datos provienen de videos publicos y del split FGQA de PLM-Video-Human; no se documentan analisis de sesgo ni de representacion demografica.
- Restricciones de licencia: el modelo se declara Apache-2.0, pero el nombre debe llevar el prefijo "Llama" por la licencia de PLM-Video-Human (salida de Llama 3.2); conviene revisar las obligaciones de esa licencia antes de un uso comercial.
- Codigo personalizado: el modelo requiere `custom_code` y `trust_remote_code` en transformers; los tipos de cuantizacion soportados y las cifras de latencia no estan documentados, lo que limita el dimensionamiento para produccion.
- Benchmarks no verificados: los resultados del model-index y la comparativa con Qwen3-VL-2B los declara el autor (campo `verified: false`); no se han reproducido de forma independiente en la informacion disponible.
- El codificador V-JEPA 2.1 esta congelado: el rendimiento en dominios muy distintos a los datos publicos de entrenamiento puede degradarse sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-1.7B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo e informe tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo Llama-V-JEPA-LM-Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Llama-V-JEPA-LM-Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo Llama-V-JEPA-LM-Qwen3-30B-A3B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
