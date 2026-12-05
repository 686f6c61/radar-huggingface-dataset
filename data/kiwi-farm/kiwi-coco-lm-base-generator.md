# kiwi-farm/kiwi-coco-lm-base-generator

## Resumen

Kiwi COCO-LM Base Generator es un modelo encoder de tipo ModernBERT desarrollado por kiwi-farm, pensado como generador de ruido dentro del marco de preentrenamiento COCO-LM. Con 79.897.600 parámetros y 6 capas, su función es producir sustituciones de tokens verosímiles que alimentan al discriminador de Kiwi COCO-LM (161M de parámetros, 22 capas) durante el preentrenamiento con Replaced Token Detection y Corrective Language Modeling. No es un modelo de generación de texto libre: es una pieza interna de un pipeline de preentrenamiento.

El modelo parte de answerdotai/ModernBERT-base y aplica un reajuste de vocabulario: elimina tokens multilingües poco frecuentes del vocabulario original y los sustituye por tokens coreanos, manteniendo los pesos heredados. Después realiza preentrenamiento adicional sobre corpus coreano e inglés con la metodología COCO-LM, lo que le permite manejar entradas de hasta 8192 tokens. El resultado es un encoder bilingüe coreano-inglés con contexto largo.

Su relevancia es acotada y práctica: sirve para reproducir o auditar el preentrenamiento de la familia Kiwi COCO-LM, y como artefacto de referencia para quien quiera estudiar adaptaciones de vocabulario sobre ModernBERT. Para tareas downstream se usa el discriminador, no este generador. La licencia Apache 2.0 facilita su reutilización, aunque su utilidad directa en producción es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo ModernBERT (6 capas, 768 dimensiones, atención con soporte de Flash Attention 2) |
| Parametros totales | 79.897.600 (incluye embeddings de 64k x 768, aprox. 49M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens |
| Tipos de cuantizacion | No disponible (no se documentan en la model card) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de 6 capas y 768 dimensiones derivado de ModernBERT-base, con atención diseñada para aprovechar Flash Attention 2. El vocabulario es de 64.000 tokens en Byte-level BPE, con 26.858 tokens que contienen caracteres hangul (41,97% del vocabulario). El tokenizador se guardó en formato de transformers v5, por lo que la carga con `AutoTokenizer` puede fallar en la rama v4.x.

El entrenamiento parte de los pesos de ModernBERT-base tras recortar tokens multilingües poco frecuentes y añadir tokens coreanos, seguido de preentrenamiento adicional sobre corpus coreano e inglés. La metodología COCO-LM combina tres señales: Replaced Token Detection (detectar si un token fue sustituido), Corrective Language Modeling (reconstruir el token original) y Sequence Contrastive Learning (aprender representaciones a nivel de secuencia). El generador produce las sustituciones que el discriminador debe detectar y corregir. No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de sustituciones de tokens para preentrenamiento COCO-LM (función principal del modelo).
- Extracción de representaciones y embeddings de secuencia y de token (pipeline `feature-extraction`).
- Procesamiento de contexto largo de hasta 8192 tokens, útil para documentos extensos.
- Tokenización eficiente de coreano e inglés: 2,37 tokens por palabra coreana y 1,31 tokens por palabra inglesa en la muestra documentada, sin tokens UNK en las 16 sílabas raras evaluadas.
- Base para fine-tuning en clasificación, NER, QA y recuperación, igual que un BERT estándar.
- No soporta de forma nativa `fill-mask` con el token de máscara, ya que fue entrenado con tokens sustituidos por el generador, no con máscaras.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Reproducción del preentrenamiento COCO-LM: el generador se usa junto al discriminador para replicar el pipeline de entrenamiento y estudiar el efecto de las señales RTD, CLM y SCL sobre ModernBERT.
- Investigación sobre adaptación de vocabulario: sirve para analizar cómo afecta sustituir tokens multilingües por tokens coreanos en un encoder preentrenado, con métricas de tokenización y rendimiento comparables.
- Extracción de embeddings para búsqueda semántica en coreano e inglés: con contexto de 8192 tokens puede indexar documentos largos sin truncar, usando la salida del token [CLS] o pooling medio.
- Generación de datos sintéticos de ruido para entrenar modelos de detección de errores: sus sustituciones verosímiles alimentan tareas de corrección ortográfica o detección de anomalías textuales.
- Fine-tuning para clasificación de documentos largos en coreano: contratos, informes o artículos que superan los 512 tokens típicos de BERT caben en una sola pasada.
- Base para NER y relación de entidades bilingüe: el tokenizador con cobertura de hangul y la ventana larga permiten procesar párrafos completos con contexto suficiente.
- Evaluación comparativa de encoders coreanos: como referencia en estudios de tokenización y benchmarks KLUE/GLUE frente a KLUE RoBERTa, KoELECTRA o KF-DeBERTa.

## Benchmarks y rendimiento

Los resultados publicados corresponden al discriminador (Kiwi COCO-LM), no al generador. Se incluyen como referencia del ecosistema, ya que el generador no tiene benchmarks propios documentados.

| Modelo | KLUE Avg | GLUE Avg |
|---|---|---|
| Kiwi COCO-LM (discriminador) | 82,34 | 83,02 |
| KLUE RoBERTa | 80,44 | 70,75 |
| KoELECTRA | 77,79 | 69,49 |
| A.X-Encoder | 82,91 | 74,99 |
| KF-DeBERTa | 82,89 | 71,34 |
| ModernBERT | 62,36 | 80,30 |
| mmBERT | 79,33 | 81,01 |

No se han publicado resultados de benchmarks del generador en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,32 GB solo para pesos; en fp16/bf16, unos 0,16 GB. Con activaciones y contexto de 8192 tokens, el consumo puede subir a 1-2 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para entrenamiento o lotes grandes: A100, H100 o L40S; para inferencia basta una RTX 3090 o superior.
- Opciones de despliegue: transformers (v5 o superior), Text Embeddings Inference (el repo está marcado como compatible con endpoints), y exportación a ONNX. No se documenta soporte GGUF ni Ollama.
- Se recomienda instalar Flash Attention 2 (`pip install flash-attn`) para aprovechar la arquitectura de ModernBERT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Función |
|---|---|---|---|---|---|
| Kiwi COCO-LM Generator | 80M | 8192 | ko, en | Apache 2.0 | Generador de ruido para COCO-LM |
| Kiwi COCO-LM Discriminator | 161M | 8192 | ko, en | Apache 2.0 | Encoder para downstream |
| ModernBERT-base | 149M | 8192 | en (principalmente) | Apache 2.0 | Encoder generalista |
| KLUE RoBERTa | 110M aprox. | 512 | ko | No disponible en la información | Encoder coreano |

El generador no es directamente comparable en rendimiento downstream con estos modelos, ya que su rol es auxiliar en el preentrenamiento. Frente a ModernBERT-base, comparte arquitectura pero reduce capas (6 frente a 22) y adapta el vocabulario al coreano.

## Limitaciones y advertencias

- No es un modelo de generación de texto: produce sustituciones de tokens, no respuestas coherentes ni texto libre.
- No debe usarse con el pipeline `fill-mask` de forma directa; fue entrenado con tokens sustituidos por el generador, no con el token de máscara.
- Requiere transformers v5 o superior; en v4.x la carga del tokenizador puede fallar.
- El vocabulario está optimizado para coreano e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Al cargar el modelo aparecerán avisos de pesos inesperados (`rtd_head`, `scl_head`); son cabezales auxiliares de preentrenamiento y pueden ignorarse.
- Riesgo de sesgos y alucinación: no evaluado en la información disponible; al ser un encoder, el riesgo de alucinación textual es bajo, pero los sesgos del corpus de preentrenamiento no se documentan.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte por parte del autor.
- El modelo tiene 170 descargas y 2 likes en el momento de la consulta, lo que indica validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiwi-farm/kiwi-coco-lm-base-generator
- Discriminador Kiwi COCO-LM: https://huggingface.co/kiwi-farm/kiwi-coco-lm-base
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Paper COCO-LM: https://arxiv.org/abs/2102.08473
- Análisis de tokenizadores coreanos: https://github.com/bab2min/korean-tokenizer-analysis
