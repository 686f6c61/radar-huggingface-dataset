# kayrab/Qwen3.8-27B-Doktor

## Resumen

Qwen3.8-27B-Doktor es un ajuste fino supervisado del modelo base unsloth/Qwen3.8-27B, publicado por el usuario kayrab en Hugging Face. El modelo está especializado en responder preguntas de salud en turco adoptando el registro de un médico, y se ha entrenado sobre un conjunto de datos de pares pregunta-respuesta paciente-doctor en turco con 267.922 filas de entrenamiento. La licencia declarada es MIT y el idioma soportado es únicamente el turco.

El modelo parte de una arquitectura transformer de tipo Qwen3.5 con 27.781.427.952 parámetros totales (unos 27,8 mil millones), según los pesos en safetensors. El ajuste se realizó mediante QLoRA de 4 bits con la librería Unsloth, con rango de LoRA r=32, y el resultado se distribuye en formato safetensors dentro de un repositorio de 77,9 GB. La etiqueta de pipeline es text-generation, aunque los tags del repositorio incluyen image-text-to-text, lo que sugiere que el modelo base conserva capacidad multimodal.

Su relevancia es doble: por un lado, demuestra un flujo de especialización vertical de subida rápida con Unsloth sobre un modelo grande; por otro, los ejemplos publicados en la propia model card muestran respuestas clínicamente arriesgadas (recomendación de antibióticos ante fiebre, indicación de amoxicilina-clavulanato, afirmaciones categóricas sobre seguridad de fármacos en embarazo). Se trata por tanto de un modelo de investigación y demostración, no de un asistente clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (modelo base unsloth/Qwen3.8-27B) |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QLoRA 4-bit durante el entrenamiento; pesos publicados en safetensors (cuantizaciones GGUF no disponibles) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint unsloth/Qwen3.8-27B, un transformer denso de la familia Qwen3.5 con aproximadamente 27,8 mil millones de parámetros. No se dispone de información sobre la composición exacta del corpus de preentrenamiento del modelo base, ni sobre el uso de RLHF o DPO en el modelo original. El ajuste específico se realizó con QLoRA de 4 bits sobre Unsloth, con rango de LoRA r=32, y la pérdida se calculó únicamente sobre la parte de respuesta (el turno del asistente), no sobre la pregunta del usuario.

El conjunto de datos de ajuste es kayrab/patient-doctor-qa-tr-297929, con 267.922 filas de entrenamiento en turco. La plantilla de chat reutiliza la del modelo base: el sistema no se emplea, la pregunta va en el rol user y la respuesta del doctor en el rol assistant. El prefijo de respuesta incluye etiquetas think vacías antes del contenido, un detalle relevante para quien integre el modelo en producción. La model card no documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en turco con registro de médico.
- Respuesta a preguntas de salud de pacientes (síntomas, medicación, embarazo, análisis clínicos).
- Razonamiento clínico básico estructurado en listas numeradas en algunos casos.
- Soporte de plantilla de chat con roles user y assistant.
- Etiquetas think presentes en el formato de respuesta (bloque vacío en los ejemplos publicados).
- Tokens especiales de audio, imagen y vídeo definidos en el tokenizador del modelo base, aunque no se documenta su uso efectivo en este ajuste.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidad multilingüe: limitada al turco según la model card.

## Casos de uso

- Investigación sobre ajuste fino vertical de modelos grandes: sirve como caso de estudio reproducible de QLoRA con Unsloth sobre un modelo de ~28B, útil para equipos que quieran replicar el pipeline con otros dominios.
- Generación de datos sintéticos de conversación sanitaria en turco: el modelo puede producir borradores de pares pregunta-respuesta para revisión posterior por profesionales, nunca para uso directo.
- Evaluación de riesgos en asistentes sanitarios: los ejemplos publicados permiten construir suites de test sobre alucinaciones y recomendaciones peligrosas (antibióticos, embarazo, oncología) y medir la tasa de respuestas inseguras.
- Prototipado de interfaz de triaje conversacional en turco: con supervisión humana y derivación obligatoria a profesionales, para estudiar flujos de conversación multi-turno.
- Traducción y adaptación de material divulgativo sanitario: reformulación de textos médicos a un registro cercano al paciente en turco, con revisión editorial.
- Benchmarking de modelos médicos en turco: comparar el comportamiento de este ajuste frente a modelos generalistas en preguntas clínicas controladas.
- Docencia y formación de profesionales: uso como ejemplo de por qué un modelo de lenguaje no sustituye el juicio clínico, analizando sus respuestas erróneas en clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 55-60 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para comodidad.
- VRAM estimada en cuantización de 8 bits: aproximadamente 28-30 GB de pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: aproximadamente 15-16 GB de pesos, más overhead; cabe en GPUs de consumo de 24 GB con margen ajustado.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; RTX 4090 (24 GB) o RTX 3090 (24 GB) solo con cuantización de 4 bits y contexto moderado.
- Despliegue: transformers (snippet incluido en la model card), vLLM y TGI para serving en GPUs de datacenter; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kayrab/Qwen3.8-27B-Doktor | 27,8B | no disponible | Turco | MIT | Hugging Face, 505 descargas |
| unsloth/Qwen3.8-27B (base) | 27,8B | no disponible | Multilingüe (modelo base) | según modelo base | Hugging Face |
| Modelos médicos en turco de tamaño comparable | no disponible | no disponible | Turco | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no sustituye el consejo médico, el diagnóstico ni el tratamiento, y que no debe usarse sin supervisión.
- Los ejemplos publicados contienen recomendaciones clínicamente peligrosas: indicar antibióticos ante fiebre y prescribir amoxicilina-clavulanato 625 mg, o afirmar que el paracetamol es seguro durante todo el embarazo sin matices.
- Riesgo alto de alucinación en dosis, pautas y diagnósticos; el modelo responde con seguridad incluso cuando la información es insuficiente.
- El conjunto de datos se recopiló de plataformas sanitarias en línea y puede contener sesgos, restos de datos personales y errores médicos.
- Idioma limitado al turco; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- No se documenta la longitud de contexto efectiva del ajuste.
- Aunque la licencia es MIT, el uso comercial en entornos sanitarios exige evaluación regulatoria adicional y supervisión profesional; la licencia permisiva no exime de responsabilidad clínica.
- El modelo se distribuye con 0 likes y 505 descargas en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- En caso de emergencia, la model card remite a los servicios de urgencia (112 en Turquía), no al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kayrab/Qwen3.8-27B-Doktor
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- Conjunto de datos de ajuste: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
