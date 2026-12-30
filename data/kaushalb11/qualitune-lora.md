# Kaushalb11/qualitune-lora

## Resumen

QualiTune LoRA es un conjunto de adaptadores de bajo rango (LoRA) developed by Kaushalb11 para los modelos Qwen3, orientados a la clasificación de texto y la extracción de información en el dominio automovilístico. El proyecto ofrece dos tareas bien diferenciadas: nombrar los componentes defectuosos de una queja de propietario de vehículo (clasificación multietiqueta sobre 21 clases) y extraer cuatro hechos estructurados como JSON (componente, modo de fallo, situación y riesgo de seguridad).

El entrenamiento se apoya en datos públicos de la NHTSA, la agencia estadounidense de seguridad vial. El adaptador de clasificación se entrenó con 107.379 quejas de 2015 a 2022 con etiquetas de los propios ficheros de la NHTSA, y el de extracción con 4.773 respuestas válidas generadas por Qwen3-14B como modelo profesor. El tamaño de cada adaptador principal es de 70 MB sobre Qwen3-1.7B, lo que permite un despliegue muy ligero.

Es relevante ahora por su enfoque de destilación sobre un modelo pequeño (Qwen3-1.7B) con adaptadores LoRA, que supera a DeBERTa-v3-base en F1 micro (0,760 frente a 0,737) y mejora al propio profesor Qwen3-14B en extracción de hechos (71,3% frente a 65,6%), lo que demuestra que la destilación selectiva sobre modelos compactos es una alternativa económicamente viable frente al uso de modelos grandes en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3 (transformer decoder) |
| Parametros totales | No disponible para el adaptador; base Qwen3-1.7B / 0.6B / 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; configuraciones de prompt con `max_text_tokens` de 384 (clasificación) y 1024 (extracción) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; la base admite cuantizaciones estándar de Qwen3 (no detalladas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores LoRA se aplican sobre las capas de atención y MLP del modelo base Qwen3. Para la tarea de clasificación, el rango configurado es 16, con una época de entrenamiento, tasa de aprendizaje 2e-4 y unas 7 horas en una única GPU Tesla T4. El conjunto de entrenamiento son 107.379 quejas de la NHTSA (2015-2022) con las etiquetas presentes en los propios ficheros. El adaptador principal de esta tarea ocupa 70 MB sobre Qwen3-1.7B (`models/lora_full_s13/adapter`).

Para la tarea de extracción de hechos, Qwen3-14B (en cuantización de 4 bits) generó respuestas sobre 5.000 quejas, de las que 4.773 válidas se usaron como datos de entrenamiento. Se entrenó durante dos épocas en aproximadamente 48 minutos en una T4. Las etiquetas manuales no se usaron en el entrenamiento, reservándose para evaluación. El adaptador correspondiente es `extraction_train/adapters/extract_1_7b_s13`, también de 70 MB, con un umbral de confianza de 0,375 para clasificación (0,4 en `lora_full_s14`), calibrado sobre datos de 2023.

## Capacidades

- Clasificación multietiqueta de componentes defectuosos de vehículos sobre 21 clases, con posibilidad de predecir varias etiquetas por queja.
- Extracción estructurada de cuatro hechos como JSON: componente, modo de fallo, situación y riesgo de seguridad.
- Generación de JSON válido (100% de validez en la evaluación con el adaptador de extracción).
- Interpretación de texto en inglés de quejas de propietarios de vehículos estadounidenses.
- Aplicación de LoRA sobre Qwen3-1.7B (y adaptadores adicionales para Qwen3-0.6B y Qwen3-4B en la carpeta `models/`).
- No dispone de tool calling, capacidades de agente, visión, audio ni razonamiento multi-paso en lo documentado en la model card.

## Casos de uso

- Clasificación automática de reclamaciones NHTSA: procesar grandes volúmenes de quejas en inglés y asignarles los componentes defectuosos con F1 micro de 0,760, útil en agregación estadística y priorización de expedientes.
- Extracción de hechos para análisis de seguridad: obtener JSON con componente, modo de fallo, situación y riesgo para estadísticas agregadas sobre defectos recurrentes, con 71,3% de hechos correctos.
- Investigación de IoT y mantenimiento predictivo: el adaptador destilado de 1.7B corre con menor coste que un 14B, permitiendo procesar 5.000 quejas en minutos en una T4.
- Pipeline de monitorización regulatoria: agrupar quejas de 2015-2022 por componente y detectar incrementos anómalos mediante series temporales de etiquetas predichas.
- Análisis de mercado por marca: el modelo generaliza a marcas no vistas en entrenamiento (BMW y MINI con F1 micro 0,763), lo que permite evaluar reclamaciones de marcas no incluidas en el dataset.
- Prototipado de asistentes de diagnóstico automovilístico: aunque el adaptador no es un modelo conversacional general, sirve como subsistema de extracción para un pipeline mayor de atención al cliente en el sector.
- Investigación sobre destilación LoRA: el proyecto publica código, informe y análisis de errores que sirven como referencia metodológica para adaptar modelos pequeños con datos generados por un modelo profesor mayor.

## Benchmarks y rendimiento

**Clasificación de componentes defectuosos (F1 micro, media de dos semillas):**

| Modelo | Desde 2024 (47.430) | BMW y MINI (16.453) |
|---|---|---|
| TF-IDF + regresión logística | 0,698 | 0,704 |
| DeBERTa-v3-base fine-tuned | 0,737 | 0,743 |
| `lora_full` (Qwen3-1.7B + LoRA) | 0,760 | 0,763 |

**Extracción de los cuatro hechos (200 quejas etiquetadas a mano de 2024 en adelante):**

| Modelo | Hechos correctos | Los cuatro correctos | JSON válido |
|---|---|---|---|
| Qwen3-1.7B sin entrenar | 40,0% | 12,5% | 64,5% |
| Qwen3-14B profesor (4-bit) | 65,6% | 26,0% | 93,0% |
| `extract_1_7b` (media de tres semillas) | 71,3% | 27,2% | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que los ejemplos requieren GPU. Para Qwen3-1.7B en float16 se estima alrededor de 3-4 GB de VRAM más el adaptador de 70 MB; no se proporciona cifra oficial.
- GPU recomendadas: el propio entrenamiento se realizó en una Tesla T4 (16 GB), por lo que el adaptador es viable en GPUs de gama media y consumer.
- Cabe en GPUs consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) con Qwen3-1.7B en float16; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: la librería declarada es `peft` junto con `transformers` y `huggingface_hub`; el autor muestra carga vía `PeftModel.from_pretrained` y `snapshot_download`. No se documentan configuraciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de extracción procesó 5.000 quejas en unos 48 minutos en una T4 con lotes de 8.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrenamiento | F1 micro | Licencia |
|---|---|---|---|---|---|
| QualiTune `lora_full` | LoRA sobre Qwen3-1.7B | Base 1.7B + 70 MB adaptador | Supervisado NHTSA 2015-2022 | 0,760 | Apache 2.0 |
| DeBERTa-v3-base | Transformer encoder | ~184M | Fine-tuned | 0,737 | MIT (según origen) |
| TF-IDF + regresión logística | Lineal | -- | Supervisado | 0,698 | -- |

