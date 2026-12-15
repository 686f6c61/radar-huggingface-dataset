# miguelag99/BEVPredFormer-scale05-short

## Resumen

BEVPredFormer es un modelo de visión por computador para conducción autónoma que realiza predicción de instancias en representación BEV (Bird's Eye View) a partir únicamente de cámaras. Lo desarrolla un grupo de investigación de la Universidad de Alcalá (Miguel Antunes-García, Santiago Montiel-Marín, Fabio Sánchez-García, Rodrigo Gutiérrez-Moreno, Rafael Barea y Luis M. Bergasa), y el checkpoint aquí descrito corresponde a la variante de corto alcance (`scale05-short`) publicada junto al artículo en la revista Sensors y en arXiv.

El modelo recibe un barrido multi-cámara de nuScenes (3 fotogramas pasados, 6 cámaras a 448x800 píxeles) y produce, sobre una rejilla BEV de 30 m x 30 m con resolución de 0,15 m/celda (200 x 200), la segmentación de vehículos, su centerness, offsets, flow y las instancias futuras para 6 fotogramas de horizonte temporal. No es un modelo de lenguaje: es un modelo discriminativo de visión con 111.566.052 parámetros y licencia MIT.

Su relevancia radica en que combina un encoder de imagen EfficientViT, proyección 3D basada en atención tipo BEVFormer, un encoder BEV UNet disperso, un transformer espacio-temporal guiado por diferencias y cabezas de predicción multiescala, logrando 64,10 IoU y 55,46 VPQ en el split de validación de nuScenes para el ajuste de corto alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: EfficientViT (encoder de imagen) + proyección 3D con atención tipo BEVFormer + UNet disperso en BEV + transformer espacio-temporal guiado por diferencias + cabezas multiescala |
| Parametros totales | 111.566.052 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de 3 fotogramas pasados y 6 cámaras, salida de 6 fotogramas futuros) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `bevpredformer`, con `pytorch_model_hub_mixin` / `model_hub_mixin`) |

## Arquitectura y entrenamiento

BEVPredFormer es un modelo cámara-solo (camera-only) para predicción de instancias en BEV. La arquitectura encadena cinco componentes: un encoder de imagen EfficientViT que procesa las 6 cámaras redimensionadas a 448x800; una proyección 3D basada en atención inspirada en BEVFormer que eleva las características de imagen a la rejilla BEV; un encoder BEV de tipo UNet disperso (sparse UNet); un transformer espacio-temporal guiado por diferencias que modela la evolución temporal entre fotogramas; y cabezas de predicción multiescala que generan segmentación (`binimg`), `centerness`, `offsets`, `flow` e instancias futuras. La rejilla BEV cubre 30 m x 30 m a 0,15 m/celda (200 x 200 celdas).

El checkpoint corresponde a la etapa 2 (stage-2) del entrenamiento, es decir, el modelo completo de predicción de instancias. Se entrena sobre el dataset nuScenes, con entradas de 3 fotogramas pasados y 6 cámaras, y predicción de 6 fotogramas futuros. El post-procesado de instancias utiliza NMS con kernel 13 y umbral de confianza 0,1, valores almacenados en `config.json` bajo `postproc_kwargs`. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición exacta del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo discriminativo de visión). La innovación técnica destacable es el transformer espacio-temporal guiado por diferencias, que enfoca la atención en las regiones donde cambia el contenido entre fotogramas.

## Capacidades

- Segmentación de vehículos en representación BEV a partir de imágenes multi-cámara.
- Predicción de `centerness` y `offsets` para la detección de instancias en BEV.
- Estimación de `flow` (flujo de movimiento) por instancia.
- Predicción de instancias futuras para 6 fotogramas de horizonte temporal.
- Procesamiento de barridos multi-cámara (6 cámaras) con memoria temporal de 3 fotogramas pasados.
- Salida estructurada por fotograma y canal: `out["bev"]` con `binimg`, `centerness`, `offsets` y `flow`, cada uno con forma (B, T, C, H, W).
- Post-procesado de instancias integrado mediante NMS (kernel 13, umbral 0,1).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión sin componente lingüístico).
- No dispone de modo de razonamiento (thinking), visión generalista, audio ni generación de texto.

## Casos de uso

