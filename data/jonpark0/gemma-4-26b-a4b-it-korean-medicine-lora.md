# jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora

## Resumen

`jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora` es un adaptador LoRA entrenado por el usuario jonpark0 sobre el modelo base `google/gemma-4-26B-A4B-it`. El adaptador está especializado en medicina tradicional coreana (한의학): preguntas y respuestas sobre literatura clásica, traducción de textos antiguos y terminología médica coreana. Se publica como repositorio PEFT de 0,1 GB, con pesos en safetensors y licencia apache-2.0.

El adaptador se entrenó durante 1 epoch con 32.000 ejemplos procedentes de servicios de información de literatura clásica del Instituto Coreano de Medicina Oriental y de datos abiertos de terminología y ontología. El autor declara explícitamente que es de uso exclusivamente investigador no comercial y advierte de que no debe emplearse para juicios médicos reales como diagnóstico o prescripción.

Su relevancia radica en que demuestra una especialización de dominio muy concreta sobre un modelo base grande: mejora sustancialmente las métricas de generación de texto especializado (F1 en traducción de textos clásicos de 34,3 a 75,7) a costa de una ligera degradación en pruebas de conocimiento médico general (KMMLU-Pro-2026). El repositorio no incluye la model card completa del modelo base, por lo que muchos datos técnicos del modelo subyacente figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | No disponible para el modelo base; adaptador LoRA: 37.171.200 pesos entrenables |
| Parametros activos | No disponible para el modelo base (MoE); el adaptador no entrena pesos de expertos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 (repositorio); uso declarado por el autor: solo investigacion no comercial |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 32, alpha 32, dropout 0,05 y tasa de aprendizaje 1e-4 con decaimiento coseno, entrenado con batch de 16 y longitud máxima de 768 tokens. Solo se actualizaron las capas lineales de atención y MLP del modelo de lenguaje: 205 capas con adaptador, sumando 37.171.200 pesos LoRA. El modelo base es un MoE y no se entrenaron los pesos de los expertos; tampoco existen capas de codificador de imagen ni de audio en el adaptador. No consta si el modelo base se entrenó con RLHF, DPO u otras técnicas posteriores al preentrenamiento.

Los datos de entrenamiento provienen de dos fuentes: el servicio de información de literatura clásica del Instituto Coreano de Medicina Oriental (portal de datos públicos de Corea), con 16.000 pares de pregunta-respuesta sobre literatura clásica y manuales modernos, 5.440 ejemplos de traducción y 1.449 resúmenes de capítulos; y datos abiertos de terminología y ontología de medicina coreana (licencia Apache 2.0), con 9.111 entradas de definiciones, composición de prescripciones, indicaciones y sinónimos de materia médica. Los ítems de examen no se usaron para entrenar.

## Capacidades

- Generación de texto en coreano especializado en medicina tradicional coreana.
- Respuesta a preguntas sobre literatura clásica de medicina oriental y manuales modernos.
- Traducción de textos médicos clásicos a coreano moderno.
- Generación de definiciones terminológicas, composiciones de prescripciones, indicaciones y sinónimos de materia médica.
- Actúa como adaptador modular sobre el modelo base: hereda las capacidades generales de `google/gemma-4-26B-A4B-it` (generación, razonamiento, etc.), condicionadas a la degradación observada en pruebas de conocimiento médico general.
- No incorpora capacidades de visión ni audio en el adaptador (no hay capas de codificador de imagen ni de audio entrenadas).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información.

## Casos de uso

- Búsqueda y respuesta en literatura médica clásica coreana: dado que el LoRA mejora el F1 de pregunta-respuesta sobre textos clásicos de 18,7 a 39,5, puede emplearse en asistentes de consulta documental para investigadores que necesitan localizar pasajes relevantes sobre tratamientos y síntomas.
- Traducción automática de tratados médicos antiguos: el salto de F1 de 34,3 a 75,7 en traducción de textos clásicos lo hace adecuado para preprocesar corpus históricos antes de su análisis filológico o de su indexación.
- Glosarios y normalización terminológica: la mejora en definiciones de términos (F1 de 13,2 a 25,1) y sinónimos de materia médica (23,1 a 52,8) permite usar el adaptador para enriquecer bases de datos terminológicas y ontologías médicas.
- Resumen de capítulos de tratados médicos: el modelo base se entrenó con 1.449 resúmenes de capítulos, por lo que puede generar abstracts o fichas breves de capítulos para catálogos y bibliotecas digitales.
- Extracción de composición de prescripciones: el F1 en composición de prescripciones sube de 14,8 a 36,6, lo que sirve para convertir descripciones en texto libre de formulaciones clásicas en estructuras semi-estructuradas.
- Investigación académica en humanidades médicas coreanas: el adaptador es adecuado como componente de experimentos reproducibles con conjuntos de datos públicos de literatura clásica, dado su tamaño reducido (0,1 GB) y su licencia Apache 2.0.
- Prototipado de asistentes de consulta para estudiantes en entornos controlados, siempre que se mantenga la advertencia del autor de no usar el modelo para decisiones clínicas.