Nota: DeBERTa-v3-base es más de 20 veces más rápido según la model card, por lo que para grandes volúmenes de texto podría ser preferible. No se dispone de comparación con otros adaptadores del mismo repositorio ni con modelos destilados similares.

## Limitaciones y advertencias

- Las etiquetas de componentes son ruidosas: en una comprobación manual de 94 quejas aleatorias juzgables, un 33% tenían etiqueta incorrecta o faltante.
- El adaptador de extracción elige "loss of function" con demasiada frecuencia y pasa por alto peligros que el propietario no explicita.
- Solo aproximadamente un 27,2% de las quejas tienen los cuatro hechos correctos; el autor recomienda usar la salida para estadísticas y ordenación, no para decisiones individuales sobre un vehículo.
- El entrenamiento está limitado a inglés y a vehículos estadounidenses; no se garantiza rendimiento en otros idiomas o mercados.
- No debe usarse para decisiones de seguridad sin validación humana.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales (atribución, aviso de cambios), pero los datos NHTSA de origen deben respetar sus propios términos de uso.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación externa; creado el 26 de diciembre de 2026 y actualizado el 30 de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Kaushalb11/qualitune-lora
- Código: https://github.com/Kaushal-11/QualiTune
- Informe: https://github.com/Kaushal-11/QualiTune/blob/main/docs/report.md
- Análisis de errores: https://github.com/Kaushal-11/QualiTune/blob/main/docs/error_analysis.md
