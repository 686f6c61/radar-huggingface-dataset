# coarse-grained-forecasting-benchmark/forecasting-models

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de checkpoints de modelos generativos de predicción probabilística entrenados para un benchmark de forecasting condicional a partir de observaciones de grano grueso (coarse-grained). Lo publica el colectivo anónimo `coarse-grained-forecasting-benchmark` como material suplementario de un envío de investigación titulado "Generative Forecasting from Coarse Observations: Does Cascading Help?", actualmente en revisión para ICLR 2026. El problema que aborda es la reconstrucción y predicción de estados físicos completos cuando solo se dispone de mediciones parciales o promediadas espacialmente.

El repositorio incluye cinco familias de checkpoints, una por cada sistema físico del benchmark: `euler`, `sqg` (quasi-geostrophic), `het-waves` (ondas heterogéneas), `nonlinear-kg` (Klein-Gordon no lineal) y `passive-scalar`. Para cada sistema se entrenan tres variantes metodológicas: Direct SI (sampling importance directo), Cascaded SI (con profundidad de cascada S configurable) y EDM (modelo de difusión con preconditioning de Karras et al.). Los pesos están en formato PyTorch (`model.pt`) e incluyen pesos EMA, paso de entrenamiento y configuración.

La relevancia práctica es acotada a investigación en forecasting científico con modelos generativos: no es un modelo de propósito general, no procesa texto y no está pensado para despliegue en aplicaciones de usuario final. Su valor está en servir como referencia reproducible para comparar estrategias de condicionamiento jerárquico (cascada) frente a condicionamiento directo en tareas de asimilación y predicción de sistemas dinámicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos generativos de difusión (EDM y variantes SI) sobre datos físicos; arquitectura interna no detallada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia lingüística) |
| Tipos de cuantizacion | No disponible; pesos en punto flotante PyTorch |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.pt` (checkpoint PyTorch con pesos EMA, paso de entrenamiento y configuración), cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

La model card describe tres enfoques de modelado generativo condicional: Direct SI, Cascaded SI y EDM. El enfoque EDM corresponde a modelos de difusión con el marco de preconditioning de Karras et al., mientras que las variantes SI implementan muestreo por importancia con condicionamiento directo o en cascada. La profundidad de cascada S es un hiperparámetro que controla cuántas etapas de condicionamiento jerárquico se aplican; el repositorio incluye barridos sobre S = 02, 05, 10, 20 y 40 para cada sistema, salvo el passive scalar, cuyo modelo seleccionado es Direct SI (S = 1).

No se detalla en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). Cada checkpoint se entrena con la normalización específica de su dataset (`data/normalization.npz`) y el muestreo se realiza con los pesos EMA. El código de reproducción (implementaciones de Direct SI, Cascaded SI y EDM, configuraciones, resultados registrados y scripts) está incluido en el subdirectorio `code/` del repositorio.

## Capacidades

- Predicción probabilística de estados físicos completos a partir de observaciones coarse-grained en cinco sistemas: Euler, SQG, ondas heterogéneas, Klein-Gordon no lineal y escalar pasivo.
- Generación de muestras condicionadas: los modelos producen ensembles de trayectorias o campos, no una única predicción determinista.
- Modelado de incertidumbre mediante muestreo generativo (difusión / importance sampling).
- Comparación controlada de estrategias de condicionamiento: directo frente a cascada con distintas profundidades S.
- Reproducibilidad de resultados del paper mediante scripts incluidos (`reproduce.table2`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso lingüístico ni capacidades multilingües.
- No incluye visión, audio ni modo de razonamiento explícito (etiquetas think ausentes).

## Casos de uso

- Investigación en forecasting científico: usar los checkpoints como línea base reproducible para comparar métodos de condicionamiento generativo en sistemas dinámicos conocidos. Adecuado porque cada sistema tiene sus tres variantes (Direct SI, Cascaded SI, EDM) entrenadas con la misma configuración.
- Asimilación de datos con observaciones parciales: aplicar el modelo para reconstruir campos completos a partir de mediciones coarse-grained, evaluando el error frente al `truth_bank` del dataset correspondiente.
- Estudio de sensibilidad a la profundidad de cascada: el barrido S = 02 a 40 permite analizar empíricamente si el condicionamiento jerárquico mejora la predicción según el sistema físico.
- Docencia y formación en modelos generativos para física: el código incluido y los comandos de reproducción permiten ejecutar ejemplos en CPU (`--device cpu`) con pocas muestras (`--n-samples 16`), útil para demostraciones.
- Benchmarking de nuevos métodos: el repositorio sirve como referencia contra la que comparar propuestas de forecasting probabilístico en los cinco sistemas publicados.
- Validación de pipelines de evaluación: los scripts de reproducción y `SHA256SUMS` permiten verificar la integridad de checkpoints y resultados en entornos de CI de investigación.
- Reproducción de resultados de un paper en revisión: útil para revisores y lectores que quieran verificar las tablas del envío a ICLR 2026.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados registrados en el subdirectorio `code/` y un script `reproduce.table2`, pero no incluye cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de los checkpoints no se detalla y el repo completo ocupa 0,7 GB, lo que sugiere pesos de pequeño o medio tamaño, pero no permite una estimación fiable por modelo.
- GPU recomendadas: no disponible. El ejemplo de la model card ejecuta la reproducción en CPU (`--device cpu`), lo que indica que es viable sin GPU para muestras reducidas.
- Compatibilidad con GPU de consumo: probablemente sí para los checkpoints individuales, dado el tamaño del repo, pero no confirmado por el autor.
- Opciones de despliegue: no aplican servidores de inferencia de LLM (vLLM, TGI, llama.cpp, Ollama). El despliegue se hace mediante el código PyTorch incluido, gestionado con `uv`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (forecasting-models) | Difusión / SI para forecasting físico | No disponible | No aplica | CC BY 4.0 | Hugging Face, pesos + código |
| Alternativas de forecasting científico generativo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa interna más directa es entre las propias variantes del repositorio: Direct SI, Cascaded SI (con distintas S) y EDM, por sistema físico.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa ni genera texto, y no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.
- Dominio restringido a cinco sistemas físicos concretos; no generaliza a otros sistemas sin reentrenamiento.
- La model card corresponde a un envío anónimo en revisión (ICLR 2026); los resultados pueden cambiar y el paper no está aceptado.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque no aplican al dominio.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el código y los datos asociados deben citarse según el BibTeX indicado.
- El uso en producción requiere integrar el código de reproducción y gestionar dependencias (`uv`, `clean-fid`, descarga de datasets); no hay API ni servidor listo para usar.
- Los checkpoints incluyen solo tensores y valores Python simples; deben cargarse con `weights_only=True` por seguridad.
- No se especifican los parámetros totales ni el coste computacional de entrenamiento, lo que dificulta estimar requisitos de reentrenamiento.

## Enlaces

- Repositorio de modelos en Hugging Face: https://huggingface.co/coarse-grained-forecasting-benchmark/forecasting-models
- Código de reproducción: https://huggingface.co/coarse-grained-forecasting-benchmark/forecasting-models/tree/main/code
- README del código: https://huggingface.co/coarse-grained-forecasting-benchmark/forecasting-models/blob/main/code/README.md
- Paper (OpenReview, en revisión): https://openreview.net/forum?id=wqlsVnnqok
- Dataset Euler: https://huggingface.co/coarse-grained-forecasting-benchmark/euler
- Dataset SQG: https://huggingface.co/coarse-grained-forecasting-benchmark/sqg
- Dataset ondas heterogéneas: https://huggingface.co/coarse-grained-forecasting-benchmark/het-waves
- Dataset Klein-Gordon no lineal: https://huggingface.co/coarse-grained-forecasting-benchmark/nonlinear-kg
- Dataset escalar pasivo: https://huggingface.co/coarse-grained-forecasting-benchmark/passive-scalar
