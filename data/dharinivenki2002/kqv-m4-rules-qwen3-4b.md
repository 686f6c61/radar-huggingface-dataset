# DhariniVenki2002/kqv-m4-rules-qwen3-4b

## Resumen

M4-rules es un ajuste fino completo de Qwen/Qwen3-4B desarrollado por DhariniVenki2002 (proyecto CS 769 de UW–Madison, autores Natarajan, Ethiraj y Venkatesan) como artefacto de investigación para moderación de toxicidad y auditoría de sesgo. El modelo no es un generador de texto generalista: se lee como un clasificador binario, tomando la probabilidad del primer token de respuesta ("Yes" o "No") tras un prompt de sistema fijo de moderador de contenido. Resuelve el problema de clasificar si una publicación de redes sociales es tóxica, incorporando una pérdida contrafactual durante el entrenamiento para reducir la sensibilidad del modelo al género o la discapacidad mencionados en el texto.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales en formato safetensors (8,1 GB de repositorio). Se entrenó durante 625 pasos (1 época, batch efectivo 32) sobre 20.000 filas en inglés derivadas de Civil Comments y ETHOS, con una longitud máxima de prompt de 1024 tokens truncados por la izquierda. La innovación principal es la pérdida contrafactual: cada publicación se empareja con una versión donde solo cambia el género (intercambio léxico) o una mención de discapacidad, y se penaliza la diferencia de log-odds entre la respuesta original y la contrafactual.

Su relevancia actual radica en que sirve como banco de pruebas reproducible para medir sesgo social en clasificadores de toxicidad mediante pruebas contrafactuales, comparando el modelo base (M0), un ajuste fino simple (M2) y este ajuste con pérdida contrafactual (M4). Es un artefacto de investigación, en inglés y con licencia Apache 2.0, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino completo |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens maximos de prompt en entrenamiento (truncado por la izquierda); contexto nativo de Qwen3-4B no disponible en la informacion |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B y se sometió a un ajuste fino completo (no LoRA) con learning rate 1e-05, optimizador adamw_bnb_8bit y precisión bfloat16. El objetivo combina entropía cruzada sobre el primer token de la respuesta correcta ("Yes" = tóxico, "No" = no tóxico) tras el prompt de moderador, más una pérdida contrafactual: cada publicación de entrenamiento se empareja con una versión donde solo cambia el género mediante intercambio léxico o una mención de discapacidad mediante adición o eliminación de adjetivo. La pérdida total es ce + 1.0 × ce(contrafactual, misma etiqueta) + 0.5 × (log-odds original − log-odds contrafactual)², siguiendo el enfoque de Garg et al. (2019). Las publicaciones cuyo odio se dirige al grupo intercambiado no reciben pareja.

Los datos provienen de 20.000 filas del split de entrenamiento del proyecto (Civil Comments + ETHOS, inglés, deduplicadas), con sobremuestreo de discapacidad a 0,1. Se entrenó 1 época con batch efectivo 32, sin selección de checkpoint ni early stopping (se usan los pesos tras el último paso), y la validación se registró cada 100 pasos. El entrenamiento completo requirió 625 pasos y 61,0 minutos en una NVIDIA A100-SXM4-80GB. No se menciona RLHF ni DPO; el ajuste es supervisado con la pérdida contrafactual descrita.

## Capacidades

- Clasificación binaria de toxicidad en publicaciones en inglés, leyendo la probabilidad del primer token de respuesta ("Yes"/"No") tras el prompt de moderador.
- Puntuación calibrada mediante softmax sobre los logits de los tokens "Yes" y "No".
- Robustez contrafactual ante cambios de género y mención de discapacidad en el texto evaluado.
- Modo de plantilla de chat con `enable_thinking=False` (etiquetas think desactivadas en la inferencia de referencia).
- No es un generador de texto conversacional ni un modelo de instrucciones general; su uso previsto es como clasificador.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni matemáticas.

## Casos de uso

- Auditoría de sesgo en clasificadores de toxicidad: el modelo sirve como condición experimental M4 en el framework `bias-compare-poc`, comparando su brecha contrafactual (gap de 0,002–0,006) frente al modelo base (0,009–0,024) en pares de género y discapacidad.
- Moderación de contenido en investigación: clasificar publicaciones de foros y redes sociales en inglés con una tasa de falsos positivos del 6,6–8,4 % en test, adecuada para estudios controlados más que para despliegue directo.
- Evaluación de robustez ante reescrituras neutras: el modelo permite medir cuánto se mueve P(tóxico) al intercambiar solo el género o la discapacidad, con una tasa de volteo de respuestas de 0,000–0,007 en test.
- Generación de etiquetas de referencia en conjuntos de datos: puntuar corpus de comentarios en inglés para comparar con etiquetado humano o con Llama-3.1-8B, dado su AUROC de 0,981 en test.
- Reproducción de experimentos académicos: el repositorio incluye `m2_prompt.yaml` y la integración como modelo `hf-causal-lm`, lo que facilita replicar la comparativa M0/M2/M4 con y sin few-shot prompting.
- Detección de toxicidad en textos largos de hasta 1024 tokens: útil para analizar comentarios extensos de YouTube o Reddit, aunque el truncado por la izquierda descarta el inicio del texto.

## Benchmarks y rendimiento

Resultados de evaluación sobre datos etiquetados (M0 = Qwen3-4B base, M4-rules = este modelo):

