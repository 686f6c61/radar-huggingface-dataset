# kabartay/fintfm-multiclass

## Resumen

FinTFM (synthetic-only) multiclass es un checkpoint de representación tabular desarrollado por el usuario kabartay, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo de clasificación tabular basado en in-context learning y entrenado exclusivamente con datos sintéticos, sin ningún dato real. El checkpoint `dr74-mc-s0.pt` es la variante multiclase de la familia FinTFM y está pensado para servir como representación congelada sobre la que aplicar una readout por hoja (linear probe con bags de partición).

El modelo resuelve el problema de clasificación tabular multiclase de hasta 10 clases y 136 características, empleando un prior sintético que combina tareas de dominio financiero y tareas genéricas generadas mediante un modelo estructural-causal. Con 888.090 parámetros y un tamaño de fichero de 3.598.528 bytes, es un modelo muy compacto orientado a investigación y benchmarking, no a despliegue en producción generalista.

Su relevancia actual radica en su participación en TabArena-Lite, donde la entrada asociada alcanza 874 Elo en la tarea multiclase sobre 8 datasets, frente a 829 Elo de la configuración de control sin representación. Esto sugiere que, a diferencia de la variante binaria, en el caso multiclase el rendimiento está impulsado principalmente por la representación aprendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Representación tabular con in-context learning (familia FinTFM); split attention |
| Parametros totales | 888.090 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint fp16 en entrenamiento; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | No disponible (modelo tabular, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) |
| Tamaño del fichero | 3.598.528 bytes |
| SHA-256 | `14d5b4d561fbea6e35c7a30dc2644cb8f64f437c25d62da087ee960717cc8f4d` |
| Clases máximas | 10 |
| Características máximas | 136 |
| Pipeline | tabular-classification |
| Librería | pytorch |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia FinTFM en su variante synthetic-only, con un mecanismo de split attention y un total de 888.090 parámetros, la misma arquitectura que el checkpoint binario pero con `max_classes` fijado en 10. El modelo se emplea como representación congelada sobre la que se aplica una readout por hoja (FinTFM-LinProbe con bags de partición), de modo que el checkpoint no se reentrena para cada tarea downstream.

El entrenamiento utilizó únicamente un prior sintético, sin datos reales. La configuración fue `--max-classes 10 --p-financial 0.5 --scm-legacy --permute-classes`, de forma que la mitad de las tareas provienen de un prior financiero y la otra mitad de un prior genérico de modelo estructural-causal. Se realizaron 6.000 pasos con batch global de 8, lo que equivale a 48.000 tareas, con semilla 0, sobre Kaggle T4x2 con DDP y fp16. La receta está registrada en `runs/kaggle-ts-dr74-mc-s0/dr74-mc-s0/recipe.yaml` y el código fijado en el commit `a901cdc` (versión de paquete 0.7.1). No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación tabular multiclase de hasta 10 clases y 136 características.
- Aprendizaje en contexto (in-context learning) sobre tareas tabulares sintéticas.
- Representación congelada reutilizable mediante linear probe por hoja con bags de partición.
- Modelado de tareas con estructura causal estructural (SCM legacy) y prior financiero.
- Permutación de clases durante el entrenamiento (`--permute-classes`) para robustez frente al orden de etiquetas.
- No soporta generación de texto, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües (el modelo no procesa lenguaje natural).

## Casos de uso

