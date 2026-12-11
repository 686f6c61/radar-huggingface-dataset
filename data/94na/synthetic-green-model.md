# 94na/synthetic-green-model

## Resumen

SGM 1.0.0 (Synthetic Green Model) es un modelo de reconstrucción de canal sintético para imágenes de satélite geoestacionario, desarrollado por el usuario 94na. Su función es estimar el canal verde (reflectancia TOA equivalente a AHI B02, ~0,51 μm) que el instrumento ABI del satélite GOES-19 no captura de forma nativa, a partir de las bandas azul, roja e infrarrojo cercano y de sus medias locales en una ventana de 5 × 5 píxeles. El modelo no es un LLM sino una red de regresión por píxel orientada a teledetección, empaquetada como modelo PyTorch con pesos `sgm-1.0.0.pt`.

El problema que resuelve es concreto: ABI carece de banda verde, lo que obliga a usar fórmulas de coloración fijas (CIRA) que producen desviaciones cromáticas en superficies de cielo despejado. SGM corrige dos de esos sesgos (aguas someras cálidas en Bahamas y suelo desnudo elevado en los Andes) mediante ajustes regionales calibrados contra imágenes VIIRS colocalizadas, aplicando la corrección según profundidad de agua, elevación, proporción tierra/mar y condiciones espectrales.

La relevancia actual es que permite generar composiciones RGB día-noche a 1 km y 4 km de resolución a partir de escaneos GOES-19, con un pipeline reproducible (descarga, inferencia y renderizado) y licencia MIT. El repositorio ocupa 0,1 GB y las etiquetas declaradas son `remote-sensing`, `satellite-imagery`, `goes-abi` y `earth-observation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de regresión por píxel (PyTorch); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo no generativo de texto); ventana espacial de 5 × 5 píxeles (~20 km) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (documentación); el modelo no procesa lenguaje |
| Licencia | MIT |
| Formato de pesos | `sgm-1.0.0.pt` (PyTorch) |

## Arquitectura y entrenamiento

La model card describe un modelo que opera píxel a píxel: recibe los factores de reflectancia azul, rojo e infrarrojo cercano junto con sus medias en un vecindario de 5 × 5 píxeles y estima la reflectancia verde TOA equivalente a AHI B02. La salida se combina con las bandas observadas mediante una transformación CIRA fija para renderizar RGB diurno. En el crepúsculo, el renderizador mezcla gradualmente la imagen diurna con nubes infrarrojas (C13) y la textura nocturna Black Marble 2016 de NASA; la banda C07 aporta detalle de nubes bajas cuando está disponible. No se especifica el número de capas, parámetros ni la función de pérdida en la información proporcionada.

El entrenamiento se apoya en observaciones de GOES-19 ABI y Himawari AHI, con referencias de color regionales de NOAA-20 VIIRS. La versión 1.0.0 usa los pesos de la iteración de desarrollo v8 y añade dos ajustes regionales calibrados contra VIIRS colocalizado: uno para aguas someras cálidas (Bahamas) y otro para suelo desnudo seco y elevado (Andes). La intensidad de cada corrección se modula por profundidad de agua, elevación, proporción tierra/mar y condiciones espectrales. No se documentan número de tokens, composición del dataset ni uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Estimación de reflectancia verde TOA a partir de bandas azul, roja e infrarrojo cercano de GOES-19 ABI.
- Renderizado de composiciones RGB día-noche a 1 km (10848 × 10848) y 4 km (2712 × 2712).
- Mezcla automática de capa infrarroja (C13) y textura nocturna Black Marble en la transición crepúsculo/noche.
- Uso opcional de C07 para detalle de nubes bajas nocturnas.
- Corrección regional de color en aguas someras cálidas y suelo desnudo elevado.
- Entrada directa desde archivos MCMIPF de 2 km (`infer_regional.py`) o descarga automatizada desde AWS Open Data.
- Ejecución en CUDA o CPU con selección automática de dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Generación de productos RGB diurnos para GOES-19: el modelo reconstruye el canal verde que ABI no mide, permitiendo composiciones en color natural sin depender solo de la fórmula CIRA fija.
- Monitorización meteorológica operativa: con composiciones día-noche a 1 km se pueden seguir sistemas convectivos y nubosidad a lo largo del terminador, donde el renderizador mezcla IR y luz nocturna.
- Verificación de color en zonas costeras: el ajuste específico para Bahamas reduce el error de canal G − B de 15,29 a 8,20 niveles de 8 bits, útil para productos de aguas someras.
- Cartografía de suelo desnudo en altitud: el ajuste andino baja el error R − G de 17,54 a 7,81, adecuado para regiones áridas elevadas.
- Investigación en teledetección: permite reproducir experimentos con pesos y mapas incluidos en el paquete, con checksums SHA-256 y metadatos de versión.
- Pipelines de datos abiertos: descarga automatizada desde NOAA GOES en AWS y caché reutilizable facilitan la generación por lotes de composites históricos.
- Educación y divulgación: el comando `render_goes.py` con una marca temporal UTC produce una imagen lista para publicar con dependencias mínimas.

## Benchmarks y rendimiento

| Region (cielo despejado) | Pixeles reservados | Metrica de diferencia de canal | v7 MAE | SGM 1.0.0 MAE |
|---|---:|---|---:|---:|
| Bahamas banks | 4.154 | G − B | 15,29 | 8,20 |
| Andean bare ground | 5.049 | R − G | 17,54 | 7,81 |

Las métricas son error absoluto medio en la diferencia de canal especificada, en niveles de visualización de 8 bits (0–255). La evaluación se hizo sobre la rejilla de 4 km y la mayoría de píxeles reservados provienen del 5 de diciembre de 2026. La model card advierte que estos números describen el color de visualización en cielo despejado en esas dos regiones y que la reflectancia verde estimada puede diferir sustancialmente de una medición directa.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,1 GB y los pesos se cargan en memoria, pero no se publica el consumo exacto.
- GPU recomendadas: no disponible; el modelo selecciona CUDA o CPU automáticamente.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo pequeño (repo de 0,1 GB) es plausible que quepa en GPUs consumer, pero no hay dato oficial.
- Opciones de despliegue: ejecución directa con Python 3.11+ y PyTorch mediante `render_goes.py` e `infer_regional.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. El modo 1 km procesa 10848 × 10848 píxeles y el 4 km 2712 × 2712, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SGM 1.0.0 (94na) | Regresión por píxel, canal verde GOES-19 | 5 × 5 píxeles (~20 km) | MAE 8,20 (G − B) y 7,81 (R − G) en regiones de prueba | MIT | Hugging Face |
| Fórmula CIRA fija (línea base v7) | Transformación analítica | no aplica | MAE 15,29 y 17,54 en las mismas regiones | Uso público (referencia) | Incluida en el paquete |
| Modelos genéricos de superresolución/colorización satelital | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de reconstrucción de canal verde para ABI en la documentación proporcionada.

