# BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42

## Resumen

BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42 es un modelo de clasificación de jets de partículas para física de altas energías, desarrollado por Libor "Burny" Burian (Hypercurious Lab) y publicado en Hugging Face bajo licencia MIT. Su tarea es el jet tagging: distinguir jets procedentes de quarks top (señal) frente a jets de QCD (fondo) a partir de las propiedades cinemáticas de los constituyentes del jet. Forma parte de un conjunto de experimentos reproducibles del repositorio collider-physics-machine-learning, identificado por el run ID `t1_m2_c2_top_muon_s42`.

El modelo es una red neuronal de aproximadamente 2,33 millones de parámetros (2 327 284 exactos) implementada en PyTorch, etiquetada como Lorentz-equivariant, lo que indica que su diseño respeta las transformaciones de Lorentz propias de los datos de colisionadores. El checkpoint se publica con el sufijo `muon`, que sugiere el uso del optimizador Muon durante el entrenamiento, y `s42`, que corresponde a la semilla 42.

Es relevante porque demuestra un flujo de trabajo completo y reproducible para jet tagging con métricas de física experimental (R50, R30, ECE, QCD Mass-Sculpting DCorr) además de métricas estándar de clasificación (accuracy, ROC AUC). No es un modelo de lenguaje ni un modelo generativo: es un clasificador discriminativo específico de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal Lorentz-equivariant en PyTorch (detalles internos no disponibles) |
| Parametros totales | 2 327 284 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo discriminativo, no aplica contexto secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible en la model card (repo de 0,0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

La model card describe el modelo como Lorentz-equivariant, una familia de arquitecturas diseñadas para que las representaciones internas se transformen de forma consistente bajo transformaciones de Lorentz. Esto es habitual en jet tagging porque los constituyentes de un jet se describen con cuadrimomentos y la física subyacente es invariante Lorentz. El modelo opera sobre jets con un número variable de constituyentes (los ejemplos muestran entre 17 y 61 constituyentes por jet) y produce una probabilidad de que el jet provenga de un quark top.

El entrenamiento se realizó sobre el dataset denominado `top` dentro del track `track1` (main), con la configuración `m2_c2` y el optimizador Muon con semilla 42. No se dispone de información sobre el número de eventos de entrenamiento, la composición exacta del dataset, el esquema de aumento de datos ni si hubo calibración posterior. La calibración de temperatura se menciona en la métrica ECE, que se reporta como "val temp-scaled", lo que indica que se aplicó escalado de temperatura sobre el conjunto de validación para obtener probabilidades mejor calibradas. No se menciona RLHF ni DPO, que no aplican a un clasificador de este tipo.

## Capacidades

- Clasificación binaria de jets: distingue jets de top frente a jets de QCD.
- Entrada basada en constituyentes: procesa jets con número variable de constituyentes (17 a 61 en los ejemplos publicados) caracterizados por magnitudes cinemáticas como masa del jet (m_J) y momento transverso (p_T).
- Salida probabilística calibrada: devuelve una probabilidad por clase; la ECE reportada es 0,00255 tras escalado de temperatura en validación.
- Equivariancia Lorentz: el diseño respeta transformaciones de Lorentz, lo que reduce la necesidad de aumento de datos basado en rotaciones y boosts.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador discriminativo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Etiquetado de jets en análisis de física de altas energías: el modelo se aplica a colecciones de jets reconstruidos (por ejemplo, con algoritmos anti-kT) para separar jets de top de jets de QCD, con una accuracy de 0,94197 y un ROC AUC de 0,98674 en la evaluación publicada.
- Selección de eventos en búsquedas de nueva física: al disponer de R50 = 487,71498 y R30 = 1999,14851, el modelo permite definir puntos de trabajo con tasas de rechazo de fondo controladas, útiles para optimizar la sensibilidad de búsquedas de resonancias de top.
- Control de calidad de datos en pipelines de reconstrucción: la ECE baja (0,00255) permite usar las probabilidades como estimaciones fiables para construir muestras de control y validar la calibración del detector.
- Estudios de sculpting de masa de QCD: la métrica QCD Mass-Sculpting DCorr = 0,66923 permite evaluar cuánto sesga el clasificador la distribución de masa del fondo, un aspecto crítico en análisis con ajustes de masa.
- Reproducción de experimentos de jet tagging: al estar el código y el paper enlazados en GitHub y publicarse el run ID, el modelo sirve como referencia reproducible para comparar optimizadores (Muon) y arquitecturas Lorentz-equivariant.
- Integración en pipelines de inferencia en PyTorch: al ser un modelo de 2,33 millones de parámetros, puede ejecutarse en CPU o en GPU de gama media dentro de flujos de análisis por lotes sobre eventos simulados o datos reales.
- Benchmarking de métodos de calibración: la combinación de accuracy, ROC AUC, ECE y métricas específicas de física lo convierte en un caso de prueba para comparar técnicas de calibración de probabilidades en clasificadores científicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Accuracy | 0,94197 |
| ROC AUC / Macro OvO AUC | 0,98674 |
| R50 | 487,71498 |
| R30 | 1999,14851 |
| ECE (val temp-scaled) | 0,00255 |
| QCD Mass-Sculpting DCorr | 0,66923 |

Ejemplos de predicciones publicados en la model card:

| Jet | Verdad | Prediccion | Probabilidad | m_J (GeV) | p_T (GeV) | Constituyentes |
|---|---|---|---:|---:|---:|---:|
| #0 | QCD | QCD | 0,99991 | 73,59 | 604,31 | 17 |
| #30 | Top | Top | 1,0 | 165,97 | 551,76 | 38 |
| #1 | QCD | QCD | 0,99317 | 113,15 | 564,02 | 61 |
| #31 | Top | Top | 0,99973 | 179,94 | 636,02 | 45 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en precisión completa (2,33 millones de parámetros, aproximadamente 9 MB en float32), más el coste de los datos de entrada; no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como GTX 1650, RTX 3060 o superiores, y también en CPU.
- Cabe en consumer GPU: sí, con amplio margen.
- Opciones de despliegue: PyTorch nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Dado el tamaño reducido, se espera una inferencia por lotes muy rápida, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables con parámetros, contexto, rendimiento y licencia documentados. El modelo pertenece a la categoría de clasificadores Lorentz-equivariant para jet tagging (por ejemplo, familias como ParticleNet o LorentzNet), pero no se dispone de datos de esos modelos en la información proporcionada para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42 | 2 327 284 | no aplica | Accuracy 0,94197; AUC 0,98674 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse sobre el dataset `top`, su comportamiento fuera de esa distribución (otros procesos, otras condiciones del detector) no está garantizado.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de sobreconfianza en las probabilidades fuera de la distribución de entrenamiento; la ECE reportada es solo sobre validación.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni secuencias lingüísticas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Caveats para producción: el repositorio figura con tamaño 0,0 GB en el momento de la consulta, por lo que los pesos pueden no estar disponibles o no haberse subido; el formato de pesos no se especifica en la model card. No se documentan requisitos de preprocesado (normalización de cuadrimomentos, orden de constituyentes, padding) más allá de lo que se deduce de los ejemplos. Las métricas publicadas provienen de un único fichero de resultados (`results/t1_m2_c2_top_muon_s42.json`) y no se detalla el tamaño ni la composición del conjunto de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c2-top-muon-s42
- Código y paper: https://github.com/BurnyCoder/collider-physics-machine-learning
