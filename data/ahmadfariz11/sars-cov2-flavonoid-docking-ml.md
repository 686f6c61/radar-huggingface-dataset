# ahmadfariz11/sars-cov2-flavonoid-docking-ml

## Resumen

El modelo `sars-cov2-flavonoid-docking-ml` es un regresor tabular basado en `scikit-learn` desarrollado por Ahmad Fariz como parte de su tesis de grado en el Departamento de Ingeniería Metalúrgica y de Materiales de la Universidad de Indonesia (FTUI, 2023). Su objetivo es predecir la puntuación de docking molecular de compuestos bioflavonoides frente a la proteasa principal del SARS-CoV-2 (Mpro, PDB: 7L14), sustituyendo total o parcialmente el costoso cálculo de AutoDock Vina por un modelo de aprendizaje automático entrenado sobre descriptores moleculares.

El modelo resuelve un problema clásico de cribado virtual en descubrimiento de fármacos: el docking molecular exhaustivo sobre bibliotecas grandes de compuestos es computacionalmente prohibitivo. Entrenado sobre 32.813 compuestos bioflavonoides con puntuaciones de docking calculadas mediante AutoDock Vina (media −9,285 kcal/mol, mínimo −16,182 kcal/mol), el sistema emplea descriptores numéricos generados con AlvaDesc y compara varios algoritmos (KNN, ExtraTrees, Gradient Boosting y ANN).