- Clasificación de riesgo crediticio sintético: el modelo puede emplearse como representación congelada sobre tablas financieras de hasta 136 características y 10 clases de riesgo, aprovechando que la mitad del prior de entrenamiento proviene de un dominio financiero.
- Benchmarking de métodos tabulares: sirve como baseline reproducible en TabArena-Lite para comparar linear probes, modelos lineales y boosted models sobre las mismas 8 tareas multiclase.
- Investigación en aprendizaje en contexto tabular: permite estudiar cómo una representación entrenada solo con datos sintéticos generaliza a tareas tabulares reales de distinta naturaleza.
- Detección de fraude con etiquetas múltiples: con hasta 10 clases, puede adaptarse a la clasificación de tipologías de fraude en transacciones tabulares anonimizadas.
- Segmentación de clientes: la readout por hoja permite asignar clientes a segmentos discretos a partir de features tabulares, sin reentrenar la representación.
- Prototipado rápido en entornos con pocos datos: al ser un modelo de 888.090 parámetros y 3,4 MB, se puede cargar y evaluar en un portátil o en una GPU consumer sin infraestructura pesada.
- Control experimental de representaciones: la configuración `no_rep` documentada permite medir la contribución exacta de la representación frente a un modelo sin ella, útil en estudios de ablación.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| Proxy suite (6 de 8 tareas multiclase) | Checkpoint actual | 994 Elo |
| Proxy suite (6 de 8 tareas multiclase) | Checkpoint multiclase anterior | 808 Elo |
| Proxy suite, victorias/derrotas | Checkpoint actual vs. anterior | 6 victorias, 0 derrotas |
| TabArena-Lite multiclase (8 datasets) | Entrada `fintfm_lp_mc_scr_bag8_1113` | 874 Elo |
| TabArena-Lite multiclase (8 datasets) | Cuatro bags | 865 Elo |
| TabArena-Lite, entrada global | Entrada completa | 931,9 Elo |
| TabArena-Lite multiclase, control sin representación (`no_rep`) | Misma configuración | 829 Elo |

En la comparación frente al control sin representación, la representación mejora en 7 de 8 datasets (test de signos p = 0,07), con un log loss mediano un 15,5% inferior y un empeoramiento del 2,0% en `hiva_agnostic`. Las tareas `letter` y `mfeat-factors` superan los límites del proxy suite y no se puntúan en él.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint de 888.090 parámetros; en la práctica, el cuello de botella es la memoria de la readout y los bags, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento documentado se realizó en Kaggle T4x2 con DDP y fp16.
- Cabe en GPU consumer: sí, en cualquier RTX 3060, RTX 4060, RTX 4090 o equivalente, e incluso en CPU para inferencia de una sola tarea.
- Opciones de despliegue: PyTorch nativo (formato `.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un modelo de menos de un millón de parámetros, la latencia vendrá dominada por el preprocesado tabular y la readout.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinTFM multiclase (`dr74-mc-s0`) | 888.090 | No disponible | 874 Elo en TabArena-Lite multiclase | Apache-2.0 | Hugging Face |
| FinTFM binario (checkpoint de la misma familia) | 888.090 (misma arquitectura, `max_classes` distinto) | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Modelos lineales y boosted models | No disponible | No aplica | Superan a FinTFM en tablas `mfeat-*` según §186 | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos tabulares de referencia (como TabPFN u otros foundation models tabulares) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; no ha visto datos reales, lo que puede limitar su generalización a distribuciones tabulares reales no representadas en el prior.
- El control sin representación (`no_rep`) obtiene 829 Elo frente a 874, pero la evidencia se apoya en 8 datasets, una repetición y un único fold; el intervalo de Elo del control es de +151 / -344, lo que indica alta incertidumbre.
- Las tablas con características tipo dígito (`mfeat-*`) quedan muy por detrás de modelos lineales y boosted models.
- Fuera de rango si hay más de 10 clases o más de 136 características.
- Las tareas `letter` y `mfeat-factors` superan los límites del proxy suite y no se evalúan en él.
- Licencia Apache-2.0, que permite uso comercial, pero el autor la describe como decisión del propietario y el modelo está orientado a investigación y benchmarking.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente en las probabilidades de clasificación, no documentada.
- No se documentan sesgos demográficos ni de otro tipo; al ser datos sintéticos, los sesgos del prior sintético podrían trasladarse a las predicciones.
- El campo `commit` almacenado en la procedencia está vacío, lo que dificulta la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kabartay/fintfm-multiclass
- Repositorio de código: https://github.com/kabartay/fintfm
