# Indigma/SeLMRoute-Laya

## Resumen

SeLMRoute-Laya es un modelo de enrutamiento de LLM (no un modelo generativo) desarrollado por Indigma. Se trata de un `CatBoostRegressor` entrenado con el objetivo `MultiRMSE` que predice el rendimiento de 20 LLM candidatos a partir de 40 características semánticas probabilísticas extraídas con Laya. El pipeline completo es: consulta → evidencia semántica de Laya → vector `ProbabilityMass` de 40 dimensiones → 20 puntuaciones predichas → ranking de candidatos.

El modelo no genera respuestas ni invoca al LLM seleccionado: únicamente produce puntuaciones de regresión para ordenar candidatos. Las salidas no son probabilidades calibradas y no están garantizadas en el rango [0, 1]. Es relevante como componente de infraestructura para sistemas de enrutamiento de LLM orientados al rendimiento, con un enfoque interpretable y basado en características semánticas explícitas en lugar de texto crudo.

La arquitectura es un árbol potenciado (CatBoost) sobre características numéricas, no un transformer. La longitud de contexto, el número de parámetros y el soporte multilingüe no aplican en el sentido habitual de un LLM y no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CatBoost (`CatBoostRegressor` con objetivo `MultiRMSE`), árboles potenciados sobre características numéricas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no procesa texto crudo; consume 40 características numéricas) |
| Tipos de cuantización | no disponible (no se documentan cuantizaciones; el checkpoint es `model.cbm`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.cbm` (formato nativo de CatBoost) |

## Arquitectura y entrenamiento

El modelo es un `CatBoostRegressor` con objetivo `MultiRMSE` que mapea un vector de 40 características semánticas a 20 puntuaciones de rendimiento predichas, una por cada LLM candidato. Las características provienen de 16 sondas semánticas extraídas con Laya: ocho probabilidades binarias (columnas con sufijo `__noul`) y ocho distribuciones de cuatro niveles (columnas con sufijo `__p__0` a `__p__3`), lo que da 8 + 8 × 4 = 40 entradas. Las sondas cubren ámbitos como razonamiento matemático, razonamiento sobre código, lógica formal, recuperación factual, afecto social, interacción con herramientas, conocimiento externo, información actual y especialización de dominio, entre otras.

El entrenamiento se realizó sobre los conjuntos `Indigma-Innovations/SeLMRoute-Semantic-Features` y `NPULH/LLMRouterBench`. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de regresión de este tipo). La sonda diagnóstica `task_family` y las columnas auxiliares quedan excluidas como entradas del checkpoint. El orden exacto de características y de nombres de modelo se documenta en `metadata.json`, y es imprescindible respetarlo: la columna j de entrada debe corresponder a `feature_names[j]` y la columna k de salida a `model_names[k]`.

## Capacidades

- Predicción de rendimiento de 20 LLM candidatos a partir de 40 características semánticas numéricas.
- Ranking de candidatos: las puntuaciones más altas se ordenan primero para enrutamiento orientado al rendimiento.
- Enrutamiento semántico basado en evidencia probabilística extraída con Laya.
- Modelado probabilístico e interpretable mediante características explícitas.
- No genera texto ni respuestas; no invoca al LLM seleccionado.
- No procesa texto crudo: requiere que las características se extraigan previamente con Laya y se alineen según `metadata.json`.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no aplica (no es un LLM generativo).

## Casos de uso

- Enrutamiento de consultas en producción: dado un vector de 40 características semánticas extraído con Laya, el modelo devuelve 20 puntuaciones y permite seleccionar el LLM candidato con mayor rendimiento predicho para esa consulta concreta.
- Optimización de coste y calidad: al ordenar candidatos por rendimiento predicho, un sistema puede elegir el modelo más adecuado por consulta en lugar de usar un único LLM fijo para todo el tráfico.
- Clasificación previa de la naturaleza de la consulta: las sondas semánticas (matemáticas, código, lógica formal, conocimiento externo, información actual) permiten decidir si una consulta requiere un modelo especializado en razonamiento, en recuperación factual o en interacción con herramientas.
- Sistemas de enrutamiento interpretables: al basarse en características explícitas y no en texto crudo, las decisiones de enrutamiento son auditables y trazables a sondas concretas.
- Evaluación offline de políticas de enrutamiento: el checkpoint puede aplicarse sobre características congeladas del dataset `SeLMRoute-Semantic-Features` para comparar políticas de selección de modelo sin coste de inferencia de LLM.
- Integración en pipelines de orquestación de agentes: como componente de decisión previo a la llamada al LLM, para dirigir consultas con requisitos de herramienta o de información actual hacia modelos con mejores puntuaciones predichas en esas dimensiones.
- Investigación en model routing: punto de partida reproducible (código y características publicados) para estudiar enrutamiento semántico y modelado probabilístico de selección de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el ejemplo de inferencia se ejecuta sobre una muestra del pool de entrenamiento y no constituye una evaluación en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un `CatBoostRegressor` sobre 40 características numéricas, por lo que la inferencia es ligera y no requiere GPU dedicada en la práctica.
- GPU recomendadas: no aplica; la inferencia de CatBoost puede ejecutarse en CPU.
- Cabe en consumer GPU: sí, en cualquier equipo con CPU; no requiere GPU.
- Opciones de despliegue: librería `catboost` de Python (carga de `model.cbm`), con el ejemplo `inference.py` y `requirements.txt` del repositorio. No se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp) porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La extracción de características con Laya (dependencia opcional `live-laya`, `laya==0.3.5`) es el paso potencialmente más costoso del pipeline completo; el paquete fuente apunta a Python 3.13.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento de LLM en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- Las salidas son puntuaciones de regresión, no probabilidades calibradas, y no están garantizadas en el rango [0, 1].
- El modelo no genera respuestas ni llama al LLM seleccionado; es solo un componente de enrutamiento.
- Requiere extracción previa de características con Laya y alineación estricta con `metadata.json`; usar todas las columnas del CSV fuente (112 columnas) es incorrecto.
- El checkpoint debe emparejarse con la versión correspondiente de Laya (`laya==0.3.5` según el proyecto fuente).
- El ejemplo de inferencia se ejecuta sobre una muestra del pool de entrenamiento, no sobre evaluación held-out.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero las predicciones de rendimiento pueden ser inexactas fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0; se incluyen `LICENSE`, `NOTICE` y `CITATION.cff` en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el tamaño del repo se reporta como 0.0 GB.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Indigma/SeLMRoute-Laya
- Paper: https://arxiv.org/abs/2609.34736
- Código fuente: https://github.com/Indigma-Innovations/SeLMRoute
- Características congeladas: https://huggingface.co/datasets/Indigma-Innovations/SeLMRoute-Semantic-Features
- Instrucciones de enrutamiento en vivo: https://github.com/Indigma-Innovations/SeLMRoute#6-notebook-3-optional-live-routing-of-a-new-query
