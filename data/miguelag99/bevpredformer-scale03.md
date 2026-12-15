# miguelag99/BEVPredFormer-scale03

## Resumen

BEVPredFormer-scale03 es un checkpoint de prediccion de instancias en espacio BEV (Bird's Eye View) para conduccion autonoma, desarrollado por Miguel Antunes-Garcia y colaboradores de la Universidad de Alcala en el marco del articulo "BEVPredFormer: Spatio-Temporal Attention for BEV Instance Prediction in Autonomous Driving" (Sensors, 2026). No es un modelo de lenguaje: es una red de vision por computador disenada para, a partir de un barrido multicamara de nuScenes (3 fotogramas pasados, 6 camaras), segmentar vehiculos en BEV y predecir sus instancias futuras y su flujo optico a 6 fotogramas vista.

La arquitectura combina un codificador de imagen EfficientViT, una proyeccion 3D basada en atencion al estilo BEVFormer, un codificador BEV UNet disperso, un transformer espacio-temporal guiado por diferencias y cabezas de prediccion multiescala. El modelo tiene 111.566.052 parametros y opera sobre una rejilla BEV de 100 m x 100 m a 0,5 m/celda (200 x 200), con imagenes de entrada de 6 camaras redimensionadas a 224x480.

Este checkpoint corresponde a la etapa 2 (modelo completo de prediccion de instancias) con configuracion de "long range" y baja resolucion de entrada. Su relevancia radica en que aborda una tarea central para la planificacion en conduccion autonoma (prediccion de ocupacion y movimiento futuro de agentes) con un enfoque camara-only, sin necesidad de LiDAR, y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (encoder de imagen) + proyeccion 3D tipo BEVFormer + UNet BEV disperso + transformer espacio-temporal guiado por diferencias + cabezas multiescala |
| Parametros totales | 111.566.052 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada: 3 fotogramas pasados, 6 camaras, 224x480) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Biblioteca | bevpredformer |
| Tamano del repositorio | 0,4 GB |
| Rejilla BEV | 100 m x 100 m a 0,5 m/celda (200 x 200) |
| Dataset | nuScenes |
| Postprocesado de instancias | NMS kernel 5, umbral de confianza 0,1 (en `config.json`, `postproc_kwargs`) |
| Etapa | stage-2 (red completa de prediccion de instancias) |

## Arquitectura y entrenamiento

BEVPredFormer es un modelo camara-only de prediccion de instancias en BEV. El pipeline parte de 6 camaras con 3 fotogramas pasados, codifica cada imagen con un EfficientViT, proyecta las features al espacio BEV mediante atencion deformable multiescala al estilo BEVFormer, procesa el volumen BEV con un UNet disperso (spconv) y aplica un transformer espacio-temporal guiado por diferencias para modelar la evolucion temporal. Finalmente, cabezas de prediccion multiescala producen segmentacion ("binimg"), centerness, offsets y flujo ("flow") para 6 fotogramas futuros, cada uno con forma (B, T, C, H, W).

El entrenamiento se realiza sobre nuScenes. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). Como innovacion tecnica destacable, el transformer espacio-temporal guiado por diferencias explota las diferencias entre fotogramas para modelar el movimiento, y la proyeccion 3D basada en atencion permite obtener una representacion BEV sin LiDAR. El modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que debe ejecutarse dentro del entorno Docker + uv del repositorio.

## Capacidades

- Segmentacion de vehiculos en BEV a partir de imagenes multicamara.
- Prediccion de instancias futuras (6 fotogramas) y de flujo de movimiento.
- Prediccion de centerness y offsets para el postprocesado de instancias.
- Modelado espacio-temporal de escenas de conduccion con 3 fotogramas de historial.
- Funcionamiento camara-only (sin LiDAR ni radar).
- Cobertura de un rango BEV de 100 m x 100 m a resolucion de 0,5 m/celda.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision especializado).

## Casos de uso

