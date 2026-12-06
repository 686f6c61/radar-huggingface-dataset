# Falcon7211/loma-l

## Resumen

LoMa-L es un modelo de emparejamiento de puntos clave (*keypoint matching*) publicado en Hugging Face por el usuario Falcon7211 bajo el identificador `Falcon7211/loma-l`. Se trata de la conversión a `transformers` de los pesos LoMa-L presentados en el artículo "LoMa: Local Feature Matching Revisited" (arXiv:2604.04931), un trabajo orientado a la correspondencia de características locales entre pares de imágenes. El modelo no es un LLM ni un generador de texto: su tarea es detectar puntos clave en dos imágenes y emparejarlos, lo que lo sitúa en el ámbito de visión por computador (SfM, SLAM, reconstrucción 3D, registro de imágenes).

La arquitectura combina un detector de puntos clave SuperPoint (del repositorio `magic-leap-community/superpoint`) con un matcher tipo transformer de atención cruzada cuyo descriptor tiene dimensión 512 y 8 cabezas de atención. La red de descriptores se apoya en DeDoDe-G, que a su vez usa VGG-19 y `dinov2-large` como backbones auxiliares, con entrada RGB de 784x784 por defecto. El checkpoint contiene 372.189.475 parámetros en formato safetensors y el repositorio ocupa 4,7 GB.

