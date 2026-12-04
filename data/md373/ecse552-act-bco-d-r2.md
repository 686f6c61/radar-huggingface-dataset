# md373/ecse552-act-bco-D-r2

## Resumen

md373/ecse552-act-bco-D-r2 es un checkpoint de robótica basado en ACT (Action Chunking Transformer), el modelo de imitación propuesto por Zhao et al. para aprendizaje de políticas de manipulación a partir de demostraciones. Lo publica el usuario md373 en el marco del proyecto de la asignatura ECSE 552 de la Universidad McGill, titulado "Learning to Manipulate a New Object from Action-Free Videos", y se entrena sobre el dataset Autobrik/ecse552-ocbench-block en una revisión concreta del mismo.

El checkpoint emplea la implementación original de ACT sin modificar, pero con adaptaciones en el pipeline de datos: solo se usan imágenes (el estado del robot se pone a cero), las 7 dimensiones de acción del proyecto se rellenan con ceros hasta las 14 de ACT, y los episodios son de longitud variable. La frecuencia de control es de 10 Hz con chunks de 20 acciones (2 segundos por chunk), frente a los 100 pasos a 50 Hz del ACT original.

Es relevante como ejemplo reproducible de reutilización de un modelo de imitación para un dominio concreto (manipulación de un objeto nuevo a partir de vídeos sin acciones), con artefactos de entrenamiento completos (checkpoints, estadísticas de normalización, historial de pérdidas y procedencia). No es un modelo de lenguaje ni un modelo fundacional general: es una política visomotora específica de tarea, con 1,3 GB de pesos y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), implementación original sin modificar |
| Parametros totales | no disponible (repo de 1,3 GB con múltiples checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; ventana de observación definida por el dataset) |
| Tipos de cuantizacion | no disponible (checkpoints en formato nativo de PyTorch) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | checkpoints de PyTorch (`policy_best.ckpt`, `policy_last.ckpt`, `selected.ckpt`) |
| Entrada | imágenes (estado del robot a cero) |
| Salida | 7 dimensiones de acción (objetivos articulares absolutos), rellenadas a 14 |
| Frecuencia de control | 10 Hz, chunk de 20 acciones (2 s) |
| Dataset de entrenamiento | Autobrik/ecse552-ocbench-block, revisión `e3d9dc6c4a97d3fe51d86837b86c5ae4ea54a7de` |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con un cuello de botella de variación latente (CVAE) que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de imitación. Esta ficha reutiliza la implementación original de tonyzhaozh/act sin cambios de código; las diferencias están en la configuración de datos y de acciones descritas en la model card.

El entrenamiento se realizó sobre el dataset Autobrik/ecse552-ocbench-block con episodios de longitud variable. Se emplean solo imágenes como observación y las acciones se representan como objetivos articulares absolutos en 7 dimensiones, rellenadas con ceros hasta las 14 de la implementación original. El chunk de 20 acciones a 10 Hz equivale temporalmente al chunk de 100 a 50 Hz de ACT. El repositorio incluye varios runs organizados como `n<demos>/seed<k>/`, con checkpoints de mejor y última validación, un `selected.ckpt` elegido por rendimiento en rollouts de validación, estadísticas del dataset, historial de pérdidas por época y metadatos de procedencia. Los runs pueden combinar colecciones oracle (d) y objetivos pseudo-etiquetados (b)/(c), listados en `act_run.json`.

## Capacidades

- Predicción de trayectorias de acciones articulares para manipulación robótica a partir de observaciones visuales.
- Ejecución de políticas de imitación con chunking temporal (20 acciones por inferencia a 10 Hz).
- Aprendizaje a partir de demostraciones, incluyendo configuraciones con objetivos pseudo-etiquetados derivados de vídeos sin acciones.
- Normalización de acciones mediante `dataset_stats.pkl`, incluida en cada run.
- Soporte para múltiples colecciones de datos en un mismo entrenamiento (oracle y pseudo-etiquetadas).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de pensamiento.

## Casos de uso

