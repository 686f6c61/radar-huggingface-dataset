# knowledgator/gliformer-0.8b-v1.5

## Resumen

GLiFormer 0.8B v1.5 es un modelo de extracción de información y clasificación desarrollado por Knowledgator, construido sobre el encoder bidireccional de Qwen3.5-0.8B. A diferencia de los modelos generativos convencionales, GLiFormer emplea un único encoder compartido que lee el texto junto con la especificación de la tarea (tipos de entidad, etiquetas de clase, esquemas de registro) y produce las salidas mediante cabezas ligeras especializadas. Esto permite definir etiquetas y esquemas en tiempo de inferencia sin reentrenamiento.

El modelo resuelve el problema de la fragmentación en pipelines de extracción de información: en lugar de desplegar modelos separados para NER, clasificación, extracción de relaciones y parsing estructurado, un solo checkpoint cubre todas esas tareas y puede ejecutar varias en una sola pasada. El backbone tiene 853M parámetros y el checkpoint completo con las cabezas de tarea alcanza 1.29B parámetros.

Es relevante porque combina la flexibilidad de esquemas dinámicos con un tamaño contenido (5.2 GB en el repositorio) y licencia Apache 2.0, lo que facilita su integración en producción. El checkpoint también incluye cabezas de clasificación de imágenes y detección de objetos, aunque la documentación disponible cubre únicamente las tareas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (Qwen3.5) con cabezas de tarea ligeras |
| Parametros totales | 1.29B (853M backbone + cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de 5.2 GB, libreria gliformer) |

## Arquitectura y entrenamiento

GLiFormer se organiza en torno a un encoder compartido que procesa conjuntamente el texto de entrada y la especificación de la tarea. Sobre ese encoder se montan cabezas ligeras que producen distintos tipos de salida: entidades nombradas con offsets de caracteres, etiquetas de clasificación (simples o agrupadas), relaciones conjuntas entidad-relación, registros estructurados con campos tipados (texto, clase categórica, fecha, número), campos calculados mediante pequeños programas aritméticos sobre números leídos del texto, ediciones de texto y embeddings. El backbone es el encoder bidireccional de Qwen3.5-0.8B, y el checkpoint parte de `knowledgator/gliformer-omni-0.8b-post`.

La innovación principal es la definición de esquemas en tiempo de inferencia: los tipos de entidad, las etiquetas de clase, los tipos de relación y los esquemas de registro se pasan como argumentos, de modo que el modelo no requiere reentrenamiento para nuevas taxonomías. Los esquemas pueden expresarse como diccionarios o como modelos Pydantic anidados, con validación opcional de salida. Los campos marcados como calculados se resuelven con un programa que opera sobre los números extraídos (copia, suma, resta, multiplicación, división). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas (NER) con etiquetas definidas en inferencia, devolviendo texto, etiqueta, offsets de inicio y fin, y puntuación de confianza.
- Clasificación de texto con etiquetas arbitrarias, incluyendo grupos de etiquetas nombrados (por ejemplo, sentimiento y temática en una sola llamada).
- Extracción conjunta de relaciones entidad-relación, especificando tipos de entidad y tipos de relación por grupo.
- Extracción estructurada de registros con campos de texto, clase categórica (selección entre opciones dadas, simple o múltiple), fecha y número.
- Soporte de esquemas anidados multinivel mediante modelos Pydantic, con validación de salida opcional.
- Campos calculados: cómputo aritmético sobre números presentes en el texto (suma, resta, multiplicación, división, copia).
- Extracción de embeddings de texto y ediciones de texto (según la descripción de la familia GLiFormer).
- Ejecución de varias tareas en una sola pasada sobre el mismo texto.
- Procesamiento por lotes (`batch_size`) para extracción masiva.
- El checkpoint incluye cabezas de clasificación de imágenes y detección de objetos, aunque no se documenta su uso.
- No se documenta soporte de tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Extracción de entidades en documentos legales o financieros: se definen los tipos de entidad relevantes (partes, importes, fechas, jurisdicciones) en tiempo de inferencia y el modelo devuelve las menciones con offsets, lo que permite resaltarlas en un visor sin reentrenar.
- Enrutado y clasificación de tickets de soporte: con etiquetas agrupadas (categoría y prioridad) se clasifica cada ticket en una sola llamada, y con extracción estructurada se obtienen campos como cliente, categoría y fecha de apertura.
- Construcción de registros estructurados desde texto libre: usando esquemas Pydantic anidados se extraen jerarquías como empresa-departamento-empleado directamente desde descripciones narrativas, con validación de tipos.
- Análisis financiero automatizado: los campos calculados permiten obtener variaciones (por ejemplo, crecimiento de ingresos entre dos ejercicios) leyendo los importes del texto y aplicando la operación aritmética indicada.
- Extracción de relaciones para grafos de conocimiento: la extracción conjunta de relaciones permite poblar un grafo con pares cabeza-relación-cola (por ejemplo, persona-trabaja_en-organización) sin definir un esquema fijo de antemano.
- Normalización y enriquecimiento de datos en pipelines ETL: el modelo puede procesar lotes de textos con `batch_size` y devolver registros tipados listos para insertar en una base de datos, reduciendo la necesidad de reglas manuales.
- Anonimización o etiquetado previo: la detección de entidades con offsets de caracteres facilita localizar y enmascarar datos personales en flujos de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1.29B parámetros totales, en FP16 se requieren aproximadamente 2.6 GB solo para pesos, más memoria para activaciones y cabezas de tarea.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPU de consumo con suficiente VRAM.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en FP16, aunque no se confirma en la documentación.
- Opciones de despliegue: la librería oficial `gliformer` (instalable con `pip install gliformer -U` o desde el repositorio de GitHub) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiFormer 0.8B v1.5 | 1.29B (853M backbone) | no disponible | NER, clasificación, relaciones, estructurado, cálculo, embeddings | apache-2.0 | Hugging Face, librería gliformer |
| Modelos NER dedicados (tipo BERT-base) | ~110M | ~512 tokens | NER y clasificación con etiquetas fijas | variable | Hugging Face |
| LLMs generativos pequeños con salida estructurada | variable | variable | Extracción vía prompting | variable | Hugging Face, APIs |

La comparativa concreta con alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente a modelos NER dedicados es la definición de etiquetas y esquemas en inferencia sin reentrenamiento y la cobertura de múltiples tareas en un solo checkpoint.

## Limitaciones y advertencias

- Solo se declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- No se especifica la longitud máxima de contexto, lo que impide planificar el truncado de documentos largos con precisión.
- Al ser un modelo de extracción y no generativo, puede fallar en textos ambiguos o con entidades solapadas; no se documentan tasas de alucinación.
- Los campos calculados dependen de que los números se lean correctamente del texto; errores en la extracción numérica se propagan al resultado del cálculo.
- El uso de las cabezas de imagen y detección de objetos no está documentado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-0.8B.
- No se documentan sesgos conocidos ni evaluaciones de robustez; conviene validar en el dominio objetivo antes de producción.
- La librería `gliformer` es específica del ecosistema del autor; la integración con stacks de inferencia estándar no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knowledgator/gliformer-0.8b-v1.5
- Repositorio GitHub de GLiFormer: https://github.com/Knowledgator/GLiFormer
- Documentación de GLiFormer: https://docs.knowledgator.com/docs/frameworks/gliformer/
- Blog de presentación: https://knowledgator.com/blog/system-one-model
- API Extract-It: https://platform.knowledgator.com/inference/extract-it
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
