# Hassan-touayouch/chunkpoint-small

## Resumen

chunkpoint-small es un modelo de token classification basado en mmBERT-small (140,6 millones de parámetros) especializado en detectar puntos de corte naturales en texto: finales de párrafo y finales de sección o tema. Lo desarrolla Hassan-touayouch y su propósito es segmentar documentos largos en fragmentos coherentes para pipelines de RAG y recuperación de información, sustituyendo heurísticas de corte por caracteres o tokens fijos.

El modelo lee únicamente las palabras del texto, por lo que funciona incluso en entradas sin saltos de línea ni puntuación, como transcripciones o PDF mal extraídos. Está disponible en transformers y además distribuye una versión int8 en ONNX que se ejecuta en CPU con la misma precisión que el modelo en punto flotante. Su relevancia radica en que ofrece una mejora sustancial en F1 de corte (0,825 de media en diez idiomas frente a 0,675 de SaT-12l) y en Recall@5 (0,943 en XQuAD) con un coste de 38 ms de GPU por cada 1.000 tokens.

La arquitectura es ModernBERT, la ventana de contexto efectiva durante el entrenamiento llega a 4.096 tokens y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repo ocupa 1,3 GB y soporta diez idiomas (inglés, francés, alemán, español, italiano, portugués, neerlandés, árabe, chino y japonés).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base mmBERT-small) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con ventanas de hasta 4.096 tokens |
| Tipos de cuantizacion | int8 (ONNX incluido en el repo) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, ar, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |
| Tarea | token-classification (etiquetas: none, paragraph, section) |
| Modelo base | jhu-clsp/mmBERT-small (MIT) |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT con licencia MIT, y se afina como cabecera de token classification con tres etiquetas por token: `none`, `paragraph` (el párrafo termina tras ese token) y `section` (fin de sección o tema). El ajuste se hizo en dos fases: una época sobre secuencias de 1.024 tokens y después 3.000 pasos sobre secuencias de hasta 4.096 tokens, con pérdida de entropía cruzada ponderada.

El corpus de entrenamiento consta de 300.000 ventanas (30.000 por idioma) extraídas de Wikipedia (CC-BY-SA 3.0, GFDL), FineWeb-2 y FineWeb-Edu (ODC-By 1.0). Las etiquetas se derivan de los saltos de línea y encabezados originales. El 30 % de las ventanas están alteradas: sin puntuación ni mayúsculas, con ruido tipo PDF o sin encabezados, para aumentar la robustez en entradas degradadas. El dataset no se publica por contener datos personales, pero los scripts de reconstrucción están en el repositorio.

La inferencia con transformers devuelve una etiqueta por token; el umbral recomendado para cortar es `1 - P(none) > 0,8`, elegido sobre el conjunto de validación. Los archivos ONNX requieren `input_ids` y `attention_mask` con padding a múltiplo de 64 tokens, algo que la librería `chunkpoint` gestiona automáticamente.

## Capacidades

- Detección de finales de párrafo y de sección o tema para segmentación de texto largo.
- Generación de etiquetas por token para construir cortes adaptativos al contenido.
- Funciona sobre texto sin saltos de línea, sin puntuación y sin mayúsculas (caso de PDF mal extraídos y transcripciones).
- Compatibilidad con Markdown y HTML a través de la librería `chunkpoint`.
- Soporte multilingüe en diez idiomas, incluidos árabe, chino y japonés.
- Despliegue en ONNX int8 sobre CPU con precisión equivalente al modelo en punto flotante.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio; su única salida es la clasificación token a token.

## Casos de uso

- Segmentación para RAG: dividir documentos legales (F1 de 0,821 en el conjunto out-of-domain de legal) en fragmentos coherentes antes de indexarlos, mejorando la recuperación frente a cortes fijos o recursivos.
- Procesamiento de transcripciones: segmentar actas de reuniones o entrevistas sin puntuación, un caso duro donde el modelo mantiene F1 0,679.
- Limpieza de PDF: trocear texto extraído con ruido y sin estructura y recuperar agrupaciones por párrafos.
- Pipelines de búsqueda multilingüe: un mismo modelo sirve para inglés, español, árabe o japonés, útil en despliegues multiidioma sin mantener diez splitters distintos.
- Procesado por lotes en CPU: la versión ONNX int8 permite ejecutar la segmentación en servidores sin GPU manteniendo F1 0,830 frente a 0,831.
- Preparación de datasets de evaluación: separar en secciones temáticas documentos largos antes de extraer pares pregunta-respuesta o tus propias tareas de QA.
- Chunking de Markdown y HTML en generadores de documentación o bases de conocimiento internas.

## Benchmarks y rendimiento

Métricas de F1 de corte con tolerancia de 3 tokens (media en los 10 idiomas), Recall@5 sobre XQuAD (en, de, es, ar, zh) con fragmentos de máximo 256 tokens y latencia en GPU (ms por 1.000 tokens):

