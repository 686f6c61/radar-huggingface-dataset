# astropt/astropt3-15m

## Resumen

AstroPTv3 15M es un modelo multimodal de tipo "large observation model" para astronomia, desarrollado por el proyecto abierto UniverseTBD. Su backbone es un transformer decoder-only de 14,23 millones de parametros que se entrena de forma autorregresiva sobre secuencias intercaladas de imagenes, espectros y valores escalares de catalogo pertenecientes al mismo objeto astronomico. Los tokens continuos se modelan mediante flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas.

Esta ficha corresponde al escalon de 15M de la escalera de escala AstroPTv3, entrenado durante 100.000 pasos con 42,04B de tokens nuevos sin relleno (167,91B sin relleno en total, 209,72B brutos) sobre una receta de 55 modalidades del Multimodal Universe. El checkpoint total suma 20,51M de parametros, incluyendo los flujos JetFormer (5,30M) y los codificadores, decodificadores y embeddings de caja y posicion (0,99M).

Su relevancia radica en que demuestra generacion cruzada bidireccional entre modalidades (por ejemplo, generar espectros o valores de catalogo a partir de imagenes, y viceversa) de forma zero-shot, y publica 110 checkpoints intermedios con el calendario de Pythia, lo que facilita estudios de escalado y de dinamica de entrenamiento en astronomia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas |
| Parametros totales | 20.510.080 (backbone: 14.225.664; flujos JetFormer: 5.297.024; encoders/decoders/embeddings: 987.392) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en bfloat16) |
| Idiomas soportados | No disponible (modelo multimodal de datos astronomicos, no de texto natural) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (bfloat16, ~40 MB por checkpoint) |

## Arquitectura y entrenamiento

El backbone tiene 8 capas, dimension oculta 256, 2 cabezas de consulta y 1 de clave/valor (GQA 2:1, head_dim=128), tamano intermedio 2048 (FFN de 8x) y sin codificacion posicional (NoPE) cada cuatro capas. Los tokens continuos de cada modalidad se transforman con flujos JetFormer (hidden 64, profundidad 4, 8 pasos, 8 cabezas) y se decodifican con cabezas de mezcla de gaussianas.

El entrenamiento cubre 55 modalidades: 12 bandas de imagen calibradas (Legacy Survey North DR11 en g, r, z; Legacy Survey South DR10 en g, r, i, z; HSC PDR3 en g, r, i, z, y) en parches de 8x8 sobre 96x96 con peso de muestreo North:South de 2:3; 1 RGB de visualizacion (galaxies-with-hats, parches 4x4x3 sobre 96x96); 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins); y 40 escalares de catalogo procedentes de 7 catalogos (min_catalogs=3). Se entrenaron 100.000 pasos en 16 A100-40GB (NERSC Perlmutter, 40,4 horas) con batch global de 512 x 4096 = 2.097.152 tokens/paso, 42,04B de tokens nuevos sin relleno (75,47M de objetos nuevos) y 80,06% de empaquetado con eco 4x.

El optimizador es AdamW (beta1=0.9, beta2=0.95, weight decay 0.1, grad clip 1.0) con LR pico 6e-4, warmup lineal de 2k pasos, fase constante hasta 80k y decaimiento lineal WSD en los ultimos 20k hasta 0. Se usa semilla 42 y ruido latente decreciente de 0.1 a 0.0.

## Capacidades

- Generacion autorregresiva multimodal sobre imagenes, espectros y escalares de catalogo intercalados.
- Generacion cruzada bidireccional zero-shot entre modalidades del mismo objeto (imagen a espectro, espectro a imagenes, catalogo a imagen, etc.).
- Modelado de tokens continuos mediante flujos normalizadores JetFormer y cabezas de mezcla de gaussianas.
- Muestreo condicional y no condicional mediante el script `generate.py` del repositorio.
- Soporte de revisiones por checkpoint intermedio (110 ramas con calendario Pythia).
- No dispone de tool calling, capacidad de agentes, razonamiento multi-paso, thinking mode, vision general ni audio.

## Casos de uso

