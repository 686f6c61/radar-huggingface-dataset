# miguelag99/TGRIP-CLIPB16-short

## Resumen

TGRIP-CLIPB16-short es un checkpoint del modelo TGRIP, un sistema de prediccion de instancias de vehiculos en espacio BEV (bird's-eye view) orientado a conduccion autonoma, desarrollado por Miguel Antunes-Garcia y colaboradores (Universidad de Alcala, segun la afiliacion del paper). El modelo resuelve la tarea de predecir instancias futuras de vehiculos a partir de un barrido multicamara de nuScenes (3 fotogramas pasados, 6 camaras), combinando deteccion, segmentacion y prediccion de movimiento en una unica salida BEV.

La variante "short" opera sobre una rejilla BEV de 30 m x 30 m con resolucion de 0,15 m/celda (200 x 200). Durante el entrenamiento se emplea una rama semantica supervisada con embeddings de CLIP ViT-B/16 que no se utiliza en inferencia. El modelo tiene 150.253.284 parametros y se distribuye en formato safetensors bajo licencia MIT, con un pipeline de object-detection.

Es relevante porque propone un enfoque guiado por texto (via CLIP) para la supervision semantica de caracteristicas BEV, lo que permite entrenar prediccion de instancias sin anotaciones densas manuales, y porque publica resultados cuantitativos en el split de validacion de nuScenes (IoU 64,60 y VPQ 55,96 en rango corto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de prediccion BEV multicamara con rama semantica supervisada por CLIP ViT-B/16 (solo entrenamiento); usa MultiScaleDeformableAttention y spconv |
| Parametros totales | 150.253.284 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: 3 fotogramas pasados, 6 camaras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `tgrip`, PyTorch Model Hub Mixin) |

## Arquitectura y entrenamiento

TGRIP es una red de percepcion para conduccion autonoma que procesa un barrido multicamara (3 fotogramas pasados de 6 camaras de nuScenes) y produce una representacion BEV con multiples cabezas: `binimg` (segmentacion), `centerness`, `offsets` y `flow`, cada una con forma (B, T, C, H, W). La rejilla BEV cubre 30 m x 30 m a 0,15 m/celda (200 x 200 celdas). La red emplea operadores CUDA personalizados, en concreto MultiScaleDeformableAttention y spconv, lo que exige el entorno Docker + uv del repositorio oficial.

Durante el entrenamiento, una rama semantica supervisa las caracteristicas BEV con semantica BEV instance-aware generada por un modelo vision-lenguaje, materializada en este checkpoint como embeddings de `openai/clip-vit-base-patch16`. Esta rama y sus pesos se incluyen en el checkpoint, pero no se necesitan en inferencia. El post-procesado de instancias usa NMS con kernel 13 y umbral de confianza 0,1, almacenados en `config.json` bajo `postproc_kwargs`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Prediccion de instancias futuras de vehiculos en BEV a partir de entrada multicamara.
- Deteccion de objetos (pipeline declarado: `object-detection`).
- Segmentacion BEV (`binimg`), centerness, offsets y flujo (`flow`) por instancia y por paso temporal.
- Prediccion de movimiento de vehiculos (motion prediction) en rango corto (30 m x 30 m).
- Supervisado semanticamente mediante embeddings de CLIP ViT-B/16 (solo en entrenamiento).
- No dispone de generacion de texto, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Prediccion de trayectorias de vehiculos cercanos en sistemas ADAS: el modelo genera mapas de flujo y centerness en BEV sobre 30 m x 30 m, utiles para anticipar movimientos en maniobras de baja velocidad y entorno urbano.
- Fusion multicamara en pipelines de percepcion: integra 6 camaras y 3 fotogramas pasados en una representacion BEV unica, simplificando la fusion posterior con lidar o radar.
- Evaluacion comparativa en nuScenes: sirve como baseline reproducible con scripts de validacion (`val_short`) para medir IoU y VPQ frente a otros metodos de instance prediction.
- Investigacion en supervision guiada por lenguaje: permite estudiar como los embeddings de CLIP ViT-B/16 mejoran la semantica BEV sin anotaciones densas manuales.
- Prototipado de planificacion local: las salidas de flujo y offsets alimentan modulos de prediccion de intencion a corto plazo en entornos estructurados.
- Generacion de conjuntos de datos sinteticos de instancias BEV: las predicciones pueden usarse para aumentar datos de entrenamiento de otros modelos de percepcion.

## Benchmarks y rendimiento

Resultados publicados en el split de validacion de nuScenes (configuracion short range):

| Setting | IoU | VPQ |
|---|---:|---:|
| Short range | 64,60 | 55,96 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,6 GB en safetensors y el modelo tiene 150,25 M de parametros, por lo que en fp32 ocuparia aproximadamente 0,6 GB de pesos mas activaciones y buffers BEV (200 x 200 x T x C).
- GPU recomendadas: no disponible; requiere CUDA por los operadores personalizados (MultiScaleDeformableAttention y spconv).
- Cabe en GPU consumer: previsiblemente si (por tamano de pesos), pero no confirmado en la informacion disponible.
- Opciones de despliegue: entorno Docker + uv del repositorio TGRIP; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El paper referencia el enfoque TGRIP frente a metodos de instance prediction en nuScenes, pero no se incluyen cifras de terceros en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TGRIP-CLIPB16-short | 150,25 M | no disponible | IoU 64,60 / VPQ 55,96 (nuScenes val) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena exclusivamente con nuScenes, por lo que su generalizacion a otras ciudades, condiciones climaticas o sensores no esta documentada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones erroneas de instancias en escenarios fuera de distribucion.
- Limitaciones de contexto o idioma: la rejilla BEV se limita a 30 m x 30 m (rango corto); no hay soporte linguistico.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; deben respetarse tambien las condiciones de uso de nuScenes y de CLIP ViT-B/16 si se redistribuyen pesos derivados.
- Caveats para produccion: requiere operadores CUDA personalizados y el entorno del repositorio; la rama semantica con CLIP se incluye en el checkpoint pero no se usa en inferencia (peso extra innecesario); el post-procesado NMS (kernel 13, umbral 0,1) esta fijado en `config.json` y debe revisarse para cada despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/TGRIP-CLIPB16-short
- Paper (arXiv): https://arxiv.org/abs/2607.04812
- Repositorio de codigo: https://github.com/miguelag99/TGRIP
- Diagrama de arquitectura: https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
- Publicacion en Image and Vision Computing: https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: https://doi.org/10.1016/j.imavis.2026.106300
- CLIP ViT-B/16 (dependencia de entrenamiento): https://huggingface.co/openai/clip-vit-base-patch16
