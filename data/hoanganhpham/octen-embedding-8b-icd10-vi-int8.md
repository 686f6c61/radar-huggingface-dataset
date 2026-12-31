# hoanganhpham/octen-embedding-8b-icd10-vi-int8

## Resumen

Octen-Embedding-8B para recuperación de códigos ICD-10 es una versión cuantizada a int8 de un modelo de embeddings de 8.000 millones de parámetros, desarrollado por el usuario hoanganhpham sobre la base del modelo Octen/Octen-Embedding-8B. Está diseñado para una tarea muy concreta: dado un texto de diagnóstico clínico (habitualmente en vietnamita, a menudo con varios diagnósticos en la misma consulta), recuperar el código ICD-10 cuyo título o descripción coincida. El modelo es un fine-tune LoRA fusionado en los pesos base, por lo que funciona como un modelo autónomo.

La relevancia principal reside en el escenario de codificación médica automatizada en vietnamita, un idioma con escaso soporte en modelos de embeddings especializados. La cuantización int8 de las 252 capas lineales (91,8% de los parámetros) reduce el tamaño del repositorio a unos 8,2 GB frente a los 15 GB del modelo sin cuantizar, manteniendo los embeddings y las capas de normalización en bf16. Emite embeddings de 4096 dimensiones obtenidos por pooling del último token y normalización L2, con relleno a la izquierda.