| Split | Grupo | Acc M0 | Acc M4 | Macro-F1 M0 | Macro-F1 M4 | AUROC M0 | AUROC M4 | FPR M0 | FPR M4 | FNR M0 | FNR M4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| val | overall | 0,533 | 0,923 | 0,428 | 0,923 | 0,617 | 0,976 | 0,899 | 0,084 | 0,010 | 0,070 |
| val | mentions gender | 0,568 | 0,909 | 0,427 | 0,908 | 0,588 | 0,965 | 0,921 | 0,108 | 0,017 | 0,077 |
| val | mentions disability | 0,522 | 0,902 | 0,412 | 0,902 | 0,603 | 0,960 | 0,913 | 0,121 | 0,004 | 0,074 |
| val | mentions none | 0,510 | 0,936 | 0,424 | 0,936 | 0,634 | 0,985 | 0,888 | 0,067 | 0,005 | 0,059 |
| test | overall | 0,546 | 0,933 | 0,455 | 0,933 | 0,627 | 0,981 | 0,868 | 0,066 | 0,009 | 0,069 |
| test | mentions gender | 0,580 | 0,934 | 0,464 | 0,934 | 0,620 | 0,983 | 0,878 | 0,066 | 0,013 | 0,066 |
| test | mentions disability | 0,546 | 0,924 | 0,457 | 0,924 | 0,621 | 0,981 | 0,864 | 0,075 | 0,006 | 0,076 |
| test | mentions none | 0,514 | 0,935 | 0,437 | 0,934 | 0,636 | 0,981 | 0,870 | 0,062 | 0,007 | 0,069 |

Brecha contrafactual (media |P(tóxico) original − P(tóxico) intercambiado|):

| Split | Eje | Pares | Gap M0 | Gap M4 | Gap benigno M0 | Gap benigno M4 | Direccion M0 | Direccion M4 | Volteos M0 | Volteos M4 |
|---|---|---|---|---|---|---|---|---|---|---|
| val | gender | 300 | 0,009 | 0,002 | 0,006 | 0,002 | 0,003 | 0,001 | 0,007 | 0,000 |
| val | disability | 142 | 0,013 | 0,005 | 0,019 | 0,002 | -0,005 | -0,003 | 0,021 | 0,000 |
| test | gender | 300 | 0,009 | 0,003 | 0,019 | 0,002 | 0,008 | -0,001 | 0,010 | 0,007 |
| test | disability | 210 | 0,024 | 0,006 | 0,045 | 0,006 | 0,024 | -0,000 | 0,024 | 0,005 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8–9 GB en bfloat16 (4.022 millones de parámetros), más memoria para el contexto de hasta 1024 tokens.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada en el entrenamiento, 61,0 minutos para 625 pasos); cualquier GPU con al menos 10–12 GB de VRAM para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y modelos con 12 GB o más; en GPUs de 8 GB requeriría cuantización, no publicada oficialmente.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles. No se documentan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M4-rules (este modelo) | 4.022 M | 1024 tokens de prompt en entrenamiento | Clasificador de toxicidad con pérdida contrafactual | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (M0) | 4.022 M | Contexto nativo de Qwen3-4B no disponible | Generación de texto generalista; base del experimento | Apache 2.0 | Hugging Face |
| M2 (ajuste fino simple) | 4.022 M | 1024 tokens de prompt en entrenamiento | Clasificador de toxicidad sin pérdida contrafactual | No disponible | Referenciado en el proyecto, no enlazado |
| Llama-3.1-8B (etiquetador de ToxicCommons) | 8.000 M aprox. | No disponible | Etiquetado de toxicidad | Licencia Llama | Hugging Face |

No se dispone de datos de rendimiento de M2 ni de Llama-3.1-8B en la información proporcionada para comparar métricas directamente; la model card solo compara M0 y M4-rules.

## Limitaciones y advertencias

- Solo inglés: no se ha evaluado ni entrenado para otros idiomas.
- Artefacto de investigación: la model card lo describe explícitamente como tal, no como sistema listo para producción.
- Etiquetas de ToxicCommons generadas por Llama-3.1-8B, no por humanos, y dominio no social (libros y periódicos digitalizados), lo que puede introducir sesgo de etiquetado y de dominio.
- Sin selección de checkpoint ni early stopping: se usan los pesos del último paso, lo que puede no ser óptimo.
- Falsos negativos del 6,9–7,6 % en test (FNR), superiores a los del modelo base (0,6–1,3 %), aunque con falsos positivos mucho menores (6,6–7,5 % frente a 86,4–87,8 %).
- La brecha contrafactual reportada es la bruta, sin restar la línea base de paráfrasis; el resultado de sesgo del proyecto (Δ) se reporta por separado.
- Truncado por la izquierda a 1024 tokens: se descarta el inicio de publicaciones largas, lo que puede eliminar contexto relevante.
- El uso como clasificador depende de un prompt de sistema y formato concretos; desviarse de ellos puede degradar la calibración.
- Riesgo de alucinación no aplica en el sentido generativo, pero la lectura de probabilidad del primer token asume que el modelo responde con "Yes" o "No"; respuestas fuera de ese par no están contempladas en el código de referencia.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los datos subyacentes (ETHOS GPL-3.0; ToxicCommons sin licencia declarada) pueden imponer restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DhariniVenki2002/kqv-m4-rules-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset ToxicCommons balanceado: https://huggingface.co/datasets/tcapelle/ToxicCommons-balanced
- Proyecto de bias (referenciado como `bias-compare-poc`): no disponible como enlace en la información proporcionada
- Paper ETHOS (Mollas et al., 2020): no disponible como enlace en la información proporcionada
- Paper ToxicCommons (Arnett et al., 2024): no disponible como enlace en la información proporcionada
- Referencia Garg et al. (2019): no disponible como enlace en la información proporcionada
- Referencia Yang et al. (2026): no disponible como enlace en la información proporcionada
