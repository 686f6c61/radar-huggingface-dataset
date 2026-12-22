# astropt/astropt3-15m

## Resumen

AstroPTv3 15M es un modelo multimodal de tipo "large observation model" orientado a astronomía, desarrollado por el proyecto UniverseTBD y publicado bajo el identificador `astropt/astropt3-15m`. Se trata de un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes a un mismo objeto astronómico. Los tokens continuos se modelan mediante flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas.

El checkpoint publicado corresponde al escalón de 15M de la escalera de escalado de AstroPTv3, entrenado durante 100.000 pasos sobre una receta de 55 modalidades del dataset Multimodal Universe (42,04B tokens nuevos no de relleno, 167,91B tokens no de relleno totales con empaquetado del 80,06%). El backbone tiene 14,23M de parámetros y el total asciende a 20,51M al incluir los flujos JetFormer por modalidad y los codificadores/decodificadores de modalidad.

Su relevancia radica en que propone un enfoque unificado para datos astronómicos heterogéneos: en lugar de entrenar modelos separados para imágenes, espectros y fotometría, un único backbone autoregresivo aprende a generar y condicionar unas modalidades sobre otras de forma bidireccional zero-shot. El modelo se distribuye en safetensors en bfloat16 y con licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion GQA y flujos normalizadores JetFormer por modalidad |
| Parametros totales | 20.510.080 (backbone: 14.225.664; flujos JetFormer: 5.297.024; codificadores/decodificadores y embeddings: 987.392) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No aplica (modelo multimodal de datos astronomicos; no se documentan idiomas) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16, 40 MB por checkpoint) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 8 capas, dimensión oculta 256, 2 cabezas de consulta y 1 de clave/valor (GQA 2:1, `head_dim=128`), tamaño intermedio 2048 (FFN 8x) y sin codificación posicional (NoPE) cada cuarta capa. Sobre este backbone se acoplan flujos normalizadores JetFormer por modalidad (dimensión oculta 64, profundidad 4, 8 pasos, 8 cabezas) y cabezas de mezcla de gaussianas para modelar tokens continuos, junto con codificadores y decodificadores específicos de cada modalidad y embeddings de caja y posición.

El entrenamiento cubre 55 modalidades: 12 bandas de imagen calibradas (Legacy Survey North DR11 `g,r,z`; Legacy Survey South DR10 `g,r,i,z`; HSC PDR3 `g,r,i,z,y`, con parches 8x8 sobre 96x96 y peso de muestreo North:South de 2:3), 1 RGB de visualización (`galaxies-with-hats`, parches 4x4x3 sobre 96x96 con `pre_flow_noise_max=0.20`), 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catálogo de 7 catálogos (`min_catalogs=3`). Se ejecutaron 100.000 pasos en 16xA100-40GB (NERSC Perlmutter, 40,4 horas) con batch global de 512x4096 = 2.097.152 tokens por paso, optimizador AdamW (β₁=0,9, β₂=0,95, wd=0,1, grad clip 1,0), LR pico 6e-4, warmup lineal de 2k pasos, constante hasta 80k y decaimiento lineal WSD hasta 0 en 20k, semilla 42 y ruido latente de 0,1 a 0,0. El código se basa en `nanotron`.

## Capacidades

- Generación autorregresiva multimodal de imágenes astronómicas, espectros y valores escalares de catálogo.
- Generación cruzada bidireccional zero-shot entre modalidades (por ejemplo, condicionar espectro o fotometría a partir de imagen, o viceversa).
- Modelado de tokens continuos mediante flujos normalizadores JetFormer y cabezas gaussianas, no limitado a tokens discretos.
- Generación condicional y no condicional mediante el script `generate.py` del repositorio.
- Soporte de 55 modalidades simultáneas: 12 bandas de imagen calibradas, RGB de visualización, 2 espectros y 40 escalares de catálogo.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- No se documenta capacidad multilingüe (el modelo no procesa texto natural).

## Casos de uso

- Generación condicional de espectros a partir de imagen: dado un objeto con bandas fotométricas conocidas, el modelo puede muestrear un espectro plausible en DESI DR1 o SDSS DR17, útil para predecir corrimientos al rojo aproximados antes de disponer de espectroscopía real.
- Predicción de fotometría a partir de espectro o imagen: los 40 escalares de catálogo permiten estimar magnitudes y redshifts (`Z_loss`, `photometry_loss`) como paso previo a la selección de candidatos para seguimiento telescópico.
- Generación de imágenes sintéticas de galaxias: el modelo puede muestrear bandas calibradas (Legacy Survey, HSC) condicionadas a un espectro o a un conjunto de escalares, útil para aumentar datasets de entrenamiento en pipelines de clasificación morfológica.
- Análisis de galaxias en Legacy Survey y HSC PDR3: al estar entrenado específicamente sobre esas bandas y parches 8x8 sobre 96x96, sirve como extractor o generador de representaciones para tareas de morfología y clasificación en esos surveys.
- Investigación en modelos de observación astronómica: el checkpoint es el escalón de 15M de una escalera de escalado con 110 checkpoints intermedios publicados (ramas `step000001` a `step100000`), lo que permite estudiar leyes de escalado y dinámica de entrenamiento en datos astronómicos.
- Prototipado de generación cruzada multimodal: la generación bidireccional zero-shot entre imagen, espectro y escalares permite construir demos de inferencia de modalidades ausentes en objetos con observaciones parciales.
- Validación de recetas de datos: la receta de 55 modalidades con `min_catalogs=3` y pesos de muestreo North:South 2:3 puede reutilizarse como referencia para entrenar modelos mayores sobre Multimodal Universe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de propósito general. La model card reporta pérdidas de validación sobre un panel fijo de 1.024 objetos retenidos (incluyendo 128 slots reservados de HSC) en el paso 100.000:

