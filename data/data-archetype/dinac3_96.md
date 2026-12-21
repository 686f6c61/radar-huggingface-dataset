# data-archetype/dinac3_96

## Resumen

`dinac3_96` es un autoencoder semántico de 96 canales y stride 16 diseñado para difusión latente, desarrollado por data-archetype y fuertemente inspirado en semantic_vae. Su función es comprimir imágenes a un espacio latente determinista que pueda alimentar modelos de difusión o flow matching aguas abajo, manteniendo al mismo tiempo alta fidelidad de reconstrucción y coherencia semántica.

La versión 3.0 conserva el encoder DINOv3 ViT-B/16 congelado con proyección lineal a 96 canales (32 canales semánticos y 64 de reconstrucción) de las versiones 1.0 a 2.0, pero sustituye el decodificador por defecto por un decodificador Flow-Matching de 128,53 M de parámetros destilado con eDMD a 4 pasos Euler sin guiado. En el mismo repositorio se distribuyen también el decodificador FM sin destilar (31 NFE con CFG 1,5) y el decodificador determinista heredado de la versión 2.0, mediante ficheros safetensors separados.

Su relevancia actual radica en que demuestra que un decodificador generativo destilado a muy pocos pasos puede competir en FID con decodificadores deterministas de un solo paso, manteniendo compatibilidad byte a byte con los latentes existentes y con los modelos de difusión ya entrenados sobre ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder semántico: encoder DINOv3 ViT-B/16 congelado + proyección lineal a 96 canales (stride 16); decodificador Flow-Matching con tronco DiT 8 × 1024, 12 register tokens y up-path convolucional SwiGLU |
| Parametros totales | Decodificador v3: 128,53 M; parámetros del encoder no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (se menciona ejecución nativa en bf16 para el modelo comparable) |
| Idiomas soportados | No disponibles (modelo de imagen) |
| Licencia | dinov3-license (other) |
| Formato de pesos | safetensors (ficheros separados: `encoder.safetensors`, `decoder_v3.safetensors`, `decoder_v3_undistilled.safetensors`, `decoder_v2_legacy.safetensors`) |

## Arquitectura y entrenamiento

El encoder es un DINOv3 ViT-B/16 congelado detrás de un patch embedding entrenable; sus 12 bloques se estandarizan y se proyectan linealmente a 96 canales con stride 16. El latente resultante es determinista, sin ruido posterior, y se divide en 32 canales semánticos y 64 canales de reconstrucción. Esta parte permanece idéntica desde la versión 1.0.

El decodificador v3 es un modelo Flow-Matching de 128,53 M de parámetros con tronco DiT de 8 bloques y dimensión 1024, 12 register tokens, arquitectura residual Block AttnRes con modulación temporal (procedente de PrismFlow 2B) y un up-path convolucional SwiGLU condicionado a resolución completa. Se entrenó con error cuadrático medio de velocidad puro de flow matching y se destiló mediante eDMD de copia completa a 4 pasos Euler sin guiado, partiendo de ruido 0,5× con `logsnr_shift = +1.0`. El decodificador sin destilar usa 16 pasos DPM++ 2M con CFG 1,5 y `guidance_t_max = 0.99`. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Codificación de imágenes a un latente determinista de 96 canales con stride 16, compatible con modelos de difusión latente y flow matching.
- Reconstrucción de imágenes mediante tres decodificadores intercambiables: v3 destilado (4 pasos Euler), v3 sin destilar (31 NFE) y legacy v2 determinista (1 paso).
- Modo solo encoder (`decoder="none"`) para codificar datasets o alimentar captioners de latentes.
- Separación explícita entre canales semánticos (32) y de reconstrucción (64) en el latente.
- Soporte de PyTorch, incluido MPS desde la versión 1.51.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un componente de visión.

## Casos de uso

- Entrenamiento de modelos de difusión latente sobre ImageNet u otros datasets: el latente de 96 canales y stride 16 reduce la resolución espacial 16× y se ha validado con un DiT condicional de unos 190 M de parámetros entrenado 100k pasos con batch 256 sobre ImageNet-1k.
- Compresión de datasets de imágenes para almacenamiento o transmisión: el modo solo encoder permite codificar grandes colecciones a latentes deterministas que se decodifican después con el decodificador elegido.
- Reconstrucción de alta fidelidad en pipelines de edición: el decodificador legacy v2 ofrece el mejor equilibrio en métricas de reconstrucción (rFID 0,74, LPIPS-VGG 0,071) con un solo paso.
- Generación rápida en producción: el decodificador v3 destilado a 4 pasos Euler sin guiado reduce el coste de decodificación frente a los 31 NFE del modelo sin destilar, con rFID 1,55 y PSNR 28,9.
- Investigación en destilación de decodificadores generativos: el repositorio incluye simultáneamente versiones destilada, sin destilar y determinista sobre el mismo latente, lo que permite comparar metodologías de forma controlada.
- Alimentar captioners de latentes o modelos aguas abajo que consuman el espacio latente de 96 canales sin necesidad de reentrenar el encoder.
- Evaluación comparativa frente a semantic_vae en benchmarks de generación y reconstrucción sobre ImageNet a resoluciones mixtas de 256 y 384 píxeles.

## Benchmarks y rendimiento

Generación (latente idéntico en todas las versiones, decodificado con el decodificador 1.0; DiT condicional de ~190 M, 10.000 muestras frente a 810.000 imágenes reales de ImageNet a resoluciones mixtas; menor es mejor):

