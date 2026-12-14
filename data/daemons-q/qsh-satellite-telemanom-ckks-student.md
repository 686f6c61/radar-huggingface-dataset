# Daemons-Q/qsh-satellite-telemanom-ckks-student

## Resumen

El modelo `qsh-satellite-telemanom-ckks-student` es un predictor lineal de un solo paso (next-step forecaster) desarrollado por Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación cuánticamente segura. El modelo opera sobre las últimas 8 filas de telemetría con 6 canales (48 entradas) y produce un pronóstico por canal mediante 6 productos escalares, lo que se traduce en 294 parámetros totales (288 pesos y 6 sesgos). Su propósito es servir como "student" destilado del teacher Telemanom, lo bastante pequeño como para ser evaluado bajo cifrado homomórfico CKKS.

La relevancia del modelo reside en su enfoque de privacidad: el pronóstico se calcula de forma cifrada y el cliente descifra el resultado para aplicar el umbral de Telemanom en texto plano. Esto permite detección de anomalías en telemetría de satélites sin exponer los datos crudos al servidor de inferencia. El modelo se distribuye en formato ONNX y está pensado para ejecutarse con onnxruntime-web.

El modelo se enmarca en el caso de uso `satellite_comms` y se entrena sobre el conjunto de datos ESA Anomaly Dataset (ESA-ADB), concretamente los canales ligeros 41-46 de Mission1. No es el teacher en texto plano y sus métricas deben leerse en relación con dicho teacher, no con la literatura publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión lineal (6 productos escalares sobre 8 filas x 6 canales) |
| Parametros totales | 294 (288 pesos + 6 sesgos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 filas de telemetría (ventana de 8 x 6) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo numérico de series temporales) |
| Licencia | CC-BY-3.0-IGO |
| Formato de pesos | ONNX (repo con `library_name: onnx`); se menciona `weights.json` en la model card |

## Arquitectura y entrenamiento

El modelo es un predictor lineal de siguiente paso: para cada uno de los 6 canales, calcula un producto escalar entre los pesos del canal y las últimas 8 filas estandarizadas (z-scored), más un sesgo. Fue entrenado mediante ridge regression (`ridge_alpha = 1000000.0`) ajustada a los pronósticos del teacher Telemanom sobre sus ventanas de entrenamiento no etiquetadas. El student anterior era logístico y clasificaba las flags del teacher a partir de 8 filas, pero no podía seguir al teacher reentrenado porque un umbral sobre el error de pronóstico no es lineal en la ventana; un pronóstico sí es aproximadamente lineal en las últimas filas, y el umbral de Telemanom no necesita más.

El entrenamiento se realizó con el script `scripts/train/satellite_student_forecaster.py` a partir del teacher publicado. Los datos provienen del ESA Anomaly Dataset (ESA-ADB), versión 1.0 del registro Zenodo 12528696, Misión 1, canales ligeros 41-46. El conjunto tiene 14 años de telemetría para Mission1 y un 1,19% de puntos anotados entre Mission1 y Mission2 (1,80% en Mission1). La evaluación se realizó en texto plano, de forma offline, midiendo la concordancia con el teacher.

## Capacidades

- Pronóstico de telemetría de satélite de un solo paso sobre 6 canales a partir de una ventana de 8 filas.
- Evaluación bajo cifrado homomórfico CKKS mediante `encryptedLinearBatch`, permitiendo inferencia sobre datos cifrados.
- Integración con el procedimiento de umbralización de Telemanom para detección de anomalías (el cliente descifra el pronóstico y aplica el umbral en texto plano).
- Ejecución en navegador mediante onnxruntime-web (etiqueta `onnxruntime-web`).
- Diseñado para orquestación cuánticamente segura en el proyecto QSMPC-QKD-QHE-AI-Hybrid.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Detección de anomalías en telemetría de satélites con privacidad preservada: el modelo pronostica el siguiente paso de 6 canales cifrados con CKKS; el cliente descifra el pronóstico y aplica el umbral de Telemanom, de modo que el servidor de inferencia nunca ve los datos en claro. Es adecuado por su pequeño tamaño (294 parámetros) que hace viable la evaluación homomórfica.
- Monitorización de constelaciones de satélites en entornos con requisitos de seguridad cuántica: se integra en el pipeline QSMPC-QKD-QHE-AI-Hybrid para orquestar inferencia cifrada sobre enlaces QKD.
- Despliegue en navegador para operadores de misión: al estar en ONNX y soportar onnxruntime-web, permite ejecutar el pronóstico en el cliente sin depender de un backend centralizado.
- Sustitución del teacher Telemanom en entornos con recursos limitados: con 294 parámetros frente a los 84.860 del teacher, reduce el coste computacional manteniendo una concordancia medida de 0,999624.
- Validación de pipelines de detección de anomalías en investigación: sirve como referencia para comparar el rendimiento de un student destilado frente al teacher en la métrica F0.5 corregida por eventos de ESA-ADB.
- Prototipado de esquemas de cifrado homomórfico en series temporales: su simplicidad lineal lo convierte en banco de pruebas para evaluar latencia y precisión de CKKS en inferencia de telemetría.
- Educación y demostraciones de privacidad diferencial y cifrado homomórfico aplicado a datos espaciales, dado su tamaño reducido y su licencia abierta CC-BY-3.0-IGO.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| `agreement` (student vs teacher) | 0,999624 |
| `disagreement_on_positives` | 0,024323 |
| `floor` | 0,0105 |
| `forecast_mae_student_to_teacher` | 0,126269 |
| `k_rows` | 8 |
| `metric_delta` | 0,010171 |
| `metric_delta_pp` | 1,0171 |
| `n_eval` | 7.364.160 |
| `n_scoring_units` | 29 |
| `n_unlabelled_windows` | 7.208.289 |
| `ridge_alpha` | 1.000.000,0 |
| `student_metric` | 0,93977 |
| `student_params` | 294 |
| `teacher_metric` | 0,949941 |
| `teacher_params` | 84.860 |
| `wall_clock_s` | 354,1 |

