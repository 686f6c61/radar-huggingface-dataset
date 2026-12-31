# astropt/astropt3-450m

## Resumen

AstroPTv3 450M es un modelo multimodal de tipo "large observation model" para astronomía, desarrollado por el proyecto abierto UniverseTBD (publicado bajo el espacio de nombres `astropt` en Hugging Face). Se trata de un transformer decoder-only entrenado de forma autorregresiva sobre secuencias intercaladas de imágenes, espectros y valores escalares de catálogo pertenecientes al mismo objeto astronómico, lo que permite modelar conjuntamente observaciones heterogéneas de galaxias y estrellas.

La versión publicada corresponde al escalón de 450M de la escalera de escalado AstroPTv3, entrenada durante 100.000 pasos sobre la receta Multimodal Universe de 55 modalidades (12 bandas fotométricas calibradas, 1 imagen RGB de visualización, 2 espectros y 40 escalares de catálogo). Con 537,59M de parámetros totales (453,28M en el backbone y 78,86M en los flujos normalizadores JetFormer por modalidad), el modelo aprende una representación compartida de observaciones astronómicas que habilita generación condicional cruzada entre modalidades.

Su relevancia actual radica en que demuestra que un backbone de tipo LLM puede entrenarse de forma autorregresiva sobre datos astronómicos reales de gran escala (209,72B tokens brutos, 46,55B tokens frescos no de relleno) y producir predicciones zero-shot creíbles, por ejemplo espectros a partir de imágenes o imágenes a partir de espectros. La publicación de 110 checkpoints intermedios con schedule estilo Pythia facilita estudiar la dinámica de entrenamiento y reutilizar snapshots concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con flujos normalizadores JetFormer por modalidad y cabezas de mezcla gaussiana |
| Parametros totales | 537.593.216 (backbone 453.280.768 + flujos 78.855.552 + encoders/decoders/embeddings 5.456.896) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | No disponible (modelo multimodal astronómico, sin modalidad de texto natural) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bfloat16, 1.03 GB por checkpoint) |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only de 453,28M de parámetros con 16 capas, dimensión oculta 1024, 8 cabezas de query y 4 de KV (GQA 2:1, `head_dim=128`), tamaño intermedio 8192 (FFN 8×) y NoPE cada 4 capas. Sobre él se añaden flujos normalizadores JetFormer específicos por modalidad (78,86M de parámetros: dimensión oculta 256, profundidad 4, 8 pasos, 8 cabezas) y cabezas de mezcla gaussiana, que permiten modelar tokens continuos (píxeles, flujo espectral, escalares) en lugar de tokens discretos. Los encoders, decoders y embeddings de cajas y posición suman 5,46M adicionales.

El entrenamiento cubre 100.000 pasos en 34,6 horas sobre 64 GPU A100-40GB en NERSC Perlmutter, con batch global de 512 × 4096 = 2.097.152 tokens por paso. Se consumieron 46,55B tokens frescos no de relleno (83,53M objetos muestreados), 185,18B tokens no de relleno con 88,30% de empaquetado y 4× eco, y 209,72B tokens brutos incluyendo relleno. El optimizador es AdamW (β₁=0,9, β₂=0,95, weight decay 0,1, grad clip 1,0), con LR pico 2e-4, warmup lineal de 2k pasos, tramo constante hasta 80k y decaimiento lineal WSD de 20k pasos hasta 0,0, semilla 42 y ruido latente de 0,1 a 0,0.

Las 55 modalidades incluyen 12 bandas de imagen calibradas (Legacy Survey North DR11 en g, r, z; Legacy Survey South DR10 en g, r, i, z; HSC PDR3 en g, r, i, z, y; parches 8×8 sobre 96×96 con peso de anclaje 2:3 Norte:Sur), 1 RGB de visualización (parches 4×4×3 sobre 96×96, orientación alineada con FITS, `pre_flow_noise_max=0,20`), 2 espectros (DESI DR1 y SDSS DR17, parches de 64 bins) y 40 escalares de catálogo (7 catálogos, `min_catalogs=3`).

## Capacidades