## Limitaciones y advertencias

- La reflectancia verde es una estimación; puede desviarse de forma notable de una medición directa y requiere validación independiente para uso cuantitativo.
- Los ajustes regionales están calibrados solo para Bahamas y Andes; su extrapolación a otras superficies no está validada.
- La evaluación se limita a cielo despejado en dos regiones y a la rejilla de 4 km; el producto a 1 km no cuenta con evaluación cuantitativa publicada.
- No se documentan sesgos demográficos (no aplica), pero sí posibles sesgos espectrales en superficies no cubiertas por la calibración.
- Riesgo de artefactos de color en condiciones de iluminación rasante, nubes bajas o mezclas crepusculares no evaluadas.
- Dependencia de datos de terceros (NOAA GOES, JMA Himawari, NASA Black Marble, Terrain Tiles) con sus propios términos de uso.
- La licencia MIT cubre código y pesos, pero no necesariamente las imágenes de terceros generadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado en Hugging Face, lo que limita la integración automática.

## Enlaces

- Hugging Face: https://huggingface.co/94na/synthetic-green-model
- Licencia MIT: https://huggingface.co/94na/synthetic-green-model/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/94na/synthetic-green-model/blob/main/SHA256SUMS
- Metadatos de versión: https://huggingface.co/94na/synthetic-green-model/blob/main/version.json
- Métricas por fecha: metrics.json (referenciado en la model card)
- Registro de verificación: examples/verification.json (referenciado en la model card)
- NOAA GOES Open Data: https://registry.opendata.aws/noaa-goes/
- Himawari AHI Open Data: https://registry.opendata.aws/noaa-himawari/
- NASA Black Marble: https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/
- Terrain Tiles: https://registry.opendata.aws/terrain-tiles/
- Créditos de Terrain Tiles: https://github.com/tilezen/joerd/blob/master/docs/attribution.md
- Ejemplo de escaneo NOAA: https://noaa-goes19.s3.us-east-1.amazonaws.com/ABI-L2-MCMIPF/2025/187/23/OR_ABI-L2-MCMIPF-M6_G19_s20251872300214_e20251872309534_c20251872310003.nc