La métrica objetivo es la F0.5 corregida por eventos (ESA-ADB). La línea base a batir es 0,968 (ESA-ADB Supplementary Table 9, arXiv:2406.17826 v2; Tabla 18 de la versión DMLR 2026, leída el 2026-11-07), Mission1 lightweight (canales 41-46), Telemanom-ESA-Pruned: F0.5 corregida por eventos de 0,968 (precisión 0,999, recall 0,862) para anomalías solas. El student obtiene 0,93977 frente al teacher 0,949941, con un delta de 1,0171 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (294 parámetros en FP32 ≈ 1,2 KB); el coste dominante es el cifrado CKKS y el entorno de ejecución ONNX.
- GPU recomendadas: no se requiere GPU; el modelo puede ejecutarse en CPU. Para el cifrado CKKS, se recomienda CPU con soporte de operaciones modulares eficientes; no se especifican modelos de GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU y en navegador.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime (CPU/GPU), y el pipeline del proyecto QSMPC-QKD-QHE-AI-Hybrid. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: `wall_clock_s` de 354,1 s para la evaluación completa de 7.364.160 puntos, lo que da una tasa aproximada de 20.800 pronósticos por segundo en el entorno de evaluación (texto plano y CKKS combinados, según la model card). No se desglosa la latencia por modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métrica F0.5 (eventos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-satellite-telemanom-ckks-student | 294 | 8 filas x 6 canales | 0,93977 | CC-BY-3.0-IGO | Hugging Face (ONNX) |
| Teacher Telemanom (referencia del proyecto) | 84.860 | No disponible | 0,949941 | No disponible | No disponible |
| Telemanom-ESA-Pruned (línea base publicada) | No disponible | No disponible | 0,968 | No disponible | ESA-ADB (arXiv:2406.17826) |

No se dispone de datos de otros modelos comparables de la misma categoría (predictores lineales cifrados para telemetría de satélites) en la información proporcionada.

## Limitaciones y advertencias

- Es un predictor lineal de siguiente paso, no un modelo generativo ni un detector de anomalías autónomo; la detección depende del umbral de Telemanom aplicado por el cliente.
- Sus métricas deben leerse contra el teacher, no contra la literatura publicada; la comparación con la línea base de 0,968 no es directa porque el student se evalúa con un floor elegido por regla sobre los meses de validación, no con el floor manual de 0,05/7 del paper.
- La concordancia con el teacher se midió offline en texto plano; el comportamiento bajo CKKS puede diferir por errores de aproximación del cifrado.
- El modelo no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; su ámbito es exclusivamente numérico y de series temporales.
- Riesgo de alucinación no aplica en el sentido generativo, pero el pronóstico puede desviarse en regímenes no vistos durante el entrenamiento.
- La licencia CC-BY-3.0-IGO permite uso comercial con atribución, pero la model card advierte que el término CC BY 3.0 IGO aparece en la página de Zenodo y no en sus metadatos REST, lo que puede generar ambigüedad legal si se verifica solo por API.
- El dataset ESA-ADB versión 1.0 fue reemplazado por una versión 2 (registro 15237121) con checksums distintos y sin documentación de cambios, lo que afecta a la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o el repo está vacío.
- La model card menciona que el modelo no es el teacher en texto plano y que sus números deben interpretarse en ese contexto; no debe usarse como sustituto directo de Telemanom en producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-satellite-telemanom-ckks-student
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset ESA-ADB (Zenodo v1): https://zenodo.org/records/12528696
- Dataset ESA-ADB (Zenodo v2): https://zenodo.org/records/15237121
- Paper ESA-ADB (arXiv): https://arxiv.org/abs/2406.17826
- Licencia CC-BY-3.0-IGO: https://creativecommons.org/licenses/by/3.0/igo/
