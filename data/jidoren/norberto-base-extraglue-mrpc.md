# jidoren/NorBERTo-base-extraglue-mrpc

## Resumen

`NorBERTo-base-extraglue-mrpc` es un modelo de clasificación de pares de frases en portugués (detección de paráfrasis) obtenido por ajuste fino de `Itau-Unibanco/NorBERTo-base`, un encoder ModernBERT preentrenado en portugués. Lo publica el usuario de Hugging Face jidoren (Victor Hugo Bitencourt) y se distribuye con licencia MIT.

El modelo resuelve una tarea binaria concreta: decidir si dos textos en portugués expresan el mismo contenido semántico (`PARAPHRASE`) o no (`NOT_PARAPHRASE`). Se entrenó sobre la configuración `mrpc_pt-BR` del conjunto `PORTULAN/extraglue`, la adaptación al portugués brasileño del corpus MRPC de GLUE, y declara 0,8504 de accuracy y 0,8902 de F1 en el split de test.

Su relevancia es acotada pero práctica: es un checkpoint pequeño (149,6 millones de parámetros, 1,8 GB en el repositorio), con interfaz estándar de `transformers` y compatible con Text Embeddings Inference y endpoints de Hugging Face, lo que permite desplegarlo como servicio de clasificación de pares sin infraestructura pesada. No es un modelo generativo: no produce texto ni admite tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de clasificación de secuencias |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ModernBERT soporta ventanas largas, pero la card no declara el valor efectivo) |
| Tipos de cuantizacion | No disponible (solo se documenta entrenamiento en fp16; el repo contiene safetensors sin variantes GGUF/ONNX) |
| Idiomas soportados | Portugues (`pt`, segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Itau-Unibanco/NorBERTo-base`, un ModernBERT preentrenado en portugués, y le añade una cabeza de clasificación de secuencias para la tarea de parafraseo. ModernBERT sustituye la posición absoluta por codificaciones rotatorias (RoPE), alterna capas de atención local y global y emplea implementaciones optimizadas de atención, lo que reduce el coste de inferencia frente a un BERT clásico del mismo tamaño.

El ajuste fino se realizó sobre `PORTULAN/extraglue`, subconjunto `mrpc_pt-BR`, durante 3 épocas con batch de entrenamiento y de evaluación de 32, precisión fp16, estrategia de evaluación y guardado cada 50 pasos tomando el checkpoint 200, 2 workers de DataLoader y el resto de hiperparámetros por defecto de la API `Trainer` de Transformers. El hardware empleado fue una NVIDIA L4 en Google Colab. No se documenta ningún tipo de alineación por preferencias (RLHF o DPO) ni datos de entrenamiento adicionales más allá del citado corpus.

## Capacidades

- Clasificación binaria de pares de frases en portugués: paráfrasis (`PARAPHRASE`) frente a no paráfrasis (`NOT_PARAPHRASE`).
- Puntuación de similitud semántica derivada de la probabilidad de la clase `PARAPHRASE`.
- Entrada de dos segmentos de texto mediante `text` y `text_pair` en la API de `pipeline`.
- Formato de salida con etiqueta y `score` por par.
- Compatible con `transformers`, Text Embeddings Inference y endpoints de Hugging Face.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Detección de duplicados en catálogos de noticias: comparar titulares o entradillas para agrupar piezas que cubren el mismo hecho, usando la probabilidad de `PARAPHRASE` como umbral configurable.
- Deduplicación de preguntas frecuentes: emparejar consultas de usuarios con entradas existentes de una base de conocimiento antes de crear una nueva, aprovechando que el modelo evalúa pares cortos con coste bajo.
- Enrutado de incidencias en soporte: comprobar si el mensaje entrante reformula un ticket conocido y reutilizar su categoría, reduciendo trabajo de triaje manual.
- Control de calidad de traducciones: verificar que la frase traducida mantiene el contenido de la original en flujos de revisión en portugués.
- Agrupación de eslóganes y materiales de marketing: detectar variantes casi idénticas de una misma creatividad antes de su publicación.
- Normalización de formularios: identificar cuando dos respuestas de texto libre en encuestas expresan lo mismo, útil en procesos de posprocesado de datos.
- Construcción de datasets de pares: filtrar automáticamente candidatos negativos en la generación de datos sintéticos para entrenar modelos de similitud semántica.

## Benchmarks y rendimiento

Los datos provienen del `model-index` de la model card y no estan verificados por Hugging Face (`verified: false`).

| Dataset | Config / split | Metrica | Valor |
|---|---|---|---|
| PORTULAN ExtraGLUE MRPC (PT-BR) | mrpc_pt-BR / test | Accuracy | 0,8504 |
| PORTULAN ExtraGLUE MRPC (PT-BR) | mrpc_pt-BR / test | F1 | 0,8902 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en fp16 para los 149,6 millones de parámetros, más el overhead de activaciones máximo en fp32 en torno a 0,6-0,7 GB; en la práctica cabe por debajo de 1 GB.
- GPU recomendadas: cualquiera de gama media o superior; el propio autor entrenó en una NVIDIA L4. Funciona sobradamente en T4, A10G, A100, H100, RTX 3090 y RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), y también en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), endpoints de Hugging Face, y exportación manual a ONNX si se necesita. El tag `endpoints_compatible` indica compatibilidad con los endpoints gestionados de Hugging Face.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni de pares por segundo.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| `jidoren/NorBERTo-base-extraglue-mrpc` | Clasificacion de pares (parafrasis, PT-BR) | 149,6 M | No disponible | Accuracy 0,8504 / F1 0,8902 (ExtraGLUE MRPC pt-BR) | MIT |
| `Itau-Unibanco/NorBERTo-base` | Encoder preentrenado en portugues | Similar al base | No disponible | Modelo base, sin fine-tune especifico | No disponible |
| Otras alternativas de clasificacion de pares en portugues (p. ej. ajustes de BERTimbau sobre MRPC) | Clasificacion de pares | En torno a 110 M | No disponible | No disponible en la informacion proporcionada | No disponible |

No hay en la informacion disponible cifras de los modelos alternativos que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El modelo esta ajustado a un unico conjunto y una unica tarea; su comportamiento fuera de pares de frases cortas en portugués brasileño esta sin evaluar.
- Riesgo de sobreajuste al dominio de MRPC (noticias en ingles traducidas al portugués): la precision puede caer en textos tecnicos, juridicos o con jerga.
- Umbral de decision: la card muestra un ejemplo con `score` cercano a 0,51 para un par no parafraseado, lo que indica que el umbral por defecto de 0,5 puede ser fragil; conviene calibrar sobre datos propios.
- No declara metricas por variante de portugués (europeo frente a brasileño); la configuracion de entrenamiento es `mrpc_pt-BR`.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Los resultados de benchmark no estan verificados por la plataforma y corresponden a un unico checkpoint (200) seleccionado en funcion de la metrica de evaluacion; no hay estudio de varianza entre semillas.
- El modelo no genera texto y no debe usarse para razonamiento abierto ni para tareas de question answering generativo.
- No se documentan sesgos ni una evaluacion especifica de robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jidoren/NorBERTo-base-extraglue-mrpc
- Modelo base: https://huggingface.co/Itau-Unibanco/NorBERTo-base
- Dataset: https://huggingface.co/datasets/PORTULAN/extraglue
- Graficas de perdida y metricas (model card): https://cdn-uploads.huggingface.co/production/uploads/69a716eb49a0eabcfbdba7a9/cuoFJYNE1LGTn6ICqQkm_.png, https://cdn-uploads.huggingface.co/production/uploads/69a716eb49a0eabcfbdba7a9/Ttxl8gdlgLe4S1RuQtdTZ.png, https://cdn-uploads.huggingface.co/production/uploads/69a716eb49a0eabcfbdba7a9/OuZnSy7bpfkLCR7ziABhq.png
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
