# keystats/hotosm-african-highway-upernet-convnext-l-v3

## Resumen

El modelo `keystats/hotosm-african-highway-upernet-convnext-l-v3` es un modelo de segmentación semántica de imágenes aéreas especializado en la detección de carreteras en el continente africano. Lo desarrolla el usuario `keystats` y se publica en Hugging Face bajo la librería `segmentation-models-pytorch`. Se trata de un fine-tuning del modelo previo `keystats/hotosm-african-highway-upernet-convnext-l-v2`, entrenado específicamente sobre teselas aéreas del desafío HOT OSM African Highway Segmentation Challenge, con imágenes de Freetown (Sierra Leona), Nairobi (Kenia) y Stellenbosch (Sudáfrica).

La arquitectura combina un encoder ConvNeXt-Large (de la librería `timm`) con un decoder UPerNet de `segmentation-models-pytorch`, con 256 canales en el decoder. El modelo recibe teselas RGB de 256x256 píxeles normalizadas según ImageNet y devuelve un mapa de logits de 1x256x256 que, tras aplicar sigmoide, representa la probabilidad de que cada píxel pertenezca a una carretera.

Su relevancia radica en que la cartografía de carreteras en África está incompleta en OpenStreetMap, y este tipo de modelos permite extraer automáticamente la red viaria a partir de imágenes aéreas de alta resolución. La versión v3 mejora notablemente a la v2 en la métrica compuesta local (0,6665 frente a 0,5592), especialmente en Buffered F1 (0,7485 frente a 0,5571).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UPerNet (decoder, 256 canales) + ConvNeXt-Large (encoder, timm `tu-convnext_large`) |
| Parametros totales | 208.189.505 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 3x256x256 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | cc-by-4.0-odbl-1.0 (licencia compuesta: CC-BY-4.0 para imágenes, ODbL-1.0 para etiquetas) |
| Formato de pesos | safetensors (librería `segmentation-models-pytorch`) |

## Arquitectura y entrenamiento

El modelo es un segmentador semántico binario basado en la combinación UPerNet + ConvNeXt-Large. El encoder es un ConvNeXt-Large de `timm` preentrenado en ImageNet, y el decoder es un UPerNet de `segmentation-models-pytorch` con `decoder_channels` configurado a 256. La entrada es una imagen RGB de 3x256x256 píxeles normalizada con media y desviación estándar de ImageNet, y la salida es un tensor de 1x256x256 logits. Se aplica `drop_path_rate` de 0,2 durante el entrenamiento.

El fine-tuning se realizó exclusivamente sobre las teselas de la competición HOT OSM African Highway Segmentation Challenge. Se entrenó durante 15 épocas con batch size 32, optimizador AdamW con learning rate de 5e-05 para el encoder y 0,0005 para el decoder, weight decay de 0,05, un epoch de warmup y decaimiento coseno. La función de pérdida fue BCE + Dice calculada sobre bandas de 5 píxeles centradas en las líneas centrales de las carreteras. Como aumentación de datos se usaron transformaciones del grupo diedral D4 y jitter fotométrico.

Las etiquetas provienen de OpenStreetMap (`highway=*`) rasterizadas a bandas de 5 píxeles, por lo que son automáticas y pueden contener imprecisiones de unos pocos píxeles o estar incompletas. Para la evaluación se aplica un post-procesado de umbralización por histéresis (0,45 fuerte / 0,30 débil), esqueletonización a líneas centrales de un píxel y trazado a `MULTILINESTRING` en coordenadas de píxel de la tesela.

## Capacidades

- Segmentación semántica binaria de carreteras en imágenes aéreas RGB de 256x256 píxeles.
- Detección de líneas centrales de carreteras mediante umbralización por histéresis y esqueletonización.
- Trazado de la red viaria a geometrías vectoriales (`MULTILINESTRING` en WKT) en coordenadas de píxel.
- Especialización geográfica en áreas urbanas y periurbanas de África (Freetown, Nairobi, Stellenbosch).
- Procesamiento por teselas: el modelo está pensado para aplicarse sobre mosaicos de imágenes aéreas de alta resolución.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Actualización de la red viaria en OpenStreetMap: el modelo puede aplicarse sobre teselas de OpenAerialMap para detectar carreteras ausentes en OSM y generar candidatos a edición, acelerando la cartografía colaborativa en zonas con cobertura incompleta.
- Planificación de infraestructuras en África subsahariana: a partir de imágenes aéreas de alta resolución, el modelo permite obtener una máscara binaria de carreteras que alimente análisis de conectividad viaria y planificación de rutas.
- Monitorización de cambios en la red viaria: aplicando el modelo a imágenes de distintas fechas sobre la misma zona se pueden detectar carreteras nuevas o desaparecidas, útil para organismos de transporte y ONG.
- Respuesta a emergencias y logística humanitaria: la detección automática de carreteras a partir de imágenes aéreas permite evaluar la accesibilidad de zonas afectadas por desastres cuando los mapas existentes están desactualizados.
- Análisis de expansión urbana: combinando la segmentación de carreteras con series temporales de imágenes se puede cuantificar el crecimiento de la red viaria en ciudades como Nairobi o Freetown.
- Generación de datasets de entrenamiento: las predicciones del modelo, tras post-procesado, pueden servir como pseudo-etiquetas para entrenar modelos más ligeros o para ampliar la cobertura geográfica de datasets de segmentación de carreteras.
- Integración en pipelines de teledetección: el modelo se carga con `smp.from_pretrained` y puede integrarse en flujos de procesamiento por lotes de teselas con PyTorch, aplicando el post-procesado de histéresis y esqueletonización documentado.

