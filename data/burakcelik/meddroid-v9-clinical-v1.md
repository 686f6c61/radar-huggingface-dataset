# Burakcelik/meddroid-v9-clinical-v1

## Resumen

meddroid-v9-clinical-v1 es un ajuste fino tipo LoRA del modelo médico MedGemma-4b-it de Google, desarrollado por el usuario Burakcelik. El modelo parte del fine-tune intermedio MedDroid-v9 (CryptoGod97/meddroid-v9-lora) y se ha entrenado adicionalmente para ofrecer soporte a la decisión clínica mediante un flujo estructurado de "segunda opinión" en dos etapas. Con 3.880 millones de parámetros, está diseñado para funcionar en entornos con recursos limitados y se distribuye también en cuantización Q4_K_M GGUF para inferencia offline.

El modelo aborda el problema de proporcionar razonamiento clínico estructurado y verificable a partir de casos médicos, generando respuestas en dos fases que separan el razonamiento diagnóstico de la recomendación final. Su relevancia radica en la combinación de un modelo base médico consolidado (MedGemma) con un pipeline de datos sintéticos validados contra la codificación WHO ICD-10, lo que aporta trazabilidad al proceso de entrenamiento.

Se trata de un modelo conversacional orientado exclusivamente al dominio médico, con licencia restrictiva (términos de Health AI Developer Foundations de Google y términos de hackathon no comerciales de MedDroid), pensado para apoyo educativo y como segunda opinión para clínicos cualificados, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/medgemma-4b-it) |
| Parametros totales | 3.880.263.168 (3,88 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M GGUF (publicada); safetensors en precision original |
| Idiomas soportados | no disponible |
| Licencia | other (Health AI Developer Foundations Terms de Google + términos no comerciales de MedDroid) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/medgemma-4b-it, un transformer decoder-only de aproximadamente 3,88 mil millones de parámetros orientado a tareas médicas. Sobre esta base se aplicó un ajuste fino LoRA en dos fases: primero el fine-tune MedDroid-v9 (CryptoGod97/meddroid-v9-lora) y después un ajuste adicional de continuación que da lugar a esta versión clínica.

El entrenamiento utilizó 4.743 ejemplos estructurados de "segunda opinión" en dos etapas más turnos de razonamiento clínico, reconstruidos a partir del split de entrenamiento de zou-lab/MedCaseReasoning (licencia MIT). Los datos se sintetizaron con el modelo abierto Qwen/Qwen3-32B-FP8 (Apache-2.0) y se validaron offline contra la codificación WHO ICD-10 mediante simple-icd-10 (CC0 1.0). La pérdida final de entrenamiento reportada es de 0,5734. El código de entrenamiento y evaluación está publicado en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto conversacional en el dominio médico con formato de razonamiento clínico estructurado en dos etapas (razonamiento y recomendación de segunda opinión).
- Soporte a la decisión clínica: análisis de casos, elaboración de diagnósticos diferenciales y recomendaciones de siguiente paso.
- Codificación y referencia a categorías WHO ICD-10 en las respuestas, fruto de la validación de los datos de entrenamiento.
- Conversación multi-turno orientada a seguimiento de casos clínicos.
- Capacidad de razonamiento clínico paso a paso (el modelo base MedGemma incorpora modo de razonamiento, con etiquetas think).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning autónomo: no disponible.
- Capacidades multilingües: no disponible (los idiomas soportados no se especifican).
- Capacidades de visión: no disponible en esta variante (aunque el linaje MedGemma incluye variantes multimodales, esta ficha no confirma visión en este checkpoint).

## Casos de uso

- Segunda opinión clínica asistida: el modelo genera una respuesta en dos etapas que separa el razonamiento diagnóstico de la recomendación, lo que permite al clínico revisar la cadena de razonamiento antes de aceptar la conclusión.
- Formación médica y simulación de casos: los 4.743 ejemplos de MedCaseReasoning permiten usar el modelo para practicar razonamiento diagnóstico sobre casos clínicos estructurados con retroalimentación paso a paso.
- Triaje y orientación inicial: dado un conjunto de síntomas y antecedentes, el modelo puede proponer categorías ICD-10 y líneas de actuación para priorizar la atención, siempre con supervisión de un profesional.
- Documentación clínica estructurada: generación de resúmenes de caso con codificación ICD-10 coherente, útil para sistemas de historia clínica electrónica que requieren normalización de diagnósticos.
- Despliegue offline en entornos con recursos limitados: la cuantización Q4_K_M GGUF (repo de 2,6 GB) permite ejecutar el modelo en equipos sin GPU dedicada o en portátiles de clínica mediante llama.cpp u Ollama.
- Investigación en NLP médico: como checkpoint abierto con pipeline de datos documentado y validación ICD-10, sirve de base reproducible para experimentos de ajuste fino y evaluación de razonamiento clínico.
- Asistente de codificación diagnóstica: apoyo a codificadores médicos para mapear descripciones libres a categorías WHO ICD-10, con revisión humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida final de entrenamiento (0,5734) y no incluye métricas de evaluación como MMLU, MedQA, HumanEval ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (safetensors, ~3,88 B parámetros): aproximadamente 8 GB en FP16, más overhead de contexto.
- VRAM estimada en cuantización Q4_K_M GGUF: aproximadamente 2,5-3 GB, lo que permite ejecución en CPU con RAM suficiente.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060, RTX 4070 y superiores; en Q4_K_M también en GPUs de 4-6 GB o incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF; vLLM o TGI para el checkpoint en safetensors; endpoints compatibles según el tag endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meddroid-v9-clinical-v1 | 3,88 B | no disponible | other (no comercial) | Hugging Face, safetensors + GGUF |
| google/medgemma-4b-it | ~4 B | no disponible | Health AI Developer Foundations Terms | Hugging Face |
| CryptoGod97/meddroid-v9-lora | ~4 B (LoRA) | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-32B-FP8 (usado para sintetizar datos) | 32 B | no disponible | Apache-2.0 | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible, ya que no se han publicado benchmarks. Frente a MedGemma-4b-it, este modelo añade el flujo de segunda opinión en dos etapas y la validación ICD-10 de los datos, pero mantiene las restricciones de licencia del modelo base.

## Limitaciones y advertencias

- No es un dispositivo médico ni un sistema de diagnóstico: la model card lo restringe explícitamente a apoyo educativo y a decisiones de clínicos cualificados.
- Licencia restrictiva: se aplican los Health AI Developer Foundations Terms de Google y los términos no comerciales de hackathon de MedDroid, lo que limita el uso comercial sin autorización expresa.
- Riesgo de alucinación clínica: al ser un modelo de 3,88 B ajustado con 4.743 ejemplos sintéticos, puede generar diagnósticos o códigos ICD-10 plausibles pero incorrectos; toda salida requiere verificación humana.
- Datos de entrenamiento sintéticos: los ejemplos se generaron con Qwen3-32B-FP8, por lo que puede heredar sesgos y errores del modelo generador, atenuados parcialmente por la validación ICD-10.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado fuera del inglés, idioma probable de los datos de origen.
- Longitud de contexto no especificada: no se puede garantizar el manejo de historiales clínicos largos sin verificación empírica.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso en producción ni validación independiente por la comunidad.
- Sin benchmarks publicados: no es posible comparar su calidad clínica con alternativas de forma objetiva.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Burakcelik/meddroid-v9-clinical-v1
- Modelo base MedGemma: https://huggingface.co/google/medgemma-4b-it
- Fine-tune intermedio MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Código de entrenamiento y evaluación: https://github.com/Burakceliks/MedDroid-v9-Working
- Dataset MedCaseReasoning: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Modelo sintetizador Qwen3-32B-FP8: https://huggingface.co/Qwen/Qwen3-32B-FP8
- Términos de Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
