# diogocarapito/text-to-icpc2

## Resumen

text-to-icpc2 es un sistema de recuperación (retriever) especializado en la codificación clínica mediante la clasificación ICPC-2, desarrollado por diogocarapito. El modelo resuelve un problema concreto de la atención primaria: transformar texto libre escrito por un médico de familia en una lista de problemas (en portugués europeo o inglés) en un código ICPC-2 estandarizado, cubriendo los 686 códigos de síntoma (componente 1) y diagnóstico (componente 7). No es un modelo generativo, sino un encoder de frases afinado que se combina con un índice kNN sobre las descripciones de los códigos y los ejemplos etiquetados, agregando resultados por código.

Técnicamente se construye sobre `intfloat/multilingual-e5-base`, un transformer encoder de 278 millones de parámetros, afinado con 62.149 filas del dataset `diogocarapito/text-to-icpc2`. La innovación práctica es que el índice kNN admite retroalimentación confirmada sin reentrenar el modelo, lo que permite mejorar el sistema en producción de forma incremental. Es relevante ahora porque demuestra que un enfoque de recuperación ligero supera ampliamente al modelo v1 anterior basado en BERT portugués (0,922 frente a 0,346 en top-1 sobre el mismo conjunto de test).

El modelo está pensado como software de investigación, no como dispositivo médico, y toda sugerencia debe ser validada por el clínico. Su licencia MIT cubre pesos, código y datos sintéticos, aunque las rúbricas ICPC-2 tienen sus propias restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), fine-tuned para sentence-similarity |
| Parametros totales | 278.043.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base e5-base, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | MIT (pesos, código y datos sintéticos); rúbricas ICPC-2 sujetas a términos de WONCA |
| Formato de pesos | safetensors |
| Pipeline | sentence-similarity |
| Modelo base | intfloat/multilingual-e5-base |
| Filas de entrenamiento | 62.149 |
| Tamaño del repo | 2,4 GB |
| Descargas | 40 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa en su variante base, inicializado desde `intfloat/multilingual-e5-base` y afinado para producir embeddings de frases orientados a similitud semántica. El sistema completo no se limita al encoder: combina el modelo de embeddings con un índice kNN construido sobre las descripciones de los códigos ICPC-2 y todos los ejemplos etiquetados, con agregación de resultados por código. Esto convierte la tarea de codificación en un problema de recuperación de vecinos más cercanos en el espacio de embeddings, en lugar de una clasificación generativa.

El entrenamiento utilizó 62.149 filas del dataset `diogocarapito/text-to-icpc2`, que incluye datos sintéticos generados por modelos de la misma familia que después se usaron para construir los conjuntos de evaluación gold. Los conjuntos `gold_dev` y `gold_test` fueron redactados por Claude y verificados (o recodificados o descartados) por un médico de familia, y no se usaron en entrenamiento. El conjunto `val` es una partición por hash de la distribución de entrenamiento. Una característica destacable es que la retroalimentación confirmada puede añadirse al índice kNN sin reentrenar el modelo, lo que facilita el mantenimiento y la mejora continua en producción.

## Capacidades

- Codificación de texto clínico libre a códigos ICPC-2 de síntoma (componente 1) y diagnóstico (componente 7).
- Recuperación de los k códigos más probables con puntuación de similitud asociada (top-k configurable, por ejemplo k=3).
- Soporte bilingüe: portugués europeo e inglés en la misma entrada.
- Manejo de listas de problemas tal como las escribe un médico de familia.
- Actualización incremental del índice kNN con retroalimentación confirmada, sin reentrenamiento.
- No es un modelo generativo: no produce texto libre, solo recupera códigos y puntuaciones.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Codificación automática de listas de problemas en historia clínica electrónica: el sistema recibe el texto libre que el médico escribe en la lista de problemas y devuelve los códigos ICPC-2 candidatos con puntuación, que el clínico confirma o corrige. Es adecuado porque su top-3 alcanza 0,980 en el conjunto gold_test.
- Asistencia a la codificación en atención primaria: integrado en el flujo de consulta, sugiere códigos mientras el médico teclea, reduciendo el tiempo de codificación manual y los errores de clasificación.
- Normalización retrospectiva de registros clínicos: procesar en lote listas de problemas históricas en portugués o inglés para mapearlas a ICPC-2 y habilitar análisis epidemiológicos agregados.
- Investigación en atención primaria: convertir cohortes de texto libre en códigos estandarizados para estudios de prevalencia, comorbilidad o uso de servicios, con la ventaja de un modelo ligero que se ejecuta en CPU.
- Sistemas de ayuda a la decisión clínica: como paso previo de codificación que alimenta reglas o alertas basadas en códigos ICPC-2, con la salvaguarda de que toda sugerencia requiere validación médica.
- Mejora continua con retroalimentación: en un despliegue real, las confirmaciones del clínico se añaden al índice kNN sin reentrenar, de modo que el sistema se adapta al vocabulario local de cada centro.
- Evaluación de calidad de codificación: comparar la codificación humana con las sugerencias del modelo para detectar discrepancias y formar al personal.