- Prediccion de ocupacion y movimiento de agentes en planificacion de trayectorias: el modelo entrega mapas BEV de segmentacion, centerness, offsets y flujo para 6 fotogramas futuros, que un planificador puede usar para evaluar colisiones y seleccionar maniobras seguras.
- Percepcion camara-only en vehiculos de bajo coste: al no requerir LiDAR, permite desplegar prediccion BEV en plataformas con solo camaras, reduciendo el coste del hardware.
- Evaluacion comparativa de arquitecturas BEV en investigacion: el checkpoint sirve como referencia reproducible (IoU 40,96 y VPQ 34,12 en nuScenes val, configuracion long range) para comparar nuevos metodos de prediccion de instancias.
- Generacion de datos sinteticos de ocupacion futura para simulacion: las predicciones de flujo e instancias pueden alimentar simuladores de trafico o entornos de validacion de planificadores.
- Monitorizacion de entorno en flotas y robots moviles: la rejilla BEV de 100 m x 100 m permite detectar y anticipar el movimiento de vehiculos cercanos en entornos urbanos.
- Investigacion en atencion espacio-temporal: el transformer guiado por diferencias puede reutilizarse o adaptarse para otras tareas de prediccion temporal en video (por ejemplo, seguimiento multiobjeto en BEV).
- Validacion de pipelines de conduccion autonoma en nuScenes: el checkpoint se carga directamente desde el Hub con `BEVPredFormerModel.from_pretrained` y se evalua con los scripts del repositorio, facilitando la integracion en pipelines de CI para comprobar regresiones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Configuracion | IoU | VPQ |
|---|---:|---:|
| Long range (224x480) | 40,96 | 34,12 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (por ejemplo, latencia o throughput).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el checkpoint pesa 0,4 GB en safetensors (111,6 M de parametros), pero el consumo real depende del tamano de batch, del numero de fotogramas y de los operadores CUDA personalizados (MultiScaleDeformableAttention y spconv).
- GPU recomendadas: no disponible. El modelo requiere CUDA y los operadores personalizados del repositorio; se ejecuta con `.cuda().eval()`.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el peso de los parametros es reducido, pero el uso de memoria de las activaciones y de spconv no esta documentado.
- Opciones de despliegue: entorno Docker + uv del repositorio BEVPredFormer; carga via `bevpredformer.hub.BEVPredFormerModel.from_pretrained`; evaluacion con `uv run python bevpredformer/val.py ckpt.path=hf://miguelag99/BEVPredFormer-scale03 data/augs@data.img_params=scale_0_3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la informacion disponible. Como referencia cualitativa de la misma categoria (prediccion de instancias BEV camara-only sobre nuScenes), podrian considerarse trabajos como FIERY, StretchBEV o ViP3D, pero no se dispone de sus cifras en esta ficha para una comparacion rigurosa.

| Modelo | Parametros | Contexto/entrada | Rendimiento (nuScenes val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer-scale03 | 111.566.052 | 3 fotogramas, 6 camaras, 224x480 | IoU 40,96 / VPQ 34,12 | MIT | Hugging Face |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en vision para conduccion autonoma: no es un modelo de lenguaje ni un asistente general; no admite prompts de texto ni tool calling.
- Entrenado y evaluado unicamente sobre nuScenes: el rendimiento fuera de la distribucion de ese dataset (otras ciudades, condiciones meteorologicas o sensores) no esta documentado.
- Entrada de baja resolucion (224x480): el propio autor indica que es un checkpoint de baja resolucion, lo que puede limitar la deteccion de objetos pequenos o lejanos.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv): no funciona en entornos sin CUDA ni con bibliotecas estandar; es necesario usar el entorno Docker + uv del repositorio.
- Postprocesado dependiente de configuracion: NMS kernel 5 y umbral de confianza 0,1 estan fijados en `config.json`; cambiarlos altera las metricas.
- Riesgo de alucinacion en el sentido de predicciones de movimiento erroneas: como todo modelo predictivo, puede generar trayectorias o instancias futuras plausibles pero incorrectas; no debe usarse como unica fuente de decision en seguridad.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento en nuScenes puede introducir sesgos geograficos y de condiciones de captura.
- Licencia MIT: permite uso comercial, pero el codigo y los operadores CUDA del repositorio deben revisarse por separado; el dataset nuScenes tiene sus propias condiciones de uso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-scale03
- Paper (arXiv): https://arxiv.org/abs/2604.02930
- Paper (Sensors, MDPI): https://www.mdpi.com/1424-8220/26/22/7206
- DOI: https://doi.org/10.3390/s26227206
- Codigo: https://github.com/miguelag99/BEVPredFormer
