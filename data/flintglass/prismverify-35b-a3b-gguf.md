# flintglass/PrismVerify-35B-A3B-GGUF

## Resumen

PrismVerify-35B-A3B es un modelo especializado en la verificación de fidelidad (groundedness) y detección de alucinaciones en pipelines de generación aumentada por recuperación (RAG). Lo desarrolla flintglass y se distribuye bajo licencia Apache 2.0. Su función no es la generación general de texto, sino la evaluación de si una afirmación (claim) está respaldada por un contexto recuperado, emitiendo un veredicto estructurado en JSON. El repositorio que nos ocupa contiene las cuantizaciones GGUF del modelo base, listas para llama.cpp y Ollama.

La arquitectura es un transformer de tipo mezcla de expertos (MoE) con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que le permite una inferencia rápida pese a su tamaño total. El modelo trabaja con una ventana de contexto de 8K tokens y está orientado a un único idioma, el inglés. Su relevancia actual radica en que aborda uno de los problemas más persistentes de los sistemas RAG en producción: distinguir entre respuestas fieles al contexto, afirmaciones no respaldadas y contradicciones explícitas.

El autor reporta métricas notables para su categoría: un Macro F1 de 0,7930 en un conjunto de cinco benchmarks (+10,19 puntos), un F1 de 0,8048 en RAGTruth (Macro F1 de 0,8522), una mejora de +21,80 puntos en FinQA-OOD y una tasa de JSON válido del 99,93%. El repositorio GGUF acumula 722 descargas y ofrece dos cuantizaciones (Q4_K_M y Q6_K) pensadas para despliegue local y en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 8K tokens |
| Tipos de cuantizacion | Q4_K_M (~21 GB), Q6_K (~28 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 35.500 millones de parámetros totales y alrededor de 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La ventana de contexto es de 8192 tokens, suficiente para pares contexto-afirmación típicos en RAG. El modelo base se distribuye en safetensors y este repositorio ofrece las conversiones GGUF verificadas para llama.cpp y Ollama.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo está entrenado específicamente para la tarea de verificación: recibe un contexto y una afirmación, y devuelve un veredicto estructurado con los campos `verdict` (FAITHFUL, UNSUPPORTED o CONTRADICTION), `hallucinated` (booleano) y `reason` (máximo 30 palabras). La model card menciona el uso de etiquetas think en el formato de prompt, lo que sugiere un modo de razonamiento interno antes de emitir la respuesta.

## Capacidades

- Verificación de fidelidad: compara una afirmación contra un contexto y determina si está respaldada, no respaldada o contradicha.
- Detección de alucinaciones: clasifica binariamente si la afirmación contiene información inventada respecto al contexto.
- Salida estructurada en JSON con tasa de validez reportada del 99,93%.
- Razonamiento acotado mediante etiquetas think antes del veredicto.
- Generación de una justificación breve (hasta 30 palabras) del veredicto emitido.
- Diseñado para integración en pipelines RAG como componente de control de calidad.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni generación general de texto.

## Casos de uso

- Control de calidad en pipelines RAG: el modelo se intercala entre el recuperador y el generador para validar que cada afirmación de la respuesta está respaldada por los documentos recuperados, descartando o marcando las no soportadas antes de mostrarlas al usuario.
- Filtrado de alucinaciones en atención al cliente automatizada: con un contexto de 8K tokens puede procesar fragmentos de documentación de producto y verificar las respuestas generadas, reduciendo el riesgo de información incorrecta en conversaciones multi-turno.
- Auditoría de respuestas en dominios financieros: la mejora reportada de +21,80 puntos en FinQA-OOD lo hace adecuado para verificar afirmaciones sobre cifras, variaciones porcentuales y datos contables extraídos de informes.
- Validación de resúmenes documentales: comprobar que cada frase de un resumen generado tiene correspondencia con el texto fuente, marcando las que introducen información no presente.
- Moderación de contenido generado en producción: como paso de verificación previo a la publicación de contenido automático, detectando contradicciones entre la salida y las fuentes citadas.
- Evaluación offline de sistemas RAG: uso del modelo como juez automático para medir la fidelidad de un conjunto de respuestas generadas por otro modelo, sustituyendo revisiones manuales costosas.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M (~21 GB) permite ejecutar el verificador en una GPU de 24 GB o en Apple Silicon de 32 GB, integrándolo en entornos sin acceso a la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| Macro F1 en 5 benchmarks | 0,7930 (+10,19 pts) |
| RAGTruth F1 | 0,8048 |
| RAGTruth Macro F1 | 0,8522 |
| FinQA-OOD | +21,80 pts |
| JSON válido | 99,93% |

No se han publicado en la información disponible los resultados desglosados por benchmark individual ni las comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: ~21 GB para Q4_K_M y ~28 GB para Q6_K.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB, válida para Q4_K_M), GPUs de 32-48 GB para Q6_K.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M en una RTX 4090 de 24 GB; Q6_K requiere 32-48 GB.
- Apple Silicon: Q4_K_M en 32 GB de memoria unificada; Q6_K en 64 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y Ollama; el repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura MoE con ~3B activos favorece una inferencia rápida, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables de verificación de alucinaciones (por ejemplo, clasificadores especializados o LLM jueces de mayor tamaño) que permitan una comparación rigurosa de parámetros, contexto y rendimiento. Los datos disponibles se limitan a las métricas propias del modelo.

## Limitaciones y advertencias

- Solo soporta inglés; no está validado para otros idiomas.
- Ventana de contexto limitada a 8K tokens, lo que restringe la longitud del contexto y la afirmación que se pueden verificar en una sola pasada.
- Es un modelo especializado: no debe emplearse para generación general de texto, código o tareas conversacionales abiertas.
- Riesgo de alucinación en la propia verificación: aunque orientado a detectarla, el modelo puede clasificar erróneamente afirmaciones ambiguas o que requieran conocimiento externo al contexto.
- La justificación está limitada a 30 palabras, lo que reduce la trazabilidad detallada del veredicto.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a contextos adversarios o prompts de inyección.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y citar la procedencia.
- Las métricas reportadas provienen del autor y no se han verificado de forma independiente en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismVerify-35B-A3B