| Metodo | F1, test | F1, out of domain | Recall@5 | GPU ms / 1k tokens |
|---|---|---|---|---|
| chunkpoint-small | 0,825 | 0,736 | 0,943 | 38 |
| SaT-12l (wtpsplit) | 0,675 | 0,646 | 0,934 | 104 |
| fine-chunker | 0,478 | 0,431 | 0,926 | 386 |
| Chonky mmBERT-small | 0,443 | 0,437 | 0,928 | 97 |
| Semantic (Chonkie) | 0,319 | 0,277 | 0,926 | 13 |
| Fixed, 256 tokens | 0,040 | 0,040 | 0,909 | 6 |
| Recursive, 1.000 caracteres | 0,040 | 0,041 | 0,899 | 4 |

F1 de chunkpoint-small por idioma en el conjunto de test:

| en | fr | de | es | it | pt | nl | ar | zh | ja |
|---|---|---|---|---|---|---|---|---|---|
| 0,802 | 0,862 | 0,806 | 0,833 | 0,822 | 0,822 | 0,787 | 0,859 | 0,831 | 0,823 |

F1 en conjuntos out-of-domain:

| Conjunto | news | transcript | legal | markdown |
|---|---|---|---|---|
| F1 | 0,779 | 0,679 | 0,821 | 0,666 |

La variante int8 ONNX obtiene F1 0,830 frente a 0,831 del modelo original en 300 ventanas de test. Con fragmentos de máximo 128 tokens, SaT-12l (0,929) y fine-chunker (0,927) superan el Recall@5 de chunkpoint-small (0,919).

## Requisitos de hardware

- Inferencia en punto flotante: 140,6 millones de parámetros, unos 560 MB en fp32 y aproximadamente 280 MB en fp16. Cabe holgadamente en cualquier GPU consumer con 2 GB o más de VRAM.
- Variante ONNX int8: unos 140 MB, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier RTX con 4 GB o más, además de T4, L4, A10, A100 y H100. En el caso consumer, RTX 3050, RTX 3060 o superiores son suficientes.
- Despliegue: librería `chunkpoint` (backend transformers u ONNX), `transformers` directamente, ONNX Runtime; también es compatible con `endpoints_compatible` en el Hub. No hay paquetes GGUF publicados para llama.cpp ni Ollama.
- Rendimiento publicado: 38 ms de GPU por cada 1.000 tokens en el modelo original; la latencia en CPU con la variante ONNX int8 no está detallada en la información disponible.
- La ejecución ONNX exige padding a múltiplo de 64 tokens, gestionado por la librería.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | F1 (test) | F1 (OOD) | Recall@5 | GPU ms / 1k tokens |
|---|---|---|---|---|---|---|---|---|
| chunkpoint-small | ModernBERT fine-tuned | 140,6 M | 10 idiomas | Apache 2.0 | 0,825 | 0,736 | 0,943 | 38 |
| SaT-12l (wtpsplit) | Segmentador de cortes | no disponible | multilingüe | no disponible | 0,675 | 0,646 | 0,934 | 104 |
| fine-chunker | Segmentador | no disponible | no disponible | no disponible | 0,478 | 0,431 | 0,926 | 386 |
| Chonky mmBERT-small | Chunker semántico | based on mmBERT-small | no disponible | no disponible | 0,443 | 0,437 | 0,928 | 97 |
| Semantic (Chonkie) | Chunker semántico | no disponible | no disponible | no disponible | 0,319 | 0,277 | 0,926 | 13 |

Los datos de parametría y licencia de los modelos comparados no aparecen en la información disponible; los valores de F1, Recall@5 y latencia son los publicados en la model card de chunkpoint-small.

## Limitaciones y advertencias

- El conjunto de test proviene de las mismas fuentes que el entrenamiento, por lo que la comparación más justa es la de out-of-domain (F1 0,736).
- Con fragmentos de máximo 128 tokens, SaT-12l y fine-chunker obtienen mejor Recall@5 (0,929 y 0,927 frente a 0,919).
- Las transcripciones sin puntuación y el Markdown crudo son las entradas más difíciles (F1 0,679 y 0,666).
- No se han probado idiomas fuera de la lista admitida.
- Las rupturas de tema no están anotadas por humanos; las etiquetas de `section` derivan de encabezados originales y pueden no reflejar la estructura semántica del lector.
- El dataset de entrenamiento no es público por contener datos personales; la reproducibilidad depende de los scripts del repositorio.
- El modelo base mmBERT-small tiene licencia MIT y el modelo publicado Apache 2.0, por lo que el uso comercial está permitido sin restricciones específicas conocidas.
- Al tratarse de un modelo de token classification, cualquier salida debe pasarse por un umbral: `1 - P(none) > 0,8` es el recomendado por el autor sobre validación. Ajustarlo mal degrada la calidad del chunking.
- Para uso en ONNX, olvidar el padding a múltiplo de 64 tokens provoca errores de inferencia.
- El modelo no genera texto ni ofrece ningún control sobre el contenido: solo marca puntos de corte. No debe emplearse para tareas de comprensión o generación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hassan-touayouch/chunkpoint-small
- Librería y código: https://github.com/Touayouch/chunkpoint
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