| Metrica de validacion | Valor |
|---|---|
| `val/image_family_loss` | -0,0244 nats/dim |
| `val/galaxies_loss` | -85,0 por token de 48 dims / -1,77 nats/dim |
| `val/legacy_north_r_loss` | -82,1 |
| `val/hsc_r_loss` | -21,6 |
| `val/spectrum_family_loss` | -0,690 nats/dim |
| `val/spectra_loss` (DESI DR1) | -42,0 |
| `val/sdss_spectra_loss` (SDSS DR17) | -66,4 |
| `val/scalar_family_loss` | -3,77 |
| `val/Z_loss` (DESI) | -3,66 |
| `val/sdss_Z_loss` | -3,14 |
| `val/gwh_redshift_loss` | -3,00 |
| `val/photometry_loss` | -3,24 |
| `val/legacy_south_photometry_loss` | -3,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 40 MB en bfloat16, por lo que la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM; no se documentan requisitos adicionales de memoria para el pipeline de generación.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente. El entrenamiento se realizó en 16xA100-40GB en NERSC Perlmutter.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 20,51M de parámetros.
- Opciones de despliegue: la model card indica `transformers` (`AutoModel.from_pretrained`) tras instalar el paquete `astropt3` desde el repositorio `UniverseTBD/astroPT3` en el commit `5190416`. Para muestreo se usa `astro/scripts/generate.py --checkpoint <dir> --config-file astro/configs/nanotron/astropt3-15m.yaml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de observación astronómica multimodal) en la información proporcionada. Los datos disponibles solo permiten caracterizar este checkpoint dentro de su propia escalera de escalado (AstroPTv3, escalón de 15M de 100k pasos), sin cifras de los escalones superiores.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AstroPTv3 15M | 20,51M (14,23M backbone) | No disponible | CC-BY-SA-4.0 | Hugging Face (`astropt/astropt3-15m`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de dominio muy específico (astronomía): no es un modelo de propósito general y no procesa texto natural ni código.
- Riesgo de alucinación en el sentido de generar observaciones plausibles pero no reales: la generación cruzada zero-shot produce muestras representativas, no medidas; no debe interpretarse como datos observacionales.
- El checkpoint es un escalón pequeño (15M) de una escalera de escalado; su calidad está acotada por ese tamaño y por el presupuesto de entrenamiento de 100k pasos.
- Los checkpoints intermedios (ramas `step000001` a `step100000`) son instantáneas a mitad de schedule, no ejecuciones convergidas más cortas; usar `step080000` o anteriores implica pesos pre-cooldown WSD.
- Licencia CC-BY-SA-4.0: permite uso comercial pero impone atribución y compartir-igual (share-alike) sobre obras derivadas; conviene revisar implicaciones antes de integrarlo en productos propietarios.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplica texto), pero la composición del dataset (pesos North:South 2:3, `min_catalogs=3`) sesga la distribución hacia los surveys incluidos (Legacy Survey, HSC, DESI, SDSS).
- No se documenta longitud de contexto máxima, lo que limita planificar secuencias largas de múltiples objetos o modalidades.
- El código de inferencia requiere instalar el repositorio `UniverseTBD/astroPT3` en un commit concreto (`5190416`) y `nanotron` en `aec6d4d`; la compatibilidad con versiones futuras de `transformers` no está garantizada.
- El identificador del modelo en la model card aparece como `Smith42/astroPT3-15m`, distinto del ID del Hub `astropt/astropt3-15m`; verificar la ruta correcta al cargar pesos.

## Enlaces

- Hugging Face: https://huggingface.co/astropt/astropt3-15m
- Repositorio de código: https://github.com/UniverseTBD/astroPT3/tree/51904160a759aa752a5d9cc20439d3f30b0569a3
- Logs W&B, segmento 1 (0 a 64k): https://forge.coreweave.com/wandb/smith42/astropt3/runs/s823pv4f
- Logs W&B, segmento 2 (64k a 100k): https://forge.coreweave.com/wandb/smith42/astropt3/runs/iyn5h8d8
- Muestras del paso 100k: https://forge.coreweave.com/wandb/smith42/astropt3/runs/lna7cy5i
- Proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
- Referencia sobre el logo (deep lore): https://doi.org/10.4000/12m9y