- Generacion de espectros sinteticos a partir de imagenes: dado un objeto con bandas fotometricas, el modelo puede muestrear un espectro DESI o SDSS coherente con las imagenes, util para aumentar catalogos de entrenamiento de clasificadores.
- Imputacion de bandas faltantes: si un objeto carece de determinadas bandas (por ejemplo, HSC), el modelo puede generar las bandas ausentes condicionadas al resto de modalidades disponibles.
- Estimacion de redshifts y parametros de catalogo: el modelo modela escalares como redshift y fotometria de forma conjunta con imagenes y espectros, permitiendo muestrear distribuciones condicionales de estos valores.
- Estudio de escalado en astronomia: los 110 checkpoints intermedios permiten analizar curvas de aprendizaje y el efecto del calendario WSD en un modelo de dominio cientifico.
- Generacion de galaxias sinteticas para pruebas de pipelines: el muestreo no condicional produce objetos con combinaciones coherentes de imagenes y catalogos, util para validar codigo de reduccion de datos.
- Investigacion de representaciones multimodales: el backbone puede usarse como extractor de caracteristicas para tareas aguas abajo (clasificacion morfologica, deteccion de anomalias) en conjuntos astronomicos.
- Validacion de tecnicas de modelado de datos continuos: sirve como banco de pruebas para comparar JetFormer frente a otras parametrizaciones de tokens continuos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la instantanea de validacion en el paso 100.000 sobre un panel fijo de 1.024 objetos retenidos:

| Metrica | Valor |
|---|---|
| val/image_family_loss | -0.0244 nats/dim |
| val/galaxies_loss | -85.0 por token de 48 dims (-1.77 nats/dim) |
| val/legacy_north_r_loss | -82.1 |
| val/hsc_r_loss | -21.6 |
| val/spectrum_family_loss | -0.690 nats/dim |
| val/spectra_loss (DESI DR1) | -42.0 |
| val/sdss_spectra_loss (SDSS DR17) | -66.4 |
| val/scalar_family_loss | -3.77 |
| val/Z_loss (DESI) | -3.66 |
| val/sdss_Z_loss | -3.14 |
| val/gwh_redshift_loss | -3.00 |
| val/photometry_loss | -3.24 |
| val/legacy_south_photometry_loss | -3.87 |

## Requisitos de hardware

- El checkpoint pesa ~40 MB en bfloat16, por lo que la inferencia cabe en cualquier GPU consumer (incluso VRAM inferior a 4 GB), aunque el tamaño exacto de la memoria depende de la longitud de secuencia de muestreo.
- El entrenamiento completo se realizo en 16 A100-40GB (NERSC Perlmutter) durante 40,4 horas; el paso de 15M es asequible en una sola A100 o H100 para reentrenamientos.
- Opciones de despliegue: `transformers` con las clases Auto registradas por el paquete `astropt3`; los muestreos requieren el script `astro/scripts/generate.py` del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 15M | 20,51M totales (14,23M backbone) | No disponible | 55 (12 bandas, RGB, 2 espectros, 40 escalares) | CC BY-SA 4.0 | Hugging Face, 110 checkpoints |
| Otros escalones de la escalera AstroPTv3 | No disponible en la informacion | No disponible | No disponible | CC BY-SA 4.0 | No disponible en la informacion |

No se dispone de datos sobre modelos astronomicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay analisis publicado de sesgos en la informacion disponible; el sesgo procede de la mezcla de catalogos (Legacy Survey, HSC, DESI, SDSS) y del peso de muestreo North:South 2:3.
- Riesgo de alucinacion: como modelo generativo, puede producir combinaciones de imagenes, espectros y escalares fisicamente incoherentes; las muestras son representativas y no garantizan coherencia fisica exacta.
- Limitaciones de contexto e idioma: no se especifica longitud de contexto; el modelo no maneja texto natural, solo datos astronomicos.
- Licencia: CC BY-SA 4.0 exige atribucion y compartir igual las obras derivadas, lo que restringe su uso en productos propietarios.
- Caveats para produccion: los checkpoints anteriores al paso 100.000 son instantaneas a mitad del calendario, no ejecuciones converged mas cortas; las etiquetas think no estan presentes en este modelo.
- Uso: modelo de investigacion de 15M de parametros; el repo ocupa 4,5 GB por los 110 checkpoints publicados.

## Enlaces

- Hugging Face: https://huggingface.co/astropt/astropt3-15m
- Codigo: https://github.com/UniverseTBD/astroPT3/tree/51904160a759aa752a5d9cc20439d3f30b0569a3
- Logs W&B (segmento 1): https://forge.coreweave.com/wandb/smith42/astropt3/runs/s823pv4f
- Logs W&B (segmento 2): https://forge.coreweave.com/wandb/smith42/astropt3/runs/iyn5h8d8
- Muestras paso 100k: https://forge.coreweave.com/wandb/smith42/astropt3/runs/lna7cy5i
- Comunidad UniverseTBD: https://universetbd.org
- Discord: https://discord.gg/MNEVegvfJq
- Referencia del logo: https://doi.org/10.4000/12m9y
