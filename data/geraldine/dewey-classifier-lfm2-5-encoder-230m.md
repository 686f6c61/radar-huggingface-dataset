# Geraldine/dewey-classifier-lfm2-5-encoder-230m

## Resumen

Dewey classifier es un modelo de clasificación de texto derivado de LiquidAI/LFM2.5-Encoder-230M, un encoder bidireccional de 230 millones de parámetros. Lo desarrolla el usuario Geraldine y su función es asignar a una tesis doctoral francesa una de las 100 clases de la taxonomía Dewey (clasificación decimal de materias). El modelo resuelve un problema concreto de biblioteconomía: la asignación automática de materia a partir de la disciplina, el título y el resumen de un documento.

El modelo se ha afinado sobre tesis doctorales francesas publicadas entre 1985 y 2025, procedentes de un espejo en Zenodo de thèses.fr. La entrada es una concatenación de tres campos (disciplina, título y resumen) y la salida es una distribución softmax de 100 clases, lo que permite tanto predicción de etiqueta única mediante argmax como salidas multi-etiqueta mediante top-k o umbral. El resumen se trunca a 384 tokens.

Es relevante para equipos que gestionan repositorios documentales o bibliotecas digitales en francés y necesitan una clasificación temática automática, con un rendimiento medido de 0,8309 de accuracy en test y 0,9835 de top-5. La licencia Apache 2.0 facilita su integración en producción sin restricciones comerciales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (Lfm2Bidirectional) + mean pooling + cabeza Linear(1024, 100) |
| Parametros totales | 230M (encoder base) + cabeza de clasificación de 1024x100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la inferencia trunca a 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | francés (entrenado sobre tesis francesas); el título y el resumen admiten respaldo en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuerpo del modelo y módulos de la cabeza en modules.safetensors) |

## Arquitectura y entrenamiento

El modelo reutiliza el cuerpo del encoder LFM2.5-Encoder-230M de LiquidAI, que es un transformer bidireccional con representación oculta de 1024 dimensiones. Sobre ese cuerpo se aplica mean pooling de los tokens no-pad y una cabeza lineal de 1024 a 100 clases. La inferencia requiere cargar el cuerpo con AutoModel y los pesos de la cabeza desde modules.safetensors, tal como detalla la model card.

El entrenamiento se realizó sobre tesis doctorales francesas de 1985 a 2025, descartando filas sin etiqueta o sin título y conservando filas sin resumen o sin disciplina. Para las clases raras se aplicaron aumentaciones sintéticas dentro de la misma clase (objetivo de 1200 ejemplos por clase, máximo de 70 000 ejemplos totales) mediante word-dropout del título y recombinación de resúmenes de la misma clase. No se documenta en la información disponible el uso de RLHF ni DPO; se trata de un fine-tuning supervisado de clasificación con una única semilla.

## Capacidades

- Clasificación de texto en 100 clases Dewey, con salida softmax de 100 vías.
- Predicción de etiqueta única mediante argmax y salida multi-etiqueta mediante top-k o umbral.
- Procesamiento de entradas compuestas por disciplina, título y resumen, con tolerancia a campos ausentes (marcador [NO_DISCIPLINE] y filas solo con título y disciplina).
- Respaldo multilingüe en título y resumen cuando falta la versión francesa.
- No dispone de generación de texto, razonamiento libre, código, matemáticas, visión ni audio.
- No documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al francés como idioma principal de entrenamiento.

## Casos de uso

- Asignación automática de materia en bibliotecas digitales: el modelo recibe disciplina, título y resumen de una tesis y devuelve la clase Dewey más probable, lo que permite poblar metadatos de materia sin intervención manual en repositorios como thèses.fr.
- Triaje de depósitos en repositorios institucionales: al ingerir una tesis nueva, el clasificador propone una clase Dewey y el personal de biblioteca solo valida o corrige, reduciendo el tiempo de catalogación.
- Enriquecimiento de registros OAI-PMH: integrado en un pipeline de recolección, el modelo añade la etiqueta Dewey a registros que llegan sin materia, usando el campo oai.0 como referencia de la taxonomía.
- Búsqueda facetada por materia: las etiquetas generadas alimentan filtros de materia en el buscador del repositorio, mejorando la navegación temática sobre corpus de tesis.
- Detección de desbalance temático: al clasificar un corpus completo, la distribución de las 100 clases permite analizar qué disciplinas están infrarrepresentadas en un fondo documental.
- Clasificación multi-etiqueta exploratoria: usando top-k o umbrales sobre la softmax, se pueden asignar varias materias a tesis interdisciplinares, algo útil en tesis que combinan, por ejemplo, física y biología.
- Control de calidad de metadatos: comparar la clase predicha con la clase Dewey declarada por el autor permite detectar errores de catalogación y priorizar revisiones.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado, según la model card:

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,8309 |
| Top-5 accuracy | 0,9835 |
| Macro-F1 | 0,8375 |
| Weighted-F1 | 0,8300 |
| Micro-F1 | 0,8309 |
| Mejor macro-F1 de validación durante entrenamiento | 0,8374 |

No se han publicado comparaciones con otros modelos de clasificación Dewey en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para el encoder de 230M más la cabeza; en fp16, aproximadamente 0,5 GB. No se documentan cuantizaciones específicas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son suficientes y quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con trust_remote_code para el cuerpo del encoder; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de clasificación con cabeza personalizada.
- Latencia y throughput: no disponibles en la información proporcionada; con 384 tokens de entrada y 230M de parámetros, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación Dewey en la documentación proporcionada. Como referencia del modelo base, se puede comparar con el propio encoder sin afinar:

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dewey classifier (este modelo) | 230M + cabeza | Clasificación en 100 clases Dewey | truncado a 384 tokens | Apache 2.0 | Hugging Face |
| LiquidAI/LFM2.5-Encoder-230M | 230M | Encoder general | no disponible | no disponible en la información | Hugging Face |
| Clasificadores Dewey alternativos | no disponible | Clasificación Dewey | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre 100 clases Dewey, con una distribución de cola larga; las clases poco frecuentes tienen peor rendimiento.
- Los resúmenes se truncan a 384 tokens, por lo que tesis con resúmenes largos pierden información.
- Entrenado con una única semilla; el macro-F1 en test es la señal más fiable y no hay validación cruzada.
- El idioma principal es el francés; el respaldo a títulos o resúmenes en otros idiomas puede degradar la precisión.
- Riesgo de alucinación de etiqueta: al ser un clasificador, siempre devuelve una distribución sobre 100 clases, incluso ante entradas fuera de dominio; conviene aplicar umbrales de confianza.
- Sesgos potenciales derivados del corpus de tesis francesas de 1985 a 2025 y de las aumentaciones sintéticas en clases raras.
- Las filas sin disciplina se marcan con [NO_DISCIPLINE], lo que puede sesgar la predicción en esos casos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base LiquidAI/LFM2.5-Encoder-230M antes de desplegar.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geraldine/dewey-classifier-lfm2-5-encoder-230m
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-230M
- thèses.fr: https://theses.fr
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web realizada.
