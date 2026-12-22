# BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42

## Resumen

BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42 es un modelo de aprendizaje profundo para física de colisionadores de alta energía, concretamente para la tarea de jet tagging (clasificación de jets de quarks frente a jets de gluones). Lo desarrolla Libor "Burny" Burian (Hypercurious Lab) dentro de la track1 de su proyecto collider-physics-machine-learning, y se publica en Hugging Face con licencia MIT.

El modelo es un clasificador pequeño, de 2.327.860 parámetros, entrenado sobre el conjunto de datos `qg_exp` con una arquitectura de tipo Lorentz-equivariant implementada en PyTorch. No es un modelo de lenguaje: no genera texto ni tiene ventana de contexto, sino que toma jets reconstruidos (con masa, momento transverso y constituyentes) y devuelve una probabilidad de que el jet provenga de un quark o de un gluón.

Su relevancia radica en que demuestra un flujo de entrenamiento reproducible (run `t1_m4a_qg_exp_muon_reg_s42`, con optimizador Muon y regularización) que alcanza una accuracy de 0,843 y un ROC AUC de 0,915, con una calibración muy ajustada (ECE de 0,0031) y métricas específicas del dominio como R50, R30 y QCD Mass-Sculpting DCorr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lorentz-equivariant (PyTorch); detalles internos no disponibles |
| Parametros totales | 2.327.860 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación, no multilingüe) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo con tamaño de 0,0 GB; probablemente pesos gestionados externamente o no subidos) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un modelo Lorentz-equivariant implementado en PyTorch, orientado a jet tagging en física de colisionadores. El identificador del run (`t1_m4a_qg_exp_muon_reg_s42`) sugiere el uso del optimizador Muon junto con regularización, y el dataset empleado es `qg_exp`. No se detallan el número de capas, la dimensionalidad de las representaciones, el número de tokens o eventos de entrenamiento, ni si hubo fases de ajuste fino o calibración posterior (aunque las métricas mencionan un temperature scaling en validación).

El modelo tiene 2.327.860 parámetros, lo que lo sitúa en la categoría de modelos ligeros entrenables en una sola GPU. La innovación técnica destacable es el sesgo inductivo de equivariancia de Lorentz, que permite que las representaciones internas respeten las transformaciones del grupo de Lorentz propias de los datos de colisionadores, algo habitual en arquitecturas como Particle Transformer o LorentzNet, aunque aquí no se especifica cuál se usa exactamente.

## Capacidades

- Clasificación binaria de jets: distingue jets de quark frente a jets de gluón a partir de variables cinemáticas y de constituyentes.
- Entrada basada en jets reconstruidos: la model card muestra ejemplos con masa del jet (m_J en GeV), momento transverso (p_T en GeV) y número de constituyentes (N).
- Salida probabilística calibrada: proporciona probabilidades por clase (por ejemplo, p=0,88845 para gluón), con una ECE de 0,0031 tras temperature scaling en validación.
- Evaluación específica de física: métricas R50, R30 y QCD Mass-Sculpting DCorr, además de accuracy y ROC AUC.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión o audio.

## Casos de uso

- Etiquetado de jets en análisis de física de partículas: el modelo clasifica jets como quark o gluón con una accuracy de 0,843, útil para seleccionar muestras en estudios de QCD y en búsquedas de nueva física donde la composición quark/gluón es un fondo relevante.
- Calibración de clasificadores en pipelines experimentales: su ECE de 0,0031 permite usar las probabilidades directamente en análisis estadísticos sin recalibración adicional, lo que simplifica la integración en flujos de análisis existentes.
- Control de calidad de datos simulados: al comparar las predicciones del modelo con las etiquetas verdaderas de simulación (como en los ejemplos de la model card), se pueden detectar sesgos o anomalías en los generadores de eventos.
- Evaluación de técnicas de entrenamiento: al estar asociado a un run concreto con optimizador Muon y regularización, sirve como punto de referencia para comparar variantes de entrenamiento sobre el dataset `qg_exp`.
- Estudio de métricas de sculpting: la métrica QCD Mass-Sculpting DCorr (0,20520) permite evaluar cómo afecta la selección basada en el modelo a la forma de la distribución de masa, un criterio clave en búsquedas de resonancias.
- Prototipado rápido en investigación: con 2,3 millones de parámetros, el modelo se puede entrenar y evaluar en una GPU de consumo, lo que facilita experimentos iterativos en entornos académicos con recursos limitados.
- Integración en flujos de análisis reproducibles: el código y el paper están enlazados en un repositorio de GitHub, lo que permite reproducir el entrenamiento y adaptar el modelo a otros datasets de jets.

## Benchmarks y rendimiento

Resultados publicados en la model card (fuente única: `results/t1_m4a_qg_exp_muon_reg_s42.json`):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,84301 |
| ROC AUC / Macro OvO AUC | 0,91453 |
| R50 | 41,87605 |
| R30 | 105,15247 |
| ECE (val temp-scaled) | 0,00310 |
| QCD Mass-Sculpting DCorr | 0,20520 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,3 millones de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: PyTorch (el único framework mencionado en las etiquetas); no se indican vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de jet tagging ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un clasificador específico de física de colisionadores: no es un modelo de lenguaje y no debe evaluarse con criterios de LLM (contexto, idiomas, generación de texto).
- El repositorio de Hugging Face tiene un tamaño de 0,0 GB, por lo que los pesos pueden no estar disponibles directamente en la plataforma; habría que consultar el repositorio de GitHub para obtenerlos.
- La evaluación se basa en una única fuente de resultados (`results/t1_m4a_qg_exp_muon_reg_s42.json`); no hay validación independiente publicada en la información disponible.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de dominio más allá del propio ámbito de aplicación (jets de quarks y gluones en el dataset `qg_exp`).
- La licencia MIT permite uso comercial, pero no se especifican condiciones adicionales ni atribuciones requeridas más allá de las de la propia licencia.
- El modelo se entrenó sobre un dataset concreto (`qg_exp`); su generalización a otros conjuntos de datos o a condiciones experimentales distintas no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m4a-qg-exp-muon-reg-s42
- Código y paper: https://github.com/BurnyCoder/collider-physics-machine-learning
