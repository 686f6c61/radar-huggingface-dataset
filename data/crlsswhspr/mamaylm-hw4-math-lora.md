# crlsswhspr/MamayLM-HW4-Math-LoRA

## Resumen

MamayLM-HW4-Math-LoRA es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario crlsswhspr sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parámetros derivado de la familia Gemma 3 de Google. El adaptador está especializado en la resolución de problemas de matemáticas escolares de quinto grado en ucraniano: aritmética, fracciones, decimales, porcentajes, divisibilidad, redondeo y ecuaciones. No se trata de un modelo autónomo, sino de un complemento que debe cargarse junto al modelo base mediante PEFT.

El proyecto se enmarca en el curso de Inteligencia Artificial de la UCU (Universidad Católica Ucraniana) del año 2026, en la tarea HW4, y forma parte de una competición de Kaggle sobre modelos pequeños de lenguaje para matemáticas escolares ucranianas. La aproximación técnica combina destilación de conocimiento desde Qwen/Qwen3-4B con generación de datos sintéticos verificados programáticamente y un procedimiento de inferencia que ejecuta las expresiones generadas mediante un intérprete aritmético.

La relevancia del adaptador reside en su metodología: demuestra cómo un modelo base de 4B parámetros, mediante un adaptador de rango 8 y datos cuidadosamente filtrados, puede alcanzar un 96,72% de exactitud en un conjunto de validación de 305 problemas, superando ampliamente el mejor prompting directo (70,16%). El repositorio ocupa solo 0,1 GB, lo que refleja la naturaleza compacta del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | Adaptador LoRA con rango 8 (modelo base: 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion (entrenamiento); el adaptador es compatible con el modelo base en safetensors |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el modelo base MamayLM-Gemma-3-4B-IT-v1.0, que es un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parámetros. La configuración LoRA emplea rango 8, alpha 16 y dropout 0,05, con cuantización 4-bit NF4 y doble cuantización durante el entrenamiento. El entrenamiento se realiza en FP32 con AdamW, learning rate final de 1,5e-5, 2 épocas, batch size de 1 y acumulación de gradientes de 8 (batch efectivo de 8), sobre una NVIDIA Tesla T4. El checkpoint seleccionado es el 259 de la etapa Specialist Verified.

El proceso de entrenamiento consta de varias etapas. Primero, se parte de un conjunto etiquetado de 1.526 problemas, dividido en 1.221 de entrenamiento (80%) y 305 de validación (20%) con semilla 42. Se realiza destilación de conocimiento desde Qwen/Qwen3-4B, que genera expresiones matemáticas para los problemas de entrenamiento; estas se evalúan y se contrastan con las respuestas de referencia. En la etapa Specialist Verified se aceptan 29 ejemplos verificados del profesor de entre 249 candidatos. La etapa Specialist SFT genera 479 ejemplos sintéticos únicos que cubren divisibilidad, reducción de fracciones, MCD y MCM, junto con 479 ejemplos KEEP para enseñar al modelo cuándo preservar predicciones previas. La etapa final añade ejemplos sintéticos de fracciones, potencias, aritmética decimal, redondeo y porcentajes, con objetivos verificados programáticamente antes del entrenamiento. Qwen3-4B se usa únicamente durante la preparación de datos, no en inferencia.

## Capacidades

- Generación de expresiones matemáticas para problemas de quinto grado: aritmética, fracciones, decimales, porcentajes, divisibilidad, redondeo y ecuaciones.
- Producción de expresiones evaluables por un intérprete aritmético externo, lo que permite verificar la corrección del resultado.
- Aprendizaje de comportamiento KEEP: el modelo puede decidir preservar una predicción previa en lugar de generar una nueva.
- Capacidad de destilación: imita el comportamiento de Qwen3-4B en la generación de expresiones matemáticas.
- Soporte de tool calling: no disponible de forma nativa; la evaluación de expresiones se realiza mediante un pipeline externo.
- Soporte de agentes y razonamiento multi-paso: limitado al procedimiento de inferencia definido (ejecución aritmética, comprobación de acuerdo y fallback).
- Capacidades multilingües: solo ucraniano.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Resolución automatizada de problemas de matemáticas escolares ucranianas: el adaptador genera la expresión aritmética correspondiente a un enunciado de quinto grado, que luego se evalúa con un intérprete para obtener la respuesta final. Es adecuado porque se ha entrenado específicamente sobre el currículo de ese nivel.
- Evaluación educativa a escala: integrado en una plataforma de corrección automática, permite procesar lotes de problemas y comparar la expresión generada con la respuesta de referencia, gracias a la métrica de exact-match tras normalización.
- Generación de datos sintéticos verificados: el pipeline de entrenamiento documentado (generación de expresiones, evaluación y filtrado) puede reutilizarse para crear nuevos conjuntos de problemas matemáticos con objetivos verificados programáticamente.
- Investigación en destilación de conocimiento: sirve como caso de estudio reproducible de cómo un modelo profesor de 4B (Qwen3) puede transferir capacidad matemática a un adaptador de rango 8 sobre otro modelo base de 4B.
- Prototipado de asistentes educativos en ucraniano: al estar basado en MamayLM-Gemma-3-4B-IT, hereda la capacidad conversacional del modelo base y añade especialización matemática, lo que permite construir tutores que expliquen y resuelvan ejercicios.
- Competiciones y benchmarks de modelos pequeños: el adaptador y su pipeline de inferencia están diseñados para la competición de Kaggle Ukrainian School Math SLM HW4, por lo que sirven como línea base reproducible para comparar aproximaciones.
- Experimentación con QLoRA en hardware consumer: el entrenamiento se realizó en una Tesla T4, lo que demuestra la viabilidad de afinar adaptadores matemáticos con recursos limitados.

## Benchmarks y rendimiento

Los resultados publicados corresponden al conjunto de validación fijo de 305 problemas, con métrica de exact-match tras normalización de la respuesta. La accuracy de 96,72% corresponde al procedimiento completo de inferencia Specialist Verified (ejecución aritmética, comprobación de acuerdo y fallback a predicciones previas), no al adaptador de forma aislada.

| Metodo | Correctos | Precision |
|---|---:|---:|
| Best prompting | 214/305 | 70,16% |
| Tool Distillation | 278/305 | 91,15% |
| Qwen Retry | 283/305 | 92,79% |
| Retrieval SFT | 282/305 | 92,46% |
| Specialist SFT | 294/305 | 96,39% |
| Specialist Verified | 295/305 | 96,72% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,1 GB; el modelo base de 4B en FP16 requiere aproximadamente 8 GB de VRAM, y en cuantización 4-bit unos 3-4 GB.
- GPU recomendadas: NVIDIA Tesla T4 (usada en entrenamiento), RTX 3090, RTX 4090, A100, H100.
- Cabe en GPU consumer: sí, en RTX 3060 de 12 GB o superiores con cuantización; en FP16 requiere al menos 8-10 GB.
- Opciones de despliegue: PEFT 0.17.1 con transformers para cargar el adaptador; el modelo base puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF, aunque el adaptador LoRA requiere fusión o carga dinámica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-HW4-Math-LoRA | Adaptador LoRA rango 8 sobre base 4B | No disponible | 96,72% en validación propia (305 problemas) | Gemma | Hugging Face (22 descargas) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | No disponible | Gemma | Hugging Face (INSAIT-Institute) |
| Qwen3-4B (profesor) | 4B | No disponible | No disponible | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |

La comparación directa con alternativas no es posible porque el rendimiento reportado se mide en un conjunto de validación específico del proyecto y con un pipeline de inferencia propietario. No se dispone de resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) para este adaptador.

