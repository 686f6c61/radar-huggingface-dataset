# AL-mozahem/NLP-08-Arabic-Topic-Finetuned

## Resumen

NLP-08-Arabic-Topic-Finetuned es un modelo de clasificación de texto en árabe desarrollado por AL-mozahem como proyecto educativo de investigación. Se trata de un ajuste fino (fine-tuning) de `CAMeL-Lab/bert-base-arabic-camelbert-mix`, un BERT base entrenado específicamente para árabe, sobre un subconjunto del conjunto de datos `Davlan/sib200` para clasificar textos en siete categorías temáticas: entretenimiento, geografía, salud, política, ciencia/tecnología, deportes y viajes.

No es un modelo fundacional preentrenado desde cero, sino un clasificador de etiquetas fijas con 109 millones de parámetros. Su relevancia radica en ser un ejemplo reproducible y ligero de clasificación temática en árabe, con artefactos ONNX incluidos para inferencia en navegador mediante Transformers.js, lo que facilita su uso en entornos con recursos limitados.

La evaluación publicada por el autor sobre un conjunto de prueba de 204 muestras reporta una precisión (accuracy) de 0,882 y un F1 macro de 0,874, aunque el propio autor advierte de que no está validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.086.727 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX float32 (416,33 MB) y ONNX q8 (104,76 MB) |
| Idiomas soportados | arabe (ar) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `CAMeL-Lab/bert-base-arabic-camelbert-mix`, un BERT base con 109 millones de parámetros especializado en árabe. Sobre esta base se realizó un ajuste fino supervisado para clasificación de texto con siete etiquetas fijas. El conjunto de datos de entrenamiento es un subconjunto de `Davlan/sib200`, con 701 muestras de entrenamiento, 99 de validación y 204 de prueba. El entrenamiento se ejecutó durante 5 épocas.

No se dispone de información sobre el número total de tokens de preentrenamiento del modelo base, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador de este tipo). La innovación técnica destacable es la inclusión de artefactos ONNX cuantizados a 8 bits (104,76 MB) para ejecución en navegador con Transformers.js v3.

## Capacidades

- Clasificación de texto en árabe en siete categorías temáticas fijas: entretenimiento, geografía, salud, política, ciencia/tecnología, deportes y viajes.
- No es un modelo de clasificación zero-shot: solo soporta las etiquetas entrenadas.
- No genera texto, no razona, no escribe código ni resuelve matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al árabe; no se ha evaluado en otros idiomas ni dialectos.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Inferencia en Python mediante `transformers.pipeline('text-classification', ...)` y en navegador mediante Transformers.js v3 con `dtype: 'q8'`.

## Casos de uso

- Clasificación de noticias en árabe: el modelo puede etiquetar titulares o artículos en una de las siete categorías temáticas para alimentar sistemas de recomendación o agregadores de contenido. Es adecuado por su tamaño reducido y su precisión del 88,2 % en el conjunto de prueba.
- Moderación y organización de foros: permite agrupar automáticamente publicaciones de usuarios en árabe por temática para facilitar la navegación y el filtrado.
- Enrutamiento de consultas en atención al cliente: puede clasificar mensajes entrantes en categorías temáticas para dirigirlos al departamento correspondiente, siempre como paso previo a una revisión humana.
- Análisis de corpus académicos: útil para etiquetar grandes volúmenes de texto árabe en estudios de ciencias sociales o humanidades, dado su carácter educativo y su licencia abierta.
- Inferencia en navegador: gracias a los artefactos ONNX q8 (104,76 MB), puede ejecutarse íntegramente en el cliente con Transformers.js v3 para aplicaciones web que clasifiquen texto árabe sin enviar datos a un servidor.
- Prototipado educativo: sirve como ejemplo reproducible de fine-tuning de un modelo BERT árabe para cursos y talleres de procesamiento de lenguaje natural.
- Clasificación de reseñas o comentarios: permite segmentar opiniones de usuarios árabes por temática para análisis de mercado, con la advertencia de que no debe usarse para decisiones de alto impacto.

## Benchmarks y rendimiento

Resultados medidos por el script de entrenamiento sobre el conjunto de prueba (204 muestras):

| Metrica | Valor |
|---|---|
| eval_loss | 0,454883 |
| eval_accuracy | 0,88235 |
| eval_macro_f1 | 0,87433 |
| eval_weighted_f1 | 0,88034 |
| eval_runtime | 0,2166 s |
| eval_samples_per_second | 941,962 |
| eval_steps_per_second | 60,027 |
| epocas | 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se dispone de comparativas con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (416,33 MB de ONNX float) y unos 0,15 GB en q8 (104,76 MB).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere GPU dedicada, funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso iGPU) y en CPU convencional.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Transformers.js v3 en navegador con `onnx/model_quantized.onnx`, y ONNX Runtime.
- Latencia y throughput: el script de evaluación reporta 941,96 muestras por segundo y 60,03 pasos por segundo en el entorno de entrenamiento; no se dispone de cifras de latencia en producción.

## Comparativa con modelos similares

No se dispone de datos de comparación con modelos similares en la información proporcionada. El modelo base `CAMeL-Lab/bert-base-arabic-camelbert-mix` es la referencia directa, pero no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Uso educativo y de investigación: no está validado para producción.
- El modelo puede producir salidas incorrectas o sesgadas.
- Solo soporta las siete etiquetas entrenadas; no es clasificación zero-shot.
- El rendimiento en dialectos árabes y dominios de texto fuera del dataset no está establecido por la evaluación.
- Nunca deben usarse las predicciones de forma aislada para tomar decisiones de alto impacto o punitivas.
- Licencia cc-by-sa-4.0: obliga a preservar los créditos de la fuente y las obligaciones de compartir bajo la misma licencia; revisar compatibilidad para uso comercial.
- El conjunto de datos de origen (`Davlan/sib200`) también tiene licencia cc-by-sa-4.0, cuyos créditos y obligaciones deben respetarse.
- Las métricas publicadas miden únicamente el subconjunto de prueba descrito (204 muestras) y no deben extrapolarse a otros dominios.
- No confundir las demostraciones sintéticas con calidad de producción verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AL-mozahem/NLP-08-Arabic-Topic-Finetuned
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Dataset de origen: https://huggingface.co/datasets/Davlan/sib200
- Dataset preparado por el autor: https://huggingface.co/datasets/AL-mozahem/NLP-08-Arabic-Topics-Data
