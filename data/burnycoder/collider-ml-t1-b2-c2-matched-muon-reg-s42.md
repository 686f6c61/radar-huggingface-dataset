# BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42

## Resumen

BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42 es un modelo de clasificación de jets de colisionador (jet tagging) desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro del repositorio collider-physics-machine-learning. Su tarea es distinguir jets procedentes de quarks top de jets de QCD en un dataset denominado `top`, un problema de alta relevancia en física de altas energías porque la identificación eficiente de jets de top es clave para reducir fondos en análisis del LHC.

El modelo pertenece a la categoría de redes lorentz-equivariantes (equivariantes bajo el grupo de Lorentz), con 2.339.042 parámetros entrenados en PyTorch. Se trata de un experimento de investigación (track1, baseline) con un run identificado como `t1_b2_c2_matched_muon_reg_s42`, lo que sugiere el uso de optimizador Muon con regularización. No es un modelo de lenguaje: no genera texto ni soporta instrucciones, sino que produce una probabilidad de clasificación binaria por jet.

Su relevancia actual es metodológica: documenta métricas de física de partículas (R50, R30, QCD mass-sculpting DCorr) junto con métricas estándar de clasificación, y ofrece un punto de comparación reproducible para arquitecturas equivariantes en jet tagging.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal lorentz-equivariante (PyTorch); detalles internos no disponibles |
| Parametros totales | 2.339.042 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de jets, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible en la información proporcionada |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un modelo lorentz-equivariante implementado en PyTorch, con 2.339.042 parámetros, entrenado sobre el dataset `top` y clasificado como `track1 (baseline)`. El nombre del run (`t1_b2_c2_matched_muon_reg_s42`) sugiere el uso de optimizador Muon con regularización y una semilla fija (s42), pero la información disponible no detalla la arquitectura concreta (capas, representaciones de momento, mecanismo de equivariancia) ni los hiperparámetros de entrenamiento.

No se dispone de datos sobre el volumen de tokens o eventos de entrenamiento, la composición exacta del dataset, ni sobre si se empleó algún esquema de calibración posterior. La métrica ECE aparece reportada como "val temp-scaled", lo que indica que se aplicó escalado de temperatura sobre el conjunto de validación para calibrar las probabilidades.

## Capacidades

- Clasificación binaria de jets de colisionador: distingue jets de top frente a jets de QCD.
- Salida probabilística calibrada (p. ej. `p=0.99989` para un jet de QCD y `p=0.99985` para un jet de top en los ejemplos de la model card).
- Procesamiento de jets con número variable de constituyentes (los ejemplos muestran N entre 17 y 61 constituyentes).
- Equivariancia de Lorentz como propiedad arquitectónica, orientada a robustez frente a boosts y rotaciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Identificación de jets de top en análisis del LHC: el modelo asigna una probabilidad de top a cada jet, lo que permite seleccionar eventos con alto contenido de tops y reducir fondos de QCD en búsquedas de nueva física.
- Etiquetado de jets en pipelines de reconstrucción offline: con 2,3 M de parámetros, puede integrarse en cadenas de análisis sobre eventos ya reconstruidos sin un coste computacional elevado.
- Estudios de calibración de probabilidades: las métricas ECE (0,00139) y el escalado de temperatura documentado permiten usar el modelo como referencia para evaluar técnicas de calibración en clasificadores de física.
- Comparación de arquitecturas equivariantes: sirve como baseline reproducible (run con semilla fija s42) para medir la ganancia de modelos lorentz-equivariantes frente a baselines no equivariantes.
- Evaluación de métricas específicas de física: las métricas R50 (531,35) y R30 (2294,48) y el QCD mass-sculpting DCorr (0,67568) permiten caracterizar el rendimiento en términos de rechazo de fondo y sculpting de masa.
- Docencia e investigación en ML para física de partículas: el repositorio asociado y la model card ofrecen un ejemplo completo de entrenamiento y evaluación con métricas del dominio.

## Benchmarks y rendimiento

Métricas reportadas en la model card (fuente única: `results/t1_b2_c2_matched_muon_reg_s42.json`):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,94168 |
| ROC AUC / Macro OvO AUC | 0,98672 |
| R50 | 531,35263 |
| R30 | 2294,47727 |
| ECE (val temp-scaled) | 0,00139 |
| QCD Mass-Sculpting DCorr | 0,67568 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 2,34 M de parámetros en fp32 el modelo ocupa aproximadamente 9,4 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o GPU integrada moderna.
- Opciones de despliegue: no se documentan en la información disponible (el modelo es PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de jet tagging lorentz-equivariantes ni resultados de otros runs del mismo repositorio.

## Limitaciones y advertencias

- Modelo de investigación con solo 5 descargas y 0 likes; no hay evidencia de uso en producción ni de validación externa.
- Entrenado únicamente sobre el dataset `top`; no se documenta generalización a otros datasets o condiciones experimentales.
- El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos o que el repo está vacío; conviene verificar antes de su uso.
- No se dispone de información sobre sesgos, dominios de aplicación fuera de física de colisionador ni robustez frente a distribuciones fuera de dominio.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de sobreconfianza en las probabilidades si el jet pertenece a una clase no representada en el entrenamiento.
- Licencia MIT: permite uso comercial con atribución, pero el modelo no está pensado para aplicaciones comerciales fuera del ámbito de investigación en física.
- La métrica ECE muy baja (0,00139) está calculada con escalado de temperatura sobre validación; sin ese escalado el modelo podría estar menos calibrado.
- No hay información sobre el código de inferencia ni sobre el formato exacto de entrada esperado más allá de los ejemplos de jets con constituyentes.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-b2-c2-matched-muon-reg-s42
- Código y paper: https://github.com/BurnyCoder/collider-physics-machine-learning
