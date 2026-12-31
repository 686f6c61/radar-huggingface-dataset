# astropt/astropt3-190m

## Resumen

AstroPTv3 190M es un modelo multimodal de tipo "large observation model" especializado en astronomía, desarrollado por el proyecto abierto UniverseTBD. Se trata de un transformer decoder-only de 188,96 millones de parámetros en su backbone (237,40 millones en total, incluyendo los flujos de normalización JetFormer por modalidad y los codificadores/decodificadores de modalidad) entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo del mismo objeto astronómico.

El modelo cubre 55 modalidades: 12 bandas de imagen calibradas (Legacy Survey North DR11, Legacy Survey South DR10 y HSC PDR3), 1 imagen RGB de visualización, 2 tipos de espectros (DESI DR1 y SDSS DR17) y 40 escalares de catálogo procedentes de 7 catálogos. Es relevante ahora porque representa el eslabón de 190M de la escalera de escalado de AstroPTv3 entrenada durante 100.000 pasos, con todos los checkpoints intermedios publicados siguiendo el calendario de Pythia, lo que permite estudiar dinámicas de entrenamiento y hacer generación condicional entre modalidades (por ejemplo, predecir espectros a partir de imágenes o viceversa) sin necesidad de pipelines específicos por tarea.

La arquitectura emplea atención con GQA 3:1, NoPE en cada cuarta capa y flujos normalizantes JetFormer con cabezas de mezcla gaussiana para modelar tokens continuos. El entrenamiento consumió 209,72B tokens brutos (180,88B no-padding, 45,28B frescos no-padding) sobre 64 GPU A100-40GB de NERSC Perlmutter en 19,3 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizantes JetFormer por modalidad y cabezas de mezcla gaussiana |
| Parametros totales | 237.399.424 (188,96M backbone + 44,74M flujos JetFormer + 3,70M codificadores/decodificadores y embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | No disponible (modelo multimodal sobre datos astronómicos, no orientado a lenguaje natural) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bfloat16, ~453 MB por checkpoint; repositorio total 52,3 GB por las 110 ramas de checkpoints) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 188.959.488 parámetros con 12 capas, tamaño oculto 768, 6 cabezas de consulta y 2 de clave/valor (GQA 3:1, `head_dim=128`), tamaño intermedio 6144 (FFN 8x) y sin codificación posicional (NoPE) en cada cuarta capa. Los tokens continuos se modelan mediante flujos normalizantes JetFormer por modalidad (44.740.480 parámetros: dimensión oculta 192, profundidad 4, 8 pasos, 8 cabezas) con cabezas de mezcla gaussiana, lo que permite tratar imágenes, espectros y escalares como secuencias autorregresivas intercaladas del mismo objeto.

El entrenamiento se realizó durante 100.000 pasos con AdamW (`β₁=0.9, β₂=0.95, wd=0.1`, grad clip 1.0), LR pico 6e-4, 2k de warmup lineal, constante hasta 80k y decaimiento WSD lineal hasta 0.0 en los últimos 20k, semilla 42 y ruido latente de 0.1 a 0.0. El lote global fue de 512 x 4096 = 2.097.152 tokens por paso, con 81,17M de objetos frescos muestreados y 86,25% de empaquetado con eco 4x. Se entrenó en bfloat16 sobre 64 A100-40GB de NERSC Perlmutter durante 19,3 horas en un único segmento. Las 55 modalidades incluyen 12 bandas calibradas (parches 8x8 sobre 96x96, peso de muestreo ancla North:South 2:3), una imagen RGB de visualización (parches 4x4x3 sobre 96x96 con `pre_flow_noise_max=0.20`) y espectros de 64 bins.

## Capacidades

- Generación autorregresiva multimodal intercalada de imágenes, espectros y valores escalares de catálogo de un mismo objeto astronómico.
- Generación condicional cruzada: predicción de imágenes RGB y banda r a partir de espectros, y predicción de espectros a partir de imágenes, con varias muestras a temperatura 1.0.
- Modelado de 55 modalidades simultáneas dentro de una única secuencia, incluyendo 12 bandas fotométricas calibradas en múltiples surveys.
- Representación de valores escalares de catálogo (redshift Z, fotometría y otras magnitudes) condicionada a la observación multimodal.
- Generación incondicional de objetos astronómicos sintéticos.
- No se documentan capacidades de lenguaje natural, tool calling, function calling ni razonamiento multi-paso sobre texto.

## Casos de uso

- Generación condicional de imagen a partir de espectro: dada la espectroscopía DESI o SDSS de una galaxia, el modelo predice su imagen en bandas fotométricas y RGB para contrastar modelos de población estelar y morfología.
- Generación condicional de espectro a partir de imagen: a partir de bandas fotométricas calibradas, predecir el espectro correspondiente para priorizar objetivos en estudios espectroscópicos masivos.
- Completado de catálogo multimoda: dado un objeto con solo fotometría o solo espectroscopía parcial, generar las modalidades faltantes y usar la predicción como imputación en pipelines de clasificación o selección de objetivos.
- Estimación de redshift condicionada a imagen y espectro: usar el modelo como componente de un ensemble para predecir el redshift escalar (`val/gwh_redshift_loss` = -3.12 en la validación) cuando no hay cobertura espectroscópica completa.
- Estudio de dinámicas de escalado: la disponibilidad de 110 checkpoints intermedios (Pythia schedule) permite investigar cómo emergen capacidades de generación cruzada a lo largo del entrenamiento, desde 1k hasta 100k pasos.
- Aumento de datos astronómicos: generar objetos sintéticos coherentes entre sus 12 bandas, RGB, espectro y escalares para entrenar otros modelos (clasificadores morfológicos, modelos de redshift) en regímenes con pocos datos reales.
- Benchmarking de modelos astronómicos: usar el panel fijo de validación de 1.024 objetos (incluyendo 128 slots HSC reservados) como referencia para comparar futuros modelos observacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Como referencia objetiva, el panel fijo de validación de 1.024 objetos a 100.000 pasos reporta:

