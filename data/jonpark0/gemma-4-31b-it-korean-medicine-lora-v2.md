# jonpark0/gemma-4-31B-it-korean-medicine-lora-v2

## Resumen

`jonpark0/gemma-4-31B-it-korean-medicine-lora-v2` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-31B-it` para tareas de medicina tradicional coreana (hanuihak). Lo publica jonpark0 (Yeochoon Park) y su objetivo es especializar un LLM multimodal abierto en terminología, textos clásicos, formulaciones y farmacopea de la medicina coreana, un dominio con vocabulario técnico muy específico y poco cubierto por los modelos generalistas.

El adaptador se ha entrenado sobre 44.244 registros (300 reservados para validación interna) procedentes de servicios de datos públicos del Instituto de Medicina Coreana de Corea del Sur, del portal de datos públicos y de ontologías abiertas bajo Apache 2.0. El resultado se distribuye como pesos LoRA en safetensors de aproximadamente 1 GB, separados del modelo base de 31.000 millones de parámetros.

Su relevancia radica en que mezcla ajuste por parámetros eficiente (r=32, alpha=32, 244,8 millones de pesos LoRA) con un dominio altamente especializado y una evaluación propia sobre 810 preguntas no vistas, donde el adaptador mejora de forma notable la F1 en tareas de recuperación terminológica (por ejemplo, +45,2 puntos en traducción de textos clásicos y +67,2 en propiedades de materias medicinales) sin degradar gravemente los benchmarks médicos generales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal `google/gemma-4-31B-it`; se entrenan solo las capas lineales de atención y MLP del modelo de lenguaje |
| Parámetros totales | Modelo base de 31.000 millones; LoRA de 244.858.880 parámetros repartidos en 410 capas |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el entrenamiento se hizo con máximo 1.024 tokens por ejemplo) |
| Tipos de cuantización | No disponible (los pesos LoRA se distribuyen en safetensors; las cuantizaciones dependen del modelo base que se use) |
| Idiomas soportados | Coreano (`ko`), según la metadata del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it`, un transformer multimodal con codificadores de imagen y audio. Sin embargo, el LoRA solo entrena las capas lineales de atención y MLP del modelo de lenguaje, y no incluye pesos en los codificadores de imagen ni de audio. La configuración de LoRA es r=32, alpha=32, dropout 0,05, learning rate 1e-4 con scheduler cosine, batch de 16 y secuencia máxima de 1.024 tokens, durante 1 epoch. El adaptador altera 410 capas y suma 244.858.880 parámetros entrenables.

El conjunto de datos v2 está compuesto por 15.298 pares de preguntas y respuestas extraídos de los servicios de información de textos clásicos del Instituto de Medicina Coreana (Corea del Sur), 5.414 traducciones, 1.085 resúmenes de capítulos, 7.962 registros de composición e indicaciones de formulaciones, 3.581 términos de síntomas, 1.461 materias medicinales y 9.443 entradas de definiciones, composiciones, indicaciones y sinónimos de hierbas de una ontología abierta bajo Apache 2.0. El total declarado es de 44.244 registros, de los cuales 300 se reservaron para comprobación durante el entrenamiento. Respecto de la v1, se eliminaron del entrenamiento las variantes y combinaciones de fórmulas evaluadas en el test, y las preguntas de examen no se usaron en el entrenamiento.

No se menciona el uso de RLHF, DPO ni técnicas como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto especializado en terminología de medicina tradicional coreana.
- Traducción y comprensión de textos clásicos de hanuihak.
- Respuesta a preguntas sobre formulaciones, composición de remedios e indicaciones.
- Consulta de propiedades de materias medicinales (sabor, naturaleza, meridiano, sinónimos).
- Identificación y normalización de términos de síntomas.
- Capacidad de procesamiento multilingüe limitada: el repositorio declara únicamente coreano (`ko`).
- Soporte del modelo base (no garantizado tras el ajuste LoRA): al estar construido sobre un modelo multimodal, podría exponer selección de herramientas y razonamiento de varios pasos, pero la información disponible no lo confirma.
- Al tratarse de un adaptador PEFT sobre un modelo 31B, se comporta como un LLM generalista al que se le añade conocimiento terminológico de dominio.

