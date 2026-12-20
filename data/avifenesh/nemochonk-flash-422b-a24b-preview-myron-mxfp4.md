# Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4

## Resumen

NemoChonk Flash 422B A24B Preview · Myron MXFP4 es una cuantización comunitaria del checkpoint base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario Avifenesh. Se trata de un modelo de mezcla de expertos (MoE) de 422.000 millones de parámetros totales con 24.000 millones activos por token, optimizado para ejecutarse en dos estaciones DGX Spark (GB10) mediante el formato propietario Myron.

El checkpoint reduce el payload de pesos de texto a 191,71 GiB (unos 200 GiB de descarga completa, incluyendo pesos nativos MTP y de visión separados) seleccionando canales intermedios por experto en 36 capas enrutadas (18.432 expertos en total) para minimizar la energía descartada de la activación squared-ReLU bajo un presupuesto de almacenamiento. Conserva los valores MXFP4 originales de Mistral y los grupos de escala de la proyección descendente.

Su relevancia radica en que demuestra una vía práctica para servir un modelo MoE de 422B en hardware de escritorio de gama alta con memoria unificada, aunque a costa de un formato no estándar: Transformers, llama.cpp y vLLM no pueden cargarlo directamente y requieren el motor Flare de Myron.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 36 capas enrutadas, 18.432 expertos |
| Parámetros totales | 422B |
| Parámetros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (valores MXFP4 originales con selección de canales por experto; exponentes BF16 empaquetados por separado) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | Myron (formato propietario; no compatible con safetensors estándar, GGUF ni vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422B parámetros totales y 24B activos, distribuidos en 36 capas enrutadas con 18.432 expertos. La cuantización Myron MXFP4 mantiene los valores MXFP4 de Mistral y los grupos de escala originales de la proyección descendente, y añade una selección de canales intermedios independiente por experto que minimiza la mayor fracción estimada de energía squared-ReLU descartada bajo un presupuesto de almacenamiento. La estimación se basa en pesos y no garantiza el comportamiento para prompts individuales. Myron empaqueta los exponentes BF16 por separado y restaura los valores densos originales en lectura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El checkpoint incluye pesos nativos MTP (multi-token prediction) y de visión separados, lo que sugiere capacidades multimodales en el modelo base, aunque no se ha establecido paridad multimodal tras la cuantización. El autor menciona decodificación especulativa mediante un borrador Tether (Flash Tether), con una mejora medida de 12,15 a 14,06 tokens generados por segundo con una primera propuesta.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un MoE de 422B con 24B activos, orientado a tareas de razonamiento general.
- Modo de razonamiento extendido: las pruebas del autor indican que las respuestas incluyen razonamiento (etiquetas think) y que, en el cohorte de 48 prompts, todas las respuestas de Tether seguían en fase de razonamiento al alcanzar el límite de 64 tokens.
- Capacidades multimodales: el paquete incluye pesos de visión separados, pero el autor no ha verificado paridad multimodal tras la cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 422B en dos DGX Spark: el checkpoint está diseñado específicamente para caber en dos GB10 con un payload de texto de 191,71 GiB, lo que permite ejecutar un modelo de esta escala sin infraestructura de centro de datos.
- Investigación en cuantización de MoE: la selección de canales por experto con minimización de energía squared-ReLU descartada es un método reproducible (el repositorio publica `widths.json` con el ancho retenido de cada experto) útil para estudiar el impacto de la poda estructurada en modelos de mezcla de expertos.
- Evaluación de decodificación especulativa: el par Tether + Flare permite medir el efecto de un borrador de primera propuesta sobre el throughput (12,15 vs. 14,06 tok/s en el cohorte de 48 prompts), un caso de uso directo para investigar técnicas de aceleración.
- Servicio de razonamiento de baja concurrencia: con 12-14 tokens/s por petición en dos GB10, es adecuado para cargas interactivas de un solo usuario o pocos usuarios concurrentes donde prima la privacidad y el control local sobre el throughput.
- Prototipado de pipelines con motor Flare: el checkpoint `flash-tp2` (reparto 55/45 de canales enrutados, 194,95 GiB antes de tensores replicados) sirve como punto de partida para desarrollar recetas de servicio personalizadas.
- Validación numérica de cuantizaciones: el autor publica una comparación de divergencia KL (0,00122 nats de media, mismo token top en 259 de 262 posiciones en cinco pasajes cortos), útil como referencia para metodologías de verificación de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos publicados por el autor son:

| Métrica | Resultado | Condiciones |
|---|---|---|
| Coincidencia de token top (empaquetado vs. original) | 259 de 262 posiciones | Cinco pasajes cortos, ambas partes recalculan sus rutas |
| Divergencia KL media | 0,00122 nats | Mismo conjunto de cinco pasajes |
| Throughput, decodificación simple | 12,15 tok/s | 48 prompts en frío, dos GB10, Flare nativo, 64 tokens generados por petición, excluye procesamiento de prompt y arranque |
| Throughput, con borrador Tether | 14,06 tok/s | Mismas condiciones, una primera propuesta de borrador |
| Tareas completadas correctamente | 6 de 6 | Test separado de seis tareas |

El autor advierte que la comprobación numérica es pequeña y que no ha establecido precisión amplia en tareas ni paridad multimodal. También señala que los límites de caché pueden alterar las puntuaciones del modelo y las muestras con la misma semilla.

## Requisitos de hardware

- VRAM/memoria: payload de texto de 191,71 GiB en el checkpoint empaquetado; descarga completa de unos 200 GiB; el checkpoint `flash-tp2` requiere 194,95 GiB de payload de texto antes de tensores replicados, grafos capturados, pesos de borrador y almacenamiento KV.
- GPU recomendadas: dos DGX Spark (GB10) con memoria unificada, configuración probada por el autor. No se han publicado requisitos para A100, H100 u otras GPU.
- GPU de consumo: el tamaño (casi 200 GiB de pesos) impide su ejecución en GPU de consumo individuales (RTX 4090, 24 GB); se requiere memoria agregada de dos GB10 o hardware equivalente.
- Despliegue: exclusivamente mediante el motor Flare de Myron (revisión probada en el repositorio `avifenesh/myron`), con CUDA PyTorch, NumPy, safetensors y tiktoken. Transformers, llama.cpp y vLLM no pueden cargarlo directamente.
- Espacio en disco: unos 650 GiB libres para la descarga, ambas disposiciones y ficheros temporales; la conversión se ejecuta en CPU y necesita memoria de sistema considerable.
- Latencia y throughput: 12,15 tok/s con decodificación simple y 14,06 tok/s con borrador Tether en dos GB10, excluyendo procesamiento de prompt y arranque.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas. La información proporcionada solo permite comparar con el checkpoint base del que deriva:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B A24B Preview · Myron MXFP4 (este) | 422B totales / 24B activos | no disponible | Myron MXFP4 (propietario) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (revisión 5941d164 citada) |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE de ~400B cuantizado para hardware de escritorio).

