# ETH-CVG/flexglue

## Resumen

FlexGlue es un modelo de emparejamiento de características visuales (feature matching) desarrollado por el Computer Vision and Geometry Lab (CVG) de la ETH Zurich, presentado en el articulo "FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation" (Lindenberger, Sarlin, Miksik y Pollefeys, 2026). Resuelve un problema clasico de vision por computador: establecer correspondencias entre dos imagenes, pero con una flexibilidad inusual, ya que funciona tanto con keypoints dispersos como con rejillas densas o sin keypoints en absoluto.

El modelo emplea un backbone DINOv3 ConvNeXt-B con un cuello ligero que codifica cada imagen en un mapa de caracteristicas de stride 8, seguido de un transformer con atencion propia y cruzada que refina conjuntamente ambos mapas. Cada punto de consulta encuentra su correspondencia en la otra imagen mediante correlacion, con una lectura windowed 1.5-entmax y un desplazamiento sub-celda regresado. Ademas, predice si las dos imagenes son covisibles, lo que permite rechazar pares de aspecto similar como fachadas repetidas.

Su relevancia actual radica en que unifica en un solo modelo los modos de emparejamiento disperso (al estilo LightGlue) y denso, con 141,7 millones de parametros y un repositorio de 0,6 GB, lo que lo hace desplegable en GPUs de consumo. El port a Transformers fue contribuido por Sanskar1724 (PR huggingface/transformers#50777).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ConvNeXt-B con cuello ligero + transformer con atencion propia y cruzada; cabeza de correlacion con windowed 1.5-entmax y offset sub-celda |
| Parametros totales | 141.743.034 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no aplica contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT para cuello, transformer y cabezas; DINOv3 License (restrictiva) para los pesos del backbone ConvNeXt-B |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FlexGlue se basa en un backbone DINOv3 ConvNeXt-B que, junto con un cuello ligero, codifica cada imagen en un mapa de caracteristicas de stride 8. Sobre esos mapas actua un transformer con atencion propia (self-attention) y cruzada (cross-attention) que refina conjuntamente las caracteristicas de ambas imagenes. El emparejamiento se realiza por correlacion: cada punto de consulta busca su correspondencia en la otra imagen mediante una lectura windowed 1.5-entmax y un desplazamiento sub-celda regresado. El modelo incluye ademas una cabeza de covisibilidad que predice si las dos imagenes muestran el mismo lugar, lo que permite descartar pares de aspecto similar (por ejemplo, fachadas repetidas).

Una innovacion destacable es que cada capa del transformer dispone de su propia cabeza de emparejamiento, de modo que se pueden cargar menos capas (`num_hidden_layers=6`) para acelerar la inferencia a costa de cierta precision. El modelo soporta tres modos de emparejamiento segun se proporcionen keypoints: sin keypoints devuelve correspondencias densas sobre una rejilla mas muestras; con keypoints en ambas imagenes empareja cada uno con su punto predicho (o usa vecinos mas cercanos mutuos con `sparse_matching=True`); con keypoints en una sola imagen proyecta esos puntos en la otra. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO (no aplica a un modelo de vision de este tipo).

## Capacidades

- Emparejamiento de caracteristicas entre dos imagenes en modo denso (rejilla), disperso (keypoints dados) o mixto (keypoints en una sola imagen).
- Deteccion y emparejamiento de keypoints con coordenadas relativas en [0, 1].
- Modo de emparejamiento disperso con vecinos mas cercanos mutuos (`sparse_matching=True`), equivalente al comportamiento de LightGlue.
- Prediccion de covisibilidad: puntuacion de probabilidad de que dos imagenes muestren el mismo lugar, para rechazar pares de aspecto similar.
- Emparejamiento con keypoints propios del usuario, con soporte de mascara (`keypoints_mask`) para ignorar keypoints de una imagen.
- Ajuste de coste/precision mediante la carga de un numero reducido de capas del transformer.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de vision.

## Casos de uso

- Reconstruccion 3D y Structure-from-Motion (SfM): FlexGlue puede sustituir al emparejador clasico en pipelines de SfM/MVS, ya que devuelve correspondencias densas o dispersas entre pares de imagenes y una puntuacion de covisibilidad que filtra pares no solapados antes de la triangulacion.
- SLAM visual y localizacion: el modo de keypoints en una sola imagen permite proyectar puntos de un mapa en una imagen nueva, util para relocalizacion en sistemas de navegacion robotica o realidad aumentada.
- Emparejamiento de imagenes con rejilla densa: cuando no se dispone de un detector de keypoints (o se quiere evitar su coste), el modelo genera correspondencias densas sobre una rejilla de stride 8, adecuado para registro de imagenes medicas o satelitales.
- Rechazo de falsos positivos en recuperacion de imagenes: la cabeza de covisibilidad descarta pares de fachadas repetidas o escenas visualmente parecidas pero distintas, lo que mejora la precision en sistemas de busqueda visual y verificacion de lugar.
- Fotogrametria y cartografia: el emparejamiento sub-celda permite obtener correspondencias de alta precision entre imagenes aereas o de dron para generar ortomosaicos y modelos de elevacion.
- Integracion en pipelines de vision con Transformers: al estar portado a la libreria `transformers` (`AutoModelForKeypointMatching`, `pipeline(task="keypoint-matching")`), se integra directamente en flujos existentes de PyTorch sin dependencias adicionales del repositorio original.
- Prototipado rapido en investigacion: la posibilidad de reducir capas (`num_hidden_layers=6`) permite iterar rapidamente en experimentos de emparejamiento con menor coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 141,7 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 0,57 GB, y en fp16/bf16 alrededor de 0,28 GB, a lo que hay que sumar las activaciones de los mapas de caracteristicas de stride 8 de ambas imagenes.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo es compatible con GPUs de consumo medias y altas (por ejemplo, RTX 3060 en adelante) y con GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU de consumo: si, por el tamano de pesos (inferior a 1 GB en fp32), aunque el consumo real de VRAM depende de la resolucion de las imagenes de entrada.
- Opciones de despliegue: `transformers` (pipeline `keypoint-matching` y `AutoModelForKeypointMatching`), con instalacion desde `main` hasta la siguiente release; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlexGlue (ETH-CVG) | 141,7 M | Imagenes; mapa de caracteristicas stride 8 | Emparejamiento denso y disperso con covisibilidad | MIT + DINOv3 License | Hugging Face (`ETH-CVG/flexglue`), codigo en GitHub |
| LightGlue | No disponible | Keypoints dispersos | Emparejamiento disperso con vecinos mas cercanos mutuos | No disponible | No disponible en la informacion proporcionada |
| Modelos tipo SuperPoint + SuperGlue | No disponible | Keypoints dispersos | Deteccion y emparejamiento disperso | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita a las referencias mencionadas en la model card (LightGlue se cita como referencia del modo `sparse_matching`); no se dispone de datos de parametros, contexto ni licencia de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia de los pesos del backbone DINOv3 ConvNeXt-B es la DINOv3 License, que restringe su uso; solo el cuello, el transformer y las cabezas de emparejamiento y covisibilidad son MIT. Es imprescindible revisar los terminos antes de un uso comercial.
- El modelo requiere una version de `transformers` que incluya FlexGlue; hasta la siguiente release hay que instalar desde `main`, lo que introduce riesgo de inestabilidad en produccion.
- No se dispone de datos sobre sesgos, dominios de entrenamiento ni comportamiento fuera de distribucion (por ejemplo, imagenes medicas, satelitales o con condiciones de iluminacion extremas).
- Riesgo de alucinacion de correspondencias: como todo emparejador por correlacion, puede producir emparejamientos incorrectos en regiones sin textura o repetitivas; la puntuacion de covisibilidad y el umbral (`threshold`) mitigan pero no eliminan este riesgo.
- Al no requerir keypoints, el modo denso muestrea correspondencias de forma aleatoria cuando no se fijan semillas (`torch.manual_seed`), lo que puede afectar a la reproducibilidad si no se controla.
- Reducir el numero de capas del transformer (`num_hidden_layers`) acelera la inferencia pero degrada la precision; no se cuantifica esa degradacion en la informacion disponible.
- No es un modelo linguistico: no soporta texto, idiomas, tool calling ni agentes; cualquier uso en esos ambitos queda fuera de su proposito.
- El numero de descargas (27) y likes (1) es bajo, lo que sugiere un modelo reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ETH-CVG/flexglue
- Paper (arXiv): https://arxiv.org/abs/2610.32976
- Paper (Hugging Face): https://huggingface.co/papers/2610.32976
- Codigo original: https://github.com/cvg/FlexGlue
- Licencia (repositorio): https://github.com/cvg/FlexGlue#license
- Licencia DINOv3: https://github.com/cvg/FlexGlue/blob/main/DINOv3_LICENSE.md
- Documentacion de Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/flexglue
- PR del port a Transformers: https://github.com/huggingface/transformers/pull/50777