## Benchmarks y rendimiento

El autor publica una puntuación local compuesta (0,5 x Buffered F1 + 0,3 x APLS + 0,2 x TOPO) comparando la versión v3 con la v2:

| Metrica | v2 | v3 |
|---|---|---|
| Buffered F1 (1 m) | 0,5571 | 0,7485 |
| APLS | 0,5036 | 0,5277 |
| TOPO F1 | 0,6476 | 0,6665 |
| Puntuacion ponderada | 0,5592 | 0,6665 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de segmentación de imágenes y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 208 millones de parámetros en precisión FP32, el modelo ocupa aproximadamente 0,83 GB de pesos; en FP16 aproximadamente 0,42 GB. La VRAM total dependerá del tamaño de lote y de las activaciones intermedias.
- GPU recomendadas: no disponible. Por el tamaño del modelo (208 M de parámetros), es razonable esperar que funcione en GPUs consumer, aunque el autor no publica recomendaciones específicas.
- Cabe en GPU consumer: no confirmado en la información disponible, pero el tamaño de pesos (0,8 GB de repo) sugiere que sí es viable en GPUs con al menos 4-8 GB de VRAM.
- Opciones de despliegue: `segmentation-models-pytorch` con PyTorch (carga mediante `smp.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es con la versión anterior del mismo modelo (v2), cuyos resultados se recogen en la sección de benchmarks. No se han identificado alternativas de la misma categoría (segmentación de carreteras en imágenes aéreas) en la información disponible.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son automáticas: provienen de OpenStreetMap (`highway=*`) rasterizadas a bandas de 5 píxeles, por lo que pueden estar incompletas o desviadas unos pocos píxeles respecto a la realidad.
- Las licencias de las imágenes varían por tesela (CC-BY-4.0, CC-BY-NC-4.0, CC-BY-SA-4.0 o no especificada), lo que puede afectar al uso comercial del modelo entrenado con ellas.
- Las etiquetas están bajo ODbL-1.0 (OpenStreetMap contributors), lo que impone obligaciones de atribución y share-alike sobre los datos derivados.
- La licencia compuesta `cc-by-4.0-odbl-1.0` debe revisarse con cuidado antes de uso comercial o de redistribución de predicciones.
- El modelo está especializado en imágenes aéreas de tres localizaciones africanas concretas (Freetown, Nairobi, Stellenbosch); su generalización a otras regiones o a imágenes de satélite de distinta resolución no está garantizada.
- La entrada está fija a teselas de 256x256 píxeles normalizadas según ImageNet; no se documenta comportamiento con otras resoluciones o con imágenes no normalizadas.
- El post-procesado (histéresis 0,45/0,30, esqueletonización, trazado a WKT) es necesario para obtener líneas centrales utilizables; los logits crudos no equivalen a carreteras vectorizadas.
- No se documentan sesgos específicos ni tasas de alucinación, pero al ser un modelo de segmentación, los errores se manifiestan como falsos positivos o negativos en la máscara de carreteras.
- No hay información sobre el rendimiento en entornos de producción ni sobre latencia en hardware concreto.

## Enlaces

- Hugging Face: https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v3
- Modelo base (v2): https://huggingface.co/keystats/hotosm-african-highway-upernet-convnext-l-v2
- Librería segmentation-models-pytorch: no se proporciona enlace en la información disponible
- Repositorio timm (encoder ConvNeXt-Large): no se proporciona enlace en la información disponible
- OpenStreetMap: no se proporciona enlace en la información disponible
- OpenAerialMap: no se proporciona enlace en la información disponible
- HOT OSM African Highway Segmentation Challenge: no se proporciona enlace en la información disponible
