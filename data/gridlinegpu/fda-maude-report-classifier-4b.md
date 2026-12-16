# gridlinegpu/fda-maude-report-classifier-4b

## Resumen

El modelo `gridlinegpu/fda-maude-report-classifier-4b` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B que clasifica narrativas de eventos adversos de dispositivos médicos del sistema MAUDE de la FDA (openFDA). A partir del texto libre de un informe, devuelve un objeto JSON con cuatro codigos: tipo de evento, problema del dispositivo, problema del paciente y especialidad médica.

Lo desarrolla Gridline (gridlinegpu.com), una plataforma que entrena modelos pequenos sobre datos propios del cliente, y corresponde a la version 2 (v2) promovida en su caso de estudio. Su relevancia radica en que un adaptador de 4B parametros supera a modelos frontera de mayor tamano (Claude Opus 5.5, Claude Sonnet 5.5) en esta tarea concreta de codificacion regulatoria, con una fraccion del coste computacional.

El modelo esta pensado exclusivamente para codificar informes tal y como los presentaron sus emisores; no es un sistema clinico ni diagnostico, y su salida requiere revision por personal cualificado antes de cualquier uso regulatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 4B; rank 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; base en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las proyecciones de atencion y MLP del modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador se entreno mediante la API de fine-tuning de Gridline con sus ajustes por defecto. No se especifica la longitud de contexto del base ni detalles adicionales de la arquitectura interna.

Los datos de entrenamiento son 12.691 informes MAUDE de openFDA: 10.000 recibidos entre enero de 2025 y mayo de 2026, mas 2.691 recibidos entre junio y septiembre de 2026. Ningun tipo de dispositivo supera el 5% del conjunto y se eliminaron narrativas duplicadas. Las etiquetas son los codigos tal y como fueron presentados en los informes, sin anotacion ni generacion por parte de ningun modelo. Las narrativas estan redactadas en el estilo MAUDE de la FDA, con datos personales y confidenciales redactados como (b)(6) y (b)(4).

## Capacidades

- Clasificacion estructurada de narrativas de eventos adversos de dispositivos medicos en cuatro campos: `event_type`, `device_problem`, `patient_problem` y `specialty`.
- Generacion de salida en JSON conforme a un esquema (`output_schema.json`) con listas de etiquetas permitidas (`labels.json`).
- Decodificacion greedy (temperatura 0) para resultados deterministas.
- Uso con etiquetas think desactivadas (`enable_thinking=False`) en el chat template.
- Procesamiento de texto en ingles exclusivamente, en el estilo de redaccion MAUDE.
- No soporta vision, audio, tool calling ni razonamiento multi-paso mas alla de la generacion de la respuesta JSON.

## Casos de uso

- Triaje regulatorio de informes MAUDE: el modelo codifica automaticamente los cuatro campos de cada narrativa, permitiendo priorizar y agrupar informes por tipo de evento o problema del dispositivo antes de la revision humana.
- Deteccion temprana de senales de seguridad: al clasificar `device_problem` y `event_type` sobre lotes de informes recientes, se pueden identificar patrones emergentes (por ejemplo, "Detachment of Device or Device Component" en dispositivos cardiovasculares) para escalar a analisis epidemiologico.
- Enrutamiento a especialistas: la prediccion de `specialty` permite dirigir cada informe al equipo o revisor adecuado dentro de un flujo de trabajo regulatorio.
- Monitorizacion de calidad de codificacion: comparar los codigos generados con los presentados por los emisores sirve para auditar consistencia y detectar informes mal codificados.
- Procesamiento por lotes de historicos openFDA: dado su bajo coste frente a modelos frontera, es adecuado para clasificar grandes volumenes de informes historicos en pipelines batch.
- Integracion en pipelines de datos: la salida JSON con esquema fijo facilita la carga directa en bases de datos o sistemas de gestion documental sin post-procesado complejo.
- Extraccion de caracteristicas para analitica: los cuatro campos codificados pueden alimentar dashboards de vigilancia post-comercializacion de dispositivos medicos.

## Benchmarks y rendimiento

Precision (%) sobre 1.200 informes recibidos en octubre y noviembre de 2026, despues de todos los datos de entrenamiento, con temperatura 0. La metrica es la concordancia con los codigos presentados por los emisores.

| Modelo | Event type | Device problem | Patient problem | Specialty |
|---|---|---|---|---|
| Este adaptador (v2) | 92,1 | 73,6 | 86,3 | 81,9 |
| Claude Opus 5.5, effort medium | 91,0 | 51,4 | 81,0 | 81,0 |
| Claude Sonnet 5.5, effort high | 86,9 | 47,3 | 81,3 | 77,6 |
| qwen3.8-27b, zero-shot | 74,8 | 45,8 | 80,7 | 57,2 |

Los intervalos de confianza y las predicciones de cada modelo estan en el repositorio de benchmark del autor.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia, un modelo base de 4B en bfloat16 ocupa aproximadamente 8 GB solo en pesos, mas el adaptador (de pocos cientos de MB); en cuantizacion de 4 bits el base baja a unos 2-3 GB.
- GPU recomendadas: no especificadas por el autor. El ejemplo de uso carga el base en bfloat16, lo que cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: si, siempre que se disponga de VRAM suficiente para el base en bfloat16 o cuantizado (no se publican requisitos exactos).
- Opciones de despliegue: transformers + peft (ejemplo oficial); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media de los 4 campos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v2) | Base 4B + LoRA | No disponible | 83,5 | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 (effort medium) | No disponible | No disponible | 76,1 | Propietaria | API |
| Claude Sonnet 5.5 (effort high) | No disponible | No disponible | 73,3 | Propietaria | API |
| qwen3.8-27b zero-shot | 27B (segun nombre) | No disponible | 64,6 | No disponible | No disponible |

La comparativa se limita a los modelos incluidos en el benchmark del autor; la media es el promedio simple de los cuatro campos de la tabla de resultados.

## Limitaciones y advertencias

- No es para uso clinico: codifica informes como lo hicieron sus emisores; no diagnostica, no evalua causalidad ni da consejo medico, y su salida requiere revision por una persona cualificada antes de cualquier uso regulatorio.
- Entrenado con informes hasta septiembre de 2026; la precision de `specialty` cae a medida que cambia la mezcla de dispositivos, por lo que recomienda reentrenar con informes recientes.
- Una etiqueta por campo: los informes con varios codigos de problema de dispositivo o paciente cuentan como correctos si la etiqueta coincide con cualquiera de ellos.
- Solo narrativas en ingles en el estilo MAUDE de la FDA; no se garantiza generalizacion a otros idiomas o estilos.
- Riesgo de alucinacion no cuantificado en la model card; el uso de decodificacion greedy y listas de etiquetas cerradas reduce la variabilidad, pero no se reportan tasas de etiquetas invalidas.
- Sesgos no documentados explicitamente; la composicion de datos limita cada tipo de dispositivo al 5%, pero no se analizan sesgos por especialidad o gravedad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta respaldado por la FDA y los informes de eventos adversos por si solos no establecen causalidad.
- Requiere el modelo base Qwen/Qwen3.5-4B y el prompt de sistema (`prompt_system.txt`) con las listas de etiquetas; sin ellos el adaptador no funciona correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gridlinegpu/fda-maude-report-classifier-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de benchmark, predicciones y pre-registros: https://github.com/GridlineGPU/maude-coding-benchmark
- Gridline: https://gridlinegpu.com
- Datos openFDA: https://open.fda.gov
