# astropt/astropt3-190m

## Resumen

AstroPTv3 190M es un modelo autoregresivo, solo decoder, concebido como "large observation model" para astronomía. Lo desarrolla el proyecto abierto UniverseTBD y forma parte de una escalera de escalado (scaling ladder) en la que esta es la variante de 190 millones de parámetros entrenada durante 100.000 pasos. Manipula de forma conjunta 55 modalidades de un mismo objeto astronómico: 12 bandas de imagen calibradas, 1 imagen RGB de visualización, 2 familias de espectros y 40 escalares de catálogo, todo ello a través de una formulación intercalada de tokens continuos.

El modelo no es un generador de texto generalista: es una ficha especializada en modelar observaciones astronómicas multimodales. Cada bloque de imagen, espectro o escalar se representa como una secuencia de parches continuos y se modela con normalizing flows JetFormer específicos por modalidad y cabezas de mezcla de gaussianas, en lugar de discretizar y tokenizar los valores. El backbone del transformer es de 188,96 M de parámetros (12 capas, dimensión 768, GQA 6:2), y el total con flujos y codificadores/decodificadores asciende a 237,40 M.

Su relevancia radica en que propone una arquitectura reutilizable para predecir y completar observaciones astronómicas con una única distribución conjunta, lo que permite muestrear y condicionar objetos nuevos a partir de datos reales de DESI, SDSS, Legacy Survey y HSC. El entrenamiento se realizó en 64 GPU A100-40GB (NERSC Perlmutter) sobre 209,72 B de tokens brutos, con pesos en bfloat16 y licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone) con normalizing flows JetFormer y cabezas de mezcla de gaussianas por modalidad; NoPE cada 4 capas |
| Parametros totales | 237.399.424 (237,40 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (checkpoints en bfloat16 safetensors) |
| Idiomas soportados | No disponible; el modelo no procesa texto natural, sino modalidades astronomicas |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (bfloat16, 453 MB por checkpoint) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 12 capas con hidden size 768, 6 cabezas de consulta y 2 de clave (GQA 3:1, head_dim=128), FFN de tamaño intermedio 6144 (8×) y sin RoPE en cada cuarta capa (NoPE). La originalidad del modelo está en cómo tokeniza los datos continuos: en lugar de discretizar imágenes, espectros y escalares, usa normalizing flows JetFormer específicos por modalidad (44,74 M de parámetros, hidden 192, profundidad 4, 8 pasos, 8 cabezas) que transforman las observaciones a un espacio latente modelable con una cabeza de mezcla gaussiana. Además, hay codificadores, decodificadores y embeddings de caja y posición (3,70 M).

El entrenamiento usó 100.000 pasos sobre 64× A100-40GB en NERSC Perlmutter (19,3 h), con batch global de 2.097.152 tokens por paso. Se consumieron 209,72 B de tokens brutos, 180,88 B de tokens de no relleno al 86,25% de empaquetado con eco 4×, de los que 45,28 B son tokens frescos. El optimizador fue AdamW (β₁=0,9, β₂=0,95, wd=0,1, grad clip 1,0), con LR máximo 6e-4, 2k pasos de warmup lineal, constancia hasta el paso 80k y decaimiento WSD lineal hasta 0,0 en los últimos 20k. El ruido latente se redujo de 0,1 a 0,0. Los 110 checkpoints de la agenda Pythia se publican como ramas con nombres de 6 dígitos.

## Capacidades

- Modelado multidistribucional de observaciones astronómicas: imágenes calibradas (12 bandas), imagen RGB de visualización, espectros y 40 escalares de catálogo de un mismo objeto.
- Generación condicional y marginal (muestreo) de objetos astronómicos completos mediante `astro/scripts/generate.py`.
- Capacidad de completar (imputar) modalidades faltantes a partir de las disponibles, gracias al modelado conjunto autoregresivo.
- Regresión y modelado probabilístico de escalares de catálogo (redshift, fotometría).
- Representación de parches continuos con normalizing flows, sin tokenización discreta de valores reales.
- No se declaran capacidades de texto natural, tool calling, agentes o multilingüe (no disponibles).
- No se declara soporte de razonamiento de varios pasos ni modo thinking.

## Casos de uso

- Estimación y muestreo de redshift a partir de fotometría: el modelo modela `val/Z_loss`, `val/sdss_Z_loss` y `val/legacy_south_photometry_loss` de forma conjunta, por lo que puede condicionar la generación de un redshift a las bandas fotométricas disponible emulando la distribución de redshift de DESI y SDSS.
- Completado de espectros a partir de imagen: al estar intercaladas las modalidades img→espectro→escalar, es posible generar un espectro plausible condicionado a la imagen calibrada del objeto para inspección o búsqueda.
- Simulación de observaciones sintéticas para entrenamiento de clasificadores: muestrear objetos nuevos (imagen + espectro + escalares) para aumentar datos de un pipeline de selección morfológica o de tipos espectrales.
- Análisis de cobertura de Legacy Survey North/South y HSC: como el modelo separa explicitamente las modalidades y sus pérdidas, puede usarse para cuantificar la coherencia entre bandas calibradas y detectar objetos con anomalías de color o brillo.
- Selección de candidatos en estudios de galaxias: el modelo puede puntuar la verosimilitud de las observaciones de un objeto dado (`val/galaxies_loss`) y priorizar objetos atípicos para inspección visual en `galaxies-with-hats`.
- Benchmarking interno de pipelines de reducción y calibración: comparar las métricas de pérdida del modelo frente a la verosimilitud de datos calibrados para detectar sesgos en las bandas de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta pérdidas de validación en un panel fijo de 1.024 objetos apartados (con 128 posiciones reservadas para HSC), a continua 100.000:

| Metrica | Valor (step 100.000) |
|---|---|
| `val/image_family_loss` | -0,0710 nats/dim |
| `val/galaxies_loss` | -94,7 por token de 48 dims (-1,97 nats/dim) |
| `val/legacy_north_r_loss` | -92,7 |
| `val/hsc_r_loss` | -22,1 |
| `val/spectrum_family_loss` | -0,708 nats/dim |
| `val/spectra_loss` (DESI DR1) | -42,6 |
| `val/sdss_spectra_loss` (SDSS DR17) | -72,8 |
| `val/scalar_family_loss` | -4,06 |
| `val/Z_loss` (DESI) | -3,80 |
| `val/sdss_Z_loss` | -3,27 |
| `val/gwh_redshift_loss` | -3,12 |
| `val/photometry_loss` | -3,55 |
| `val/legacy_south_photometry_loss` | -4,20 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 237,40 M de parámetros totales en bfloat16, el peso ronda los 453 MB por checkpoint; sumando activaciones y flujos, es cómodo en una GPU con ≥8 GB de VRAM en fp16/bf16.
- GPU recomendadas: A100-40GB (entrenamiento, 64 GPU en Perlmutter), H100; para inferencia local bastan RTX 3090 o RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 con 8 GB o superior en bf16, y en configuraciones menores si se aplica cuantización (no se publican recetas de cuantización).
- Opciones de despliegue: integración con `transformers` mediante `AutoModel.from_pretrained` (paquete `astropt3` del repositorio UniverseTBD/astroPT3 en el commit `80a4a63`), más `astro/scripts/generate.py` con la configuración `astro/configs/nanotron/astropt3-190m.yaml`. No se declaran soporte para vLLM, llama.cpp, Ollama ni TGI (los tags del Hub incluyen `endpoints_compatible`, que indica compatibilidad con endpoints de inferencia).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroPTv3 190M | 237,40 M totales (188,96 M backbone) | No disponible | 55 (imagen, espectro, escalares) | CC-BY-SA-4.0 | Hugging Face, checkpoints Pythia |
| AstroPTv3 (otras escalas) | No disponible en la informacion proporcionada | No disponible | 55 | CC-BY-SA-4.0 | No disponible |
| Otros modelos astronómicos multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables del mismo tamaño o categoría con datos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No se han documentado sesgos; la formulación probabilística con mezclas gaussianas puede sobrerrepresentar las regiones del espacio de observaciones más frecuentes en el dataset del Multimodal Universe.
- Riesgo de alucinación: los normalizing flows y cabezas de mezcla pueden generar objetos sintéticos verosímiles estadísticamente pero no correspondientes a observaciones reales; cualquier muestra debe etiquetarse como sintética.
- No hay información sobre rendimiento en idiomas (no aplica) ni sobre longitud de contexto, por lo que no se puede garantizar el manejo de objetos con un número arbitrario de modalidades intercaladas.
- La licencia CC-BY-SA-4.0 exige atribución y compartir derivados bajo la misma licencia, lo que puede ser limitante en un producto comercial cerrado.
- Los checkpoints anteriores al paso 100.000 son instantáneas en mitad de la agenda, no ejecuciones más cortas convergidas: no deben interpretarse como modelos más pequeños o más rápidos con calidad equivalente.
- El panel de validación es de 1.024 objetos y las pérdidas negativas reportadas no son directamente comparables con benchmarks de tareas externas.
- El tamaño del repositorio (52,2 GB) se debe a los 110 checkpoints; descargar la rama `main` o una revisión concreta evita cargar todo el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astropt/astropt3-190m
- Repositorio de código: https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1
- Proyecto UniverseTBD: https://universetbd.org
- Discord del proyecto: https://discord.gg/MNEVegvfJq
