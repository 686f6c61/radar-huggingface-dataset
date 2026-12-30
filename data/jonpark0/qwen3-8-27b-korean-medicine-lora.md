# jonpark0/Qwen3.8-27B-korean-medicine-lora

## Resumen

Qwen3.8-27B-korean-medicine-lora es un adaptador LoRA (PEFT) publicado por jonpark0 sobre el modelo base Qwen/Qwen3.8-27B, orientado a medicina tradicional coreana (hanuihak). El adaptador se entrenó con 32.000 ejemplos de preguntas y respuestas sobre literatura clásica, traducción de textos antiguos y terminología médica coreana, e incluye datos de ontologías y definiciones de dominio público.

El repositorio contiene únicamente los pesos del adaptador (0,6 GB) en formato safetensors, con LoRA de rango 32 aplicado a capas de atención y MLP del modelo base. Su relevancia radica en que demuestra una mejora medible en tareas específicas de dominio (hasta +31,1 puntos de F1 en composición de fórmulas) con un coste de entrenamiento reducido y sin modificar los pesos originales del modelo.

Es un recurso de investigación sin uso clínico: el propio autor advierte explícitamente de que no debe emplearse para diagnóstico o prescripción reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | 159.383.552 pesos de adaptador (sobre el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrenó con LoRA de rango 32, alpha 32 y dropout 0,05, con tasa de aprendizaje 1e-4 con decaimiento coseno, batch de 16 y longitud máxima de 768 tokens. Se aplicó a 256 capas: atención y MLP de 64 capas, y solo atención en 16 capas con proyecciones q/k/v/o; las 48 capas restantes de atención no se entrenaron. No hay capas de codificador de imagen ni de audio. Los pesos del adaptador suman 159.383.552 parámetros.

El conjunto de datos comprende 16.000 pares de preguntas y respuestas (literatura clásica y manuales modernos), 5.440 ejemplos de traducción, 1.449 resúmenes de capítulos, y 9.111 entradas de terminología y ontología médica coreana de dominio público (definiciones, composición de fórmulas, indicaciones y sinónimos de hierbas). Se entrenó durante 1 época y los ítems de examen no se incluyeron en el entrenamiento. No se menciona uso de RLHF ni DPO.

## Capacidades

- Respuesta a preguntas sobre literatura médica coreana clásica y moderna.
- Traducción de textos médicos antiguos al coreano contemporáneo.
- Generación y explicación de definiciones terminológicas del dominio.
- Descripción de composición de fórmulas y sus indicaciones.
- Identificación de sinónimos de hierbas medicinales.
- Resumen de capítulos y secciones de tratados.
- Mejora específica en coreano; no se documentan capacidades multilingües adicionales.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Investigación académica en historia de la medicina coreana: el adaptador permite consultar y resumir tratados clásicos con mayor fidelidad terminológica que el modelo base.
- Traducción asistida de fuentes primarias: útil para digitalizar y traducir textos antiguos con vocabulario especializado.
- Construcción de bases de conocimiento terminológico: extracción y normalización de definiciones, sinónimos y composiciones de fórmulas.
- Educación y formación: generación de material didáctico y preguntas de estudio sobre medicina tradicional coreana.
- Evaluación comparativa de adaptadores de dominio: referencia para medir el efecto de LoRA sobre tareas especializadas en coreano.
- Prototipado de asistentes de consulta documental (no clínica): búsqueda y síntesis de información en corpus médicos coreanos.
- Análisis de ontologías: vinculación de términos y relaciones entre hierbas, fórmulas e indicaciones.

## Benchmarks y rendimiento

Resultados reportados por el autor (KMMLU-Pro-2026, precisión en opción múltiple; F1 a nivel de carácter sobre 600 ítems no usados en entrenamiento):

| Tarea | Antes | Después | Diferencia |
|---|---|---|---|
| KMMLU-Pro: médico coreano + farmacéutico | 67,9 % | 76,6 % | +8,7 |
| KMMLU-Pro: médico coreano | 62,0 % | 68,8 % | +6,9 |
| KMMLU-Pro: farmacéutico | 74,7 % | 85,5 % | +10,8 |
| KMMLU-Pro: médico | 84,2 % | 85,7 % | +1,5 |
| KMMLU-Pro: farmacéutico occidental | 77,3 % | 80,4 % | +3,2 |
| F1: preguntas y respuestas de literatura | 18,7 | 42,4 | +23,7 |
| F1: traducción de clásicos | 62,1 | 76,9 | +14,8 |
| F1: definiciones terminológicas | 14,3 | 31,0 | +16,6 |
| F1: composición de fórmulas | 15,2 | 46,3 | +31,1 |
| F1: indicaciones | 16,7 | 26,0 | +9,4 |
| F1: sinónimos de hierbas | 23,7 | 53,3 | +29,6 |

Nota: 12 de los 600 ítems de evaluación tenían respuesta idéntica en el conjunto de entrenamiento (7 de preguntas y respuestas, 5 de definiciones).

## Requisitos de hardware

- El adaptador pesa 0,6 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.8-27B completo.
- VRAM estimada: no disponible en la información proporcionada; depende de la cuantización del modelo base.
- GPU recomendadas: no disponible; para un modelo de 27B se requiere hardware de gama alta o cuantización agresiva.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Despliegue: compatible con librerías PEFT y, en general, con los frameworks que soportan adaptadores LoRA (vLLM, TGI, transformers), aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonpark0/Qwen3.8-27B-korean-medicine-lora | Qwen/Qwen3.8-27B | 159.383.552 | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | — | No aplica | No disponible | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA de dominio médico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas equivalentes.

## Limitaciones y advertencias

- Uso exclusivamente de investigación sin ánimo de lucro según el autor; no debe emplearse para diagnóstico, prescripción ni ninguna decisión clínica real.
- Riesgo alto de presentar información incorrecta como si fuera factual; el autor lo advierte explícitamente.
- Conocimiento limitado al dominio entrenado y al idioma coreano; no se documentan capacidades fuera de ese ámbito.
- La evaluación se realizó sobre 600 ítems, con 12 respuestas presentes en el entrenamiento, lo que puede inflar ligeramente los resultados.
- No se documenta longitud de contexto del modelo base ni su comportamiento en conversaciones largas.
- Licencia Apache 2.0 del adaptador, pero el uso del modelo base puede estar sujeto a condiciones adicionales no detalladas aquí.
- Descargas y "likes" en cero en el momento de la consulta: no hay validación de la comunidad.
- No se especifican requisitos de hardware ni protocolos de cuantización para el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/Qwen3.8-27B-korean-medicine-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería PEFT: https://github.com/huggingface/peft
- Datos de literatura clásica coreana (fuente citada): 공공데이터포털 (portal de datos públicos de Corea) — enlace no proporcionado en la información disponible.
- Paper o blog del autor: no disponible.
