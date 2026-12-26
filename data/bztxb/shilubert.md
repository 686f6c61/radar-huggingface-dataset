# bztxb/shiluBERT

## Resumen

shiluBERT es un modelo de clasificación multi-etiqueta de texto en chino clásico, especializado en documentos de las dinastías Ming y Qing (los llamados «实录», *shilu*). Lo publica el usuario bztxb en Hugging Face como un fine-tuning del modelo Jihuai/bert-ancient-chinese, con un preentrenamiento adicional sobre corpus públicos orientado al dominio de los *shilu*. El resultado es un encoder BERT-base de 115,5 millones de parámetros que asigna etiquetas temáticas a fragmentos de texto histórico.

El modelo resuelve un problema concreto de humanidades digitales: la clasificación automática y escalable de corpus históricos extensos (el autor reporta unos 270.000 ejemplos de entrenamiento procedentes de los *Veritable Records of the Joseon Dynasty*). Es relevante para proyectos de investigación que necesitan procesar decenas de miles de entradas de archivo sin anotación manual, y para pipelines de recuperación de información histórica.

Al ser un modelo de encoder con licencia Apache 2.0 y pesos en safetensors, su integración en producción es sencilla mediante la librería `transformers`. No es un modelo generativo: no produce texto ni mantiene conversaciones, sino etiquetas de clasificación. El repo ocupa 0,5 GB y, en la fecha de consulta, acumula 4 descargas y 0 «likes», por lo que su adopción pública es todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder Transformer) |
| Parametros totales | 115.534.274 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización genérica de `transformers`) |
| Idiomas soportados | no disponible (el preentrenamiento base es de chino clásico; el modelo card solo describe uso sobre textos históricos en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es un BERT estándar de configuración *base* (115,5 millones de parámetros), heredado de Jihuai/bert-ancient-chinese, un modelo preentrenado sobre chino antiguo. Sobre esa base, el autor indica un paso intermedio de preentrenamiento con corpus públicos para obtener el modelo orientado a *shilu* que da nombre al proyecto.

La cabeza de clasificación se entrenó como tarea de clasificación multi-etiqueta con aproximadamente 270.000 muestras extraídas de los *Veritable Records of the Joseon Dynasty* (sillok.history.go.kr). La model card no detalla hiperparámetros, número de épocas, esquema de etiquetado, número de clases, ni si hubo técnicas como MLM adicional, destilación o ajuste con datos sintéticos. Tampoco se especifica la composición exacta del corpus de preentrenamiento intermedio.

## Capacidades

- Clasificación multi-etiqueta de textos históricos en chino clásico pertenecientes a los *shilu* de las dinastías Ming y Qing.
- Inferencia sobre pasajes individuales; el modelo devuelve un vector de probabilidades por etiqueta, no texto generado.
- Capacidad de procesar grandes volúmenes de documentos (el autor reporta 270.000 ejemplos de entrenamiento), pensada para anotación masiva.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, function calling ni modo agente.
- No tiene capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe: no disponible; el modelo está orientado a chino clásico y no se documentan otros idiomas.
- No ofrece modo *thinking* ni etiquetas think.

## Casos de uso

- Clasificación temática de archivos históricos: aplicar el modelo sobre fragmentos de los *shilu* para asignar etiquetas temáticas y facilitar búsquedas estructuradas en corpus de decenas de miles de entradas.
- Enriquecimiento de catálogos digitales: procesos de anotación automática en bibliotecas y proyectos de humanidades digitales que requieren clasificar documentos sin revisión manual inicial.
- Filtrado previo en pipelines de recuperación: usar las etiquetas como metadatos para filtrar candidatos antes de aplicar búsqueda vectorial o semántica.
- Investigación histórica cuantitativa: análisis estadístico de la distribución de temas a lo largo del tiempo a partir de las etiquetas inferidas.
- Construcción de datasets etiquetados: generar conjuntos de entrenamiento preliminares para otros modelos de clasificación histórica, que luego se revisan y corrigen manualmente.
- Integración en motores de búsqueda documental: exponer las etiquetas como facetas en interfaces de consulta de archivos digitales.
- Análisis de fuentes primarias en proyectos de historia económica y social: clasificar menciones a instituciones, eventos o entidades para estudios de frecuencia.

## Benchmarks y rendimiento

Los datos reportados por el autor en la model card son:

| Metrica | Valor |
|---|---|
| Sample F1 | 0.7209 |
| Sample Precision | 0.7527 |
| Sample Recall | 0.7306 |
| LRAP | 0.8048 |
| Hamming Loss | 0.0070 |

No se han publicado resultados de benchmarks comparativos con otros modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP32: aproximadamente 0,46 GB solo para pesos (115,5 M × 4 bytes), más activaciones; en la práctica, entre 1 y 2 GB según el tamaño del lote.
- FP16/BF16: en torno a 0,23 GB de pesos, con uso total típico por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe ampliamente en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o incluso en CPU, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con PyTorch, ONNX Runtime, y exportación a formatos de inferencia estándar. No se documenta soporte específico de vLLM, llama.cpp o Ollama (son modelos orientados a generación y no aplican directamente a encoders BERT).
- Latencia y throughput: no disponibles. Al ser un modelo pequeño, se esperan tiempos de inferencia del orden de milisegundos por muestra en GPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| bztxb/shiluBERT | BERT base | 115,5 M | no disponible | Apache 2.0 | Fine-tuning de Jihuai/bert-ancient-chinese; clasificación multi-etiqueta de *shilu* |
| Jihuai/bert-ancient-chinese | BERT base | no disponible (mismo backbone esperado) | no disponible | no disponible | Modelo base sobre chino clásico; no es clasificador de *shilu* |
| bert-base-chinese | BERT base | 110 M | 512 | Apache 2.0 | Modelo general de chino moderno; no adaptado a chino clásico ni a dominio *shilu* |

La comparación con bert-base-chinese es orientativa: el modelo base de shiluBERT está preentrenado en chino antiguo, lo que suele mejorar el rendimiento en textos históricos frente a modelos de chino moderno, aunque no se dispone de comparativas numéricas publicadas para confirmarlo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El modelo se entrenó con corpus histórico, por lo que puede heredar sesgos de anotación del dataset de origen (los *Veritable Records of the Joseon Dynasty*).
- Riesgo de alucinación: limitado, al ser un clasificador y no generar texto; el riesgo se traslada a etiquetas incorrectas en fragmentos ambiguos.
- Limitaciones de idioma y contexto: orientado a chino clásico de los *shilu*; no se ha validado para chino moderno ni para otros idiomas. La longitud de contexto no está documentada (por defecto, se espera 512 tokens por ser BERT base, pero no está confirmado en la ficha).
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; el autor no indica restricciones adicionales. No obstante, conviene revisar la licencia del modelo base (Jihuai/bert-ancient-chinese) para confirmar compatibilidad.
- Caveats de producción: la adopción pública es muy limitada (4 descargas, 0 «likes»), el repo está en alemán/inglés/chino según la ficha del Hub, la documentación no detalla el esquema de etiquetas ni el número de clases, lo que dificulta su integración sin consultar el Space o el autor. No se ha verificado el rendimiento fuera del conjunto de evaluación original.
- No se documenta cómo tratar textos fuera del dominio *shilu* (por ejemplo, documentos de otras dinastías o géneros históricos).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/bztxb/shiluBERT
- Modelo base: https://huggingface.co/Jihuai/bert-ancient-chinese
- Space de demostración: https://huggingface.co/spaces/bztxb/shiluInfer
- Fuente de datos (Veritable Records of the Joseon Dynasty): https://sillok.history.go.kr