La relevancia actual es metodológica más que de producción: demuestra que los descriptores moleculares tabulares combinados con modelos de regresión clásicos pueden alcanzar un ajuste del 91,2 % (R²) y un error medio de 0,272 kcal/mol en validación externa con 97 compuestos de propóleo. No es un modelo de lenguaje ni una red neuronal profunda de gran escala, sino un artefacto de investigación académica reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos tabulares de regresión (KNN, ExtraTrees, Gradient Boosting, ANN) sobre descriptores moleculares AlvaDesc |
| Parametros totales | No disponible (depende del estimador; no se publican recuentos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | No disponible (artefacto `scikit-learn`, presumiblemente serializado con joblib/pickle; no confirmado) |

## Arquitectura y entrenamiento

El sistema no es un transformer ni un modelo de lenguaje: es un pipeline de regresión tabular. La entrada son descriptores moleculares numéricos calculados con AlvaDesc a partir de la estructura química de cada bioflavonoide; la salida es la puntuación de docking predicha en kcal/mol. Se evaluaron cuatro familias de estimadores: KNN, ExtraTrees, Gradient Boosting y una red neuronal artificial (ANN). El mejor resultado (R² = 91,2 %) se obtuvo con descriptores numéricos de AlvaDesc.

El conjunto de entrenamiento comprende 32.813 compuestos bioflavonoides con puntuaciones de docking generadas mediante una ejecución de AutoDock Vina de 36 horas contra la proteasa Mpro (PDB: 7L14). La validación externa se realizó sobre 97 compuestos de propóleo, con un error medio absoluto de 0,272 kcal/mol. El hallazgo técnico destacado es la fuerte correlación de la característica de unipolaridad (UNIP) con una mayor afinidad de docking, contrastada con datos in vitro de IC50 e índice de selectividad. No se documenta uso de RLHF, DPO ni técnicas de ajuste fino propias de modelos generativos.

## Capacidades

- Predicción de puntuaciones de docking molecular (kcal/mol) para compuestos bioflavonoides frente a Mpro del SARS-CoV-2.
- Regresión tabular sobre descriptores moleculares numéricos (AlvaDesc).
- Cribado virtual acelerado: estimación rápida de afinidad sin ejecutar AutoDock Vina por compuesto.
- Análisis de importancia de características (identificación de UNIP como descriptor relevante).
- Validación cruzada con datos experimentales in vitro (IC50, índice de selectividad).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo generativo: no produce texto, código ni imágenes.

## Casos de uso

- Cribado virtual de bibliotecas de flavonoides: usar el regresor para priorizar compuestos antes de ejecutar docking exhaustivo con AutoDock Vina, reduciendo el coste computacional en órdenes de magnitud.
- Filtrado previo en pipelines de descubrimiento de fármacos: integrar la predicción como etapa de pre-filtrado que descarte candidatos con baja afinidad predicha antes del cálculo físico.
- Estudio de relación estructura-actividad (SAR): analizar la contribución de descriptores como UNIP para guiar el diseño de análogos con mayor afinidad.
- Reproducción académica: servir como referencia metodológica para tesis y artículos que comparen descriptores moleculares en tareas de regresión de docking.
- Análisis de productos naturales: aplicar el modelo a extractos de propóleo u otras mezclas para estimar afinidad de sus componentes mayoritarios.
- Docencia en quimioinformática: ejemplo práctico de pipeline completo (descriptores AlvaDesc + regresión scikit-learn + validación externa) para cursos de machine learning aplicado a fármacos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| R² (mejor modelo, descriptores numéricos AlvaDesc) | 91,2 % |
| Error medio en validación externa (97 compuestos de propóleo) | 0,272 kcal/mol |
| Compuestos de entrenamiento | 32.813 bioflavonoides |
| Puntuación media de docking del dataset | −9,285 kcal/mol |
| Puntuación mínima de docking del dataset | −16,182 kcal/mol |
| Modelos comparados | KNN, ExtraTrees, Gradient Boosting, ANN |

No se han publicado resultados desagregados por modelo (KNN vs. ExtraTrees vs. Gradient Boosting vs. ANN) en la información disponible, ni métricas como MAE, RMSE o R² por estimador.

## Requisitos de hardware

- Inferencia en CPU: suficiente para todos los estimadores; no requiere GPU.
- VRAM estimada: 0 GB (modelo tabular, no neuronal de gran escala; la ANN es de tamaño reducido).
- GPU recomendadas: no aplica; opcionalmente cualquier GPU para entrenamiento acelerado de la ANN.
- Cabe en cualquier equipo consumer: portátil estándar con CPU moderna y RAM suficiente para cargar el artefacto serializado.
- Opciones de despliegue: `scikit-learn` + `joblib`/`pickle` en Python; servicio REST con FastAPI o Flask; integración en pipelines de quimioinformática.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, la predicción por compuesto es del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| sars-cov2-flavonoid-docking-ml | Regresión tabular (scikit-learn) | Descriptores AlvaDesc → docking | MIT | Hugging Face / GitHub |
| Modelos de docking basados en grafos (GNN) | Redes neuronales sobre grafos moleculares | Aprendizaje end-to-end estructura → afinidad | Variable | Literatura académica |
| Modelos de lenguaje químico (p. ej. ChemBERTa) | Transformer sobre SMILES | Representación molecular + fine-tuning | Generalmente permisiva | Hugging Face |

No se dispone de datos comparativos directos (mismo dataset, mismas métricas) con alternativas en la información proporcionada. La comparación con GNN o transformers químicos es cualitativa: este modelo es más ligero y reproducible, pero menos generalizable fuera del dominio de flavonoides y del target Mpro.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para bioflavonoides frente a Mpro (7L14); no se garantiza su validez para otros targets o familias químicas.
- Dependencia de descriptores AlvaDesc: requiere el software propietario/de pago AlvaDesc para generar las entradas; esto limita la reproducibilidad sin licencia.
- No es un modelo generativo ni un LLM: no procesa texto, no soporta tool calling y no debe confundirse con modelos de lenguaje.
- Riesgo de sobreajuste al dataset de AutoDock Vina: las puntuaciones de docking son aproximaciones computacionales, no afinidades experimentales; el error de 0,272 kcal/mol es frente a docking, no frente a IC50.
- Validación externa limitada a 97 compuestos de propóleo: muestra pequeña que puede no representar la diversidad química real.
- Sin información sobre sesgos, calibración fuera de distribución ni degradación con compuestos atípicos.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y con fines académicos; verificar la licencia de AlvaDesc para uso en producción.
- Fecha de creación indicada como 2026-12-07 (posible error de metadatos); sin descargas ni likes, lo que sugiere un artefacto de tesis sin mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ahmadfariz11/sars-cov2-flavonoid-docking-ml
- GitHub y PDF de la tesis: https://github.com/ahmedamedfz/sars-cov2-flavonoid-docking-ml
- Portfolio del autor: https://ahmedamedfz.github.io
- LinkedIn del autor: https://www.linkedin.com/in/ahmad-fariz-113000128/
