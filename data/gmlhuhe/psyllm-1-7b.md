# GMLHUHE/PsyLLM-1.7B

## Resumen

PsyLLM-1.7B es un ajuste fino completo del modelo Qwen3-1.7B desarrollado por el grupo GMLHUHE, disenado especificamente para generacion de dialogo en el ambito del asesoramiento psicologico y la salud mental. A diferencia de un chatbot generico, el modelo integra razonamiento diagnostico (siguiendo marcos como DSM/ICD) y razonamiento terapeutico con enfoques como terapia cognitivo-conductual (CBT), terapia de aceptacion y compromiso (ACT) y terapia psicodinamica.

El modelo se entrena sobre el dataset OpenR1-Psy, que contiene dialogos de asesoramiento multi-turno con trazas de razonamiento explicitas orientadas a producir respuestas clinicamente informadas, empaticas e interpretables. Con 1.720.574.976 parametros, se posiciona como una opcion ligera para investigacion en IA aplicada a salud mental.

Su relevancia actual radica en que democratiza la investigacion en modelos terapeuticos con razonamiento explicito en un tamano ejecutable en hardware de consumo, si bien su licencia restringe el uso a fines no comerciales y de investigacion exclusivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino completo |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (pesos safetensors en bf16/fp16; cuantizaciones GGUF/ AWQ no publicadas) |
| Idiomas soportados | No disponible (el ejemplo y el entrenamiento son en ingles) |
| Licencia | CC BY-NC 4.0 (uso no comercial); Qwen3 base bajo Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

PsyLLM-1.7B parte de Qwen3-1.7B, un transformer denso de la familia Qwen3, y se somete a un ajuste fino completo (*full fine-tuning*) usando el framework LLaMA-Factory. El entrenamiento se realiza sobre el dataset OpenR1-Psy, compuesto por dialogos de asesoramiento multi-turno con trazas de razonamiento que siguen un esquema de razonamiento diagnostico y terapeutico.

El modelo emplea el modo *thinking* de Qwen3 (etiquetas think) para generar cadenas de razonamiento antes de la respuesta final, lo que permite separar el analisis clinico interno de la respuesta empatica al usuario. El ejemplo de inferencia de la model card muestra como activar `enable_thinking=True` y como parsear el contenido de razonamiento frente al contenido final. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en el dominio de salud mental y asesoramiento psicologico.
- Razonamiento diagnostico basado en marcos DSM/ICD y razonamiento terapeutico con enfoques CBT, ACT y psicodinamica.
- Modo *thinking* con trazas de razonamiento separables de la respuesta final (etiquetas think).
- Dialogo multi-turno con conciencia del contexto conversacional.
- Generacion de respuestas empaticas e interpretables orientadas a fines clinicos simulados.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte multilingue explicito; los ejemplos estan en ingles.

## Casos de uso

- Investigacion academica en IA para salud mental: base para experimentos sobre razonamiento clinico explicito con modelos de 1.7B ejecutables en GPU de consumo.
- Generacion de datos sinteticos de asesoramiento: el modelo puede producir dialogos terapeuticos con trazas de razonamiento para ampliar o evaluar datasets como OpenR1-Psy.
- Evaluacion de tecnicas terapeuticas simuladas: comparar respuestas generadas bajo marcos CBT, ACT o psicodinamico en entornos de investigacion controlados.
- Prototipado de asistentes conversacionales educativos: desarrollo de demos y trabajos fin de grado en supervision academica, no en produccion clinica.
- Analisis de razonamiento diagnostico: estudiar como un modelo pequeno articula hipotesis clinicas a partir de descripciones de usuario, como linea de investigacion sobre interpretabilidad.
- Formacion de profesionales (entornos simulados): generar escenarios de practica conversacional con retroalimentacion terapeutica supervisada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.5-4 GB en bf16/fp16 para los 1.72B parametros mas overhead de contexto; menos de 2 GB con cuantizacion de 4 bits (cuantizaciones no publicadas, se requeriria conversion manual).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB VRAM (RTX 3060, RTX 4060 Ti, RTX 4070) para bf16 con contexto moderado; A100/H100 no necesarias pero validas para lotes grandes.
- Cabe en GPU consumer: si, incluyendo GPUs de 8 GB como la RTX 3060 con cuantizacion o la RTX 4090 para contexto largo.
- Opciones de despliegue: transformers (soporte nativo, con `device_map="auto"`), text-generation-inference (etiqueta TGI en el modelo), endpoints compatibles; llama.cpp/Ollama no tienen pesos GGUF publicados y requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PsyLLM-1.7B | 1.72B | No disponible | Asesoramiento psicologico con razonamiento | CC BY-NC 4.0 | Hugging Face |
| Qwen3-1.7B (base) | 1.72B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| PsyLLM-8B | No disponible | No disponible | Asesoramiento psicologico con razonamiento (misma familia) | CC BY-NC 4.0 (segun model card referenciada) | Hugging Face |
| Modelos genericos de 1-2B (p. ej., Llama 3.2 1B) | ~1-1.3B | No disponible | Proposito general | Licencia Llama | Hugging Face |

El principal diferencial de PsyLLM-1.7B frente a su base Qwen3-1.7B es la especializacion en razonamiento clinico-terapeutico; el coste es una licencia no comercial y un alcance de dominio restringido.

## Limitaciones y advertencias

- Uso estrictamente de investigacion y educativo: la model card advierte explicitamente que no debe emplearse en entornos clinicos o de asesoramiento psicologico reales.
- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos ajustados.
- Riesgo de alucinacion: al generar razonamiento diagnostico, puede producir hipotesis clinicas plausibles pero incorrectas; requiere supervision experta.
- Sesgos: el entrenamiento se apoya en un dataset de investigacion (OpenR1-Psy) y los sesgos de Qwen3; no se documenta analisis de sesgos en la informacion disponible.
- Idioma: no se declara soporte multilingue; los ejemplos son en ingles y el comportamiento en castellano no esta verificado.
- Longitud de contexto: no documentada; las respuestas largas de ejemplo usan `max_new_tokens=32768`, pero la ventana efectiva depende de Qwen3-1.7B y de la memoria disponible.
- Carencias funcionales: no hay soporte documentado de tool calling ni de despliegue en produccion mediante endpoints estandar sin verificacion adicional.
- No apto como sistema de crisis: cualquier aplicacion cercana a salud mental debe incorporar protocolos de derivacion y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GMLHUHE/PsyLLM-1.7B
- Paper (arXiv): https://arxiv.org/pdf/2505.15715v2
- Repositorio GitHub: https://github.com/Emo-gml/PsyLLM
- Dataset OpenR1-Psy: https://huggingface.co/datasets/GMLHUHE/OpenR1-Psy
- Modelo base Qwen3: https://huggingface.co/Qwen
- Framework LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