## Limitaciones y advertencias

- Formato propietario: Transformers, llama.cpp y vLLM no pueden cargar el checkpoint; el servicio requiere cambios compatibles en el motor Flare y en las recetas, lo que limita la portabilidad.
- Verificación numérica limitada: la comparación con el original se basa en cinco pasajes cortos (259/262 tokens coincidentes, KL de 0,00122 nats); no se ha establecido precisión amplia en tareas ni paridad multimodal.
- Selección de canales basada en pesos: la estimación de energía descartada no garantiza el comportamiento para prompts individuales; algunos expertos pueden degradarse en entradas concretas.
- Sin datos de benchmarks estándar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad en tareas reales es desconocida.
- Razonamiento truncado: en el cohorte de 48 prompts, todas las respuestas de Tether seguían en fase de razonamiento al alcanzar el límite de 64 tokens, lo que indica que presupuestos de generación cortos pueden producir respuestas incompletas.
- Sensibilidad a la caché: los límites de caché pueden cambiar las puntuaciones del modelo y las muestras con la misma semilla.
- Licencia: se aplica la Mistral 5 Ecosystem Open-Weight License, con condiciones comerciales específicas para operadores de Model as a Service y empresas por encima del umbral de ingresos, incluidas afiliadas; es obligatorio preservar la atribución y el aviso de permiso al redistribuir.
- Idiomas soportados no documentados: no hay información sobre cobertura lingüística.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión del modelo base citada: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/5941d164b2d55751022d52304750b9878eafac29
- Checkpoint Tether (decodificación especulativa): https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Tether
- Repositorio Myron (revisión probada): https://github.com/avifenesh/myron/tree/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/docs/quant/flash.md
- Evaluación numérica (eval-bounded.json): https://github.com/avifenesh/myron/blob/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/benchmarks/receipts/quant/flash/eval-bounded.json
- Cohorte de prompts en frío (native-cohort.json): https://github.com/avifenesh/myron/blob/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/benchmarks/receipts/quant/flash/native-cohort.json
- Test de seis tareas (native-answers.json): https://github.com/avifenesh/myron/blob/4ce6fd87781ae6f39d2ab95a1d4f8734d2a7d3bf/benchmarks/receipts/quant/flash/native-answers.json