| Modelo | FID | MIND | Monge-DINO |
|---|---:|---:|---:|
| `dinac3_96` | 9,04 | 8,29 | 10,92 |
| `semantic_vae` | 10,02 | 7,42 | 15,94 |

Reconstrucción (10.000 imágenes de ImageNet, 9 a 256 px y 1 a 384 px por clase):

| Modelo | rFID | rMIND | rMonge-DINOv3-B | PSNR medio | SSIM | LPIPS-VGG | LPIPS-Alex |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dinac3_96` 3.0 (`v3`, 4 pasos) | 1,55 | 0,83 | 3,68 | 28,9 | 0,854 | 0,098 | 0,036 |
| `dinac3_96` 3.0 (`v3_undistilled`, 31 NFE) | 1,54 | 0,81 | 5,50 | 29,5 | 0,868 | 0,089 | 0,032 |
| `dinac3_96` 2.0 (`legacy_v2`) | 0,74 | 0,18 | 0,67 | 29,5 | 0,864 | 0,071 | 0,029 |
| `dinac3_96` 1.5 | 0,82 | 0,21 | 1,20 | 29,0 | 0,850 | 0,078 | 0,031 |
| `dinac3_96` 1.0 | 0,82 | 0,18 | 1,38 | 28,8 | 0,840 | 0,092 | 0,033 |
| `semantic_vae` | 2,24 | 0,96 | 6,71 | 25,7 | 0,734 | 0,163 | 0,063 |

Advertencia del autor: Monge-DINO y rMonge-DINOv3-B usan características de DINOv3-B, la misma red cuyas características el decodificador heredado fue entrenado para igualar, por lo que no son métricas independientes de esa pérdida de entrenamiento; FID y MIND, sobre características Inception, sí lo son.

## Requisitos de hardware

- Tamaño del repositorio: 1,9 GB (incluye encoder y los tres decodificadores en safetensors separados).
- VRAM estimada: no disponible de forma explícita; con decodificador de 128,53 M de parámetros y pesos en bf16, el decodificador ocupa aproximadamente unos 0,26 GB, y el encoder DINOv3 ViT-B/16 una fracción adicional del total del repositorio.
- GPU recomendadas: no disponibles; el modelo soporta PyTorch MPS desde la versión 1.51, lo que indica compatibilidad con Apple Silicon.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos; no se especifican modelos concretos de GPU.
- Opciones de despliegue: PyTorch (`from_pretrained(..., decoder=...)`), con descarga selectiva del encoder y del decodificador elegido.
- Latencia y throughput: no disponibles; se conoce el coste en pasos de decodificación (4 pasos Euler para v3, 31 NFE para v3 sin destilar, 1 paso para legacy v2).

## Comparativa con modelos similares

| Modelo | Parámetros | Latente | Decodificador | Licencia | FID (generación) | rFID (reconstrucción) |
|---|---|---|---|---|---|---|
| `dinac3_96` 3.0 | Decodificador 128,53 M; encoder no disponible | 96 canales, stride 16, determinista | FM destilado 4 pasos (también 31 NFE y 1 paso) | dinov3-license | 9,04 | 1,55 (v3) / 0,74 (legacy_v2) |
| `semantic_vae` | No disponible | No disponible | No disponible | No disponible | 10,02 | 2,24 |
| `dinac3_96` 2.0 | No disponible | 96 canales, stride 16, determinista | Determinista 1 paso | dinov3-license | No disponible | 0,74 |

## Limitaciones y advertencias

- La licencia es `dinov3-license` (other), heredada del modelo base DINOv3; es necesario revisar el fichero LICENSE-DINOV3.md antes de cualquier uso comercial.
- El decodificador v3 destilado empeora las métricas de reconstrucción frente al legacy v2 (rFID 1,55 frente a 0,74; LPIPS-VGG 0,098 frente a 0,071) a cambio de ser un decodificador generativo de 4 pasos; la elección depende del caso de uso.
- Monge-DINO y rMonge-DINOv3-B no son métricas independientes del entrenamiento del decodificador heredado, según advierte el propio autor.
- El modelo es exclusivamente de imagen: no soporta texto, tool calling ni agentes.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas ni cuantizaciones.
- El decodificador v3 parte de ruido 0,5×, por lo que la reconstrucción no es determinista; para aplicaciones que requieran determinismo exacto debe usarse `legacy_v2`.
- Los latentes son compatibles byte a byte entre versiones, pero cualquier cambio futuro del encoder invalidaría los modelos de difusión entrenados sobre el latente actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/data-archetype/dinac3_96
- Licencia DINOv3: https://huggingface.co/data-archetype/dinac3_96/blob/main/LICENSE-DINOV3.md
- Informe técnico v3.0: TECHNICAL_REPORT.md (en el repositorio del modelo)
- Informe técnico del encoder y decodificador heredado (v1.0–v2.0): TECH_REPORT_ENCOD_AND_LEGACY_DEC.md (en el repositorio del modelo)
- Galería de reconstrucción: https://huggingface.co/spaces/data-archetype/dinac3-results
- Informe técnico de PrismFlow 2B: https://huggingface.co/data-archetype/prismflow_2b_research_preview/blob/main/TECHNICAL_REPORT.md
- Modelo base en timm: timm/vit_base_patch16_dinov3.lvd1689m
- Artículos referenciados en las etiquetas: arXiv:2508.10104 y arXiv:2606.02572