## Limitaciones y advertencias

- El adaptador se ha evaluado únicamente en un conjunto limitado de matemáticas escolares ucranianas de quinto grado (305 problemas de validación).
- El modelo puede generar expresiones matemáticas incorrectas; la evaluación mediante intérprete aritmético es necesaria para obtener resultados fiables.
- El acuerdo entre generaciones no garantiza corrección; el pipeline incluye comprobaciones de acuerdo y fallback, pero no elimina el riesgo de error.
- La accuracy de validación puede ser optimista porque el mismo split de validación se usó para seleccionar el checkpoint y el método.
- Reproducir los resultados reportados requiere el pipeline de inferencia completo y las predicciones de etapas anteriores, disponibles en el repositorio de GitHub.
- La licencia Gemma impone restricciones de uso comercial; es necesario revisar los términos de la licencia Gemma de Google antes de un despliegue en producción.
- El modelo solo soporta ucraniano; no se ha evaluado su comportamiento en otros idiomas.
- No se han documentado sesgos específicos, pero al ser un adaptador sobre Gemma 3 hereda los sesgos del modelo base.
- El adaptador no es autónomo: requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 y el pipeline de inferencia asociado.

## Enlaces

- Hugging Face: https://huggingface.co/crlsswhspr/MamayLM-HW4-Math-LoRA
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- GitHub del proyecto: https://github.com/crlsswhspr/ucu-ai-hw-template
- Competición Kaggle: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
