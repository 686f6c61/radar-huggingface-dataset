# astropt/astropt3-450m

## Resumen

AstroPTv3 450M es un "large observation model" multimodal para astronomía desarrollado por el proyecto UniverseTBD (publicado bajo el identificador astropt). Es un transformer decoder-only de 537,59 M de parámetros totales (453,28 M de backbone) entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo procedentes de una misma fuente astronómica. Modela los tokens continuos mediante flujos normalizadores JetFormer por modalidad y cabezas de mezcla de gaussianas.

El modelo es el escalón de 450M de una escalera de escalado AstroPTv3 entrenada durante 100.000 pasos sobre la receta Multimodal Universe de 55 modalidades (12 bandas de imagen calibradas, 1 RGB de visualización, 2 espectros y 40 escalares de catálogo). Se entrenó con 209,72B de tokens brutos (185,18B no-padding, 46,55B frescos) en 64 GPU A100-40GB de NERSC Perlmutter durante 34,6 horas.

Su relevancia radica en que propone una arquitectura común capaz de consumir datos heterogéneos de observatorios reales (Legacy Survey, HSC, DESI, SDSS) en un único modelo generativo autorregresivo, lo que permite tareas de modelado condicional, imputación de modalidades faltantes y generación de observaciones sintéticas coherentes con las demás modalidades del objeto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con JetFormer normalising flows por modalidad y cabezas de mezcla de gaussianas |
| Parametros totales | 537.593.216 (backbone: 453.280.768; flows JetFormer: 78.855.552; encoders, decoders y embeddings: 5.456.896) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints publicados en bfloat16) |
| Idiomas soportados | No disponible (modelo especializado en datos astronómicos, no en texto natural) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16, ~1,03 GB por checkpoint) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 16 capas, dimensión oculta 1024, 8 cabezas de consulta y 4 de clave/valor (GQA 2:1, head_dim 128), tamaño intermedio 8192 (FFN 8x) y sin codificación posicional (NoPE) en cada cuarta capa. Los tokens continuos de cada modalidad se modelan con flujos normalizadores JetFormer dedicados (78,86 M de parámetros; dimensión oculta 256, profundidad 4, 8 pasos, 8 cabezas) y cabezas de mezcla de gaussianas. El modelo cubre 55 modalidades: 12 bandas de imagen calibradas de Legacy Survey North DR11 (g,r,z), Legacy Survey South DR10 (g,r,i,z) y HSC PDR3 (g,r,i,z,y) en parches 8x8 sobre 96x96; 1 RGB de visualización (galaxies-with-hats, parches 4x4x3 sobre 96x96); 2 espectros de DESI DR1 y SDSS DR17 en parches de 64 bins; y 40 escalares de catálogo de 7 catálogos.

El entrenamiento se realizó con AdamW (β1=0.9, β2=0.95, weight decay 0.1, grad clip 1.0), LR pico 2e-4 con 2k pasos de warmup lineal, fase constante hasta 80k y decaimiento WSD lineal hasta 0,0 en los últimos 20k, semilla 42 y ruido latente decayendo de 0,1 a 0,0. El batch global fue de 512 x 4096 = 2.097.152 tokens por paso. Se publican los 110 checkpoints intermedios según la agenda Pythia como ramas con prefijo de seis dígitos (`step000001`, ..., `step100000`).

## Capacidades

- Modelado generativo autorregresivo conjunto de imágenes, espectros y escalares astronómicos de un mismo objeto.
- Generación condicional: dado un subconjunto de modalidades (por ejemplo, bandas fotométricas), muestrear las restantes (espectros, redshifts, otros catálogos).
- Generación incondicional de observaciones sintéticas mediante `astro/scripts/generate.py` y la configuración `astro/configs/nanotron/astropt3-450m.yaml`.
- Modelado de densidades continuas por modalidad (flows JetFormer y mezclas gaussianas), útil para cálculo de verosimilitudes y detección de valores atípicos.
- Integración con el ecosistema transformadores de Hugging Face mediante `AutoModel.from_pretrained` una vez instalado el paquete `astropt3` desde el repositorio.
- Acceso a 110 checkpoints intermedios para estudios de dinámica de entrenamiento y abliteración.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni descubrimiento multimodal general fuera del dominio astronómico.

## Casos de uso

- Imputación de modalidades en catálogos astronómicos: dado un objeto con fotometría multi-banda, el modelo puede muestrear su espectro DESI o SDSS y el valor de redshift coherente con las bandas observadas, útil para priorizar objetivos antes de asignar tiempo de telescopio.
- Generación de observaciones sintéticas para calibración de pipelines: permite producir galaxias con distribución conjunta realista de imágenes, espectros y parámetros para validar algoritmos de detección, de estimación de redshift o de clasificación sin sesgos de conjuntos sintéticos independientes por modalidad.
- Estimación de verosimilitud para selección de objetos atípicos: al ser un modelo de densidad, la log-verosimilitud por modalidad (`image_family_loss`, `spectrum_family_loss`, `scalar_family_loss`) sirve para detectar objetos con combinaciones poco frecuentes de bandas, espectro y redshift.
- Estudio de correlaciones físicas entre modalidades: la generación condicional permite medir cuán bien la fotometría predice el espectro o el redshift, y cuantificar la información mutua implícita entre modalidades de la receta Multimodal Universe.
- Aumento de datos para aprendizaje auto-supervisado: los 110 checkpoints publicados permiten estudiar cómo evoluciona la representación interna a lo largo del entrenamiento y reutilizar las capas intermedias como extractor de características para tareas descendentes.
- Reproducción y análisis de escalado: al ser un escalón de una escalera de escalado con configuración y agenda explícitas, se emplea para estudiar leyes de escalado en modelos de observación y comparar el efecto de tamaño y pasos en las pérdidas de validación.
- Investigación de interpretabilidad en modelos científicos: los checkpoints intermedios con agenda Pythia facilitan análisis de formación de conceptos físicos (por ejemplo, temperatura, metalicidad, tipo morfológico) en representaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona únicamente pérdidas de validación sobre un panel fijo de 1.024 objetos held-out (paso 100.000):