## Benchmarks y rendimiento

| split | n | top-1 | top-3 | top-5 | macro-F1 | PT top-1 | EN top-1 |
|---|---|---|---|---|---|---|---|
| gold_dev | 142 | 0,930 | 0,965 | 0,965 | 0,869 | 0,912 | 1,000 |
| gold_test | 460 | 0,922 | 0,980 | 0,985 | 0,879 | 0,925 | 0,907 |
| val | 3.568 | 0,861 | 0,961 | 0,972 | 0,844 | 0,862 | 0,860 |

Como referencia, el modelo v1 de 2024 (`text-to-icpc2-bert-base-portuguese-cased`) obtiene 0,346 de top-1 en el mismo `gold_test` (PT 0,417, EN 0,035).

## Requisitos de hardware

- VRAM estimada para inferencia: un encoder de 278 millones de parámetros en fp16 ocupa aproximadamente 0,6 GB de pesos; con overhead de activaciones y el índice kNN, el consumo es bajo y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 4 GB o más; incluso en CPU es viable por su tamaño.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` y `endpoints_compatible`), y el paquete propio `icpc2[infer]` instalable desde el repositorio de GitHub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 gold_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diogocarapito/text-to-icpc2 | 278 M | no disponible | 0,922 | MIT (rúbricas ICPC-2 con restricciones) | Hugging Face |
| text-to-icpc2-bert-base-portuguese-cased (v1, 2024) | no disponible | no disponible | 0,346 | no disponible | Hugging Face |
| intfloat/multilingual-e5-base (base sin afinar) | 278 M | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros sistemas de codificación ICPC-2 comparables en la información proporcionada.

## Limitaciones y advertencias

- El conjunto gold fue redactado por la misma familia de modelos que generó los datos sintéticos de entrenamiento, por lo que las puntuaciones son probablemente optimistas.
- El conjunto gold fue verificado por un único evaluador, lo que limita la fiabilidad de las métricas.
- Las entradas que mencionan varios problemas a la vez (por ejemplo, "HTA e DM2") reciben un solo código.
- Los códigos de proceso (de -30 a -69) quedan fuera del alcance del modelo.
- No es un dispositivo médico: es software de investigación y toda sugerencia debe ser revisada por el clínico.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de recuperar un código incorrecto, especialmente en textos ambiguos o fuera de la distribución de entrenamiento.
- Cobertura lingüística limitada a portugués europeo e inglés; no se ha validado en otras variantes del portugués ni en otros idiomas.
- Licencia MIT para pesos, código y datos sintéticos, pero las rúbricas ICPC-2 son propiedad de WONCA International Classification Committee y la traducción portuguesa proviene de ACSS (ICPC-2e v4.4); deben comprobarse los términos de WONCA antes de cualquier uso comercial.
- El modelo tiene solo 40 descargas y 0 likes, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diogocarapito/text-to-icpc2
- Dataset de entrenamiento: https://huggingface.co/datasets/diogocarapito/text-to-icpc2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo v1 anterior: https://huggingface.co/diogocarapito/text-to-icpc2-bert-base-portuguese-cased
- Repositorio de código, pipeline de datos y experimentos: https://github.com/diogocarapito/text-to-icpc2 (commit `ab6069d`)
- Demo en vivo: https://text-to-icpc2.com
