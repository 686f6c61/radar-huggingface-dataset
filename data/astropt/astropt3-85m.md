# astropt/astropt3-85m

## Resumen

AstroPTv3 85M es un modelo multimodal de observacion astronomica desarrollado por el proyecto UniverseTBD (organizacion astropt en Hugging Face). Se trata de un transformer decoder-only de 85,08 M de parametros en backbone (107,51 M en total, incluyendo los flujos por modalidad) entrenado de forma autoregresiva sobre secuencias intercaladas de imagenes, espectros y valores escalares de catalogo de un mismo objeto astronomico.

El modelo resuelve el problema de modelar conjuntamente datos heterogeneos de astronomia: 55 modalidades que incluyen 12 bandas de imagen calibradas (Legacy Survey North DR11, Legacy Survey South DR10, HSC PDR3), una imagen RGB de visualizacion, dos tipos de espectros (DESI DR1 y SDSS DR17) y 40 escalares de catalogo. Los tokens continuos se modelan con normalising flows de tipo JetFormer por modalidad y cabezas de mezcla gaussiana.

Es relevante ahora porque forma parte de la escalera de scaling AstroPTv3 en el punto de 85M y 100.000 pasos, con 110 checkpoints intermedios publicados bajo el esquema Pythia. Permite generar de forma zero-shot imagenes a partir de espectros y espectros a partir de imagenes, lo que abre la puerta a modelos de "gran observacion" en astronomia con pesos abiertos y licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con NoPE cada 4 capas, GQA 2:1 y flujos JetFormer por modalidad |
| Parametros totales | 107.509.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en bfloat16 safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bfloat16, 205 MB por checkpoint) |

Detalle adicional del backbone: 85.078.528 parametros, 12 capas, hidden size 512, 4 cabezas de query y 2 de KV (GQA 2:1, head_dim=128), intermediate size 4096 (FFN 8x). Los flujos JetFormer por modalidad suman 20.226.432 parametros (hidden 128, profundidad 4, 8 pasos, 8 cabezas) y los encoders, decoders, box y position embeddings 2.204.160.

## Arquitectura y entrenamiento

AstroPTv3 85M es un transformer decoder-only que procesa secuencias multimodales intercaladas de un mismo objeto astronomico. El backbone usa atencion con GQA 2:1 (4 cabezas de query, 2 de KV, head_dim 128) y NoPE cada cuarta capa. Las modalidades continuas no se discretizan: se modelan mediante normalising flows JetFormer especificos por modalidad (hidden 128, profundidad 4, 8 pasos, 8 cabezas) y cabezas de mezcla gaussiana, junto con encoders, decoders y embeddings de caja y posicion.

El entrenamiento cubre 100.000 pasos en 32 A100-40GB de NERSC Perlmutter (27,1 horas en dos segmentos), con batch global de 2.097.152 tokens por paso (512 x 4096). El total procesado son 45,28B tokens frescos no-padding (81,17M objetos frescos), 180,86B tokens no-padding con un 86,24% de empaquetado y eco 4x, y 209,72B tokens brutos con padding. El optimizador es AdamW (beta1=0,9, beta2=0,95, weight decay 0,1, grad clip 1,0) con LR pico 6e-4, warmup lineal de 2k pasos, constante hasta 80k y decaimiento lineal WSD de 80k a 100k hasta 0,0; semilla 42 y ruido latente decreciente de 0,1 a 0,0. La receta de datos emplea 55 modalidades con doble anclaje (peso de muestreo North:South 2:3) del recetario Multimodal Universe.

## Capacidades

- Modelado generativo multimodal de astronomia: imagenes (96x96, parches 8x8 en 12 bandas calibradas), imagenes RGB de visualizacion (parches 4x4x3) y espectros (parches de 64 bins de DESI DR1 y SDSS DR17).
- Modelado de 40 escalares de catalogo procedentes de 7 catalogos (con min_catalogs=3).
- Generacion condicional zero-shot: predice imagen RGB y banda r a partir de espectros, y espectros a partir de imagenes.
- Generacion incondicional y condicional mediante el script `astro/scripts/generate.py` con temperatura de muestreo (por ejemplo 1,0).
- Modelado de redshift y fotometria como tokens escalares (val/gwh_redshift_loss, val/photometry_loss, entre otros).
- Compatibilidad con la API de transformers mediante clases Auto registradas por el paquete `astropt3`.
- No se ha documentado soporte de tool calling, function calling, agentes, vision generalista, audio ni modo de razonamiento explicito.

## Casos de uso