| Metrica | Valor |
|---|---|
| val/image_family_loss | -0.0704 nats/dim |
| val/galaxies_loss | -93.5 por token de 48 dimensiones (-1.95 nats/dim) |
| val/legacy_north_r_loss | -93.0 |
| val/hsc_r_loss | -22.2 |
| val/spectrum_family_loss | -0.712 nats/dim |
| val/spectra_loss (DESI DR1) | -42.7 |
| val/sdss_spectra_loss (SDSS DR17) | -74.5 |
| val/scalar_family_loss | -4.07 |
| val/Z_loss (DESI) | -3.77 |
| val/sdss_Z_loss | -3.23 |
| val/gwh_redshift_loss | -3.20 |
| val/photometry_loss | -3.45 |
| val/legacy_south_photometry_loss | -4.24 |

## Requisitos de hardware

- El checkpoint en bfloat16 ocupa ~1,03 GB por checkpoint, de modo que la inferencia requiere en torno a 2-3 GB de VRAM para pesos y activaciones de contexto corto; el tamaño de contexto no está documentado, por lo que el pico de VRAM puede ser mayor con secuencias largas.
- Cabe holgadamente en GPU de consumo: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4060 Ti (16 GB). Incluso tarjetas de 8-12 GB deberían soportarlo en bfloat16.
- El entrenamiento se realizó en 64 A100-40GB de NERSC Perlmutter; la inferencia no necesita hardware de centro de datos.
- Opciones de despliegue documentadas: `transformers` (con el paquete `astropt3` instalado desde el repositorio) y el script `astro/scripts/generate.py` del repositorio UniverseTBD/astroPT3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (la arquitectura con flows JetFormer y cabezas de mezcla gaussiana no es estándar).
- Latencia y throughput estimados: no disponibles.
- El repositorio completo con los 110 checkpoints ocupa 118,3 GB, pero basta descargar la revisión concreta (`main` o una rama `stepXXXXXX`) para una sola inferencia.

## Comparativa con modelos similares

No se han documentado en la información proporcionada model cards ni métricas de modelos comparables de la misma familia o escalón. La comparativa cuantitativa con otros modelos astronómicos multimodales (ASTROMER, AstroCLIP, JEPA astronómicos u otros escalones de AstroPTv3) no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| astropt3-450m | 537.593.216 | No disponible | Solo pérdidas de validación (ver arriba) | CC-BY-SA-4.0 | Hub HF |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de dominio cerrado: entrenado sobre datos astronómicos de Legacy Survey, HSC, DESI y SDSS; no está pensado ni evaluado para texto natural ni para otras modalidades.
- Riesgo de alucinación: al ser un modelo generativo, las observaciones sintéticas pueden presentar combinaciones físicamente inverosímiles; deben validarse con criterios específicos del dominio antes de usarse en producción científica.
- Sesgos de catálogo: la receta exige `min_catalogs=3` y pondera 2:3 el ancla Legacy North vs Legacy South; esto puede introducir sesgos de selección hacia objetos que aparecen en múltiples catálogos y hacia determinadas regiones del cielo.
- Cobertura espectral limitada: solo dos espectros (DESI DR1 y SDSS DR17) en 64 bins, lo que acota la resolución y el rango de redshifts representados.
- Licencia CC-BY-SA-4.0: permite uso comercial pero impone atribución y share-alike, lo que puede afectar a productos derivados o pipelines propietarios.
- Idiomas: no disponible; no se documenta capacidad multilingüe (no aplica al ser modelo de datos científicos).
- Longitud de contexto y cuantizaciones no documentadas: hay que consultar el repositorio o el config de la carrera (`astro/configs/nanotron/astropt3-450m.yaml`) para desplegarlo en producción.
- Checkpoint intermedio: `main` equivale a `step100000` y la agenda de LR finaliza en decaimiento lineal hasta 0; cualquier rama intermedia es una instantánea a mitad de agenda, no un modelo convergido más pequeño.
- Requiere instalar código no estándar (`astropt3` desde el commit `6b115d7`) para registrar las clases `Auto` en transformers; las versiones futuras del repositorio pueden cambiar la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astropt/astropt3-450m
- Código fuente (commit entrenado): https://github.com/UniverseTBD/astroPT3/tree/6b115d74201bd5f8c5ba998989c789f00caea032
- Proyecto UniverseTBD: https://universetbd.org
- Discord del proyecto: https://discord.gg/MNEVegvfJq
- Repositorio `nanotron` (commit de referencia): https://github.com/huggingface/nanotron/tree/e124883
