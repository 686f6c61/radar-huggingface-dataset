# miguelag99/BEVPredFormer-short

## Resumen

BEVPredFormer-short es el checkpoint base (baseline) del artículo TGRIP, una propuesta de predicción de instancias de vehículos en conducción autónoma. Lo desarrolla Miguel Antunes-García y colaboradores (Universidad de Alcalá, según la afiliación habitual del grupo, aunque no se detalla en la información disponible). El modelo toma un barrido multi-cámara de nuScenes (3 fotogramas pasados, 6 cámaras) y predice instancias futuras de vehículos en representación BEV (bird's-eye view) sobre una rejilla de 30 m x 30 m a 0,15 m/celda (200 x 200).

La relevancia de este checkpoint radica en que sirve como referencia reproducible para evaluar la contribución de la rama semántica guiada por texto del sistema TGRIP completo. BEVPredFormer es la misma red sin esa rama semántica, por lo que aísla el efecto de la supervisión con un modelo visión-lenguaje durante el entrenamiento. Se distribuye con licencia MIT, en formato safetensors, con 111.566.052 parámetros y un tamaño de repositorio de 0,4 GB.

Al tratarse de un modelo de investigación especializado en percepción para conducción autónoma, su uso está orientado a evaluación académica y a pipelines de detección/predicción de instancias en BEV, no a generación de texto ni a tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de predicción de instancias en BEV (BEVPredFormer, baseline de TGRIP); detalles internos de capas no disponibles |
| Parametros totales | 111.566.052 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de percepción); entrada: 3 fotogramas pasados x 6 cámaras |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `tgrip`, con `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

BEVPredFormer es el baseline de TGRIP: la misma red de predicción de instancias en BEV sin la rama semántica. El modelo procesa un barrido multi-cámara de nuScenes compuesto por 3 fotogramas pasados y 6 cámaras, y produce mapas BEV con las salidas `binimg` (segmentación), `centerness`, `offsets` y `flow`, cada una con forma (B, T, C, H, W). La rejilla BEV cubre 30 m x 30 m con resolución de 0,15 m/celda (200 x 200 celdas). El post-procesado de instancias usa NMS con kernel 9 y umbral de confianza 0,1, parámetros almacenados en `config.json` bajo `postproc_kwargs`.

En el sistema TGRIP completo, durante el entrenamiento una rama semántica supervisa las características BEV con semántica de instancias generada por un modelo visión-lenguaje; esa rama no se utiliza en inferencia. Este checkpoint, al carecer de dicha rama, permite medir la contribución de la supervisión semántica. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset (más allá de nuScenes) ni sobre el uso de RLHF/DPO, que no aplica a este tipo de modelo. La red emplea operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), lo que condiciona su despliegue al entorno TGRIP.

## Capacidades

- Predicción de instancias futuras de vehículos en representación BEV a partir de un barrido multi-cámara.
- Detección de objetos en BEV mediante mapas de centerness y offsets.
- Segmentación binaria de vehículos (`binimg`) en la rejilla BEV.
- Estimación de flujo (`flow`) para modelar el movimiento futuro de las instancias.
- Procesamiento de entradas multi-cámara y multi-fotograma (3 fotogramas pasados, 6 cámaras) de nuScenes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión generalista ni audio.

## Casos de uso

- Evaluación académica de baselines en predicción de instancias BEV: el checkpoint permite reproducir el resultado de referencia (IoU 64,10 y VPQ 55,37 en nuScenes val) y comparar frente a variantes con rama semántica como TGRIP completo.
- Investigación en percepción para conducción autónoma: sirve para estudiar el efecto de la supervisión semántica guiada por texto aislando la red base sin dicha rama.
- Desarrollo de sistemas de predicción de trayectorias de vehículos en entorno urbano: la salida de flujo (`flow`) y las instancias detectadas en BEV pueden alimentar módulos de planificación de movimiento en un vehículo autónomo.
- Integración en pipelines de detección 3D/BEV sobre nuScenes: el modelo se carga con `TGRIPModel.from_pretrained` y se evalúa con los scripts del repositorio (`tgrip/val.py`), lo que facilita su uso como componente en experimentos de percepción.
- Benchmarking de operadores CUDA personalizados: al depender de MultiScaleDeformableAttention y spconv, es útil para validar entornos de despliegue con esos operadores en Docker y uv.
- Estudio de post-procesado de instancias: los parámetros de NMS (kernel 9, umbral 0,1) permiten analizar el compromiso entre precisión y recall en la detección de vehículos en BEV.
- Referencia para reproducción de resultados publicados: el checkpoint y los scripts de evaluación permiten verificar los números reportados en el artículo de Image and Vision Computing.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nuScenes val:

| Configuración | IoU | VPQ |
|---|---:|---:|
| Short range | 64,10 | 55,37 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo de percepción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 111,5 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,45 GB, a los que hay que sumar activaciones y los operadores CUDA personalizados (MultiScaleDeformableAttention y spconv).
- GPU recomendadas: no disponible; el modelo requiere CUDA por el uso de operadores personalizados (`model.cuda().eval()` en el ejemplo de uso).
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos, aunque no se confirma en la información disponible; se requiere compatibilidad con spconv y MultiScaleDeformableAttention.
- Opciones de despliegue: entorno TGRIP (Docker + uv) con la librería `tgrip`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. El único punto de comparación explícito es el sistema TGRIP completo (con rama semántica), frente al cual este checkpoint es el baseline sin dicha rama; no se incluyen en la model card los resultados numéricos de TGRIP completo para establecer la comparación.

| Modelo | Parámetros | Contexto | Rendimiento (nuScenes val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer-short | 111.566.052 | No aplica | IoU 64,10 / VPQ 55,37 | MIT | Hugging Face |
| TGRIP completo | No disponible | No aplica | No disponible en la información | MIT (según repositorio) | Repositorio del proyecto |
| Otros modelos de predicción BEV | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigación especializado en percepción para conducción autónoma; no es un modelo de lenguaje ni de propósito general.
- Entrenado y evaluado sobre nuScenes; su generalización a otros datasets o dominios no está documentada.
- Rango BEV limitado a 30 m x 30 m (configuración "short range"); no cubre distancias mayores.
- Depende de operadores CUDA personalizados (MultiScaleDeformableAttention y spconv) y del entorno TGRIP (Docker + uv); no se puede ejecutar con librerías estándar sin ese entorno.
- La salida requiere post-procesado específico (NMS kernel 9, umbral de confianza 0,1); cambiar estos parámetros altera los resultados.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica) ni limitaciones idiomáticas (no aplica).
- Licencia MIT: permite uso comercial, pero el modelo se distribuye como baseline académico sin garantías de robustez en producción.
- El checkpoint corresponde a la variante sin rama semántica; no incorpora la supervisión guiada por texto del sistema TGRIP completo.
- Número de descargas (34) y likes (0) muy bajos; comunidad y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-short
- Repositorio de código: https://github.com/miguelag99/TGRIP
- Artículo en arXiv: https://arxiv.org/abs/2607.04812
- Artículo en Image and Vision Computing: https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: 10.1016/j.imavis.2026.106300
- Imagen de arquitectura: https://raw.githubusercontent.com/miguelag99/TGRIP/main/docs/architecture.png