Su relevancia actual es acotada: se trata de un checkpoint comunitario con 67 descargas y 0 likes, sin licencia declarada ni idiomas especificados, y con una model card muy escueta centrada en el procedimiento de conversión. Resulta útil para quien quiera reproducir LoMa-L dentro del ecosistema `transformers` sin depender del código original de PyTorch, pero no debe confundirse con un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcher transformer de atencion cruzada (LoMa) + detector SuperPoint; descriptores DeDoDe-G (VGG-19 + dinov2-large) |
| Parametros totales | 372.189.475 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 784x784 por defecto) |
| Tipos de cuantizacion | no disponible (pesos safetensors, `dtype="auto"`) |
| Idiomas soportados | no disponible (tarea de vision, no linguistica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LoMa-L es un modelo de emparejamiento de características locales. La parte de deteccion la asume SuperPoint (`magic-leap-community/superpoint`), convertido a escala de grises mediante BT.601 dentro del `forward` de `LoMaForKeypointMatching`. La parte de descripcion y matching la constituye un transformer con `descriptor_dim=512` y `num_attention_heads=8`, que procesa descriptores densos generados por DeDoDe-G. DeDoDe-G emplea VGG-19 junto a `dinov2-large` como backbone auxiliar y trabaja por defecto con imagenes RGB de 784x784.

La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo etapas de refinamiento tipo RLHF o DPO (no aplicables en esta tarea). Tampoco se documentan innovaciones como decodificacion especulativa o atención lineal. El unico detalle tecnico relevante que se explicita es el proceso de conversion: los pesos publicados conservan la nomenclatura previa `transformers.*` del matcher, con `Wqkv` ya dividido por cabeza y `to_qk` duplicado en `q_proj`/`k_proj`; el script `conversion_mapping.py` renombra esas claves al cargar. El checkpoint original de PyTorch (`loma_L.pth`) y su SHA-256 se indican en la model card para reproducir la conversion.

## Capacidades

- Deteccion de puntos clave en imagenes mediante SuperPoint.
- Emparejamiento de puntos clave entre pares de imagenes (`keypoint-matching`).
- Generacion de descriptores locales de dimension 512.
- Post-procesado de emparejamientos con umbral configurable (`threshold=0.2` en el ejemplo de la model card).
- Integracion nativa con `transformers` mediante `AutoModelForKeypointMatching` y `AutoImageProcessor`.
- Carga con `device_map="auto"` y `dtype="auto"` para reparto automatico entre dispositivos.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Reconstruccion 3D y structure-from-motion: el modelo proporciona correspondencias entre pares de imagenes que alimentan pipelines de triangulacion y bundle adjustment; su matcher con atencion cruzada es adecuado para escenas con cambios moderados de punto de vista.
- SLAM visual: el emparejamiento de puntos clave entre fotogramas consecutivos permite estimar movimiento de camara en tiempo de ejecucion, integrandose en el ecosistema `transformers` sin reescribir el pipeline.
- Registro de imagenes (image registration): alineacion de imagenes medicas, satelitales o de inspeccion industrial mediante correspondencias densas de puntos clave.
- Fotogrametria y digitalizacion 3D: generacion de nubes de puntos a partir de conjuntos de fotografias, usando LoMa-L como motor de matching entre vistas.
- Realidad aumentada y odometria visual: seguimiento de caracteristicas entre fotogramas para anclar contenido virtual sobre el mundo real.
- Benchmarking de matchers: al estar disponible como checkpoint `transformers`, sirve para comparar frente a otros matchers (SuperGlue, LightGlue, DeDoDe) dentro de un mismo stack de inferencia.
- Docencia e investigacion en vision por computador: reproduccion del articulo LoMa con un checkpoint listo para cargar y un script de conversion documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 372 millones de parametros en fp32 suponen aproximadamente 1,5 GB solo en pesos; con activaciones y los backbones auxiliares (VGG-19 y dinov2-large) el consumo real es considerablemente mayor y no esta cuantificado en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 8-16 GB de VRAM (RTX 3080/4080/4090, A10, L4) deberia ser suficiente para inferencia en fp16, aunque no hay confirmacion oficial.
- Cabe en GPU de consumo: previsiblemente si en modelos con 8 GB o mas, pero no verificado.
- Opciones de despliegue: `transformers` (libreria declarada), con `device_map="auto"`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoMa-L (`Falcon7211/loma-l`) | 372 M | imagen 784x784 | keypoint matching | no disponible | Hugging Face |
| SuperGlue | no disponible en la informacion | no disponible | keypoint matching | no disponible | no disponible |
| LightGlue | no disponible en la informacion | no disponible | keypoint matching | no disponible | no disponible |
| DeDoDe | no disponible en la informacion | no disponible | keypoint matching | no disponible | no disponible |

No se dispone de datos verificables de parametros, contexto, rendimiento ni licencia de los modelos alternativos en la informacion proporcionada; la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar el repositorio original antes de un despliegue en produccion.
- Checkpoint comunitario con muy baja adopcion (67 descargas, 0 likes), sin garantias de mantenimiento ni soporte.
- La model card no documenta el dataset de entrenamiento, los sesgos ni las condiciones de evaluacion; no hay evidencia publicada de robustez ante cambios extremos de iluminacion, oclusiones o dominios distintos al de entrenamiento.
- Riesgo de emparejamientos erroneos (outliers) en escenas repetitivas o con texturas uniformes; el umbral de post-procesado (`threshold=0.2`) es un parametro critico que debe calibrarse por caso de uso.
- Dependencia de dos artefactos externos: SuperPoint (`magic-leap-community/superpoint`, revision concreta) y la red DeDoDe-G; cambios en esos repositorios pueden romper la reproducibilidad.
- La conversion preserva nombres de claves pre-renombrado; cargar los pesos sin el `conversion_mapping.py` actualizado puede fallar.
- No apto para tareas de lenguaje, generacion de texto ni agentes: cualquier uso en esos ambitos esta fuera de su proposito.
- No se especifican idiomas ni limitaciones de contexto linguistico porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Falcon7211/loma-l
- Articulo LoMa: https://arxiv.org/abs/2604.04931
- Repositorio del autor original: https://github.com/davnords/LoMa
- Checkpoint original PyTorch: https://github.com/davnords/storage/releases/download/loma/loma_L.pth
- Detector SuperPoint: https://huggingface.co/magic-leap-community/superpoint
- Script de conversion: https://huggingface.co/Falcon7211/loma-l/blob/main/convert_loma_to_hf.py
- Dataset de ejemplo: https://huggingface.co/datasets/hf-internal-testing/image-matching-test-dataset
