# miguelag99/BEVPredFormer-scale05

## Resumen

BEVPredFormer-scale05 es un checkpoint de predicción de instancias en espacio BEV (Bird's Eye View) para conducción autónoma, desarrollado por Miguel Antunes-García y colaboradores (Universidad de Alcalá, según la afiliación del artículo publicado en *Sensors*). El modelo es camera-only: a partir de un barrido multi-cámara de nuScenes (3 fotogramas pasados, 6 cámaras) segmenta los vehículos en BEV y predice sus instancias y flujo futuros para 6 fotogramas venideros.

La arquitectura combina un encoder de imagen EfficientViT, una proyección 3D basada en atención (estilo BEVFormer), un encoder BEV UNet disperso, un transformer espacio-temporal guiado por diferencias y cabezas de predicción multi-escala. El checkpoint corresponde a la configuración "long range" del artículo principal, con rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200) e imágenes de entrada de 448x800 píxeles.

Es relevante porque aborda una tarea central en planificación de trayectorias y percepción end-to-end: predecir la ocupación y el movimiento futuro de vehículos en una representación unificada BEV, con pesos abiertos bajo licencia MIT y resultados publicados en validación de nuScenes (IoU 43,50, VPQ 36,17).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: EfficientViT (encoder de imagen) + proyección 3D basada en atención (BEVFormer) + UNet BEV disperso + transformer espacio-temporal guiado por diferencias + cabezas multi-escala |
| Parametros totales | 111.566.052 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje; entrada: 3 fotogramas pasados x 6 cámaras a 448x800) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `bevpredformer`, con `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

BEVPredFormer es un modelo de predicción de instancias en BEV diseñado para conducción autónoma. Procesa un barrido de 3 fotogramas pasados procedentes de 6 cámaras de nuScenes, redimensionadas a 448x800. Cada imagen pasa por un encoder EfficientViT; las características resultantes se proyectan a un espacio BEV de 100 m x 100 m con resolución de 0,5 m/celda (rejilla 200 x 200) mediante un mecanismo de atención 3D inspirado en BEVFormer. Sobre la representación BEV se aplica un encoder UNet disperso (con operadores spconv) y un transformer espacio-temporal guiado por diferencias que modela la evolución temporal entre fotogramas. Finalmente, cabezas de predicción multi-escala producen segmentación (`binimg`), centerness, offsets y flujo para 6 fotogramas futuros.

El checkpoint corresponde a la etapa 2 (modelo completo de predicción de instancias) de la configuración "long range" del artículo. Se entrena sobre el dataset nuScenes. El post-procesado de instancias utiliza NMS con kernel 5 y umbral de confianza 0,1, valores almacenados en `config.json` (`postproc_kwargs`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de visión). La innovación técnica destacable es la combinación de atención espacio-temporal guiada por diferencias con una representación BEV dispersa para predecir instancias y flujo futuros de forma conjunta.

## Capacidades

- Segmentación de vehículos en BEV a partir de imágenes multi-cámara (6 cámaras, 3 fotogramas pasados).
- Predicción de instancias futuras y flujo de movimiento para 6 fotogramas venideros.
- Predicción de centerness y offsets para asociación de instancias.
- Representación BEV de largo alcance: 100 m x 100 m a 0,5 m/celda.
- Post-procesado integrado de instancias (NMS kernel 5, umbral de confianza 0,1).
- Integración con PyTorch Model Hub (`from_pretrained`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión especializado).
- No dispone de modo "thinking", visión generativa ni audio.

## Casos de uso

- Percepción para planificación de trayectorias: el modelo genera una representación BEV con segmentación, centerness, offsets y flujo futuro que un planificador puede consumir para anticipar la posición de vehículos circundantes en los próximos 6 fotogramas, gracias a su rejilla de 100 m x 100 m.
- Predicción de movimiento en sistemas ADAS: al predecir el flujo futuro de instancias, permite estimar trayectorias de vehículos cercanos y activar avisos de colisión o frenado de emergencia en un pipeline de percepción camera-only.
- Investigación en predicción de instancias BEV: sirve como baseline reproducible (pesos MIT, código público) para comparar nuevas arquitecturas espacio-temporales sobre nuScenes con métricas estándar IoU y VPQ.
- Validación de modelos camera-only frente a enfoques LiDAR: al operar únicamente con 6 cámaras, es adecuado para estudiar el rendimiento de la percepción sin sensores activos en escenarios de largo alcance.
- Integración en vehículos de bajo coste de sensores: al no requerir LiDAR, el modelo puede desplegarse en plataformas con únicamente cámaras, reduciendo el coste del hardware de percepción.
- Generación de datos sintéticos de ocupación futura: las salidas de segmentación y flujo pueden emplearse para aumentar datasets de simulación o entrenar planificadores en entornos simulados.
- Evaluación reproducida en nuScenes val: mediante el script `val.py` del repositorio, permite reproducir los resultados publicados (IoU 43,50, VPQ 36,17) para verificar la integración del checkpoint.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val (configuración long range):

| Setting | IoU | VPQ |
|---|---:|---:|
| Long range | 43,50 | 36,17 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks no aplican a este modelo de visión; no se proporcionan tablas comparativas con alternativas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 111,6 M de parámetros en safetensors (repo de 0,4 GB), la inferencia en FP32 requeriría aproximadamente 0,45 GB solo para pesos, más activaciones de las 6 cámaras a 448x800 y la rejilla BEV 200x200; se recomienda al menos 8-12 GB de VRAM para un lote pequeño.
- GPU recomendadas: no especificadas en la información disponible; por el uso de operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), se requiere una GPU NVIDIA compatible con CUDA.
- GPU de consumo: probablemente cabe en GPUs consumer NVIDIA con suficiente VRAM (p. ej., RTX 3090/4090 con 24 GB), aunque no se confirma en la documentación.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue se realiza mediante la librería `bevpredformer` en un entorno Docker + uv del repositorio, con operadores CUDA personalizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (mismos parámetros, misma tarea o mismo dataset) para construir una comparativa fiable. No disponible.

## Limitaciones y advertencias

- Modelo especializado en visión para conducción autónoma: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Dependencia de operadores CUDA personalizados (MultiScaleDeformableAttention y spconv): requiere el entorno Docker + uv del repositorio; no funciona en CPU ni en entornos sin CUDA compatible.
- Entrenado y evaluado únicamente en nuScenes: el rendimiento fuera de la distribución de nuScenes (otras ciudades, condiciones meteorológicas o sensores) no está garantizado.
- Riesgo de alucinación en el sentido de falsos positivos/negativos en la segmentación y predicción de instancias; el umbral de confianza 0,1 y el NMS kernel 5 están fijados en `config.json` y pueden requerir ajuste para otros escenarios.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- Sin datos publicados sobre sesgos, robustez ante condiciones adversas ni latencia en producción.
- El checkpoint corresponde a una única configuración ("scale05", long range); no se documentan variantes de cuantización ni versiones reducidas.
- Los resultados de benchmarks (IoU 43,50, VPQ 36,17) provienen únicamente de la model card del autor y no se han verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-scale05
- Artículo arXiv: https://arxiv.org/abs/2604.02930
- Artículo en Sensors: https://www.mdpi.com/1424-8220/26/22/7206
- Repositorio de código: https://github.com/miguelag99/BEVPredFormer
- DOI: https://doi.org/10.3390/s26227206
