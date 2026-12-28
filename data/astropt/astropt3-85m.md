# astropt/astropt3-85m

## Resumen

AstroPTv3 85M es un "large observation model" multimodal especializado en astronomía, desarrollado por el proyecto abierto UniverseTBD (astrópodos y etiqueta `astropt`). Es un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico, modelando los tokens continuos mediante flujos normalizadores JetFormer por modalidad y cabezas de mezcla gaussiana.

El modelo cuenta con 107,51 millones de parámetros totales (85,08 M en el backbone y el resto en flujos, codificadores y embeddings de modalidad) y cubre 55 modalidades simultáneas: 12 bandas de imagen calibradas (Legacy Survey North DR11, Legacy Survey South DR10 y HSC PDR3), una imagen RGB de visualización, dos familias de espectros (DESI DR1 y SDSS DR17) y 40 escalares de catálogo. Fue entrenado durante 100.000 pasos con 209,72B de tokens en bruto (45,28B de tokens frescos no-padding) en 32 GPU A100-40GB.

Su relevancia radica en que propugna un enfoque unificado de aprendizaje autoregresivo sobre observaciones astronómicas heterogéneas en lugar de modelos específicos por tarea, y publica toda la escalera de 110 checkpoints intermedios según el calendario de Pythia, lo que permite estudiar el comportamiento del modelo durante el entrenamiento y reutilizar snapshots pre-cooldown. La licencia CC-BY-SA-4.0 permite uso comercial con condiciones de atribución y compartición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo con flujos normalizadores JetFormer por modalidad y cabezas de mezcla gaussiana |
| Parámetros totales | 107.509.120 (85.078.528 backbone + 20.226.432 flujos + 2.204.160 encoders/decoders/embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint en bfloat16; no se publica soporte de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Safetensors (bfloat16, 205 MB por checkpoint) |

## Arquitectura y entrenamiento

El backbone presentado es un transformer decoder-only de 12 capas, dimensión oculta 512, 4 cabezas de consulta y 2 de clave/valor (GQA 2:1 con `head_dim=128`), FFN intermedio de 4096 (8×) y sin RoPE (NoPE) en cada cuarta capa. Sobre esta arquitectura se montan codificadores y decodificadores por modalidad más flujos JetFormer por modalidad (oculta 128, profundidad 4, 8 pasos, 8 cabezas) y cabezas de mezcla gaussiana para modelar tokens continuos. El backbone inicializa con pesos del rango de 85 M dentro de la escalera de escalado de AstroPTv3 a 100k pasos.

El entrenamiento cubre 55 modalidades con el recetario Multimodal Universe de doble anclaje: 12 bandas calibradas LSN DR11 (`g,r,z`), LSS DR10 (`g,r,i,z`) y HSC PDR3 (`g,r,i,z,y`), una imagen RGB `galaxies-with-hats` (FITS-aligned, `pre_flow_noise_max=0.20`), espectros DESI DR1 y SDSS DR17 (parches de 64 bins) y 40 escalares de 7 catálogos (`min_catalogs=3`). El entrenamiento consumió 100.000 pasos en 32 A100-40GB (NERSC Perlmutter, 27,1 h), lote global de 512 × 4096 = 2.097.152 tokens/paso, con AdamW (β₁=0,9, β₂=0,95, wd=0,1, grad clip 1,0), LR pico 6e-4, calentamiento lineal de 2k pasos, fase constante hasta 80k y decaimiento WSD lineal a 0 en 20k, semilla 42 y ruido latente 0,1 → 0,0.

## Capacidades

- Generación autorregresiva multimodal sobre observaciones astronómicas: imágenes (bandas de imagen y RGB), espectros y escalares de catálogo en una misma secuencia.
- Modelado condicional y no condicional de observaciones: muestreo de imágenes, espectros y valores de catálogo de un objeto.
- Predicción y reconstrucción de escalares astrofísicos: redshift `Z` (DESI/SDSS), `gwh_redshift` y fotometría de Legacy South, entre otros.
- Modelado de familias de modalidad mediante flujos JetFormer y mezclas gaussianas por modalidad.
- Interoperabilidad con `transformers` (clases Auto de AstroPT3 registradas por el paquete `astropt3`).
- Acceso a 110 checkpoints intermedios (calendario Pythia: pasos 1, 2, 4, ..., 512 y cada 1k hasta 100k) mediante revisiones de Hub.
- Capacidades multilingües: no aplica / no disponible (modelo de dominio astronómico, sin texto natural documentado).
- Tool calling / function calling: no documentado.
- Modos de agente o razonamiento multi-paso: no documentado.

## Casos de uso

- Caracterización unificada de objetos astronómicos: dado un objeto con bandas de imagen de Legacy Survey o HSC, el modelo puede generar su espectro y valores de catálogo condicionados en una sola pasada, por ejemplo para predecir redshift (`Z`) antes de disponer de DESI o SDSS.
- Contexto físico de objetos multibanda: al intercalar las 12 bandas calibradas (LSN DR11, LSS DR10, HSC PDR3) con el RGB `galaxies-with-hats`, el modelo puede reconstruir bandas faltantes o generar renders condicionados a las bandas existentes en `96×96`.
- Líneas base para búsqueda de anomalías: al generar muestras condicionales de imágenes y espectros de galaxias, puede compararse la discrepancia entre observación y muestra generada para detectar objetos raros o mal etiquetados.
- Estudio del escalado en astronomía: los 110 checkpoints intermedios permiten trazar curvas de pérdida por familia de modalidad (imagen, espectro, escalar) frente a tokens frescos, útil para analizar dinámicas de aprendizaje en modelos de observación.
- Investigación sobre transferencia multimodal astronómica: al exponer el estado del backbone de 85 M, sirve como inicialización o referencia para experimentos de ajuste fino sobre fines astronómicos concretos (clasificación de galaxias, estimación de redshift).
- Evaluación de flujos normalizadores en datos continuos: la combinación de flujos JetFormer y mezclas gaussianas en un transformer autoregresivo permite validar enfoques de modelado de densidad en datos físicos de alta dimensión sin discretización.
- Demos y validaciones de infraestructura de modelos científicos: el script `astro/scripts/generate.py` y el paquete `astropt3` permiten ejecutar muestreo condicional o incondicional con un checkpoint local para pruebas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no figuran evaluaciones tipo MMLU, HumanEval o GSM8K, que no son aplicables a este modelo). Los datos disponibles son pérdidas de validación sobre un panel fijo de 1.024 objetos retenidos:

