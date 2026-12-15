# miguelag99/BEVPredFormer

## Resumen

BEVPredFormer es un modelo de visión por computador para conducción autónoma desarrollado por Miguel Antunes-García y colaboradores (Universidad de Alcalá, según la afiliación del paper TGRIP). Se trata del baseline de la red TGRIP: la misma arquitectura sin la rama semántica de guiado textual. El modelo predice instancias futuras de vehículos en representación BEV (bird's-eye view) a partir de una secuencia multi-cámara de nuScenes (3 fotogramas pasados, 6 cámaras).

El modelo resuelve el problema de la predicción de instancias y movimiento de vehículos en entornos de conducción autónoma, generando mapas BEV con segmentación binaria, centerness, offsets y flujo óptico. Su relevancia radica en servir como referencia reproducible para comparar el enfoque text-guided de TGRIP frente a una línea base puramente visual, con una rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200).

Cuenta con aproximadamente 111,6 millones de parámetros, se distribuye en formato safetensors con licencia MIT y está pensado para ejecutarse dentro del entorno específico del repositorio TGRIP, que requiere operadores CUDA personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red BEV multi-cámara con predicción de instancias y flujo (baseline de TGRIP, sin rama semántica) |
| Parametros totales | 111.566.052 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 3 fotogramas pasados x 6 cámaras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BEVPredFormer es el baseline de TGRIP, es decir, la misma red sin la rama semántica que en TGRIP supervisa las características BEV con semántica de instancias generada por un modelo visión-lenguaje. La entrada es un barrido multi-cámara de nuScenes con 3 fotogramas pasados y 6 cámaras, y la salida es un tensor BEV con los canales `binimg` (segmentación), `centerness`, `offsets` y `flow`, cada uno con forma (B, T, C, H, W). La rejilla BEV cubre 100 m x 100 m a 0,5 m/celda (200 x 200).

El post-procesado de instancias utiliza NMS con kernel 9 y umbral de confianza 0,1, valores almacenados en `config.json` bajo `postproc_kwargs`. La red emplea operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que requiere el entorno Docker + uv del repositorio TGRIP para su ejecución. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Predicción de instancias futuras de vehículos en representación BEV a partir de secuencias multi-cámara.
- Segmentación binaria de instancias (`binimg`), centerness, offsets y flujo óptico (`flow`) en la rejilla BEV.
- Procesamiento de barridos multi-cámara de nuScenes (6 cámaras, 3 fotogramas pasados).
- Predicción de movimiento a futuro condicionada por egomoción futura (`future_egomotion`).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües al no ser un modelo lingüístico.
- No dispone de rama semántica en inferencia (es el baseline sin guiado textual).

## Casos de uso

- Predicción de trayectorias de vehículos en conducción autónoma: el modelo genera mapas BEV con instancias y flujo que permiten anticipar el movimiento de vehículos circundantes, útil para planificación de rutas y evitación de colisiones.
- Línea base de investigación para comparar enfoques text-guided: al ser el baseline de TGRIP, permite medir la ganancia de la rama semántica frente a una red puramente visual en el mismo dataset (nuScenes).
- Evaluación reproducible en nuScenes val: el checkpoint incluye configuración de post-procesado y scripts de validación (`eval_baseline`), lo que facilita replicar los resultados publicados (IoU 43,50; VPQ 35,65 en long range).
- Sistemas de percepción en vehículos autónomos: la salida BEV con segmentación, centerness y offsets puede integrarse en pipelines de detección y seguimiento de instancias.
- Análisis de flujo y movimiento en escenas urbanas: el canal `flow` permite estimar dinámica de escena para módulos de predicción de intenciones.
- Investigación académica en representaciones BEV: el modelo sirve como punto de partida para experimentos con rejillas BEV de 100 m x 100 m y resoluciones de 0,5 m/celda.
- Desarrollo de módulos de post-procesado: los parámetros NMS (kernel 9, umbral 0,1) y la estructura de salida permiten experimentar con técnicas de agrupación de instancias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Setting | IoU | VPQ |
|---|---|---|
| Long range | 43.50 | 35.65 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo es de 0,4 GB, lo que sugiere que los pesos en safetensors ocupan del orden de cientos de MB.
- GPU recomendadas: no disponible; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita GPU NVIDIA compatible con CUDA.
- Cabe en consumer GPU: no disponible; no se especifican requisitos mínimos, aunque el tamaño de pesos (111,6 M de parámetros) es compatible con GPUs de consumo, sujeto a la memoria necesaria para las activaciones BEV y los operadores personalizados.
- Opciones de despliegue: entorno TGRIP (Docker + uv) con el repositorio oficial; carga mediante `TGRIPModel.from_pretrained("miguelag99/BEVPredFormer")` desde la librería `tgrip`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de predicción de instancias BEV (por ejemplo, variantes de BEVFormer o enfoques text-guided similares). La única comparación disponible es interna al paper TGRIP, donde BEVPredFormer actúa como baseline frente a la versión completa con rama semántica.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer (baseline) | 111.566.052 | 3 fotogramas x 6 camaras, BEV 100 m x 100 m | IoU 43,50 / VPQ 35,65 (nuScenes val, long range) | MIT | Hugging Face |
| TGRIP (version completa) | no disponible | misma entrada, con rama semantica | no disponible en la informacion | no disponible | repositorio GitHub |
| Otros modelos BEV | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un baseline sin rama semántica: no incorpora el guiado textual de TGRIP, por lo que su rendimiento es inferior al de la versión completa en el mismo escenario.
- Dependencia de operadores CUDA personalizados (MultiScaleDeformableAttention y spconv): no se ejecuta en entornos sin GPU NVIDIA compatible ni fuera del entorno TGRIP (Docker + uv).
- Entrenado y evaluado exclusivamente en nuScenes: el dominio de aplicación está restringido a escenas de ese dataset (6 cámaras, 3 fotogramas pasados); no hay evidencia de generalización a otros datasets o configuraciones de sensores.
- Sin información sobre sesgos: no se han documentado sesgos conocidos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones erróneas de instancias o flujo en escenas fuera de distribución.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; sin embargo, el uso de nuScenes está sujeto a los términos del dataset.
- Sin datos de cuantización ni de despliegue en formatos alternativos (GGUF, ONNX, etc.): el checkpoint solo se distribuye en safetensors para la librería `tgrip`.
- No se dispone de información sobre latencia, throughput ni requisitos mínimos de VRAM, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer
- Paper (arXiv): https://arxiv.org/abs/2607.04812
- Repositorio GitHub: https://github.com/miguelag99/TGRIP
- Publicación en Image and Vision Computing: https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: https://doi.org/10.1016/j.imavis.2026.106300
- Diagrama de arquitectura: https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
