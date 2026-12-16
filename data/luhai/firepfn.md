# LUHAI/FirePFN

## Resumen

FirePFN es un modelo fundacional para clasificación tabular basado en aprendizaje en contexto (in-context learning) y en la familia de redes prior-data fitted (PFN). Lo desarrolla LUH-AI y se distribuye a través de Hugging Face con el identificador `LUHAI/FirePFN`. El modelo recibe una tabla de entrenamiento etiquetada y predice las filas de test en un único forward pass, sin entrenamiento ni ajuste de hiperparámetros por dataset, lo que elimina el coste habitual de ingeniería de características y búsqueda de hiperparámetros en problemas tabulares.

La arquitectura combina un codificador de tablas congelado de NVIDIA (Kumo-Tabular, 10,0 M de parámetros) con un backbone de 6 bloques que mezclan filas de contexto mediante SSM bidireccional Mamba-3, atención lineal con compuerta y Gated DeltaNet, en el patrón `ssm, ssm, attn, ssm, deltanet, attn`. El modelo completo tiene 55,7 M de parámetros y un coste que crece linealmente con el número de filas de entrenamiento, lo que permite manejar tablas de millones de filas en una sola GPU.

Su relevancia actual radica en que propone una alternativa sin entrenamiento por dataset frente a los pipelines clásicos de gradient boosting (XGBoost, LightGBM, CatBoost) y frente a otros modelos fundacionales tabulares, con evaluación en los benchmarks TabArena, TALENT, BeyondArena y RamanBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador de tablas Kumo-Tabular congelado + 6 bloques (Mamba-3 SSM bidireccional, atención lineal con compuerta, Gated DeltaNet) + cross-attention de test sobre contexto |
| Parametros totales | 55,7 M (10,0 M corresponden al codificador Kumo-Tabular congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 filas de contexto durante el entrenamiento (etapa 2); por defecto 100.000 filas máximas en inferencia según el protocolo del paper |
| Tipos de cuantizacion | No disponible (pesos en float32, inferencia en bf16) |
| Idiomas soportados | No aplica (modelo tabular, no de lenguaje) |
| Licencia | BSD-3-Clause para los parámetros FirePFN; OpenMDW-1.1 para el codificador Kumo-Tabular embebido |
| Formato de pesos | Checkpoint PyTorch (`fire-pfn.ckpt`, 223 MB), cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

FirePFN se estructura en tres piezas. Primero, un codificador de filas basado en el modelo pretrained de NVIDIA Kumo-Tabular (variante large classifier, revisión `v1.0.1`), que se mantiene congelado y aporta 10,0 M de parámetros. Segundo, un backbone de 6 bloques que mezclan las filas de contexto siguiendo el patrón `ssm, ssm, attn, ssm, deltanet, attn`: SSM bidireccional Mamba-3, atención lineal con compuerta y Gated DeltaNet. Tercero, una cabeza de predicción en la que las filas de test leen el contexto mediante cross-attention con una temperatura dependiente de la longitud, y un decodificador produce las probabilidades de clase.

El entrenamiento se realizó en dos etapas. La etapa 1 entrenó desde cero durante 1000 épocas. La etapa 2 amplió las longitudes de contexto hasta 32.768 filas, ejecutada como tres ciclos cosenos de 250 épocas cada uno, donde cada ciclo continúa desde el modelo final del ciclo anterior; el checkpoint publicado es el modelo final del tercer ciclo. Los datos de entrenamiento son exclusivamente tablas sintéticas generadas con la prior `graph_scm` de TabICLv2, sin datos del mundo real. El modelo soporta hasta 10 clases de forma directa y más clases mediante códigos de salida con corrección de errores (error-correcting output codes).

## Capacidades

- Clasificación tabular en contexto (in-context learning): recibe una tabla etiquetada y predice filas de test en un único forward pass, sin entrenamiento ni ajuste de hiperparámetros por dataset.
- Manejo de valores ausentes (NaN) en características numéricas.
- Soporte de entradas NumPy y pandas DataFrame con columnas numéricas.
- Codificación automática de columnas categóricas y de texto mediante un wrapper (`make_dataframe_classifier`): target encoding para categóricas con más de 500 valores distintos (excepto columnas tipo fecha/hora o tipo identificador de entidad) y ordinal encoding para el resto.
- Clasificación directa de hasta 10 clases; más clases mediante error-correcting output codes.
- Escalado lineal con el número de filas de entrenamiento, lo que permite tablas de millones de filas en una GPU.
- Estrategias de ensamblado y de muchas clases configurables en el docstring de `FirePFNClassifier`.
- Selección de características por ANOVA F-score (por defecto, hasta 200 características).
- No soporta regresión: no hay cabeza de regresión.

## Casos de uso

- Detección de fraude en transacciones: el modelo puede clasificar transacciones nuevas usando como contexto un histórico etiquetado de hasta 100.000 filas, sin reentrenar el pipeline cuando cambian las características o el volumen de datos.
- Scoring de riesgo crediticio: permite evaluar solicitudes con una tabla de referencia etiquetada y manejar valores ausentes en variables numéricas, útil en entornos donde los datos llegan incompletos.
- Clasificación de clientes para marketing: con columnas categóricas codificadas automáticamente, se puede segmentar una base de clientes nueva a partir de un histórico etiquetado sin ingeniería de características manual.
- Mantenimiento predictivo con datos de sensores: el escalado lineal con filas permite usar contextos grandes de lecturas históricas etiquetadas para clasificar el estado de equipos en una sola GPU.
- Clasificación de documentos o registros tabulares en pipelines de datos: al no requerir entrenamiento por dataset, encaja en flujos donde llegan tablas nuevas con frecuencia y no hay tiempo para ajustar modelos.
- Prototipado rápido en investigación tabular: permite obtener una línea base competitiva en segundos sobre benchmarks como TabArena o TALENT, con el protocolo por defecto del paper.
- Clasificación con muchas clases: mediante error-correcting output codes se pueden abordar problemas con más de 10 clases, como categorización de productos o de incidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el repositorio de GitHub contiene los resultados por split de este checkpoint (con la configuración por defecto) y de 12 líneas base en TabArena, TALENT, BeyondArena y RamanBench, junto con los scripts que generan las tablas y figuras del paper, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- GPU CUDA obligatoria: el modelo no funciona en CPU (el backbone usa kernels Triton).
- VRAM estimada: no disponible de forma explícita; el checkpoint pesa 223 MB en float32 y la inferencia se ejecuta en bf16, pero el consumo real depende de la longitud de contexto (hasta 100.000 filas por defecto) y del número de ensamblados.
- GPU recomendadas: no disponibles en la información; cualquier GPU CUDA compatible con Triton y Mamba-3 debería poder ejecutarlo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: librería Python `firepfn` (instalable desde GitHub), con dependencias `torch >= 2.9.1` (build CUDA) y `mamba-ssm >= 2.3.2` con los kernels de Mamba-3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de FirePFN ni de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la model card menciona que el repositorio incluye 12 líneas base evaluadas en TabArena, TALENT, BeyondArena y RamanBench, y que el modelo se apoya en el codificador NVIDIA Kumo-Tabular como componente congelado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FirePFN | 55,7 M (10,0 M congelados) | Hasta 32.768 filas en entrenamiento; 100.000 por defecto en inferencia | BSD-3-Clause + OpenMDW-1.1 | Hugging Face (`LUHAI/FirePFN`) y GitHub |
| Kumo-Tabular (NVIDIA) | No disponible | No disponible | OpenMDW-1.1 | Usado como codificador congelado |
| XGBoost / LightGBM / CatBoost | No aplica (no son redes neuronales) | No aplica | Licencias permisivas | Bibliotecas estándar |

## Limitaciones y advertencias

- Solo clasificación: no existe cabeza de regresión.
- Requiere GPU CUDA; no se ejecuta en CPU.
- Diferencias pequeñas entre ejecuciones: las probabilidades predichas pueden variar hasta aproximadamente 1e-2 entre procesos, porque los kernels Triton eligen su configuración por temporización y el redondeo en bf16 difiere. Dentro de un mismo proceso, los resultados son deterministas.
- Entrenamiento exclusivamente con datos sintéticos (prior `graph_scm` de TabICLv2), sin datos del mundo real: conviene validar las predicciones en datos propios antes de confiar en ellas, especialmente en entornos de alto riesgo.
- Licencia mixta: los parámetros FirePFN son BSD-3-Clause, pero el codificador Kumo-Tabular embebido (`table_encoder.*`) está bajo OpenMDW-1.1; si se redistribuyen esos parámetros hay que conservar el texto de la licencia y el aviso de copyright de NVIDIA.
- Por defecto se limita a 200 características (selección por ANOVA F-score) y a 100.000 filas de contexto (submuestreo estratificado de conjuntos mayores); usar todos los datos requiere configurar `max_context_rows=None`.
- Clasificación directa limitada a 10 clases; para más clases hay que recurrir a error-correcting output codes.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero al ser un modelo entrenado solo con datos sintéticos puede presentar sesgos derivados de la prior de generación y de la distribución de las tablas sintéticas.
- Idiomas: no aplica; el modelo opera sobre características tabulares, no sobre texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/LUHAI/FirePFN
- Repositorio de código: https://github.com/LUH-AI/FirePFN
- Modelo base (NVIDIA Kumo-Tabular): https://huggingface.co/nvidia/Kumo-Tabular
- Licencia BSD-3-Clause: https://huggingface.co/LUHAI/FirePFN/blob/main/LICENSE-BSD-3-Clause.txt
- Licencia OpenMDW-1.1: https://huggingface.co/LUHAI/FirePFN/blob/main/LICENSE-OpenMDW-1.1.txt