- Modelado conjunto de imágenes astronómicas (12 bandas calibradas más RGB), espectros (DESI DR1, SDSS DR17) y escalares de catálogo (40 escalares en 7 catálogos).
- Generación autorregresiva condicional entre modalidades: imágenes a partir de espectros, espectros a partir de imágenes y generación incondicional.
- Predicción zero-shot evaluada en galaxias de validación retenidas (panel fijo de 1.024 objetos, con 128 slots HSC reservados).
- Generación estocástica con temperatura: la model card reporta 4 muestras por panel a temperatura 1,0 para dos galaxias retenidas.
- Modelado de incertidumbre mediante flujos normalizadores JetFormer y cabezas de mezcla gaussiana, no solo predicción puntual.
- Uso mediante `AutoModel.from_pretrained` de `transformers` tras registrar las clases Auto de AstroPT3 (`import astropt3`).
- Acceso a 110 checkpoints intermedios con schedule Pythia vía revisiones de Hub (`step000001` a `step100000`).
- No se documentan capacidades de texto natural, tool calling, agentes, visión genérica ni multilingüismo.

## Casos de uso

- Generación de espectros a partir de imágenes: dado el RGB o bandas de un objeto, el modelo puede muestrear espectros sintéticos DESI/SDSS; útil como augmentación de datos para pipelines de clasificación espectral o para comprobar coherencia física entre fotometría y espectro observado.
- Generación de imágenes a partir de espectros: estimación zero-shot de bandas fotométricas y RGB rojo a partir de un espectro; sirve para validar correlaciones cruzadas y para construcción de catálogos simulados.
- Imputación de bandas fotométricas faltantes: al intercalar modalidades del mismo objeto, el backbone puede condicionar una banda ausente (por ejemplo HSC y) sobre las demás bandas y los escalares disponibles, aplicable a catálogos con cobertura no uniforme.
- Modelado de redshift y propiedades de galaxia desde escalares: los 40 escalares de catálogo incluyen redshift, fotometría y redshift de GWH; el modelo puede usarse como prior generativo o como extractor de representación para tareas descendentes de regresión o clasificación.
- Detección de anomalías y coherencia entre modalidades: evaluar la pérdida de validación de un objeto real frente a la distribución aprendida permite señalar observaciones atípicas (errores de calibración, contaminación de estrellas, artefactos).
- Aprendizaje por transferencia y fine-tuning: las representaciones del backbone de 450M pueden inicializar modelos más pequeños para tareas supervisadas de astronomía, especialmente si se dispone de pocas etiquetas por clase.
- Estudio de la dinámica de entrenamiento: los 110 checkpoints intermedios con schedule Pythia permiten analizar cómo emerge la capacidad de traducción entre modalidades o hacer destilación desde snapshots concretos.
- Generación de catálogos sintéticos: el modelo puede muestrear objetos completos (imágenes, espectros y escalares coherentes) para aumentar conjuntos de datos de calibración o entrenar pipelines de detección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de validación en el panel fijo de 1.024 objetos para el step 100.000:

| Metrica de validacion | Valor |
|---|---|
| val/image_family_loss | -0,0704 nats/dim |
| val/galaxies_loss | -93,5 por token de 48 dim / -1,95 nats/dim |
| val/legacy_north_r_loss | -93,0 |
| val/hsc_r_loss | -22,2 |
| val/spectrum_family_loss | -0,712 nats/dim |
| val/spectra_loss (DESI DR1) | -42,7 |
| val/sdss_spectra_loss (SDSS DR17) | -74,5 |
| val/scalar_family_loss | -4,07 |
| val/Z_loss (DESI) | -3,77 |
| val/sdss_Z_loss | -3,23 |
| val/gwh_redshift_loss | -3,20 |
| val/photometry_loss | -3,45 |
| val/legacy_south_photometry_loss | -4,24 |