- Manipulación de un objeto nuevo en laboratorio: el checkpoint `selected.ckpt` puede cargarse con `action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device)` y ejecutarse sobre el entorno de evaluación del proyecto para reproducir los resultados de test.
- Reproducción de experimentos académicos: los artefactos (`history.json`, `act_run.json`, `provenance.json`) permiten auditar la configuración exacta, la división de datos y la evolución de la pérdida de cada run.
- Comparación de estrategias de etiquetado: los runs con colecciones oracle (d) frente a pseudo-etiquetadas (b)/(c) sirven para medir el impacto de objetivos derivados de vídeos sin acciones en el rendimiento final.
- Estudio del efecto del número de demostraciones: la estructura `n<demos>/seed<k>/` permite analizar curvas de aprendizaje variando el número de demostraciones y la semilla.
- Base para ajuste fino en una tarea de manipulación relacionada: al ser ACT sin modificar y con licencia MIT, puede reutilizarse como inicialización para otros datasets de imitación con el mismo esquema de acciones.
- Docencia y prácticas de robótica: sirve como ejemplo completo de pipeline de imitación visomotora con checkpoints intermedios y métricas de validación.
- Evaluación de robustez ante cambios de cámara o iluminación: al depender solo de imágenes, permite estudiar la sensibilidad de la política a variaciones visuales en el entorno de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas de éxito en test ni comparaciones cuantitativas con otras políticas; solo menciona que `selected.ckpt` es el checkpoint evaluado en test y que se eligió por rendimiento en rollouts de validación sobre el conjunto fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo completo ocupa 1,3 GB e incluye varios checkpoints. Un único checkpoint de ACT suele requerir menos de 2 GB en FP32, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Al ser una política pequeña de imitación, es probable que quepa en GPUs de consumo, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño del repo es plausible, pero debe verificarse con el checkpoint concreto.
- Opciones de despliegue: carga mediante la API del proyecto (`action_free.act_original.ActPolicy`), que depende del repositorio de código del proyecto; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. La frecuencia de control objetivo es 10 Hz, lo que fija un presupuesto de 100 ms por inferencia de chunk, pero no se aportan medidas reales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Acciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| md373/ecse552-act-bco-D-r2 | ACT original | Imágenes (estado a cero) | 7 dims, chunk 20 a 10 Hz | MIT | Hugging Face |
| ACT original (tonyzhaozh/act) | ACT | Imágenes + estado | 14 dims, chunk 100 a 50 Hz | MIT | GitHub |
| Diffusion Policy (referencia de la literatura) | Política de difusión | Imágenes + estado | Variable | MIT | Repositorio público |
| VQ-BeT (referencia de la literatura) | Transformer con cuantización vectorial | Imágenes + estado | Variable | MIT | Repositorio público |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a arquitectura, formato de entrada/salida y licencia.

## Limitaciones y advertencias

- Modelo específico de tarea: entrenado únicamente sobre Autobrik/ecse552-ocbench-block; no generaliza a otros objetos, entornos o morfologías sin reentrenamiento.
- Dependencia exclusiva de imágenes: el estado del robot se pone a cero, lo que puede degradar la precisión en tareas donde la propiocepción es informativa.
- Representación de acciones particular: 7 dimensiones rellenadas a 14 y objetivos articulares absolutos; incompatible directamente con políticas que esperen acciones relativas o 14 dimensiones reales.
- Frecuencia de control de 10 Hz: insuficiente para tareas que requieran control reactivo de alta frecuencia.
- Sin datos de benchmarks ni métricas de éxito publicadas: no es posible estimar su rendimiento en producción a partir de la información disponible.
- Riesgo de sobreajuste a las condiciones visuales del dataset (cámaras, iluminación, fondo); no se documentan evaluaciones de robustez.
- Licencia MIT: permite uso comercial y modificación, pero el modelo carece de garantías y el autor no ofrece soporte.
- Sin sesgos lingüísticos ni de alucinación aplicables al no ser un modelo de lenguaje; el riesgo relevante es el fallo silencioso de la política en estados fuera de distribución.
- Repositorio con múltiples checkpoints y runs: es necesario seleccionar explícitamente el checkpoint (`selected.ckpt`) y cargar `dataset_stats.pkl` para una normalización correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/md373/ecse552-act-bco-D-r2
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- Implementación original de ACT: https://github.com/tonyzhaozh/act
- Código del proyecto: https://github.com/BrikHMP18/ecse-552-project