## Benchmarks y rendimiento

El autor publica resultados de KMMLU-Pro-2026 (opción múltiple) y F1 por carácter sobre 600 ítems no usados en entrenamiento (12 de ellos con respuesta duplicada en datos de entrenamiento: 7 de pregunta-respuesta y 5 de definiciones).

| Prueba | Antes | Después | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026: médico oriental + farmacéutico oriental | 74,3 % | 69,8 % | -4,4 |
| KMMLU-Pro-2026: médico oriental | 67,8 % | 65,2 % | -2,5 |
| KMMLU-Pro-2026: farmacéutico oriental | 81,7 % | 75,1 % | -6,6 |
| KMMLU-Pro-2026: médico | 82,7 % | 83,5 % | +0,8 |
| KMMLU-Pro-2026: farmacéutico | 79,8 % | 78,5 % | -1,3 |
| F1: pregunta-respuesta sobre literatura oriental | 18,7 | 39,5 | +20,7 |
| F1: traducción de textos clásicos | 34,3 | 75,7 | +41,4 |
| F1: definición de términos | 13,2 | 25,1 | +11,8 |
| F1: composición de prescripciones | 14,8 | 36,6 | +21,9 |
| F1: indicaciones | 16,8 | 22,3 | +5,4 |
| F1: sinónimos de materia médica | 23,1 | 52,8 | +29,7 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base completo: no disponible en la información proporcionada. El adaptador LoRA en sí ocupa 0,1 GB en el repositorio.
- GPU recomendadas: no disponibles. Dado que el modelo base es un MoE de 26B de parámetros totales y 4B activos, el despliegue requeriría hardware de clase A100, H100 o equivalente; no se confirma en la información disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el formato es PEFT (safetensors), lo que exige cargar el adaptador junto con el modelo base. No consta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables (adaptadores LoRA especializados en medicina tradicional coreana sobre modelos abiertos de gran tamaño).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora | Adaptador LoRA sobre `google/gemma-4-26B-A4B-it` (37,17 M pesos LoRA) | No disponible | KMMLU-Pro-2026: 65,2–83,5 % según subconjunto; F1 por carácter: 22,3–75,7 según tarea | Apache 2.0 (uso declarado solo investigación no comercial) | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso médico: el autor advierte explícitamente que el modelo no debe emplearse para diagnóstico, prescripción ni ninguna decisión médica real porque puede presentar información falsa con apariencia de hecho.
- Restricción de licencia estricta: aunque el repositorio declara Excel-2.0 no debe confundirse: la model card indica uso exclusivamente de investigación no comercial. Revisar la compatibilidad con la licencia del modelo base antes de cualquier despliegue comercial.
- Degradación del conocimiento médico general: KMMLU-Pro-2026 cae en las subcategorías de médico oriental (-2,5 %), farmacéutico oriental (-6,6 %) y farmacéutico (-1,3 %); solo mejora ligeramente en la subcategoría de médicos (+0,8 %).
- Sesgo de sobreajuste: los F1 por carácter de 39,5 en pregunta-respuesta y 75,7 en traducción son modestos y reflejan la dificultad de la tarea y el tamaño relativamente pequeño del corpus (32.000 ejemplos), por lo que no deben interpretarse como precisión clínica.
- Fuga de datos: 12 de los 600 ítems de evaluación tienen respuestas duplicadas en los datos de entrenamiento (7 de pregunta-respuesta y 5 de definiciones), lo que puede inflar ligeramente las métricas.
- Contexto limitado en entrenamiento: los ejemplos se limitan a 768 tokens, aunque la longitud de contexto efectiva del adaptador no se especifica.
- Idioma: solo coreano; no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinación en textos clásicos: la model card advierte de que el modelo puede responder con contenido incorrecto como si fuera cierto.
- El repositorio no proporciona la model card completa del modelo base ni la mayor parte de sus especificaciones (parámetros activos, cuantizaciones, contexto), lo que dificulta una evaluación técnica completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jonpark0/gemma-4-26B-A4B-it-korean-medicine-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Papers, blogs, repositorios y demos adicionales: no disponible en la información proporcionada.
