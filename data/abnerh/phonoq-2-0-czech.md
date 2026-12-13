# abnerh/phonoq-2.0-czech

## Resumen

PhonoQ 2.0 Czech es un modelo de reconocimiento fonológico a nivel de trama (framewise) para habla en checo. Lo desarrolla Abner Hernandez y deriva del sistema PhonoQ original, modernizado sobre un backbone auto-supervisado `facebook/wav2vec2-xlsr-53-espeak-cv-ft` con una cabeza Conformer entrenada para predecir rasgos fonológicos. El modelo no transcribe texto: devuelve, para cada trama de audio, probabilidades de clase para cinco familias de rasgos (modo de articulación, altura vocálica, posterioridad vocálica, punto de articulación y sonoridad) más una representación dura condicional de 22 dimensiones.

El checkpoint publicado corresponde a la ejecución en checo `output_conf_l20_a50`, época 27, con un macro-F1 de validación de 0,8833. La cabeza Conformer usa tamaño oculto 384, 4 capas y 8 cabezas de atención, y las primeras 20 capas del backbone wav2vec2 se congelaron durante el ajuste fino. Con 329.503.510 parámetros totales y un repositorio de 3,3 GB, es un modelo de tamaño medio orientado a extracción de características y clasificación de audio, no a generación de lenguaje.

Su relevancia actual está en el análisis fonético y fonológico automatizado: permite obtener alineamientos de rasgos articulatorios sobre audio real sin depender de transcripciones manuales, algo útil en investigación fonética, evaluación de pronunciación, terapia del habla y pipelines de corpus orales. La licencia MIT y el soporte de `transformers` con código personalizado facilitan su integración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (backbone auto-supervisado) + cabeza Conformer |
| Parámetros totales | 329.503.510 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | checo (cs) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,3 GB, incluye `best.ckpt` para la CLI) |

## Arquitectura y entrenamiento

El modelo combina un backbone `facebook/wav2vec2-xlsr-53-espeak-cv-ft` con una cabeza Conformer de 4 capas, tamaño oculto 384 y 8 cabezas de atención. Durante el ajuste fino se congelaron las primeras 20 capas del backbone, de modo que el entrenamiento se concentra en las capas superiores y en la cabeza de predicción. La salida es multitarea: cinco clasificadores de rasgos fonológicos (modo con 9 clases, altura vocálica con 3, posterioridad vocálica con 3, punto de articulación con 5 y sonoridad con 2) y una representación dura condicional de 22 dimensiones por trama.

El checkpoint publicado es la ejecución checa `output_conf_l20_a50`, época 27, con macro-F1 de validación de 0,8833. El trabajo subyacente se describe en la publicación de Interspeech 2026 "Multilingual Phonological Feature Recognition with Self-Supervised Speech Models", que enmarca el modelo dentro de un sistema multilingüe de reconocimiento de rasgos fonológicos. No se detallan en la información disponible el número exacto de tokens de audio de entrenamiento ni la composición completa del dataset.

## Capacidades

- Reconocimiento de rasgos fonológicos a nivel de trama sobre audio de habla checa.
- Predicción de modo de articulación: silencio, oclusiva, nasal, rótica, fricativa, africada, aproximante, lateral y vocal.
- Predicción de altura vocálica (alta, media, baja), posterioridad (anterior, central, posterior), punto de articulación (labial, alveolar, velar, palatal, postalveolar) y sonoridad (sordo, sonoro).
- Generación de una representación dura condicional de 22 dimensiones por trama, con nombres de rasgo expuestos en `feature_names`.
- Extracción de características de audio (`feature-extraction`) y clasificación de audio (`audio-classification`).
- Soporte de procesamiento por lotes con `attention_mask` para tramas válidas.
- Integración con la CLI de PhonoQ 2.0 mediante `best.ckpt`.
- No es un modelo generativo: no produce texto, código ni razonamiento simbólico.
- No soporta tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Análisis fonético de corpus orales: procesar grabaciones de Common Voice u otros corpus checos para obtener alineamientos de rasgos articulatorios por trama y estudiar patrones fonológicos a escala.
- Evaluación de pronunciación: comparar las probabilidades de rasgos predichas con las esperadas para una secuencia objetivo y detectar desviaciones en modo, punto o sonoridad.
- Terapia y análisis del habla: cuantificar la presencia de rasgos como nasalidad, lateralidad o sonoridad en producciones de pacientes y monitorizar cambios a lo largo del tiempo.
- Investigación en fonología computacional: usar la representación de 22 dimensiones como entrada para modelos posteriores de segmentación, agrupamiento o modelado prosódico.
- Enseñanza de checo como lengua extranjera: generar retroalimentación articulatoria sobre segmentos concretos a partir de las probabilidades por trama.
- Preprocesado para pipelines de reconocimiento: enriquecer transcripciones automáticas con información fonológica alineada temporalmente.
- Análisis de habla espontánea: detectar regiones de silencio y segmentar emisiones mediante la clase `silence` del clasificador de modo.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Macro-F1 de validación (checo, época 27) | 0,8833 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: en torno a 1,3-1,5 GB solo para pesos (329,5 M de parámetros), más memoria para activaciones y audio de entrada; con overhead de runtime, un presupuesto de 3-4 GB es razonable.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la CLI de PhonoQ 2.0 (`phonoq predict`), y potencialmente ONNX u otros runtimes si se exporta; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhonoQ 2.0 Czech | 329,5 M | no disponible | Rasgos fonológicos framewise (checo) | MIT | Hugging Face |
| PhonoQ original | no disponible | no disponible | Rasgos fonológicos framewise | no disponible | GitHub (TAriasVergara/PhonoQ) |
| wav2vec2-xlsr-53-espeak-cv-ft | no disponible | no disponible | Reconocimiento fonético (IPA) multilingüe | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente para checo; su uso en otros idiomas no está validado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene revisarlo antes de desplegarlo en producción.
- No es un modelo generativo ni un transcriptor: no produce texto ni etiquetas IPA directamente, sino probabilidades de rasgos.
- Riesgo de alucinación en el sentido de asignar rasgos con alta confianza a tramas ambiguas o ruidosas; las probabilidades deben interpretarse con umbrales calibrados.
- Sesgos potenciales derivados del corpus de entrenamiento (probablemente Common Voice y datos similares): acentos, edades y condiciones de grabación no representados pueden degradar el rendimiento.
- La licencia MIT permite uso comercial, pero el backbone subyacente (`facebook/wav2vec2-xlsr-53-espeak-cv-ft`) puede tener sus propias condiciones que conviene verificar.
- El repositorio incluye `best.ckpt` además de los pesos safetensors; hay que asegurar la compatibilidad de versiones de `transformers` (>=4.35, <6).
- No se documentan límites de longitud de audio ni comportamiento con muestras muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/abnerh/phonoq-2.0-czech
- Repositorio PhonoQ 2.0: https://github.com/abnerLing/PhonoQ-2.0
- PhonoQ original: https://github.com/TAriasVergara/PhonoQ
- Backbone: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
- Paper (Interspeech 2026): https://doi.org/10.21437/Interspeech.2026-2735