- Predicción de trayectorias de vehículos en planificación de conducción autónoma: el modelo entrega instancias futuras y flow para 6 fotogramas sobre una rejilla de 30 m x 30 m, lo que permite al planificador anticipar la posición de vehículos cercanos en el corto alcance.
- Detección y seguimiento de vehículos en BEV a partir de cámaras: al segmentar vehículos y predecir su flow, se puede construir un tracker BEV sin necesidad de sensores LiDAR, reduciendo coste de hardware.
- Evaluación de percepción cámara-solo en entornos urbanos de corto alcance: la rejilla de 0,15 m/celda y 30 m x 30 m es adecuada para maniobras de baja velocidad (aparcamiento, cruces, incorporaciones).
- Investigación en predicción de instancias espacio-temporal: el checkpoint sirve como referencia reproducible (MIT) para comparar arquitecturas de atención espacio-temporal en nuScenes.
- Generación de datos sintéticos de ocupación BEV para entrenamiento de planificadores: las salidas de segmentación y flow pueden alimentar simuladores o modelos de planificación que consuman mapas BEV.
- Validación de pipelines de percepción en vehículos autónomos experimentales: al ser cámara-solo y con licencia MIT, se puede integrar en prototipos de bajo coste basados en 6 cámaras y una GPU.
- Análisis de riesgo de colisión a corto plazo: combinando `centerness`, `offsets` y `flow` se pueden estimar zonas de conflicto futuro en la rejilla BEV para sistemas de alerta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validación de nuScenes:

| Setting | IoU | VPQ |
|---|---:|---:|
| Short range | 64.10 | 55.46 |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, comparativas con otros modelos o métricas por clase).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,4 GB y el modelo tiene 111,5 M de parámetros, por lo que en precisión completa (fp32) los pesos ocupan aproximadamente 0,45 GB y en fp16 aproximadamente 0,22 GB, a lo que hay que sumar activaciones de las 6 cámaras a 448x800 y la rejilla BEV de 200x200.
- GPU recomendadas: no disponible en la información proporcionada. El modelo requiere CUDA y operadores personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita una GPU NVIDIA compatible.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de parámetros es plausible en GPUs de consumo con suficiente VRAM, pero no se confirma en la documentación.
- Opciones de despliegue: el modelo se ejecuta dentro del entorno BEVPredFormer (Docker + uv) del repositorio oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo). La carga se realiza con `BEVPredFormerModel.from_pretrained(...)` y la evaluación con `uv run python bevpredformer/val.py ckpt.path=hf://miguelag99/BEVPredFormer-scale05-short experiment=short_range`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de predicción de instancias BEV (por ejemplo, variantes de BEVFormer, FIERY o modelos de predicción de ocupación). La model card solo reporta los resultados propios (IoU 64,10 y VPQ 55,46 en nuScenes val, short range) sin tabla comparativa con alternativas.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer-scale05-short | 111.566.052 | 3 fotogramas, 6 camaras 448x800, BEV 30x30 m | IoU 64,10 / VPQ 55,46 (nuScenes val) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de visión especializado en conducción autónoma; no genera texto ni mantiene conversaciones, por lo que no debe evaluarse con criterios de modelos de lenguaje.
- Entrenado exclusivamente con nuScenes: el dominio (cámaras, condiciones de iluminación, ciudades) está acotado y el rendimiento fuera de ese dominio no está garantizado.
- El alcance es de corto alcance (30 m x 30 m); no cubre percepción de largo alcance.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), lo que limita el despliegue a entornos NVIDIA con el repositorio oficial; no hay soporte documentado para CPU ni para runtimes alternativos.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica en sentido estricto) ni robustez ante condiciones adversas.
- Licencia MIT: permite uso comercial con atribución, pero el usuario debe verificar las obligaciones de atribución y las licencias de las dependencias (spconv, MultiScaleDeformableAttention, EfficientViT, nuScenes).
- El uso del dataset nuScenes está sujeto a sus propios términos, independientes de la licencia MIT del checkpoint.
- No se dispone de información sobre cuantización, latencia en producción ni requisitos mínimos de VRAM verificados.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-scale05-short
- Artículo en arXiv: https://arxiv.org/abs/2604.02930
- Artículo en Sensors: https://www.mdpi.com/1424-8220/26/22/7206
- Repositorio de código: https://github.com/miguelag99/BEVPredFormer
- DOI: 10.3390/s26227206
