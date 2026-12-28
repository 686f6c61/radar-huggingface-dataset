# inclusionAI/LingSante-Pulse-RefineICL-2

## Resumen

LingSante-Pulse-RefineICL-2 es un modelo fundacional para datos tabulares desarrollado por inclusionAI, orientado tanto a clasificación como a regresión mediante aprendizaje en contexto (in-context learning). El modelo recibe una tabla de ejemplos etiquetados y predice probabilidades de clase o valores continuos para nuevas filas, sin necesidad de reentrenamiento.

La propuesta técnica central es el llamado Thinking System, que adapta características y combina predicciones usando los datos de entrenamiento, mientras que el modelo nativo utiliza el mismo checkpoint congelado con `thinking=False`. Según la model card, el sistema Thinking redujo el error medio en 137 de 193 conjuntos de datos comparado con los mismos checkpoints congelados.

Su relevancia actual radica en que compite en benchmarks tabulares establecidos (TabArena y BeyondArena) alcanzando la primera posición en TabArena Lite de clasificación con Elo 2107.04 (1/124) en modo Thinking, lo que lo sitúa como una alternativa open source a otros modelos fundacionales tabulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular con sistema Thinking sobre backbone congelado (detalle arquitectonico no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | mitnc-1.0 (licencia personalizada, etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se compone de dos modos que comparten el mismo checkpoint congelado: un modelo nativo que se invoca con `thinking=False` y un Thinking System activado por defecto. El Thinking System realiza una búsqueda sobre los datos de entrenamiento, calibración y predicción, eligiendo correcciones sobre filas de entrenamiento reservadas respetando los límites de grupo y el orden temporal. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

En cuanto a la innovación técnica, el sistema utiliza una política de clasificación y una política de regresión únicas para ambos benchmarks, y combina ocho estimadores internos con el checkpoint suministrado en el modelo nativo. La librería de inferencia es `refineicl` (Python 3.12), con soporte para DataFrames de pandas o arrays numéricos bidimensionales.

## Capacidades

- Clasificación tabular con predicción de probabilidades por clase.
- Regresión tabular con predicción de valores continuos.
- Aprendizaje en contexto: no requiere reentrenamiento para nuevas tareas, basta con suministrar ejemplos etiquetados.
- Modo Thinking System con búsqueda, calibración y predicción sobre datos de entrenamiento.
- Modo nativo (`thinking=False`) con estimadores basados en el backbone congelado.
- Serialización del contexto ajustado para reutilización en inferencia.
- Tratamiento de categorías no vistas como valores faltantes.
- Soporte de datos tabulares mixtos tras codificación previa de texto y timestamps.
- No se mencionan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Predicción de riesgo crediticio: el modelo puede ajustarse con un histórico etiquetado de solicitudes y estimar la probabilidad de impago de nuevos clientes usando el modo Thinking para calibrar sobre filas reservadas.
- Detección de fraude en transacciones: mediante aprendizaje en contexto, se puede introducir un lote de transacciones etiquetadas y obtener probabilidades para nuevas operaciones sin reentrenar.
- Modelado de precios inmobiliarios (regresión): el regresor permite estimar el valor de inmuebles nuevos a partir de un conjunto de comparables etiquetados, con soporte para variables categóricas codificadas.
- Pronóstico de demanda y series temporales tabulares: el respeto al orden temporal en la selección de correcciones del Thinking System lo hace adecuado para datos con estructura temporal.
- Evaluación comparativa en investigación tabular: el registro `RefineICL2-thinking` en TabArena y BeyondArena permite reproducir resultados y comparar contra otros modelos fundacionales tabulares.
- Sistemas de scoring en procesos industriales: puede aplicarse a la clasificación de piezas o lotes a partir de variables de sensores, usando el modo nativo cuando no se dispone de datos de validación suficientes.
- Pipelines de analítica en producción: el modelo admite serialización del contexto ajustado, lo que facilita desplegar clasificadores o regresores entrenados in-context con recarga del checkpoint desde `model_dir`.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelo congelado, comparación Native frente a Thinking):

| Benchmark | Tarea | Splits | Native Elo (rank) | Thinking Elo (rank) | Ganancia | Datasets mejorados |
|---|---|---:|---:|---:|---:|---:|
| TabArena | Clasificación | 594 | 1954.71 (6/123) | 1996.21 (2/123) | +41.50 | 27/38 |
| TabArena | Regresión | 222 | 2357.89 (7/117) | 2477.62 (5/117) | +119.72 | 13/13 |
| BeyondArena | Clasificación | 1.446 | 1420.26 (5/55) | 1437.84 (4/55) | +17.58 | 63/98 |
| BeyondArena | Regresión | 554 | 1440.47 (6/54) | 1513.61 (5/54) | +73.14 | 34/44 |
| TabArena Lite | Clasificación | 51 | 2025.01 (4/124) | 2107.04 (1/124) | no disponible | no disponible |
| TabArena Lite | Regresión | 51 | 2480.50 (10/118) | 2626.71 (7/118) | no disponible | no disponible |

En conjunto, el Thinking System mejora el error medio en 137 de 193 datasets frente a los mismos checkpoints congelados.

## Requisitos de hardware

- Tamano del repositorio: 1,3 GB, lo que sugiere que el checkpoint puede cargarse en GPU de consumo con memoria suficiente, aunque la VRAM exacta no se detalla en la informacion disponible.
- No se especifican GPU recomendadas ni modelos concretos (A100, H100, RTX 4090).
- Opciones de despliegue: uso directo en Python mediante la libreria `refineicl` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- El modo Thinking System implica un coste adicional de búsqueda y calibracion sobre datos de entrenamiento, superior al del modo nativo, aunque no se publican cifras.
- El modelo nativo permite `cache_context=False` para reducir el almacenamiento del modelo ajustado, a cambio de recalcular el soporte en la prediccion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos concretos sobre modelos comparables (parametros, contexto o licencia) para construir una comparativa cuantitativa. Los rankings Elo publicados (por ejemplo, 1/124 en TabArena Lite de clasificacion) indican el rendimiento relativo frente a una referencia de modelos, pero los nombres y especificaciones de esos competidores no se detallan.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-Pulse-RefineICL-2 | no disponible | no disponible | Elo 2107.04 (1/124) en TabArena Lite clasificacion | mitnc-1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte para el idioma ingles; el tratamiento de texto en otros idiomas requiere codificacion previa.
- Las categorias no vistas se tratan como valores faltantes, lo que puede degradar la prediccion en dominios con alta rotacion de categorias.
- Las columnas deben mantenerse en el mismo orden entre entrenamiento y prediccion; cualquier cambio invalida el contexto ajustado.
- Los modelos ajustados con contexto en cache contienen datos de entrenamiento: la model card recomienda mantenerlos privados por motivos de confidencialidad.
- La licencia es personalizada (mitnc-1.0) y no es MIT estandar; es necesario revisar el archivo LICENSE antes de un uso comercial.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de riesgo de alucinacion (concepto menos aplicable a modelos tabulares, pero relevante para la calibracion de probabilidades).
- Los resultados principales de la seccion 5 del informe tecnico usan politicas especificas por benchmark, distintas de la politica unica de la Appendix N, lo que puede afectar a la reproducibilidad de las cifras.
- El proyecto se encuentra en fase temprana: 0 descargas y 28 likes en Hugging Face en el momento de la consulta, sin ecosistema amplio de integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2
- Informe tecnico (PDF): refineicl-2-technical-report.pdf (enlazado desde la model card)
- Guia de instalacion y evaluacion en TabArena: integrations/tabarena/README.md
- Resultados completos: integrations/tabarena/full.csv
- Resultados TabArena Lite: integrations/tabarena/lite.csv
- Guia del metodo Thinking: integrations/thinking/README.md
- Resultados de la version anterior: benchmarks/results.csv
- Ejemplos de codigo: examples/native_classification.py, examples/native_regression.py, examples/classification.py, examples/regression.py