No hay MMLU, HumanEval, GSM8K ni comparaciones numéricas con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 1,03 GB en bfloat16, por lo que la inferencia en precisión nativa cabe en menos de 2 GB de VRAM; se desconoce la VRAM adicional necesaria para buffers de atención y flujos JetFormer, así que no se puede dar una cifra exacta.
- Entrenamiento reportado: 64 × A100-40GB en NERSC Perlmutter para los 100.000 pasos completos (34,6 horas).
- GPU recomendadas para inferencia: cualquier GPU con más de 2 GB de VRAM debería bastar para pesos en bfloat16; no se documentan pruebas en GPU concretas más allá del cluster de entrenamiento.
- Cabe en GPU de consumo: por tamaño del checkpoint (1,03 GB), sí cabe en RTX 3060, RTX 3080, RTX 4090 y similares; el cuello de botella real es el código de ejecución (script de generación), no los pesos.
- Opciones de despliegue: la model card indica usar `transformers` con `AutoModel.from_pretrained` registrando las clases de AstroPT3 (`pip install "git+https://github.com/UniverseTBD/astroPT3.git@6b115d7#subdirectory=astro"`). Para muestreo condicional o incondicional hay que clonar el repo localmente con `huggingface_hub.snapshot_download` y usar `astro/scripts/generate.py --checkpoint <dir> --config-file astro/configs/nanotron/astropt3-450m.yaml`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AstroPTv3 450M (este modelo) | 537,59M totales (backbone 453,28M) | No disponible | CC-BY-SA-4.0 | Hugging Face, repo `astropt/astropt3-450m`, 110 checkpoints | Multimodal astronómico (55 modalidades), flujos JetFormer |
| AstroPTv3 15M | No disponible en la informacion proporcionada | No disponible | No disponible (probablemente misma familia, no confirmable) | Hugging Face, referenciado en la model card (`astropt/astropt3-15m`) | Escalón inferior de la misma escalera, usado como referencia de muestreo |
| Otros "large observation models" astronómicos | No disponible | No disponible | No disponible | No disponible | No se han encontrado comparables en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para construir una comparativa numérica con modelos de la misma categoría.

## Limitaciones y advertencias

- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir obras derivadas bajo la misma licencia, incluida la ShareAlike en caso de adaptación; es necesario revisar la compatibilidad si se integra en productos propietarios.
- El modelo no modela texto natural ni lenguaje: no es un asistente conversacional, no tiene soporte documentado de tool calling ni de agentes y no debe evaluarse frente a LLMs de propósito general.
- Sin datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K): la única evidencia cuantitativa son pérdidas de validación internas en un panel de 1.024 objetos; el rendimiento en tareas supervisadas concretas está por demostrar.
- Sesgos y cobertura de datos: el entrenamiento se apoya en Legacy Survey North DR11, Legacy Survey South DR10, HSC PDR3, DESI DR1, SDSS DR17 y 7 catálogos; el modelo refleja las distribuciones, selecciones y sesgos de esos surveys (por ejemplo, el peso de anclaje 2:3 Norte:Sur y el requisito `min_catalogs=3`).
- Riesgo de alucinación aplicado a datos científicos: las generaciones condicionales (espectro desde imagen o imagen desde espectro) son muestras del modelo, no observaciones; no deben tratarse como mediciones sin validación externa.
- Datos de idioma y contexto no publicados: la longitud de contexto efectiva del backbone no se indica en la model card, lo que limita la estimación de coste por objeto.
- Los checkpoints intermedios son snapshots a mitad del schedule (2k warmup, constante hasta 80k, decaimiento lineal 80k–100k), no ejecuciones convergidas de forma independiente; su uso requiere considerar la fase del schedule.
- No hay cuantizaciones publicadas (GGUF, int8, etc.) en la información disponible; desplegar en entornos con restricciones de memoria exigirá cuantizar por cuenta propia.
- Documentación y comunidad modestas: 34 descargas y 1 like en el momento de la consulta; no hay pipeline declarado en los metadatos del Hub.
- Reproducibilidad sujeta a versiones concretas de código: la model card fija commits (`UniverseTBD/astroPT3 @ 6b115d7` y `nanotron @ e124883`); cambios en versiones de la librería pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/astropt/astropt3-450m
- Modelo hermano 15M: https://huggingface.co/astropt/astropt3-15m
- Repositorio de código: https://github.com/UniverseTBD/astroPT3/tree/6b115d74201bd5f8c5ba998989c789f00caea032
- Sitio del proyecto UniverseTBD: https://universetbd.org
- Discord de UniverseTBD: https://discord.gg/MNEVegvfJq
- Referencia sobre el logo (deep lore): https://doi.org/10.4000/12m9y
