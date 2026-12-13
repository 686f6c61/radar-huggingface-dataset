# C4E-Mvula/mvula-v5-student

## Resumen
Mvula v5 es un modelo neuronal de predicción meteorológica a corto plazo para África, desarrollado por el equipo Mvula en el marco del programa Code for Earth 2026 del ECMWF (African Stream, Challenge 40). Se trata de una red convolucional (CNN) pequeña, de aproximadamente 2,17 millones de parámetros, destilada a partir de un profesor de la familia AIFS podado (estilo CREDIT, Track B). Su objetivo es hacer experimentación a escala de portátil sobre temperatura a 2 metros en África bajo un protocolo forzado por análisis.

El modelo resuelve un problema muy concreto: permitir que estudiantes, universidades y servicios meteorológicos nacionales africanos puedan inspeccionar y ejecutar un emulador de temperatura de corto alcance en CPU, sin necesidad de infraestructura HPC ni de acceso a los pesos completos de AIFS. No es un emulador global de predicción numérica del tiempo (NWP) de 10 días ni un sistema operativo de pronóstico oficial; su alcance está deliberadamente acotado a un paso de predicción forzado por análisis.

La relevancia actual radica en su carácter abierto y ligero: un checkpoint de unos 8,8 MiB, inferencia en CPU de aproximadamente 2,5 segundos por paso de +6 horas en un i7-11800H, y artefactos de evaluación públicos en el repositorio de GitHub. Es una pieza útil para docencia, prototipado y evaluación reproducible en el ámbito de la IA climática africana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red convolucional) estudiante, destilada de un profesor AIFS podado |
| Parametros totales | ~2,17 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de rejilla espacial, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible (se menciona ONNX/INT8 como producto opcional futuro, no finalizado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Codigo y model card: Apache-2.0; pesos del estudiante: uso de investigacion y evaluacion (ver NOTICE en GitHub); pesos del profesor AIFS/Anemoi: terminos originales, no redistribuidos |
| Formato de pesos | Checkpoint PyTorch (`.ckpt`, `student_global_stable_v5.ckpt`) |

## Arquitectura y entrenamiento
La arquitectura es una CNN estudiante que mapea una entrada de 65 canales (`Cin=65`) a una salida de 3 canales (`Cout=3`: `tp`, `msl`, `2t`). Se entrenó mediante destilación desde un profesor de la familia AIFS podado, siguiendo un enfoque estilo CREDIT (Track B). El checkpoint tiene un tamaño de aproximadamente 8,8 MiB y unos 2,17 millones de parámetros, lo que la sitúa en la categoría de modelos extremadamente ligeros.

El protocolo de evaluación es forzado por análisis y de un solo paso: el modelo recibe el estado de análisis y predice el siguiente paso, sin rollout autorregresivo ni emulación libre de 10 días. La campaña de evaluación empaquetada cubre África con 61 inicializaciones a las 00Z del año 2023. El canal de precipitación (`tp`) colapsó hacia condiciones secas en esta cabeza y queda fuera de alcance. No se dispone de información detallada sobre el número de tokens de entrenamiento ni la composición exacta del dataset, ya que no es un modelo de lenguaje y la model card no los detalla.

## Capacidades
- Predicción de temperatura a 2 metros (`2t`) en África a corto plazo, en modo forzado por análisis y de un solo paso.
- Emisión simultánea de tres variables: `tp`, `msl` y `2t` (aunque `tp` no es fiable).
- Inferencia en CPU con latencia de aproximadamente 2,5 segundos por paso de +6 horas en un i7-11800H.
- Ejecución en portátil y en Hugging Face Spaces gracias a su tamaño reducido.
- Inspección y experimentación docente: el modelo es pequeño y auditable.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No soporta capacidades multilingües (no procesa texto).
- No soporta rollout autorregresivo ni predicción libre a 10 días.

## Casos de uso
- Docencia universitaria en meteorología: el modelo se puede cargar en un portátil y ejecutar en CPU para ilustrar destilación, evaluación de RMSE/ACC y el efecto de la hora de inicialización (00Z, 06Z, 12Z, 18Z) sobre el error.
- Prototipado de demos interactivas en Hugging Face Spaces: con 2,17 M de parámetros y ~2,5 s por paso, es viable desplegar un dashboard que muestre mapas de temperatura para una inicialización dada.
- Evaluación reproducible de investigación: los artefactos de evaluación y las tablas completas están en el repositorio de GitHub, lo que permite reproducir las métricas empaquetadas (61 inicializaciones 00Z de 2023) y comparar variantes.
- Formación de servicios meteorológicos nacionales (NMHS): sirve como ejemplo didáctico de un emulador ligero forzado por análisis, sin sustituir los pronósticos oficiales.
- Experimentación con destilación de profesores AIFS: el checkpoint permite estudiar cómo un profesor podado transfiere habilidad a un estudiante CNN de tamaño mínimo.
- Integración en pipelines de evaluación climática: al ser PyTorch puro y ejecutable en CPU, se puede incorporar en scripts de validación automatizada dentro de CI para comprobar que las métricas no se degradan.
- Base para adaptaciones regionales: aunque los adaptadores LoRA/ENACTS por país no están incluidos, el modelo sirve como punto de partida para experimentar con ajuste fino regional.

## Benchmarks y rendimiento
Datos empaquetados para África (61 inicializaciones 00Z, 2023), solo un paso forzado por análisis. Las columnas son horas de inicialización del análisis, no plazos de rollout autorregresivo.

| Inicializacion (IC) | RMSE (°C) | ACC | Bias (°C) |
|---|---:|---:|---:|
| 00Z (principal) | 1,38 | 0,97 | −0,12 |
| 06Z | 7,80 | 0,45 | −5,33 (frío sistemático) |
| 12Z | 4,38 | 0,75 | −1,12 |
| 18Z | 3,23 | 0,84 | +1,30 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no aplica en sentido estricto; el checkpoint ocupa ~8,8 MiB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no son necesarias; el modelo está pensado para CPU (i7-11800H como referencia).
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch en CPU, paquete `lapai-forecast-africa` vía pip, `run_mvula.py` (info/bench/dashboard) y Apptainer. No hay producto ONNX/INT8 finalizado.
- Latencia: ~2,5 s por paso de +6 horas en i7-11800H. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mvula v5 student | ~2,17 M | Un paso forzado por análisis, África | RMSE 1,38 °C (00Z), ACC 0,97 | Apache-2.0 (código); pesos para investigación | Hugging Face + GitHub |
| Profesor AIFS (familia) | no disponible | NWP global | no disponible | Términos originales | No redistribuido aquí |
| CREDIT (estilo) | no disponible | Emulación NWP | no disponible | no disponible | Referencia metodológica |

No se dispone de datos comparativos cuantitativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- No es un emulador NWP global de 10 días ni un sistema operativo de pronóstico oficial; no debe usarse para decisiones operativas.
- Solo admite un paso forzado por análisis; no soporta rollout autorregresivo.
- El canal de precipitación (`tp`) colapsó hacia condiciones secas y queda fuera de alcance.
- Fuerte sesgo frío sistemático en inicializaciones 06Z (bias −5,33 °C, RMSE 7,80 °C), lo que limita su uso fuera de la campaña 00Z.
- La evaluación empaquetada se limita a 61 inicializaciones 00Z de 2023; la generalización a otros años no está documentada.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de predicciones no realistas fuera del dominio de entrenamiento.
- Licencia: el código es Apache-2.0, pero los pesos del estudiante son para investigación y evaluación (ver NOTICE); los pesos del profesor no se redistribuyen.
- No hay adaptadores LoRA/ENACTS por país ni versión lista para smartphone.
- No hay producto ONNX/INT8 finalizado; el despliegue en producción requeriría trabajo adicional.

## Enlaces
- Hugging Face: https://huggingface.co/C4E-Mvula/mvula-v5-student
- Repositorio de código: https://github.com/msovara/lapai-forecast-africa
- Programa Code for Earth: https://codeforearth.ecmwf.int/
- Informe y paper preliminar: carpeta `reports/` del repositorio (incluye `DRAFT_PAPER_MVULA_V5.pdf`)
