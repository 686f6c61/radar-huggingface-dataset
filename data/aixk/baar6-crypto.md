# aixk/BAAR6-crypto

## Resumen

BAAR6-crypto es un modelo de clasificación tabular publicado por el usuario aixk en Hugging Face, disponible como exportación ONNX y en formato safetensors. No es un modelo de lenguaje, sino un artefacto entrenado sobre datos tabulares (posiblemente series financieras o de criptoactivos, dado el nombre y la terminología de la model card: trades, win rate, profit factor, max drawdown). La model card indica que la salida consta de cuatro valores (`p_l`, `p_s`, `std_l`, `std_s`) y una estructura de 2.908 árboles sobre un espacio de entrada de 253 características.

El modelo se presenta como resultado de un pipeline propio denominado "Unified v12.4", con un tamaño de exportación ONNX de 5,20 MB y 241.758 parámetros declarados en los metadatos del Hub. Su relevancia es limitada a efectos prácticos: no hay documentación de arquitectura, datos de entrenamiento ni validación más allá de una única métrica out-of-sample, y los resultados reportados (retorno negativo, profit factor 0,64) indican un rendimiento pobre en el conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de árboles (2.908 árboles); arquitectura base no especificada |
| Parametros totales | 241.758 (metadatos del Hub) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (modelo tabular; entrada de 253 características) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La model card describe un modelo de tipo "Unified v12.4 ONNX" con forma de entrada `N x 253` y cuatro salidas (`p_l`, `p_s`, `std_l`, `std_s`). El número de árboles indicado es 2.908, lo que sugiere un ensemble basado en árboles de decisión (posiblemente gradient boosting), aunque no se especifica el algoritmo exacto ni el framework de entrenamiento. El tamaño de exportación en ONNX es de 5,20 MB.

No se documenta el número de tokens u observaciones de entrenamiento, la composición del dataset, ni ninguna técnica de ajuste (RLHF, DPO u otras). La model card menciona un dataset `aixk/xx` con una partición 60/20/20 y un campo `Full Refit=False`, pero sin detalles sobre variables, periodo temporal, fuente de datos ni preprocesado.

## Capacidades

- Clasificación tabular sobre vectores de 253 características.
- Producción de cuatro salidas numéricas por instancia: dos probabilidades (`p_l`, `p_s`) y dos desviaciones o incertidumbres (`std_l`, `std_s`).
- Ejecución vía runtime ONNX.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni soporte de agentes.
- No es multilingüe: no procesa lenguaje natural.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Clasificación de señales en datos tabulares: el modelo puede aplicarse a vectores de 253 variables para obtener probabilidades y desviaciones, integrándose en un pipeline de inferencia ONNX.
- Prototipado de sistemas de decisión binaria: las salidas `p_l` y `p_s` permiten umbralizar decisiones con una estimación de incertidumbre asociada (`std_l`, `std_s`).
- Evaluación de estrategias sobre datos históricos: el formato de la model card (trades, win rate, profit factor, max drawdown) indica que se concibió para evaluar señales en un entorno de trading, aunque los resultados reportados son negativos.
- Pipeline de feature engineering: puede servir como bloque de clasificación dentro de un sistema mayor que alimente 253 características ya calculadas.
- Despliegue ligero en edge o servidor: con 5,20 MB en ONNX, es viable ejecutarlo en CPUs sin GPU y con baja latencia.
- Referencia académica o de comparación: útil como ejemplo de exportación ONNX de un ensemble de árboles para clasificación tabular.

## Benchmarks y rendimiento

La model card reporta una única evaluación out-of-sample con partición 60/20/20:

| Metrica | Valor |
|---|---|
| Trades | 525 |
| Win rate (WR) | 30,9 % |
| Retorno (Ret) | -60,73 % |
| Profit factor (PF) | 0,64 |
| Max drawdown (MDD) | -61,97 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es esperable al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el artefacto ONNX ocupa 5,20 MB y el modelo puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) con uso mínimo de memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración en servicios Python con `onnxruntime`, o conversión a otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del ensemble de árboles, se espera baja latencia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación tabular con salidas probabilísticas y de incertidumbre).

## Limitaciones y advertencias

- Rendimiento pobre reportado en el propio conjunto out-of-sample: retorno de -60,73 %, profit factor de 0,64 y max drawdown de -61,97 %. No debe usarse como señal operativa sin validación adicional.
- Documentación insuficiente: no se especifican variables de entrada, periodo de entrenamiento, fuente de datos ni metodología de evaluación.
- Riesgo de sobreajuste: el dataset `aixk/xx` no está detallado y la partición 60/20/20 no garantiza generalización.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información de sesgos ni de robustez ante distribución distinta a la de entrenamiento.
- No apto para tareas de lenguaje natural, visión ni razonamiento simbólico.
- El número de descargas (0) y la ausencia de documentación adicional indican que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aixk/BAAR6-crypto
- Dataset referenciado en la model card: `aixk/xx` (sin URL directa disponible en la información proporcionada)
