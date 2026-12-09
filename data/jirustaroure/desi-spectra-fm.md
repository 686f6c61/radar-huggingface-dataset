# jirustaroure/desi-spectra-fm

## Resumen

DESI Spectra FM es un transformer encoder-only de aproximadamente 26 millones de parámetros, desarrollado por el usuario independiente jirustaroure, diseñado para estimar el corrimiento al rojo (redshift) fotométrico y espectroscópico a partir de espectros ópticos de galaxias y cuásares del cartílago DESI (Dark Energy Spectroscopic Instrument). El modelo se entrena con predicción de tokens enmascarados sobre los datos EDR/SV3 distribuidos a través del proyecto Multimodal Universe, e incorpora de forma conjunta una cabeza supervisada de regresión/clasificación de redshift, de modo que el aprendizaje supervisado forma parte de la representación desde el inicio y no como una etapa posterior.

La versión actual del checkpoint, v2.1, no es un modelo entrenado desde cero, sino un ajuste fino del encoder v1 con una nueva cabeza de clasificación sobre 100 bins de log(1+z), pesos de clase estimados a partir de 80.000 etiquetas reales y una ponderación 1:1 entre la pérdida de reconstrucción y la de clasificación. Sobre un conjunto histórico de 2.000 objetos con etiqueta válida, el modelo reduce los valores atípicos catastróficos del 22,6 % al 14,95 % y la dispersión NMAD de 0,083 a 0,030 en comparación con la versión v1.