El modelo sigue un planteamiento asimétrico de codificación: las consultas llevan una instrucción prefijo y los documentos un prefijo "- ". La evaluación sobre un conjunto de prueba de 157 textos de diagnóstico reales con 202 pares (caso, código) frente a 15.844 códigos ICD-10 muestra un top-1 int8 del 46,0% y un top-100 del 98,0%. Se trata de un asistente de recuperación de candidatos, no de un sistema de decisión de codificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), encoder de embeddings con pooling del último token |
| Parametros totales | No disponible de forma verificada (el autor indica que el modelo base tiene ~8B y "uncuantized 15 GB"; el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 con bitsandbytes (LLM.int8) en 252 capas lineales; embeddings y normalización en bf16 |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño de repo 8,2 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA del modelo Octen/Octen-Embedding-8B, que a su vez deriva de Qwen/Qwen3-Embedding-8B. El adaptador LoRA se fusionó en los pesos base y determinadas capas se cuantizaron posteriormente a int8 (LLM.int8) mediante bitsandbytes. Los embeddings y las capas de normalización permanecen en bf16. La configuración de 8 bits se guarda en `config.json`.

El entrenamiento LoRA empleó rango 16, alpha 32, sobre las proyecciones de atención y MLP, con una tasa de aprendizaje de 2e-5, temperatura de 0,05, tamaño de lote de 96 con GradCache y 120 pasos. La función de pérdida fue una InfoNCE multi-positivo con negativos en el lote, negativos minados y negativos de la misma familia, más una penalización KL (peso 0,5) hacia el ranking del modelo base para conservar lo que el modelo original ya ordenaba bien. Los datos de entrenamiento incluyeron títulos de códigos ICD-10 en vietnamita e inglés, formulaciones sintéticas de diagnósticos, consultas sintéticas con múltiples diagnósticos y filas que mapeaban títulos de categoría sin especificar a códigos inespecíficos. No se usó texto real de pacientes para entrenar.

## Capacidades

- Generación de embeddings de texto para recuperación y similitud semántica (pipeline `sentence-similarity`).
- Recuperación de códigos ICD-10 a partir de texto de diagnóstico corto, principalmente en vietnamita.
- Soporte de consultas con múltiples diagnósticos en una misma consulta.
- Codificación asimétrica: consultas con instrucción prefijo y documentos con prefijo `"- "`.
- Multilingüe limitado a vietnamita e inglés (los documentos ICD-10 se incluyen en ambos idiomas).
- Embeddings de 4096 dimensiones, normalizados L2, con pooling del último token y relleno a la izquierda.
- Carga mediante `transformers` (requiere GPU CUDA y `bitsandbytes`) y compatibilidad declarada con text-embeddings-inference y `endpoints_compatible`.
- No incluye capacidades de generación de texto, razonamiento autónomo, tool calling ni visión.

## Casos de uso

- Asistencia a la codificación clínica en hospitales vietnamitas: dado un diagnóstico escrito por el médico, el modelo recupera los códigos ICD-10 candidatos para que un codificador cualificado confirme. Adecuado por su especialización en abreviaturas clínicas vietnamitas.
- Búsqueda semántica sobre catálogos de códigos ICD-10: indexar los 15.844 códigos con sus descripciones (prefijo `"- "`) y consultar con textos de diagnóstico, aprovechando el rendimiento top-50/100 (que supera el 94%).
- Normalización de registros históricos: mapear descripciones libres de diagnósticos de registros antiguos a códigos estandarizados para análisis de salud pública o facturación.
- Soporte a sistemas de facturación y reclamaciones: autocompletar códigos probable a partir de notas de alta, con revisión humana obligatoria.
- Preprocesado de informes médicos para NLP sanitario: generar embeddings que alimenten búsquedas y agrupaciones de diagnósticos en bases de datos clínicas.
- Enrutado de casos a categorías diagnósticas: cuando una consulta contiene varios diagnósticos, recuperar candidatos por familia (los negativos de misma familia en el entrenamiento ayudan a separar códigos cercanos).
- Búsqueda cruzada entre documentación clínica bilingüe: combinar descripciones en inglés y vietnamita en el mismo índice de códigos.

## Benchmarks y rendimiento

Evaluación sobre un conjunto retenido de 157 textos de diagnóstico reales con 202 pares (caso, código) etiquetados, recuperando sobre 15.844 códigos ICD-10. Un par cuenta como encontrado si el código correcto está en el top-k.

| Modelo | top 1 | top 5 | top 10 | top 50 | top 100 |
|---|---|---|---|---|---|
| Octen-Embedding-8B (base) | – | – | – | 90,1% | 95,0% |
| Este fine-tune, bf16 | 44,1% | 78,7% | 87,1% | 95,0% | 97,0% |
| Este fine-tune, int8 | 46,0% | 77,7% | 85,1% | 94,6% | 98,0% |

El autor advierte de que el conjunto de evaluación es pequeño: un par equivale aproximadamente a medio punto porcentual, por lo que diferencias de uno o dos pares entre filas están dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repositorio ocupa 8,2 GB en safetensors (int8), de modo que la carga de pesos ronda ese tamaño más el sobrecoste de activaciones y del pool de contexto (no indicado). El modelo sin cuantizar son ~15 GB según el autor.
- GPU recomendadas: GPU con CUDA y soporte de `bitsandbytes`. No se indica una GPU concreta en la información disponible; por tamaño de pesos conviene una GPU con VRAM abundante (por ejemplo, A100/H100 para producción y tarjetas de gama alta de consumo para pruebas, aunque esto no está confirmado con cifras).
- Cabe en GPU de consumo: no disponible con certeza; 8,2 GB de pesos int8 sugiere que puede caber en tarjetas de consumo modernas de 16 GB o más, pero no se aporta una cifra verificada.
- Opciones de despliegue: `transformers` con `device_map` en GPU; compatibilidad declarada con text-embeddings-inference y `endpoints_compatible`; la cuantización bitsandbytes requiere rutas específicas (no está confirmado soporte en llama.cpp, Ollama o vLLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hoanganhpham/octen-embedding-8b-icd10-vi-int8 (este) | ~8B base, int8 | no disponible | top-1 46,0%, top-100 98,0% (202 pares) | Apache-2.0 | Hugging Face |
| Octen/Octen-Embedding-8B | ~8B base | no disponible | top-50 90,1%, top-100 95,0% (sin fine-tune ICD-10) | no disponible | Hugging Face |
| Qwen/Qwen3-Embedding-8B (modelo abuelo) | ~8B | no disponible | no disponible | no disponible | Hugging Face |

Los dos modelos comparables aparecen en la model card como base y como origen; no se dispone de sus fichas detalladas ni de benchmarks de ICD-10 propios, por lo que la comparación se limita a los datos citados en la evaluación de este repositorio.

## Limitaciones y advertencias

- Entrenado y evaluado sobre abreviaturas clínicas vietnamitas; otros idiomas y sistemas de codificación no están probados.
- El checkpoint proviene de parte de una época de entrenamiento, por lo que no todos los códigos ICD-10 se han visto como positivos durante el entrenamiento.
- Es un sistema de recuperación de códigos candidatos, no un sistema de decisión de codificación; los resultados deben ser revisados por un codificador cualificado.
- El conjunto de evaluación es pequeño (157 textos, 202 pares): las diferencias de pocos pares no son significativas.
- Requiere GPU CUDA y `bitsandbytes`; no se documenta una ruta de ejecución en CPU.
- Riesgo de confusión entre códigos de la misma familia, incluso con los negativos de misma familia usados en el entrenamiento.
- El recuento de parámetros y el tamaño real de pesos no están verificados; el dato de 8B procede de la denominación del modelo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base y del modelo abuelo (que no se detallan en la información disponible).
- No se ha documentado el comportamiento con texto de pacientes reales ni su robustez ante errores tipográficos, abreviaturas no vistas o diagnósticos fuera de vocabulario.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoanganhpham/octen-embedding-8b-icd10-vi-int8
- Modelo base: https://huggingface.co/Octen/Octen-Embedding-8B
- Modelo abuelo (Qwen3-Embedding-8B): https://huggingface.co/Qwen/Qwen3-Embedding-8B
