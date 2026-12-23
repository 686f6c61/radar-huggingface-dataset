# carryminaxi/fnds-muril-hindi-gujarati

## Resumen

FNDS MuRIL es un clasificador binario de noticias falsas para hindi y guyaratí, desarrollado por el usuario carryminaxi como parte de un proyecto de equipo de estudiantes. Se construye mediante fine-tuning de google/muril-base-cased, un encoder BERT multilingüe preentrenado específicamente para lenguas de la India, y se publica como modelo de respaldo dentro de la aplicación VERITAS de detección de noticias falsas. El modelo recibe texto periodístico y devuelve una etiqueta: Real (0) o Fake (1).

Con 237,5 millones de parámetros, el modelo se enmarca en la categoría de clasificadores encoder pequeños, con inferencia rápida y requisitos de hardware modestos. Su relevancia radica en cubrir dos idiomas con poca cobertura en herramientas de verificación automatizada, aunque se trata de un proyecto académico sin licencia declarada ni script de entrenamiento conservado, lo que limita su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, google/muril-base-cased) |
| Parámetros totales | 237.557.762 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa truncación a 256 tokens en el ejemplo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hindi (hi), guyaratí (gu) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/muril-base-cased, un encoder de la familia BERT entrenado por Google Research con texto de 17 lenguas indias, y se somete a fine-tuning para clasificación binaria de secuencias en hindi y guyaratí. No se documenta ningún cambio arquitectónico: la cabeza de clasificación estándar produce dos etiquetas (Real y Fake).

El conjunto de entrenamiento del proyecto contiene 38.252 artículos en hindi y guyaratí etiquetados como reales o falsos, pero es texto de terceros y no se ha publicado. El script de entrenamiento no se conservó, por lo que se desconocen hiperparámetros, número de épocas, composición exacta del dataset y si hubo técnicas de regularización o aumento de datos. No se menciona RLHF, DPO ni ningún otro procedimiento de alineación, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación binaria de texto periodístico en hindi y guyaratí en dos clases: Real (0) y Fake (1).
- Detección de desinformación basada en estilo de escritura, no en verificación factual.
- Inferencia mediante pipeline de text-classification de transformers con truncación configurable.
- Compatible con Text Embeddings Inference y endpoints compatibles según las etiquetas del repositorio.
- No soporta inglés.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Filtrado previo en aplicaciones de verificación de noticias: el modelo actúa como primera capa de cribado para artículos en hindi y guyaratí, descartando o marcando candidatos antes de una revisión humana o de un verificador factual externo.
- Moderación de contenido en plataformas regionales: integrado en un pipeline de ingesta, permite señalar piezas con estilo propio de desinformación en idiomas indios donde las herramientas comerciales tienen poca cobertura.
- Investigación académica sobre detección de fake news multilingüe: sirve como línea base de fine-tuning sobre MuRIL para comparar con otros encoders (XLM-R, IndicBERT) en tareas de clasificación.
- Componente de respaldo en sistemas de verificación: tal como se usa en VERITAS, puede operar como clasificador secundario cuando el modelo principal no está disponible o no cubre el idioma.
- Análisis de corpus periodísticos: para estudios de propagación de desinformación, el modelo permite etiquetar automáticamente grandes volúmenes de titulares y resúmenes en hindi y guyaratí.
- Prototipado rápido con hardware limitado: al ser un encoder de 237 millones de parámetros, cabe en una GPU de consumo y permite iterar en demos y pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card (muestras pequeñas, primeros 256 tokens de cada texto):

| Prueba | Aciertos |
|---|---|
| Dataset del proyecto, hindi y guyaratí, real y fake | 120 de 120 |
| Noticias hindi de 2026 no vistas, titular + resumen (todas reales) | 56 de 60 |
| Noticias hindi de 2026 no vistas, solo titular (todas reales) | 51 de 60 |
| Noticias guyaratí de 2026 no vistas, titular + resumen (todas reales) | 48 de 60 |
| Noticias guyaratí de 2026 no vistas, solo titular (todas reales) | 31 de 60 |

El propio autor advierte de que la primera fila probablemente incluye datos de entrenamiento y, por tanto, dice poco sobre el uso real. Las filas de 2026 contienen solo noticias reales, de modo que miden la tasa de falsos positivos sobre noticias verdaderas, no la capacidad de detectar noticias falsas nuevas. No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB (237,5 millones de parámetros); en fp16 aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema para volúmenes moderados.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference, y exportación a ONNX u otros formatos si se requiere optimización, aunque no se documenta en el repositorio.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera inferencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| carryminaxi/fnds-muril-hindi-gujarati | 237,5 M | no disponible | hi, gu | no disponible | Hugging Face |
| google/muril-base-cased | 237,5 M | 512 tokens | 17 lenguas indias | Apache 2.0 | Hugging Face |
| IndicBERT (ai4bharat) | 33 M | 512 tokens | 12 lenguas indias | MIT | Hugging Face |
| XLM-RoBERTa base | 278 M | 512 tokens | 100 idiomas | MIT | Hugging Face |

MuRIL base y XLM-R base son los encoders comparables más directos en tamaño y cobertura; IndicBERT es una alternativa más ligera. FNDS MuRIL es el único de la tabla afinado específicamente para detección de noticias falsas en hindi y guyaratí, pero carece de licencia declarada y de documentación de entrenamiento, mientras que los modelos base tienen licencias permisivas y están ampliamente validados.

## Limitaciones y advertencias

- El modelo juzga estilo de escritura y no verifica hechos; no debe usarse como prueba de que una noticia sea verdadera o falsa.
- Es poco fiable con textos cortos, especialmente titulares en guyaratí; la aplicación original solo lo usa a partir de 20 palabras.
- No funciona con inglés.
- La licencia no está declarada, lo que impide asumir permisos de uso comercial.
- El script de entrenamiento no se conservó y el dataset no se ha publicado, por lo que el entrenamiento no es reproducible.
- Los resultados publicados se basan en muestras pequeñas y, en el caso de las pruebas de 2026, solo con noticias reales, lo que no permite estimar la tasa de detección de noticias falsas nuevas.
- Riesgo de sesgo derivado del dataset de terceros no publicado y de la distribución concreta de noticias con las que se entrenó.
- Proyecto de estudiantes sin mantenimiento declarado ni versión posterior; descargas y likes en cero en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carryminaxi/fnds-muril-hindi-gujarati
- Modelo base: https://huggingface.co/google/muril-base-cased
- Repositorio de la aplicación VERITAS: https://github.com/Manan005/FNDS_DE