## Casos de uso

- Apoyo a la búsqueda terminológica en bases de datos de medicina tradicional coreana: el adaptador mejora la coincidencia con definiciones y sinónimos de ingredientes (F1 de 14,4 a 40,8 en sinónimos de materias medicinales), por lo que resulta útil para normalizar y enlazar consultas a ontologías y catálogos internos.
- Asistente para investigación y estudio de textos clásicos: la F1 en traducción de textos clásicos pasa de 38,6 a 83,8, lo que lo convierte en un apoyo para la traducción y el resumen de fuentes históricas coreanas.
- Indexación y recuperación de formulaciones clásicas: la F1 en composición de formulaciones sube de 15,5 a 46,2, también en formulaciones de libros de texto (de 19,2 a 55,3), útil para sistemas de consulta de recetarios y farmacopea.
- Documentación técnica de productos medicinales: el adaptador mejora notablemente la respuesta sobre sabor, naturaleza y meridiano de materias medicinales (F1 de 18,9 a 86,1 y de 6,2 a 51,2 en términos de síntomas), lo que permite extraer información estructurada de fichas de producto.
- Educación y materiales didácticos en hanuihak: sirve para generar preguntas y respuestas guiadas sobre definiciones e indicaciones, con la ventaja de la mejora de F1 en estas tareas (de 14,0 a 33,7 en definiciones de términos y de 15,5 a 46,2 en composición de formulaciones).
- Pipelines de extracción de información en publicaciones sobre medicina coreana: el modelo puede utilizarse para resaltar entidades y construir resúmenes de capítulos, aunque su uso en producción requiere validación humana.
- Investigación sobre ajuste por parámetros eficiente en dominios de baja representación: la publicación incluye una comparación de siete modelos y dos versiones de datos que puede servir de referencia metodológica.

## Benchmarks y rendimiento

Resultados en `KMMLU-Pro-2026` (objetivo: preguntas de opción múltiple; la model card indica que los valores antes del entrenamiento y de la v1 son mediciones anteriores):

| Examen | Antes del entrenamiento | Tras v1 | Tras v2 | Diferencia v2 − antes |
|---|---|---|---|---|
| Médico de hanuihak + farmacéutico de herboristería | 79,3% | 77,8% | 78,9% | −0,4 |
| Médico de hanuihak | 72,5% | 69,6% | 71,0% | −1,4 |
| Farmacéutico de herboristería | 87,1% | 87,1% | 88,0% | +0,8 |
| Médico | 91,7% | 90,2% | 88,7% | −3,0 |
| Farmacéutico | 87,4% | 87,1% | 87,1% | −0,3 |

Resultados en 810 preguntas no vistas (F1 a nivel de carácter, sobre 100; la model card advierte de que no son comparables con los valores publicados para la v1):

