# aiden-jeon/tabsil

## Resumen

TabSil es un modelo fundacional para datos tabulares desarrollado por Aiden-Jeon. A diferencia de los modelos de lenguaje, su entrada es una tabla de entrenamiento y su salida son predicciones sobre las filas de test en un único forward pass, sin pasos de gradiente sobre los datos del usuario (aprendizaje en contexto). Un mismo conjunto de pesos cubre tanto clasificación como regresión.

El modelo combina diseños publicados de TabPFN-3.5, Kumo-Tabular y TabICLv2 en una arquitectura denominada `column_row_transformer`, con 221.553.734 parámetros y pesos en safetensors. Se entrenó exclusivamente sobre tablas sintéticas generadas a partir del prior de grafos SCM de TabICLv2, ampliado con transformaciones de tabla adaptadas del prior de Kumo-Tabular.

Es relevante porque evita el reentrenamiento por tarea: con un único checkpoint se puede clasificar o regresar sobre tablas nuevas en una sola pasada. La versión descrita en esta ficha son los pesos v1.2, que sustituyen a v1 y v1.1 y se distribuyen bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | column_row_transformer (etapas de columna/fila + etapa en contexto) |
| Parametros totales | 221.553.734 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 filas de entrenamiento y 6.000 características (límites de evaluación); entrenado hasta 10.240 filas y 100 características |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques. Un codificador de celdas al estilo TabPFN-3.5 normaliza z-score cada característica sobre las filas de entrenamiento, añade indicador de valores ausentes, agrupa 3 características por token y suma features de Fourier aprendidas y rangos ECDF dentro de columna, con anchura 256. Le siguen seis pares intercalados de bloque de columna (256 puntos inductivos que resumen las filas de entrenamiento) y bloque de fila (4 tokens CLS por fila, 4 cabezas), cuyas 4 salidas CLS se unen en un vector de fila de 1.024 dimensiones. La etapa en contexto final tiene 24 capas, 16 cabezas y anchura 1.024; las filas de test atienden solo a las de entrenamiento y nunca entre sí. La temperatura de atención usa RMSNorm q/k sin ganancia multiplicada por un log-scale aprendido, con puerta de consulta al estilo QASSMax de TabICLv2.

La salida de clasificación emplea un decodificador de recuperación para muchas clases (hasta 160) y la de regresión predice 999 cuantiles con pérdida pinball, convertidos en una distribución sobre 5.000 buckets. El entrenamiento siguió el currículo de TabICLv2 en dos etapas: la etapa 1 (250.000 pasos, tablas de 1.024 filas con 30-90% de filas de entrenamiento, prior `graph_scm`) usó 32 GPU H100 durante 49,8 horas (1.593 H100-horas); la etapa 2 (10.000 pasos, tablas de 400 a 10.240 filas, prior `graph_scm_hicard_missing`) partió de los pesos de la etapa 1 con optimizador nuevo. Se usó Muon en todos los parámetros, bf16 con matmuls TF32, `torch.compile`, lotes de 256 tablas y una tarea por paso. La inferencia es un ensemble de 8 miembros con barajado de características y clases, columna identificadora de fila, cuatro transformaciones numéricas cíclicas y codificación one-hot para categóricas de hasta 20 categorías.

## Capacidades

- Clasificación tabular con hasta 160 clases en un único forward pass, sin ajuste fino.
- Regresión tabular mediante predicción de 999 cuantiles y distribución sobre 5.000 buckets.
- Aprendizaje en contexto: la tabla de entrenamiento se aporta en la propia llamada y el modelo predice las filas de test.
- Manejo de valores ausentes mediante indicador de celda y transformaciones del prior de entrenamiento.
- Soporte de columnas categóricas de alta cardinalidad (columnas de recuento log(1+n)).
- Soporte de tablas anchas: reparto balanceado de columnas en miembros cuando se superan 768 columnas.
- Ensemble interno de 8 miembros configurable desde `config.json`.
- No dispone de tool calling, capacidades de agente, visión, audio ni multilingüismo.