| Metrica | Valor |
|---|---|
| `val/image_family_loss` | -0.0710 nats/dim |
| `val/galaxies_loss` | -94.7 por token de 48 dim / -1.97 nats/dim |
| `val/legacy_north_r_loss` | -92.7 |
| `val/hsc_r_loss` | -22.1 |
| `val/spectrum_family_loss` | -0.708 nats/dim |
| `val/spectra_loss` (DESI DR1) | -42.6 |
| `val/sdss_spectra_loss` (SDSS DR17) | -72.8 |
| `val/scalar_family_loss` | -4.06 |
| `val/Z_loss` (DESI) | -3.80 |
| `val/sdss_Z_loss` | -3.27 |
| `val/gwh_redshift_loss` | -3.12 |
| `val/photometry_loss` | -3.55 |
| `val/legacy_south_photometry_loss` | -4.20 |

Comparativa con modelos similares: no disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bfloat16 ocupa ~453 MB; con estados de activación y caché de contexto típicos, la inferencia requiere del orden de 1-2 GB de VRAM, aunque no se documentan medidas exactas. Para generar muestras condicionales, el script de generación necesita cargar además los flujos JetFormer y codificadores/decodificadores (~50 MB adicionales).
- GPU recomendadas: el modelo cabe sin problemas en GPU de consumo (RTX 3060 12GB, RTX 4070, RTX 4090). Para replicar el entrenamiento se usaron 64 A100-40GB; para fine-tuning se recomienda al menos una A100, H100 o H200 por el coste de los flujos y del cómputo autorregresivo sobre secuencias multimodales.
- Cabe en GPU consumer: sí, con margen amplio para inferencia y para cuantizaciones experimentales en bfloat16 o float16.
- Opciones de despliegue: la librería transformers con el paquete `astropt3` instalado desde el repositorio (instalación vía `pip install "git+...#subdirectory=astro"`), uso de `AutoModel.from_pretrained("astropt/astropt3-190m")`, y generación mediante `astro/scripts/generate.py` con el fichero de configuración `astro/configs/nanotron/astropt3-190m.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la salida incluye tokens continuos con flujos normalizantes y no es un modelo de lenguaje puro.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento procesó 2.097.152 tokens por paso sobre 64 A100-40GB en un total de 19,3 horas para 100.000 pasos.

## Comparativa con modelos similares

No disponible. Los metadatos identifican como modelos hermanos el AstroPTv3 15M (enlace incluido en la model card) y la escalera de 100k pasos a la que pertenece este checkpoint, pero no se proporcionan especificaciones de esos modelos ni de alternativas como AstroPTv1 o modelos de foundation astronómicos como Gaia o modelos de survey multibanda.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 190M | 237,4M totales / 188,96M backbone | no disponible | cc-by-sa-4.0 | safetensors bfloat16 | Hugging Face (53 descargas) |
| AstroPTv3 15M | no disponible | no disponible | no disponible | no disponible | Hugging Face (enlace en model card) |
| Alternativas de foundation astronómico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre datos astronómicos de surveys concretos (Legacy Survey North DR11, Legacy Survey South DR10, HSC PDR3, DESI DR1, SDSS DR17); no es un modelo de lenguaje general y no debe usarse para tareas de texto, código o razonamiento lingüístico.
- Los resultados de validación son pérdidas de familia, no métricas downstream: no se han publicado benchmarks de clasificación morfológica, estimación de redshift o generación condicional evaluada con métricas estándar astronómicas como RMSE de Z o AUC de selección.
- Los checkpoints intermedios son instantáneas a mitad del calendario de aprendizaje, no ejecuciones convergidas más cortas; usarlos sin tener en cuenta el LR y el ruido latente vigentes puede producir estimaciones sesgadas.
- La licencia CC BY-SA 4.0 es copyleft: cualquier obra derivada (incluido fine-tuning o modelos que integren estos pesos) debe distribuirse bajo la misma licencia y con atribución, lo que puede ser restrictivo para uso comercial en productos propietarios.
- No se documentan sesgos conocidos, límites de contexto ni riesgos específicos de alucinación para este modelo; la ausencia de esa información no implica que no existan. La generación condicional puede producir objetos sintéticos no físicamente plausibles y debe validarse contra simulaciones o datos reales antes de uso científico.
- El repositorio pesa 52,3 GB por las 110 ramas de checkpoints; para descargar solo la revisión principal conviene usar `revision="main"` o `revision="step100000"` en `snapshot_download`.
- No se documenta soporte de cuantización ni despliegue en motores de inferencia de alto rendimiento como vLLM o TGI; la integración está limitada al paquete `astropt3` del repositorio UniverseTBD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astropt/astropt3-190m
- Modelo hermano AstroPTv3 15M: https://huggingface.co/astropt/astropt3-15m
- Repositorio de código (UniverseTBD/astroPT3, commit 80a4a63): https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Dependencia nanotron (commit 5499d0a): https://github.com/huggingface/nanotron/tree/5499d0a
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
- Referencia al logo (DOI): https://doi.org/10.4000/12m9y