- Prediccion de imagen a partir de espectro: dado el espectro de una galaxia se generan imagenes en banda r y RGB con el modelo, util para validar coherencia entre observaciones espectroscopicas y fotometricas en pipelines de seleccion de candidatos.
- Prediccion de espectro a partir de imagen: se generan espectros plausibles para galaxias con solo datos fotometricos, util como paso previo de priorizacion antes de solicitar tiempo de telescopio.
- Estimacion de redshift y fotometria como tokens escalares: el modelo ha sido entrenado sobre los escalares Z (DESI y SDSS), GWH redshift y fotometria de Legacy South, lo que permite obtener distribuciones generativas de estas magnitudes como baseline de modelos de photo-z.
- Generacion incondicional de objetos sinteticos: muestrear galaxias y estrellas sinteticas coherentes entre imagen, espectro y catalogo para aumentacion de datos y pruebas de sesgo de pipelines de reduccion.
- Deteccion de incoherencias entre modalidades: la loss por familia (val/image_family_loss, val/spectrum_family_loss, val/scalar_family_loss) sirve como metrica de anomalia sobre objetos reales en controles de calidad.
- Investigacion sobre scaling laws en dominios cientificos: los 110 checkpoints intermedios bajo el esquema Pythia permiten estudiar la evolucion de la perdida con el numero de pasos y comparar con el rung de 15M del mismo proyecto.
- Estudio de representaciones multimodales astronomicas: extraer embeddings del backbone para tareas downstream como clasificacion morfologica o agrupamiento de objetos anomalos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta unicamente perdidas de validacion sobre un panel fijo de 1.024 objetos reservados:

| Metrica | Valor |
|---|---|
| val/image_family_loss | -0,0566 nats/dim |
| val/galaxies_loss | -91,4 por token de 48 dims / -1,90 nats/dim |
| val/legacy_north_r_loss | -89,0 |
| val/hsc_r_loss | -22,0 |
| val/spectrum_family_loss | -0,706 nats/dim |
| val/spectra_loss (DESI DR1) | -42,5 |
| val/sdss_spectra_loss (SDSS DR17) | -72,2 |
| val/scalar_family_loss | -3,91 |
| val/Z_loss (DESI) | -2,73 |
| val/sdss_Z_loss | -2,93 |
| val/gwh_redshift_loss | -3,17 |
| val/photometry_loss | -3,36 |
| val/legacy_south_photometry_loss | -4,07 |

## Requisitos de hardware

- Inferencia en bfloat16: el checkpoint pesa 205 MB, por lo que la VRAM necesaria es del orden de 1-2 GB incluyendo overhead de runtime; no se publican cifras exactas de VRAM.
- Entrenamiento: 32 GPU A100-40GB en NERSC Perlmutter durante 27,1 horas para 100.000 pasos.
- Cabe en GPU consumer: si, cualquier GPU con 4 GB o mas de VRAM es suficiente para inferencia; no se han publicado pruebas concretas con modelos como RTX 4090.
- Despliegue: el autor documenta la carga via transformers (`AutoModel.from_pretrained`) y la generacion con `astro/scripts/generate.py` del repositorio de codigo; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el modelo no es un modelo de lenguaje estandar, por lo que esas herramientas no serian aplicables directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|
| AstroPTv3 85M | 107,51 M totales (85,08 M backbone) | 55 (imagenes, espectros, escalares) | CC-BY-SA-4.0 | Hugging Face, 110 checkpoints |
| AstroPTv3 15M | no disponible | 55 (misma receta) | CC-BY-SA-4.0 | Hugging Face (astropt/astropt3-15m) |
| Otros modelos astronomicos multimodales | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el rung 15M de la misma escalera, que corresponde a un modelo mas pequeno entrenado con la misma receta y los mismos indices de sorteo en las figuras de generacion. No se dispone de datos de rendimiento ni de parametros del 15M en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el muestreo de datos pondera 2:3 North:South y filtra catalogos con min_catalogs=3, lo que introduce sesgos de cobertura del cielo que no se cuantifican en la model card.
- Riesgo de alucinacion: el modelo es generativo, por lo que las imagenes y espectros sintetizados no corresponden a observaciones reales y no deben interpretarse como tales.
- Limitaciones de idioma y contexto: el modelo no es un modelo de lenguaje y no procesa texto; la longitud de contexto no esta documentada y las modalidades de imagen se limitan a 96x96 con parches de 8x8 (o 4x4x3 para RGB).
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede impactar en uso comercial propietario.
- Caveats para produccion: los checkpoints intermedios son instantaneas en mitad del calendario de LR (no ejecuciones convergidas mas cortas); solo `main` y `step100000` corresponden al estado final. Los datos de validacion son perdidas, no metricas de tarea downstream. El repositorio pesa 23,7 GB por los 110 checkpoints, lo que puede dificultar el despliegue si se descarga completo en vez de una revision concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astropt/astropt3-85m
- Modelo 15M de la escalera: https://huggingface.co/astropt/astropt3-15m
- Codigo (astroPT3, commit 80a4a63): https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Organizacion UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
- Referencia sobre el logo: https://doi.org/10.4000/12m9y
