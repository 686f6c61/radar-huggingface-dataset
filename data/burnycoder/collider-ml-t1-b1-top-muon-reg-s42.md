# BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42

## Resumen

BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42 es un modelo de clasificación binaria de jets (jet tagging) para física de altas energías, desarrollado por Libor "Burny" Burian (Hypercurious Lab). Su tarea es distinguir jets procedentes de la desintegración de un quark top de jets de fondo QCD, un problema clásico en experimentos de colisionadores como el LHC. El modelo pertenece a la categoría de modelos Lorentz-equivariantes, es decir, diseñados para respetar las simetrías del grupo de Lorentz en los datos de entrada, algo habitual en arquitecturas de aprendizaje profundo aplicadas a física de partículas.

El repositorio corresponde a una ejecución concreta (run ID `t1_b1_top_muon_reg_s42`) de la pista `track1` (baseline) sobre el dataset `top`, con 2.030.626 parámetros. Se publica bajo licencia MIT y en formato PyTorch, con un tamaño de repositorio de 0,0 GB (probablemente pesos muy pequeños o no materializados en el repo). No se proporcionan datos sobre idiomas, pipeline ni contexto, ya que no es un modelo de lenguaje.

Su relevancia radica en que documenta métricas de evaluación detalladas (accuracy, ROC AUC, ECE, R50, R30, DCorr) y ejemplos de predicción, lo que permite reproducir y comparar resultados dentro del proyecto de código abierto collider-physics-machine-learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como lorentz-equivariant, PyTorch) |
| Parametros totales | 2.030.626 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de clasificación de jets) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (formato exacto no disponible) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un modelo Lorentz-equivariante implementado en PyTorch, con 2.030.626 parámetros, entrenado sobre el dataset `top` dentro de la pista `track1` (baseline). El nombre de la ejecución incluye `muon_reg`, lo que sugiere el uso del optimizador Muon y de regularización, aunque no se detalla la configuración de entrenamiento.

No se especifican en la información disponible el número de tokens o eventos de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detalla la arquitectura interna (tipo de red, número de capas, mecanismo de equivarianza). El código y el paper asociado están referenciados en el repositorio de GitHub del autor.

## Capacidades

- Clasificación binaria de jets: distingue jets de top frente a jets de fondo QCD.
- Equivarianza de Lorentz: la arquitectura está diseñada para respetar simetrías del grupo de Lorentz.
- Salida con probabilidad calibrada: la model card reporta ECE (val temp-scaled) de 0,00117, lo que indica una calibración muy buena tras temperature scaling.
- Evaluación con métricas específicas de física de partículas: ROC AUC, R50, R30 y QCD Mass-Sculpting DCorr.
- Entrada basada en constituyentes del jet: los ejemplos muestran jets con número de constituyentes N variable (17, 38, 61, 45) y variables como masa m_J y p_T.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Etiquetado de jets en análisis de física de colisionadores: el modelo clasifica jets como top o QCD con una accuracy de 0,94177 y ROC AUC de 0,98682, adecuado para selección de eventos en estudios de física del quark top.
- Selección de señal en búsquedas del LHC: con un R50 de 537,0 y R30 de 2148,0, el modelo permite aplicar umbrales de rechazo de fondo QCD en pipelines de análisis offline.
- Calibración de probabilidades en producción: el ECE de 0,00117 tras temperature scaling lo hace apto para combinar predicciones en análisis estadísticos que requieren probabilidades bien calibradas.
- Control de sculpting de masa: el DCorr de 0,67226 en QCD Mass-Sculpting permite evaluar el sesgo introducido en la distribución de masa del jet, relevante para análisis con ajustes de masa.
- Reproducción de baselines en investigación: al ser una ejecución `baseline` de `track1` con código y paper públicos, sirve como referencia para comparar arquitecturas Lorentz-equivariantes.
- Integración en pipelines de PyTorch: al estar implementado en PyTorch y con licencia MIT, puede incorporarse en flujos de inferencia o entrenamiento dentro de frameworks de física de partículas.
- Evaluación de modelos de jet tagging: las métricas publicadas (accuracy, AUC, R50, R30, ECE, DCorr) permiten usarlo como punto de comparación frente a otros clasificadores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 0,94177 |
| ROC AUC / Macro OvO AUC | 0,98682 |
| R50 | 537,00532 |
| R30 | 2148,02128 |
| ECE (val temp-scaled) | 0,00117 |
| QCD Mass-Sculpting DCorr | 0,67226 |

No se han publicado resultados de benchmarks comparativos con modelos similares en la información disponible; los valores anteriores son las métricas de evaluación del propio modelo sobre el dataset `top`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 2.030.626 parámetros, el modelo es muy pequeño y cabría en cualquier GPU consumer, pero no se especifica el consumo real.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con PyTorch (incluidas RTX 4090, A100, H100) sería suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente, dado el reducido número de parámetros (2,03 M), aunque no se confirma en la model card.
- Opciones de despliegue: PyTorch (formato declarado); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (jet tagging Lorentz-equivariante) ni datos de referencia para establecer una comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al entrenarse sobre el dataset `top`, el rendimiento fuera de esa distribución no está garantizado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero las predicciones son probabilísticas y deben interpretarse con las métricas de calibración reportadas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el repositorio tiene 0,0 GB y 11 descargas, lo que sugiere que los pesos pueden no estar materializados o que el modelo es de muy reciente publicación; conviene verificar la disponibilidad real de los artefactos antes de integrarlo. No se detalla la arquitectura interna ni el procedimiento de entrenamiento en la model card, por lo que la reproducibilidad depende del repositorio de GitHub referenciado.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b1-top-muon-reg-s42
- GitHub (código y paper): https://github.com/BurnyCoder/collider-physics-machine-learning