| Tarea | Ítems | Antes del entrenamiento | Tras v2 | Diferencia |
|---|---|---|---|---|
| Definición de términos | 74 | 14,0 | 33,7 | +19,7 |
| Indicaciones | 76 | 16,1 | 23,4 | +7,3 |
| Sinónimos de materias medicinales | 77 | 24,6 | 57,4 | +32,8 |
| Composición de formulaciones | 73 | 15,5 | 46,2 | +30,8 |
| Preguntas sobre textos de hanuihak | 200 | 19,3 | 40,7 | +21,4 |
| Traducción de textos clásicos | 100 | 38,6 | 83,8 | +45,2 |
| Composición de formulaciones de libros de texto | 60 | 19,2 | 55,3 | +36,1 |
| Indicaciones de formulaciones de libros de texto | 60 | 15,0 | 44,1 | +29,1 |
| Sabor y naturaleza de materias medicinales | 30 | 18,9 | 86,1 | +67,2 |
| Sinónimos de materias medicinales | 30 | 14,4 | 40,8 | +26,4 |
| Términos de síntomas | 30 | 6,2 | 51,2 | +45,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, el modelo base de 31.000 millones de parámetros requiere en torno a 60-65 GB en bf16/fp16, entre 18 y 20 GB en cuantización de 4 bits y aproximadamente 15-20 GB en cuantizaciones de 3-4 bits; el adaptador LoRA añade unos pocos cientos de MB. La información disponible no incluye mediciones de memoria.
- GPU recomendadas: no disponibles de forma específica para este adaptador. Para el modelo base de 31B en precisión completa se suelen requerir A100 de 80 GB, H100 o 2 x A100 de 40 GB; con cuantización de 4 bits cabría en RTX 4090 (24 GB) o RTX 6000 Ada.
- GPU de consumo: no confirmado; con cuantizaciones agresivas podría caber en RTX 3090/4090 de 24 GB, pero no hay mediciones públicas para esta variante.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con `google/gemma-4-31B-it`. Las opciones estándar son vLLM, TGI, llama.cpp (con conversión a GGUF del modelo base y fusión de LoRA) y Ollama (solo si se fusiona el adaptador con el modelo base). La información disponible no ofrece soporte específico declarado para cada uno de estos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jonpark0/gemma-4-31B-it-korean-medicine-lora-v2` | 31.000 M (base) + 244,9 M LoRA | No disponible | F1 media relevante en dominio, con mejoras de +19 a +67 puntos en 11 tareas | Apache 2.0 | Hugging Face, 24 descargas, 1 like |
| `google/gemma-4-31B-it` (modelo base) | 31.000 M | No disponible | Puntuaciones base reflejadas en la tabla de KMMLU-Pro-2026 | Apache 2.0 | Hugging Face |
| Versión v1 del mismo adaptador | 31.000 M + LoRA v1 | No disponible | Menores ganancias en el conjunto de 810 ítems; la model card advierte de que las evaluaciones no son comparables directamente | Apache 2.0 | Hugging Face (colección `한의학 LoRA`) |

No se identifican en la información disponible otros adaptadores LoRA públicos especializados en medicina tradicional coreana con los que hacer una comparación directa.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el adaptador no debe usarse para decisiones médicas reales (diagnóstico o prescripción) porque puede presentar información incorrecta como si fuera verdadera.
- El modelo declara ser solo para investigación no comercial, aunque la etiqueta de licencia del repositorio es Apache 2.0; esta contradicción debe verificarse antes de un uso comercial. La licencia del modelo base `google/gemma-4-31B-it` debe cumplirse adicionalmente.
- Los modelos entrenados en un único dominio tienden a degradar capacidades fuera del mismo; las cifras de KMMLU-Pro-2026 muestran descensos de hasta 3,0 puntos en el examen de médico.
- El repositorio ha sido creado en 2026-12-29 y actualizado muy recientemente (2026-12-30), con 24 descargas y 1 like: la validación por parte de la comunidad es todavía muy baja.
- La información disponible no documenta sesgos específicos, pero un corpus de dominio tan concreto puede presentar un sesgo hacia literatura clásica y herbal tradicional en detrimento de la terminología médica moderna.
- Riesgo de alucinación en dosis, indicaciones y contraindicaciones, coherente con la advertencia de la model card.
- Idiomas soportados limitados a coreano (`ko`).
- No se informan datos sobre cuantizaciones, longitud de contexto real tras el ajuste ni mediciones de latencia, por lo que el uso en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/gemma-4-31B-it-korean-medicine-lora-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset `jonpark0/korean-medicine-sft-ko`: https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko
- Colección de LoRA de hanuihak: https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25782961
- DOI: 10.5281/zenodo.25782961
