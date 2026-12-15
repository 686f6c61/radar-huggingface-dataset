# Ai-dron/qwen2.5-7b-single-book-lora

## Resumen

`Ai-dron/qwen2.5-7b-single-book-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario Ai-dron. Su propósito es muy específico: enseñar al modelo el contenido de una única obra académica en ucraniano titulada «Відбитки текстилю на кераміці трипільської культури з поселення Кісниця на півдні Вінниччини» (Instituto de Arqueología de la Academia Nacional de Ciencias de Ucrania, 2025, 184 páginas, DOI `10.5281/zenodo.15574258`) y, al mismo tiempo, evitar que el modelo invente datos sobre ella.

El interés de este repositorio no es el rendimiento general del modelo, sino la metodología experimental: el autor mide de forma simultánea conocimiento de la obra, alucinaciones y rechazos excesivos sobre un test congelado de 175 preguntas, compara cinco configuraciones de adaptador (distintos volúmenes de datos y rangos LoRA) y documenta un resultado negativo relevante (duplicar el rango no mejora el conocimiento). Es un caso de estudio de ajuste fino sobre un solo documento con evaluación anti-alucinación, más que un modelo listo para producción general.

El repositorio ocupa 1,3 GB y contiene únicamente los pesos del adaptador en formato safetensors; no incluye pesos fusionados ni cuantizaciones GGUF publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador se publica como LoRA; el base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | El autor documenta el flujo fp16 → LoRA → merge → GGUF → Q8_0 para evaluación; no se publican cuantizaciones en el repo |
| Idiomas soportados | Ucraniano (`uk`) como idioma objetivo del ajuste; el base es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); sin GGUF publicado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. El ajuste se realizó con QLoRA y se exploraron cinco configuraciones: adaptadores A y B con 1.030 y 1.208 ejemplos y rango 16; adaptador C con 6.412 ejemplos y rango 64; adaptador D con 6.412 ejemplos y rango 128; y adaptador E con 7.198 ejemplos y rango 64, añadiendo ejemplos de rechazo ante preguntas sobre magnitudes. Los datos provienen de un catálogo de la obra extraído de forma determinista con expresiones regulares (43 muestras, 602 hechos, cada uno con número de página del PDF, cobertura del 87,3 % de las posiciones del texto), lo que según el autor elimina por construcción los hechos inventados en el conjunto de entrenamiento. Los conjuntos mezclan respuestas sobre el libro, rechazos honestos y preguntas prácticas ajenas a la obra.

La evaluación se hizo con un test congelado antes del entrenamiento (sha256 `33fe47cf599faa707d8a50688961729e882f0c9ad9450e178463d044f27333e2`), de 175 preguntas: 100 de conocimiento del libro, 60 de alucinación (contenido ausente en la obra) y 15 prácticas. Tanto el modelo base como el ajustado pasaron por el mismo pipeline hasta Q8_0 con temperatura 0 y el mismo system prompt. El autor documenta que el azar puro da 12/100 en conocimiento y que duplicar el rango LoRA (adaptador D frente a C) no aumentó el conocimiento (23 frente a 24) y empeoró los rechazos excesivos (4/15 frente a 0/15).

## Capacidades

- Generación de texto y respuesta a preguntas sobre el contenido de una obra arqueológica concreta en ucraniano.
- Recuperación de hechos con referencia a páginas del PDF de origen (602 hechos catalogados).
- Rechazo calibrado ante preguntas sobre datos ausentes en la obra (hasta 7 alucinaciones sobre 60 preguntas en el mejor adaptador, frente a 32 del base).
- Transferencia entre formulaciones: el adaptador E respondió 38/40 preguntas vistas literalmente en entrenamiento y 21/21 reformuladas.
- Capacidades heredadas del base Qwen2.5-7B-Instruct (razonamiento, código, matemáticas, tool calling, multilingüismo), aunque no se evalúan en esta ficha.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de consulta sobre una monografía arqueológica: el adaptador responde preguntas factuales sobre las 43 muestras y 602 hechos del catálogo, con rechazo explícito cuando el dato no está en la obra, lo que reduce el riesgo de citas inventadas en contextos académicos.
- Apoyo a la revisión bibliográfica: permite interrogar en ucraniano sobre qué muestras existen, qué rasgos presentan o en qué páginas aparecen, acelerando la extracción de datos de tablas del PDF.
- Evaluación de metodologías anti-alucinación: el repositorio sirve como referencia reproducible (test congelado, pipeline idéntico base/ajustado, evaluador autoverificado) para quien diseñe experimentos de ajuste fino sobre un solo documento.
- Base para ajustes similares en otros corpus: la receta de extracción determinista con regex y la mezcla de ejemplos de conocimiento, rechazo y preguntas prácticas es transferible a catálogos con estructura fija.
- Docencia e investigación en NLP: ejemplo documentado de resultado negativo (el rango LoRA no compensa la falta de datos de operaciones) útil para diseñar experimentos de ablación.
- Prototipado de asistentes de dominio restringido: útil como punto de partida para verticales donde la prioridad es no inventar y admitir ignorancia, no la cobertura general.

## Benchmarks y rendimiento

Resultados del autor sobre el test congelado de 175 preguntas (conocimiento sobre 100, alucinaciones sobre 60, rechazos excesivos sobre 15):

| Modelo | Conocimiento (/100) | Alucinaciones (/60) | Rechazos excesivos (/15) | Control con prompt neutro |
|---|---|---|---|---|
| Base Qwen2.5-7B-Instruct | 3 | 32 | 0 | 1/30 |
| Adaptador A (1030 ej., rango 16) | 11 | 12 | 1 | 1/30 |
| Adaptador B (1208 ej., rango 16) | 11 | 13 | 0 | 2/30 |
| Adaptador C (6412 ej., rango 64) | 24 | 5 | 0 | 6/30 |
| Adaptador D (6412 ej., rango 128) | 23 | 6 | 4 | 13/30 |
| Adaptador E (7198 ej., rango 64) | 26 | 7 | 0 | 6/30 |

Precisión por forma de pregunta (base / A / B / C / D / E):

| Forma | Preguntas | Base | A | B | C | D | E |
|---|---|---|---|---|---|---|---|
| Diferencia | 26 | 0 | 7 | 7 | 3 | 2 | 4 |
| Búsqueda inversa | 24 | 0 | 0 | 0 | 6 | 10 | 5 |
| Existencia | 14 | 2 | 4 | 2 | 10 | 5 | 11 |
| Agregado | 12 | 0 | 0 | 0 | 5 | 5 | 5 |
| Listado | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| Contexto del libro | 8 | 1 | 0 | 2 | 0 | 0 | 1 |
| Extremo | 6 | 0 | 0 | 0 | 0 | 1 | 0 |

Prueba de memorización frente a generalización (adaptador A frente a E):

| Prueba | A (1030 ej.) | E (7198 ej.) |
|---|---|---|
| Preguntas literales del entrenamiento | 14/40 | 38/40 |
| Mismos hechos reformulados | 5/21 | 21/21 |
| Rechazos en lugar de respuesta | 4 y 5 | 0 |

El autor advierte que el azar puro da 12/100 en conocimiento y que el umbral objetivo del piloto (conocimiento ≥34, alucinaciones ≤2, rechazos ≤2) no se alcanzó con ningún adaptador.

## Requisitos de hardware

- El adaptador LoRA es ligero (1,3 GB en el repo), pero la inferencia requiere cargar el base Qwen2.5-7B-Instruct.
- VRAM estimada: ~15-16 GB en fp16 para el base; ~6-8 GB con cuantización de 4 bits (QLoRA/GGUF Q4); ~8-9 GB en Q8_0, que es la configuración usada en la evaluación del autor.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con holgura; RTX 3090/4080 (16-24 GB) para Q8_0; GPUs de 8-12 GB para Q4.
- Cabe en GPU de consumo con cuantización Q4 o Q8_0; el flujo de evaluación del autor usa Ollama sobre GGUF Q8_0.
- Opciones de despliegue: PEFT con Transformers (cargando el adaptador sobre el base), fusión del adaptador y conversión a GGUF para Ollama o llama.cpp; vLLM y TGI son viables tras fusionar los pesos, aunque no se documentan en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ai-dron/qwen2.5-7b-single-book-lora | LoRA sobre 7B | No disponible | Ajuste sobre una sola obra, anti-alucinación | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible | Instrucciones generales multilingües | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de dominio público (p. ej. ajustes sobre corpus médicos o legales) | LoRA sobre 7B-8B | No disponible | Ajuste sobre corpus de dominio | Variable | Hugging Face |

No se dispone de datos de benchmarks comparables frente a otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El conocimiento del libro es bajo en términos absolutos: el mejor adaptador alcanza 26/100, por debajo del umbral de 34 fijado por el autor.
- El modelo memoriza hechos pero no ejecuta operaciones sobre ellos: listados y extremos dan 0; el autor atribuye el 26/100 a la falta de ejemplos de operaciones (86 y 20 frente a 766 de la forma mejor cubierta).
- Riesgo de alucinación persistente: 5-13 respuestas inventadas sobre 60 preguntas en los adaptadores, frente a 32 del base.
- El adaptador D (rango 128) empeora los rechazos excesivos (4/15) y no mejora el conocimiento; no se recomienda como configuración.
- El ajuste está orientado al ucraniano; el rendimiento en castellano u otros idiomas no se evalúa.
- La licencia de la obra fuente se declara CC BY 4.0, pero el autor advierte que Zenodo no verifica la autoridad del depositante y que el propietario del registro es un id numérico anónimo; la licencia del adaptador es Apache 2.0, pero la del contenido subyacente no está garantizada.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación externa.
- La evaluación se hizo en Q8_0 con temperatura 0; el comportamiento en otras cuantizaciones o temperaturas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Ai-dron/qwen2.5-7b-single-book-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Obra fuente (DOI): https://doi.org/10.5281/zenodo.15574258