El interés del modelo reside en su enfoque multitarea y en su tamaño reducido, que lo hace viable en hardware modesto, así como en la documentación explícita de sus limitaciones metodológicas. No obstante, sus propias métricas proceden de una validación histórica no independiente, por lo que cualquier uso científico requiere validación externa antes de extraer conclusiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (8 capas, d_model=512, 8 cabezas) con predicción de tokens enmascarados y cabeza de clasificación de redshift |
| Parámetros totales | ~26 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.081 píxeles espectrales (rango 3.600–9.800 Å); no disponible como longitud de contexto de tokens |
| Tipos de cuantización | no disponible (pesos en PyTorch, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de dominio científico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint_last.pt`, state_dict) y `config.json`; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only de 8 capas con dimensión de modelo 512 y 8 cabezas de atención, entrenado con predicción de tokens enmascarados sobre espectros DESI EDR/SV3 procedentes del dataset Multimodal Universe. La innovación principal es que el token de redshift se enmascara siempre y una cabeza de predicción se entrena de forma conjunta con la reconstrucción espectral, de manera que la señal supervisada de redshift condiciona la representación latente desde las primeras etapas del entrenamiento.

La versión v2.1 es un ajuste fino del encoder v1 con una nueva cabeza de clasificación sobre 100 bins de log(1+z). La función de pérdida combina entropía cruzada normalizada por log(n_bins), con pesos de clase calculados mediante la inversa de la raíz cuadrada de las frecuencias estimadas a partir de 80.000 etiquetas de entrenamiento, y una ponderación 1:1 con la pérdida de reconstrucción. La predicción oficial de redshift es `z_pred_map`, el argmax de la posterior, mientras que `z_pred` (expm1 de la esperanza de log(1+z)) se mantiene por compatibilidad hacia atrás. El checkpoint incluye además un índice FAISS de 15.000 espectros de entrenamiento y ficheros de métricas por paso.

## Capacidades

- Estimación de redshift a partir de espectros ópticos, con salida puntual (`z_pred_map`) y una medida de concentración de la posterior (`z_confidence`).
- Reconstrucción espectral sobre la rejilla de longitud de onda de entrada, útil para evaluar la coherencia del modelo con la señal observada.
- Remuestreo de otras rejillas de longitud de onda en angstroms al rango 3.600–9.800 Å (7.081 píxeles).
- Clasificación implícita en 100 bins de log(1+z) con z_max configurado en 6 (centro del último bin ≈ 5,93).
- Recuperación por similitud coseno sobre un índice FAISS de 15.000 espectros de entrenamiento.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, capacidades multimodales ni generación de texto libre.

## Casos de uso

- Estimación de redshift en pipelines de catálogo: el modelo recibe un espectro y devuelve `z_pred_map` junto con `z_confidence`, lo que permite filtrar objetos de baja concentración posterior antes de incorporarlos a un catálogo científico.
- Triaje de observaciones con cobertura parcial: al aceptar rejillas de longitud de onda remuestreadas, puede aplicarse a espectros con cobertura incompleta dentro del rango 3.600–9.800 Å, aunque el propio autor advierte que no se ha establecido la precisión fuera de DESI.
- Control de calidad de reducciones espectroscópicas: la reconstrucción en la rejilla de entrada permite comparar la señal reconstruida con la observada y detectar espectros anómalos o mal calibrados.
- Búsqueda de objetos similares: el índice FAISS incluido permite recuperar espectros de entrenamiento próximos en el espacio latente para inspección manual o para construir conjuntos de validación por similitud.
- Prototipado en astrofísica con recursos limitados: con 26 millones de parámetros y un checkpoint de ~0,1 GB, el modelo puede ejecutarse en una GPU de consumo para experimentos exploratorios antes de invertir en modelos mayores.
- Docencia y reproducción metodológica: la documentación de decisiones, hashes y métricas por paso facilita reproducir el flujo completo de ajuste fino y evaluar el efecto de la cabeza de clasificación frente a la regresión escalar.
- Filtro previo en estudios de estructura a gran escala: la reducción de atípicos catastróficos en el rango z ∈ [1,5, 2,5) (del 82,7 % al 23,5 %) lo hace útil como primera pasada, siempre con validación independiente posterior.

## Benchmarks y rendimiento

Los resultados proceden de una validación histórica sobre 2.000 objetos DESI EDR/SV3 con etiqueta válida, excluidos del ajuste fino de v2.1 pero con evidencia de exposición previa durante el entrenamiento de v1. No constituyen un test independiente.

| Métrica | v1 (50k, cabeza de regresión) | v2.1 (fine-tune, clasificación de 100 bins) |
|---|---|---|
| Atípicos catastróficos η₀.₁₅ | 22,6 % | 14,95 % |
| σ_NMAD | 0,083 | 0,030 |
| MAE normalizado ⟨\|Δz\|/(1+z)⟩ | 0,107 | 0,096 |
| η₀.₁₅ en z ∈ [1,5, 2,5) | 82,7 % | 23,5 % |
| Predicción máxima observada (z_max configurado = 6) | 2,00 | 3,52 |
| RMSE de reconstrucción (enmascarada, espacio arcsinh) | 0,819 | 0,817 |

En el lote 3 se midieron 240/2.000 atípicos (12,00 %) con espectros completos y contrato de entrada v2, un diagnóstico histórico sobre una población no independiente. El umbral de confianza ≥ 0,5 conserva 1.175/2.000 objetos con 9 atípicos (cobertura del 58,75 %, error del 0,77 %, AUROC 0,9038) sobre el mismo conjunto no independiente. En reconstrucción, sobre 50 ejemplos almacenados, el transformer obtuvo 0,81849 frente a 0,81688 de una media móvil de 301 píxeles en la banda visible, sin que ello permita afirmar equivalencia ni superioridad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para los ~26 millones de parámetros, más el espacio de activaciones para espectros de 7.081 píxeles; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es suficiente; A100 o H100 no aportan ventaja relevante por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 4 GB de VRAM; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: el paquete `desi-fm` se instala desde el tag v0.3.0 del repositorio de GitHub (no está en PyPI) y utiliza `huggingface_hub` para descargar el checkpoint. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DESI Spectra FM v2.1 | ~26 M | 7.081 píxeles (3.600–9.800 Å) | η₀.₁₅ 14,95 %; σ_NMAD 0,030 (validación no independiente) | MIT | Hugging Face + GitHub + demo en Spaces |
| CNN de referencia del autor (lote 4B) | no disponible | espectros completos | 9,29 % de atípicos en un lote distinto, no comparable con v2.1 | no disponible | no disponible |
| Baseline estratificado de 150 casos | no disponible | espectros completos | 11 errores (7,33 %) | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de estimación de redshift en la documentación proporcionada.

## Limitaciones y advertencias

- La validación es histórica y no independiente: los 2.000 objetos se excluyeron del ajuste fino de v2.1, pero hay evidencia de exposición previa durante el entrenamiento de v1, y además sirvieron para la selección de checkpoint.
- Los múltiples cambios introducidos entre v1 y v2.1 impiden atribuir la mejora únicamente a la cabeza de clasificación.
- El uso científico requiere validación independiente antes de publicar resultados.
- El máximo observado de z ≈ 3,52 no es el techo configurado (z_max = 6, centro del último bin ≈ 5,93); el comportamiento por encima de 3,52 no está caracterizado.
- `z_confidence` es una concentración de la posterior (1 − H(p)/log(100)), no una probabilidad calibrada; el umbral de 0,5 no constituye una política de servicio validada.
- El 12 % de atípicos del lote 3 es un diagnóstico histórico sobre una población no independiente y no debe compararse con el 9,29 % del CNN en un lote distinto.
- La reconstrucción tiene un RMSE de ~0,82 y no se ha demostrado superioridad frente a una media móvil simple; no se sostiene ninguna afirmación de denoising físico.
- El remuestreo a la rejilla 3.600–9.800 Å no garantiza precisión fuera de DESI ni con cobertura parcial.
- Licencia MIT: permite uso comercial, pero sin garantías; el autor no ofrece ningún respaldo científico.
- No hay información sobre sesgos poblacionales, composición detallada del dataset ni distribución de clases más allá de los pesos estimados.
- El repositorio tiene 30 descargas y ningún "like", por lo que la comunidad de validación es prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jirustaroure/desi-spectra-fm
- Demo en Spaces: https://huggingface.co/spaces/jirustaroure/desi-spectra-fm-demo
- Repositorio GitHub (tag v0.3.0): https://github.com/Julian0444/desi-spectra-fm/tree/v0.3.0
- Documentación de evaluación: https://github.com/Julian0444/desi-spectra-fm/blob/v0.3.0/docs/EVALUATION.md
- Evidencia histórica: https://github.com/Julian0444/desi-spectra-fm/blob/v0.3.0/docs/HISTORICAL_EVIDENCE.md
- Resultados del lote 3: https://github.com/Julian0444/desi-spectra-fm/blob/v0.3.0/docs/BATCH_3_RESULTS.md
- Notebook de evaluación: https://github.com/Julian0444/desi-spectra-fm/blob/main/notebooks/evaluation.ipynb
- Dataset Multimodal Universe: https://github.com/MultimodalUniverse/MultimodalUniverse
