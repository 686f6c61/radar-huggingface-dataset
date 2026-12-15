# miguelag99/TGRIP-CLIPB16-short

## Resumen

TGRIP (CLIP-B/16, short range) es un checkpoint de un modelo de visión para conducción autónoma desarrollado por Miguel Antunes-García y colaboradores (Universidad de Alcalá, según la afiliación habitual del grupo de Luis M. Bergasa). El modelo predice instancias futuras de vehículos en representación bird's-eye view (BEV) a partir de un barrido multicámara de nuScenes (3 fotogramas pasados, 6 cámaras), abordando el problema de la predicción de movimiento e instancias en entornos de conducción autónoma.

La innovación principal es el uso de supervisión semántica guiada por texto: durante el entrenamiento, una rama semántica supervisa las características BEV con embeddings de CLIP ViT-B/16 generados por un modelo visión-lenguaje. Esta rama no se utiliza en inferencia. El checkpoint está especializado en rango corto, con una rejilla BEV de 30 m x 30 m a 0,15 m/celda (200 x 200).

El modelo cuenta con aproximadamente 150 millones de parámetros y se distribuye bajo licencia MIT. Es relevante para investigadores en conducción autónoma interesados en predicción de instancias y movimiento en BEV, aunque su uso está restringido a un entorno de ejecución específico con operadores CUDA personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con representación BEV y rama semántica basada en CLIP ViT-B/16 (solo entrenamiento) |
| Parametros totales | 150.253.284 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TGRIP procesa un barrido multicámara de nuScenes compuesto por 3 fotogramas pasados y 6 cámaras, y predice instancias futuras de vehículos en una rejilla BEV de 30 m x 30 m con resolución de 0,15 m/celda (200 x 200 celdas). Durante el entrenamiento, una rama semántica supervisa las características BEV con semántica BEV consciente de instancias generada por un modelo visión-lenguaje, concretamente embeddings de `openai/clip-vit-base-patch16`. Esta rama semántica no se emplea en inferencia, aunque sus pesos se incluyen en el checkpoint.

El modelo utiliza operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), lo que implica que la inferencia debe realizarse dentro del entorno TGRIP (Docker + uv). El post-procesado de instancias emplea NMS con kernel 13 y umbral de confianza 0,1, almacenados en `config.json` bajo `postproc_kwargs`. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Predicción de instancias futuras de vehículos en representación BEV a partir de entrada multicámara.
- Generación de mapas BEV con múltiples cabeceras de salida: segmentación ("binimg"), centerness, offsets y flow, cada una con forma (B, T, C, H, W).
- Supervisión semántica guiada por texto mediante embeddings CLIP durante el entrenamiento (no en inferencia).
- Procesamiento de barridos temporales con 3 fotogramas pasados y 6 cámaras (nuScenes).
- No soporta tool calling, function calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni capacidades de visión general fuera del dominio de conducción autónoma.

## Casos de uso

- Predicción de movimiento de vehículos en conducción autónoma: el modelo genera mapas BEV con instancias futuras de vehículos a partir de 3 fotogramas y 6 cámaras, adecuado para planificación de trayectorias en rango corto (30 m x 30 m).
- Investigación en predicción de instancias BEV: sirve como referencia reproducible para comparar métodos de supervisión semántica guiada por texto en nuScenes.
- Evaluación de sistemas de percepción: permite medir IoU y VPQ en el conjunto de validación de nuScenes con los scripts del repositorio.
- Desarrollo de pipelines de percepción multicámara: integrable en entornos de investigación que requieran entrada de 6 cámaras y 3 fotogramas temporales.
- Benchmarking de modelos de conducción autónoma: útil como línea base para comparar enfoques de predicción de instancias en BEV.
- Prototipado en laboratorio: adecuado para experimentos académicos con nuScenes que requieran un checkpoint preentrenado con supervisión CLIP-B/16.

## Benchmarks y rendimiento

| Setting | IoU | VPQ |
|---|---:|---:|
| Short range | 64.60 | 55.96 |

Resultados en nuScenes val según la model card. No se han publicado resultados comparativos adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 150 millones de parámetros y pesos en safetensors (repo de 0,6 GB), la inferencia en fp32 requeriría aproximadamente 0,6 GB de pesos más activaciones.
- GPU recomendadas: no disponible; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita GPU NVIDIA compatible con CUDA.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 150 millones de parámetros, aunque no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente dentro del entorno TGRIP (Docker + uv) según el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo pertenece a la categoría de predicción de instancias y movimiento en BEV para conducción autónoma, pero no se han facilitado datos de alternativas como para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplicable en el sentido de modelos de lenguaje, pero existe riesgo de predicciones erróneas de instancias en escenarios fuera de la distribución de nuScenes.
- Limitaciones de contexto o idioma: el modelo está especializado en nuScenes y en rango corto (30 m x 30 m); no es un modelo de propósito general ni multilingüe.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; sin embargo, el uso de nuScenes como dataset de entrenamiento puede estar sujeto a sus propias condiciones de uso.
- Caveats para producción: requiere operadores CUDA personalizados y el entorno TGRIP (Docker + uv); la rama semántica se incluye en los pesos pero no se usa en inferencia; el checkpoint está especializado en rango corto y no cubre rangos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/TGRIP-CLIPB16-short
- Paper (arXiv): https://arxiv.org/abs/2607.04812
- Repositorio de código: https://github.com/miguelag99/TGRIP
- Artículo en Image and Vision Computing: https://www.sciencedirect.com/science/article/pii/S0262885626004075
- DOI: 10.1016/j.imavis.2026.106300