## Casos de uso

- Scoring de riesgo crediticio: se aporta la cartera histórica como tabla de entrenamiento y el modelo puntúa las solicitudes nuevas en una pasada, sin reentrenar por cada campaña.
- Predicción de abandono de clientes: con un histórico de características de usuario y etiqueta de baja, se clasifican los clientes activos; el soporte de valores ausentes encaja con datos CRM incompletos.
- Detección de fraude en transacciones: clasificación binaria sobre tablas de transacciones, aprovechando que la mitad de las tablas de entrenamiento del modelo fueron binarias.
- Predicción de precios o demanda: la cabeza de regresión con 999 cuantiles permite obtener intervalos de predicción, útil para planificación de inventario.
- Triaje clínico sobre datos tabulares de pacientes: clasificación con variables numéricas y categóricas mixtas y valores ausentes, sin necesidad de pipeline de entrenamiento propio.
- Etiquetado rápido de datasets internos: uso como baseline inmediato para validar la calidad de un conjunto de datos tabular antes de invertir en un modelo específico.
- Evaluación de tablas anchas de sensores o logs agregados: el reparto balanceado de columnas permite procesar tablas de más de 768 columnas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 221,5 millones de parámetros en bf16 los pesos ocupan aproximadamente 0,44 GB, aunque el consumo real depende del tamaño de la tabla de entrenamiento y del ensemble de 8 miembros.
- GPU recomendadas: el entrenamiento usó 32×H100; para inferencia no se especifican modelos concretos.
- GPU de consumo: no se confirma compatibilidad con GPU consumer en la información disponible.
- Opciones de despliegue: la librería `tabsil` (versión 0.1.1 o posterior) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles; la model card indica que `fit` ejecuta las filas de entrenamiento una vez y `predict` solo las filas de test, lo que reduce el coste por predicción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (filas/caracteristicas) | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabSil (v1.2) | 221.553.734 | hasta 1.000.000 filas / 6.000 características en evaluación | Aprendizaje en contexto, clasificación y regresión | apache-2.0 | Hugging Face (aiden-jeon/tabsil) |
| TabPFN-3.5 | no disponible | límites de evaluación equivalentes según la model card | Aprendizaje en contexto | no disponible | no disponible |
| Kumo-Tabular | no disponible | no disponible | Prior tabular con transformaciones | no disponible | no disponible |
| TabICLv2 | no disponible | no disponible | Currículo de entrenamiento con prior de grafos SCM | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con tablas sintéticas del prior, no con datos reales; el rendimiento fuera de la distribución del prior puede degradarse.
- Límite de entrenamiento de 10.240 filas y 100 características, aunque la evaluación se declara hasta 1.000.000 de filas y 6.000 características; la extrapolación más allá de lo entrenado no está garantizada.
- La versión v1 admitía hasta 60.000 filas en entrenamiento; v1.2 reduce ese límite, lo que puede afectar a tablas muy grandes.
- La inferencia depende de un ensemble de 8 miembros y de transformaciones concretas; cambiar `config.json` altera los resultados y rompe la comparabilidad con las cifras publicadas.
- Riesgo de calibración deficiente en clasificación con muchas clases o en regresión con colas extremas; no se aportan métricas de calibración.
- No hay información sobre sesgos: al entrenar con datos sintéticos, los sesgos del prior no están documentados.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte.
- Existe una versión posterior, TabSil 1.5 (aiden-jeon/tabsil-1-5), que `tabsil` 0.2.2 o posterior descarga por defecto; conviene fijar la versión para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiden-jeon/tabsil
- Versión TabSil 1.5: https://huggingface.co/aiden-jeon/tabsil-1-5
- Repositorio de código: https://github.com/Aiden-Jeon/tabsil
- Paper TabICLv2: https://arxiv.org/abs/2602.11139
- Referencia arXiv 2611.23001: https://arxiv.org/abs/2611.23001
- Referencia arXiv 2609.17895: https://arxiv.org/abs/2609.17895
