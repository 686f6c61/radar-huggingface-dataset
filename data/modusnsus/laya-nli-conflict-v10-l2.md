# Modusnsus/laya-nli-conflict-v10-l2

## Resumen

laya-nli-conflict-v10-l2 es un checkpoint de clasificación de texto desarrollado por Modusnsus (proyecto modusensus) como parte de un programa de investigación sobre cabezas de clasificación NLI orientadas a la detección de conflictos de memoria. Se construye mediante fine-tuning del modelo base convaiinnovations/laya-multilingual, un encoder multilingüe de aproximadamente 322 millones de parámetros, y se entrena sobre el dataset nyu-mll/multi_nli para producir decisiones tipadas (typed decisions) dentro de un paradigma que el autor denomina "system-one".

El modelo es relevante no por su rendimiento operativo, sino como artefacto de investigación: la propia model card lo etiqueta explícitamente como "research archive, NOT delivered". Este checkpoint (ronda 10, rerun L2 de la configuración v9) falló las puertas de aceptación de su ronda y nunca se publicó como modelo de producción. Su interés técnico radica en que, junto con otras dos ejecuciones de configuración idéntica (v9 y S2), evidencia una variabilidad extrema en la métrica B2 (de 0,3877 a 0,8890, un rango de 50 puntos porcentuales) que cruza el umbral de decisión de 0,5, lo que motivó un cambio de protocolo de evaluación en la ronda 11.

No debe confundirse con el modelo de producción vigente, slow-stack/laya-nli-conflict-v12, que lo sustituye. Este checkpoint se subió únicamente por motivos de procedencia y respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de convaiinnovations/laya-multilingual; encoder de referencia jhu-clsp/mmBERT-base) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cabeza de clasificación NLI construida sobre el encoder multilingüe laya-multilingual. El artefacto de configuración rl_agent_config.json registra el uso del encoder jhu-clsp/mmBERT-base, precisión bf16 y un umbral τ(noul) = 1,0284. El entrenamiento se realizó en un kernel de GPU de Kaggle (daphnelaurent/laya-nli-conflict-ce) sobre el dataset daphnelaurent/nli-conflict-pairs v15, con nyu-mll/multi_nli como dataset declarado. La configuración indica no_rl: true, es decir, sin refuerzo por aprendizaje (RL) en esta ejecución.

La innovación metodológica no está en la arquitectura sino en el protocolo: la ronda 10 ejecutó tres veces la misma configuración byte a byte (v9, S2 y este L2) para medir la estabilidad de las métricas. Los resultados revelaron una oscilación de 1,6 puntos porcentuales en validación principal (0,9050 / 0,8940 / 0,8890), un rango de τ(noul) de 1,03 a 1,19 y, sobre todo, una métrica B2 que varió entre 0,889, 0,3877 y 0,6951 en las tres ejecuciones. Esta dispersión motivó que la ronda 11 preinscribiera un protocolo de mediana multi-ejecución con un instrumento de familia isomórfica de 9 casos.

## Capacidades

- Clasificación de texto NLI (inferencia de lenguaje natural) orientada a detección de conflictos de memoria.
- Producción de decisiones tipadas (typed decisions) según el paradigma system-one del autor.
- Calibración de probabilidades: el artefacto val_probs.json contiene un volcado de probabilidades sobre validación congelada, con ECE de 0,0408.
- Clasificación multilingüe potencial heredada del encoder base (no confirmada en la información disponible).
- No se documentan capacidades de generación de texto, razonamiento abierto, código, matemáticas, visión, tool calling ni uso como agente.

## Casos de uso

- Investigación sobre estabilidad de métricas en clasificación NLI: sirve como una de las tres ejecuciones de referencia para estudiar la varianza entre ejecuciones idénticas y justificar protocolos de mediana multi-ejecución.
- Auditoría de calibración: el volcado de probabilidades congeladas (val_probs.json) permite reproducir análisis de ECE y curvas de fiabilidad sobre un conjunto de validación fijo de 1000 ejemplos.
- Reproducibilidad y procedencia: el manifiesto SHA256 y el registro de ronda (HANDOFF_NLI_V10.md) permiten verificar la integridad del artefacto en estudios de trazabilidad de experimentos.
- Detección de conflictos de memoria en pipelines de diálogo, como componente experimental dentro de un sistema mayor, siempre que se asuma que este checkpoint concreto no superó las puertas de aceptación.
- Estudio de sesgos diagnósticos: el conjunto de diagnóstico de sesgo (12/14 en esta ejecución) permite analizar patrones de error sistemáticos en cabezas NLI.
- Comparación de configuraciones de encoder: al compartir configuración con v9 y S2, permite aislar el efecto del encoder y del umbral τ(noul) en el rendimiento final.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en validación principal | 0,889 |
| ECE en validación | 0,0408 |
| Tamano del conjunto de validación | 1000 |
| Nuevos-10 (new-10) | 9/10 |
| Diagnostico de sesgo | 12/14 |
| Puertas superadas | 9/12 |
| B2 (metrica del autor) | 0,6951 |

Comparación entre las tres ejecuciones de configuración idéntica:

| Ejecucion | Val. principal | τ(noul) | B2 |
|---|---|---|---|
| v9 | 0,9050 | 1,03–1,19 | 0,889 |
| S2 | 0,8940 | 1,03–1,19 | 0,3877 |
| L2 (este) | 0,8890 | 1,0284 | 0,6951 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bf16 (322 M de parámetros), con margen para activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada), con endpoints_compatible según las etiquetas; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| laya-nli-conflict-v10-l2 | 321,9 M | no disponible | val 0,889; 9/12 puertas | apache-2.0 | Archivo de investigación, no entregado |
| laya-nli-conflict-v12 | no disponible | no disponible | no disponible | no disponible | Producción (sustituye a v4) |
| laya-nli-conflict-v10-s2 | no disponible | no disponible | val 0,8940; B2 0,3877 | no disponible | Ejecución de referencia misma configuración |
| convaiinnovations/laya-multilingual | no disponible | no disponible | no disponible | no disponible | Modelo base |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entregado: falló las puertas de aceptación de su ronda y no debe usarse en producción.
- Inestabilidad métrica severa: la métrica B2 oscila 50 puntos porcentuales entre ejecuciones idénticas, cruzando el umbral de decisión de 0,5; lecturas de una sola ejecución carecen de poder de decisión.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas no calibradas fuera del conjunto de validación congelado.
- Sesgos conocidos: el diagnóstico de sesgo solo supera 12 de 14 casos, lo que indica patrones de error sistemáticos no resueltos.
- Idiomas: no se documentan los idiomas soportados; el multilingüismo heredado del encoder base no está verificado para esta cabeza.
- Licencia apache-2.0 permite uso comercial, pero el estado de archivo de investigación y la falta de validación desaconsejan cualquier despliegue.
- El modelo de producción vigente es slow-stack/laya-nli-conflict-v12; cualquier evaluación debe hacerse contra ese checkpoint, no contra este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v10-l2
- Modelo de producción v12: https://huggingface.co/slow-stack/laya-nli-conflict-v12
- Ejecución de referencia S2: https://huggingface.co/slow-stack/laya-nli-conflict-v10-s2
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio del proyecto: https://github.com/modusensus
- Manifiesto SHA256: https://github.com/modusensus/laya/blob/main/kaggle_eval/archive_sha256_manifest.txt
- Registro de ronda y puertas: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V10.md
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
