# miguelag99/BEVPredFormer-short

## Resumen

BEVPredFormer-short es el checkpoint baseline del artículo TGRIP (A Text-Guided Approach to Vehicle Instance Prediction in Autonomous Driving), publicado en Image and Vision Computing. Lo desarrolla un grupo de investigación de la Universidad de Alcalá (Miguel Antunes-García, Santiago Montiel-Marín, Fabio Sánchez-García, Rodrigo Gutiérrez-Moreno, Rafael Barea y Luis M. Bergasa). No es un modelo de lenguaje, sino una red de visión para conducción autónoma que predice instancias futuras de vehículos en representación Bird's-Eye View (BEV) a partir de un barrido multicámara de nuScenes (3 fotogramas pasados, 6 cámaras).

El modelo resuelve el problema de la predicción de instancias y movimiento de vehículos en el espacio BEV: genera mapas de segmentación, centerness, offsets y flujo óptico futuros. Es relevante porque sirve como referencia cuantitativa (baseline) frente a la versión completa de TGRIP, que añade una rama semántica supervisada por un modelo visión-lenguaje durante el entrenamiento. La arquitectura es una red tipo BEVFormer con atención deformable multiescala, con 111.566.052 parámetros y un rango BEV de 30 m × 30 m a 0,15 m/celda (rejilla de 200 × 200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red BEV tipo transformer con atención deformable multiescala (MultiScaleDeformableAttention) y convoluciones dispersas (spconv); baseline de TGRIP sin rama semántica |
| Parametros totales | 111.566.052 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada: barrido de 3 fotogramas × 6 cámaras de nuScenes |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `tgrip`, con `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

BEVPredFormer es una red de percepción BEV que procesa un barrido multicámara (3 fotogramas pasados de 6 cámaras de nuScenes) y produce predicciones futuras de instancias de vehículos en una rejilla BEV de 30 m × 30 m con resolución de 0,15 m/celda (200 × 200). La salida del modelo incluye cuatro mapas por lote, tiempo y canal: `binimg` (segmentación), `centerness`, `offsets` y `flow`. Emplea operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que requiere el entorno Docker + uv del repositorio TGRIP.

Este checkpoint es el baseline del artículo TGRIP: la misma red sin la rama semántica. En la versión completa, una rama semántica supervisa las características BEV con semántica de instancias generada por un modelo visión-lenguaje durante el entrenamiento (no se usa en inferencia). El postprocesado de instancias aplica NMS con kernel 9 y umbral de confianza 0,1, valores almacenados en `config.json` (`postproc_kwargs`). No se dispone de datos sobre el número exacto de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Predicción de instancias futuras de vehículos en espacio BEV a partir de imágenes multicámara.
- Segmentación BEV (`binimg`), estimación de centerness, offsets y flujo óptico futuro (`flow`).
- Procesamiento de barridos temporales de 3 fotogramas y 6 cámaras (nuScenes).
- Rango de percepción corto: 30 m × 30 m con resolución de 0,15 m/celda.
- Postprocesado integrado de instancias mediante NMS (kernel 9, umbral 0,1).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión especializado, no un LLM).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Predicción de trayectorias e instancias de vehículos en planificación de movimiento: el modelo genera mapas de flujo y offsets futuros en BEV que un planificador puede consumir para anticipar la posición de vehículos cercanos en un radio de 30 m.
- Evaluación comparativa de investigación en predicción de instancias BEV: sirve como baseline reproducible (IoU 64,10, VPQ 55,37 en nuScenes val) frente a variantes con rama semántica o guiado textual.
- Desarrollo de sistemas de percepción en vehículos autónomos con cámaras surround: integrable en pipelines que ya trabajan con nuScenes y representaciones BEV.
- Detección y seguimiento de vehículos en entornos urbanos de corto alcance: la rejilla de 200 × 200 a 0,15 m/celda permite resolver objetos próximos con detalle submétrico.
- Generación de datos sintéticos de ocupación futura para simulación: los mapas de segmentación y flujo pueden alimentar simuladores de tráfico.
- Validación de modelos de visión-lenguaje aplicados a conducción: al ser el baseline sin rama semántica, permite aislar la contribución de la supervisión textual en experimentos controlados.
- Investigación académica en representaciones BEV: punto de partida para reproducir y extender el artículo TGRIP con nuevas ramas o datasets.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Setting | IoU | VPQ |
|---|---:|---:|
| Short range | 64,10 | 55,37 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 111,5 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,45 GB, más activaciones y buffers de los operadores CUDA personalizados (MultiScaleDeformableAttention y spconv).
- GPU recomendadas: no disponible; el modelo requiere CUDA (operadores personalizados) y el entorno Docker + uv del repositorio TGRIP.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al requerir CUDA y operadores personalizados, se espera que funcione en GPUs NVIDIA con soporte CUDA, pero no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente mediante la librería `tgrip` y el repositorio TGRIP (`TGRIPModel.from_pretrained(...)`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (nuScenes val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer-short (este) | 111,5 M | 3 fotogramas × 6 cámaras, BEV 30 m × 30 m | IoU 64,10; VPQ 55,37 | MIT | Hugging Face (miguelag99/BEVPredFormer-short) |
| TGRIP (versión completa) | no disponible | misma entrada, con rama semántica en entrenamiento | no disponible en la información proporcionada | no disponible | repositorio TGRIP / artículo |
| Otras redes BEV de predicción de instancias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (por ejemplo, otras redes de predicción de instancias BEV en nuScenes).

## Limitaciones y advertencias

- Es un baseline sin rama semántica: no incorpora la supervisión textual de TGRIP, por lo que su rendimiento es inferior al de la versión completa del artículo.
- Rango limitado: solo cubre 30 m × 30 m en BEV (configuración "short"); no está pensado para percepción de largo alcance.
- Dependencia de operadores CUDA personalizados (MultiScaleDeformableAttention y spconv): no funciona en CPU ni en entornos sin el stack CUDA adecuado; requiere el entorno Docker + uv del repositorio.
- Entrenado y evaluado únicamente en nuScenes: posible sesgo hacia la distribución de escenas, sensores y condiciones de ese dataset; la generalización a otros datasets o dominios no está documentada.
- Riesgo de alucinación en el sentido de falsos positivos o predicciones de instancias inexistentes: el postprocesado aplica NMS con umbral de confianza 0,1, relativamente permisivo, lo que puede generar detecciones espurias.
- Licencia MIT: permite uso comercial, pero el modelo depende de nuScenes para evaluación, cuyo uso está sujeto a los términos del dataset.
- Sin datos publicados sobre sesgos, latencia, throughput ni requisitos mínimos de hardware; en producción habría que medirlos empíricamente.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-short
- Artículo (arXiv): https://arxiv.org/abs/2607.04812
- Artículo (Image and Vision Computing, ScienceDirect): https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: https://doi.org/10.1016/j.imavis.2026.106300
- Repositorio de código: https://github.com/miguelag99/TGRIP
- Diagrama de arquitectura: https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