| Métrica de validación (paso 100.000) | Valor |
|---|---|
| `val/image_family_loss` | -0,0566 nats/dim |
| `val/galaxies_loss` | -91,4 por token de 48-dim (-1,90 nats/dim) |
| `val/legacy_north_r_loss` | -89,0 |
| `val/hsc_r_loss` | -22,0 |
| `val/spectrum_family_loss` | -0,706 nats/dim |
| `val/spectra_loss` (DESI DR1) | -42,5 |
| `val/sdss_spectra_loss` (SDSS DR17) | -72,2 |
| `val/scalar_family_loss` | -3,91 |
| `val/Z_loss` (DESI) | -2,73 |
| `val/sdss_Z_loss` | -2,93 |
| `val/gwh_redshift_loss` | -3,17 |
| `val/photometry_loss` | -3,36 |
| `val/legacy_south_photometry_loss` | -4,07 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 205 MB y los pesos totales suman 107,51 M de parámetros, por lo que la inferencia base requiere del orden de 0,5-1,5 GB de VRAM incluyendo buffers del codificador, flujos JetFormer (8 pasos) y activaciones de imágenes `96×96`; no se publican cifras concretas de memoria.
- GPU recomendadas: el entrenamiento se realizó en 32× A100-40GB (NERSC Perlmutter); para inferencia basta con cualquier GPU NVIDIA reciente con soporte bfloat16.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, incluso tarjetas de gama media), aunque la estimación exacta no está publicada.
- Opciones de despliegue: `transformers` con el paquete `astropt3` (instalación desde `UniverseTBD/astroPT3` en el commit `80a4a63`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de texto y requiere encoders/decoders y flujos personalizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (modelos de observación astronómica multimodal). No disponible.

## Limitaciones y advertencias

- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribución, indicar cambios y que las obras derivadas se compartan bajo la misma licencia (copyleft).
- Es un modelo de dominio astronómico: genera secuencias de observaciones (imágenes, espectros, escalares) y no texto natural, por lo que no es apto para tareas de lenguaje general.
- Los datos de validación proceden de un panel fijo de 1.024 objetos con sesgo inherente al recetario Multimodal Universe (doble anclaje con peso 2:3 North:South y ponderación de catálogos); no se documenta rendimiento fuera de ese panel.
- Riesgo de alucinación: al ser un modelo generativo autoregresivo de densidad, las muestras generadas pueden ser físicamente plausibles pero no corresponder a objetos reales; no debe usarse como sustituto de una medida astrofísica.
- Los checkpoints intermedios son instantáneas a mitad del calendario (no ejecuciones convergidas de menos pasos), por lo que su rendimiento puede ser sustancialmente menor que el del checkpoint final `step100000`.
- No se documentan idiomas soportados ni especificaciones de longitud de contexto, cuantización o throughput, lo que complica la planificación de despliegues en producción.
- El cálculo requiere tanto el código `astropt3` como los pesos; la instalación depende de un commit concreto (`80a4a63`) y de `nanotron` (`5499d0a`).

## Enlaces

- [Hugging Face: astropt/astropt3-85m](https://huggingface.co/astropt/astropt3-85m)
- [Repositorio de código UniverseTBD/astroPT3 (commit 80a4a63)](https://github.com/UniverseTBD/astroPT3/tree/80a4a63f2a5b63fb39210f9e5e9216ef79061da1)
- [Instalación del paquete astropt3](https://github.com/UniverseTBD/astroPT3.git@80a4a63f2a5b63fb39210f9e5e9216ef79061da1#subdirectory=astro)
- [Web del proyecto UniverseTBD](https://universetbd.org)
- [Discord de UniverseTBD](https://discord.gg/MNEVegvfJq)
