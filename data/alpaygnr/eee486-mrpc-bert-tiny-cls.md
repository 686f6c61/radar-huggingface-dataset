# alpaygnr/eee486-mrpc-bert-tiny-cls

## Resumen

eee486-mrpc-bert-tiny-cls es un checkpoint de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de google/bert_uncased_L-2_H-128_A-2, el modelo BERT Tiny de Google, sobre el subconjunto MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. Lo desarrolla el usuario de Hugging Face alpaygnr, presumiblemente en el contexto de un trabajo académico (el identificador "eee486" sugiere un curso universitario), y su propósito es determinar si un par de frases en inglés son paráfrasis (etiqueta 1) o no (etiqueta 0).

El modelo es deliberadamente minúsculo: 4.386.178 parámetros totales, 2 capas de encoder, dimensión oculta de 128 y 2 cabezas de atención, según la configuración del BERT Tiny original. Esta escala lo hace apto para entornos con recursos muy limitados, prototipado rápido o experimentos educativos, pero no para tareas de producción que requieran alta precisión.

La relevancia actual es limitada: se trata de un checkpoint de nicho, con cero descargas en el momento de la consulta, sin licencia declarada y con métricas procedentes de una única semilla. Resulta útil como referencia de línea base (baseline) de bajo coste para detección de paráfrasis y como ejemplo de ajuste fino de BERT Tiny sobre GLUE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (2 capas, 128 dimensiones ocultas, 2 cabezas de atención) con cabeza de clasificación de secuencias |
| Parametros totales | 4.386.178 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens (longitud máxima de entrada usada en el ajuste fino); la arquitectura base admite hasta 512 |
| Tipos de cuantizacion | No disponible (no se especifican en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/bert_uncased_L-2_H-128_A-2, un BERT Tiny con tokenizador WordPiece sin distinción de mayúsculas, 2 capas de encoder, dimensión oculta de 128 y 2 cabezas de atención. Sobre el encoder se añade la cabeza estándar de clasificación de secuencias de BERT (BertForSequenceClassification) con dos etiquetas de salida. La entrada se compone de un par de frases separadas por el token especial correspondiente y truncadas a 96 tokens.

El ajuste fino se realizó sobre los 3.668 pares de entrenamiento de MRPC (dataset nyu-mll/glue), con los siguientes hiperparámetros: tasa de aprendizaje 0,0002, longitud máxima de entrada 96, dropout de la cabeza 0,30, tamaño de lote 32, 3 épocas, optimizador AdamW con tasa de aprendizaje constante y semilla aleatoria 42. No se menciona en la model card el uso de RLHF, DPO ni ninguna innovación técnica adicional; es un ajuste fino supervisado convencional.

## Capacidades

- Clasificación de pares de frases en inglés: devuelve etiqueta 1 (paráfrasis) o etiqueta 0 (no paráfrasis).
- Detección de similitud semántica a nivel de oración, limitada a la tarea MRPC.
- Procesamiento de entradas de hasta 96 tokens con truncación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.
- Capacidad multilingüe nula: solo inglés.
- No es un modelo generativo; no produce texto libre.

## Casos de uso

- Línea base para detección de paráfrasis: sirve como referencia de bajo coste en experimentos académicos sobre MRPC, permitiendo comparar mejoras de modelos mayores contra un punto de partida de 4,4 millones de parámetros.
- Filtrado de duplicados semánticos en corpus pequeños: dado un par de frases cortas en inglés, el modelo puede señalar candidatos a duplicado antes de una revisión manual, aunque su precisión del 72,64 % en test exige validación humana.
- Prototipado educativo: útil en cursos de procesamiento del lenguaje natural para ilustrar el flujo completo de ajuste fino de BERT sobre GLUE con recursos mínimos.
- Clasificación en dispositivos con restricciones severas: sus 4,4 millones de parámetros permiten ejecución en CPU o en microcontroladores con memoria muy limitada, siempre que la tarea sea exactamente la detección de paráfrasis en inglés.
- Preetiquetado en anotación humana: puede generar etiquetas preliminares sobre pares de frases para que anotadores las revisen, reduciendo el coste inicial de una campaña de anotación.
- Pruebas de infraestructura de despliegue: por su tamaño reducido, es adecuado para validar pipelines de inferencia (carga de safetensors, tokenización con BertTokenizerFast, servicio HTTP) antes de migrar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| MRPC (validación) | Exactitud | 310/408 (75,98 %) |
| MRPC (test retenido) | Exactitud | 1253/1725 (72,64 %) |

Los resultados proceden de una única semilla (42) y no se han publicado comparaciones con otros modelos en la información disponible. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (fp32), dado el tamaño de 4,4 millones de parámetros y el reducido vocabulario efectivo del tokenizador BERT Tiny.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona sin problemas en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060 o superiores, y también en CPU.
- Opciones de despliegue: transformers (PyTorch) con BertForSequenceClassification y BertTokenizerFast; exportación a ONNX; llama.cpp y Ollama no son aplicables al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en CPU para lotes pequeños, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eee486-mrpc-bert-tiny-cls | 4,39 M | 96 tokens (ajuste) | Clasificación de paráfrasis MRPC | No disponible | Hugging Face |
| google/bert_uncased_L-2_H-128_A-2 | 4,39 M | 512 tokens | Modelo base sin ajuste | Apache 2.0 (según el modelo original de Google) | Hugging Face |
| BERT-base ajustado a MRPC | ~110 M | 512 tokens | Clasificación de paráfrasis MRPC | Apache 2.0 (según el modelo original de Google) | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Exactitud modesta: 72,64 % en test retenido, insuficiente para decisiones automatizadas sin supervisión humana.
- Métricas obtenidas con una sola semilla (42), sin intervalos de confianza ni validación cruzada; la variabilidad real es desconocida.
- Solo inglés y solo la tarea MRPC; no generaliza a otros dominios ni idiomas.
- Ventana efectiva de 96 tokens: pares de frases más largos se truncan, lo que puede degradar la clasificación.
- Riesgo de sesgos heredados del corpus MRPC y del modelo base BERT Tiny, no evaluado en la model card.
- Licencia no declarada: no queda claro si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Cero descargas y un único like en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- No es un modelo generativo: no debe emplearse para tareas de generación de texto, resumen o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpaygnr/eee486-mrpc-bert-tiny-cls
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Dataset GLUE (MRPC): https://huggingface.co/datasets/nyu-mll/glue
