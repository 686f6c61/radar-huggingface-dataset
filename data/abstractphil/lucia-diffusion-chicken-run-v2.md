# AbstractPhil/lucia-diffusion-chicken-run-v2

## Resumen

`AbstractPhil/lucia-diffusion-chicken-run-v2` es un checkpoint de generacion de imagen a texto (text-to-image) de 706 millones de parametros basado en una arquitectura DiT de flujo rectificado (`UnifiedFlowDiT-706M`) denominada internamente `chicken-run-v2`, desarrollada por el usuario AbstractPhil. El modelo se distribuye bajo licencia Apache-2.0 y se apoya en un VAE heredado de FLUX.2 (`flux2-vae`), con inicializacion parcial desde `Qwen/Qwen3.5-2B` y `AbstractPhil/qwen3.5-2b-think-symbolic-image`.

El checkpoint publicado corresponde a la familia de 1024 px en su etapa `v2.1-r3` en la raiz del repositorio, mientras que el hito mas reciente completado, `stage_1024px_v21_r4_full_ft` (un ajuste fino completo de 3.600 pasos, 460.800 vistas nativas a 1024 px), queda archivado en subdirectorios a la espera de promocion. El modelo incorpora innovaciones tecnicas poco habituales en modelos de difusion: matrices SceneDoc promovidas al optimizador NorMuon, un adaptador LoRA ortogonal proyectado (`OP-LoRA`) fusionado en fp64, un conmutador de fuerza de razonamiento (`reasoning-strength-toggle`) y un modulo de control 3D (`imprint-3d`).

Su relevancia actual radica en que documenta de forma extremadamente detallada un pipeline de entrenamiento progresivo multi-resolucion (256 px -> 512 px -> 1024 px) con metricas espectrales y de evaluacion auditadas mediante un modelo externo (`Qwen/Qwen3.5-27B-FP8` Audit v2.3), lo que lo convierte en un caso de estudio reproducible para investigadores interesados en ajuste fino de DiT y control de deriva de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (Diffusion Transformer con flujo rectificado, rotary-find, hybrid-chordal) |
| Parametros totales | 706 millones (denominacion `UnifiedFlowDiT-706M`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se mencionan variantes `phema_g8` y `phema_g16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`custom_code`, requiere `trust_remote_code` en transformers) |

## Arquitectura y entrenamiento

El modelo emplea un Diffusion Transformer con formulacion de flujo rectificado (`rectified-flow`) y un VAE de FLUX.2 (`flux2-vae`) para el espacio latente. La arquitectura incluye elementos propietarios etiquetados como `rotary-find`, `hybrid-chordal`, `pentachoron`, `imprint-3d` (control 3D de personajes) y `reasoning-strength-toggle`. El checkpoint se inicializa a partir de ruido gaussiano en el preentrenamiento base (`AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain`) y toma inicializacion parcial de `Qwen/Qwen3.5-2B` y `AbstractPhil/qwen3.5-2b-think-symbolic-image`, ademas de apoyarse en `black-forest-labs/FLUX.2-klein-4B` como modelo base declarado.

El entrenamiento es progresivo por resolucion: 256 px, 512 px y 1024 px, seguido de un pulido de 8.000 pasos sin mascara a 1024 px (`v2.0`), ampliado con `v2.1-r1` (+3.800 pasos, 486.000 vistas), `v2.1-r3` (+10.000 pasos, 1,28 millones de vistas), `v2.1-r4` (fusion exacta en fp64 de `v2.1-r3` con un LoRA ortogonal proyectado de 2.400 pasos en `blocks_find_scene_3d`) y finalmente `stage_1024px_v21_r4_full_ft` (3.600 pasos, 460.800 vistas, lote efectivo 128, 3,74 s/paso, sin saltos no finitos). Este ultimo usa `triton_normuon_ns8_fp16` con `beta2=0.95`, `Triton-SAMuon-16`, cosine beta de Polar-SNR (0,880 -> 0,975), 26 matrices SceneDoc promovidas a NorMuon, un profesor de replay `R4` congelado (`replay=0.10`, 25 % de replay Core v2) y exclusion de 6.737 filas en cuarentena. No se menciona RLHF ni DPO; el ajuste se basa en flujo rectificado y optimizadores tipo Muon/SAMuon.

## Capacidades

- Generacion de imagen a texto (text-to-image) a 1024 px con soporte multi-aspecto.
- Control 3D de personajes mediante `imprint-3d` (categoria `3d_on` en la evaluacion, con ventaja frente a `3d_off`).
- Renderizado de manos y anatomia anime mejorado: 83,3 % de deteccion MediaPipe, 2/24 casos de manos derretidas y 1/24 de dedos defectuosos en la auditoria v2.3.
- Control de identidad etnica y tono de piel (`Race/Skin` puntuado en 0,9000).
- Manejo de categorias de nicho (`Niche` 0,6296), incluidas gafas (0,915) y cuernos/alas (0,900).
- Negativas desacopladas (puntuacion 0,8037) y composicion de escenas complejas (`large_composite` 0,983).
- Conmutador de fuerza de razonamiento (`reasoning-strength-toggle`) como capacidad especial etiquetada.
- Soporte de tool calling, function calling y modo agente: no disponible.
- Capacidades de vision de entrada o audio: no disponible (el pipeline es unicamente text-to-image).

## Casos de uso

- **Generacion de ilustracion de personajes con control 3D**: el modulo `imprint-3d` permite condicionar la postura y la geometria de personajes, adecuado para pipelines de videojuegos o animacion donde se requiere coherencia entre tomas.
- **Creacion de material para animacion anime**: el modelo puntua especificamente en manos y anatomia (83,3 % de deteccion MediaPipe), por lo que es util para generar bocetos y fotogramas clave en produccion de animacion.
- **Generacion de escenas complejas multi-entidad**: el rendimiento en `large_composite` (0,983) lo hace apto para ilustraciones de portada con varios sujetos y fondo detallado.
- **Prototipado de assets con diversidad controlada**: el control sobre etnia, tono de piel y categorias de nicho (gafas, cuernos, alas) permite generar lotes de personajes diversos para catalogos y estudios de concepto.
- **Investigacion reproducible en ajuste fino de DiT**: el repositorio archiva todos los estadios de entrenamiento, adaptadores LoRA y registros, util para reproducir recetas de NorMuon/SAMuon y estudiar la deriva de distribucion.
- **Evaluacion comparativa de modelos de difusion**: su documentacion exhaustiva de auditorias con `Qwen/Qwen3.5-27B-FP8` Audit v2.3 sirve como referencia metodologica para equipos que auditan modelos generativos.
- **Generacion de negativas y prompts con restricciones**: el rendimiento en `Decoupled Negatives` (0,8037) permite controlar exclusiones de contenido en prompts negativos.

## Benchmarks y rendimiento

Las metricas publicadas corresponden a una auditoria propia con `Qwen/Qwen3.5-27B-FP8` Audit v2.3 y a la evaluacion Core v2 con 256 muestras de holdout (Flow MSE y OPTICS), no a benchmarks estandar como MMLU o FID. Se presentan a continuacion tal como aparecen en la model card.

| Metrica | `stage_1024px_v21_r4_full_ft` | Comentario |
|---|---|---|
| Core v2 Flow MSE `3d_off` text | 0,661227 | Record (73,05 % de victorias, monotonicidad estricta) |
| Core v2 Flow MSE `3d_off` deep | 0,660749 | Record |
| Core v2 Flow MSE `3d_on` text | 0,654086 | Record (77,73 % de victorias) |
| Core v2 Flow MSE `3d_on` deep | 0,653225 | Record |
| `CF3 OPTICS` | -0,006833 | Record (99,61 %) |
| `CF5` Blind 3D Spine | r = 0,9231 | Correlacion |
| Hands | 0,6438 | Mejor puntuacion historica (+0,0896 vs R4) |
| 3D hands | 0,7437 | +0,300 vs R4 |
| MediaPipe detect | 83,3 % | 100/75/75 |
| Manos derretidas | 2/24 | Reduccion desde 5/24 |
| Dedos defectuosos | 1/24 | Reduccion desde 5/24 |
| Open palm | 1,000 | Barrido 3/3 |
| Race/Skin | 0,9000 | Empatado en el primer puesto |
| Niche | 0,6296 | Primer puesto |
| Glasses | 0,915 | Categoria de nicho |
| Horns/wings | 0,900 | Categoria de nicho |
| Decoupled Negatives | 0,8037 | Primer puesto |
| `S7b` | 0,7804 | Rebote de +0,2554 (desde 0,5250) |
| `S7b` plain_caption | 0,950 | Submetrica |
| `S7b` large_composite | 0,983 | Submetrica |

Metricas espectrales reportadas: `mean_block_erank = 630,38` (+0,73 vs R4), `last_block_erank = 638,45` (+1,34 vs R4), `patch_out_spectral_norm = 0,6376`, `mean_rel_dw_norm_vs_base = 0,0802`.

No se han publicado resultados en benchmarks estandar (FID, CLIPScore, GenEval, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita. El checkpoint `g8` archivado pesa 2,85 GB en safetensors, pero el repositorio completo ocupa 114,6 GB al incluir todos los estadios y adaptadores. No se especifica el consumo de VRAM en inferencia.
- **GPU recomendadas**: no disponible.
- **GPU de consumo**: no disponible; el tamano del checkpoint `g8` (2,85 GB) sugiere que podria caber en GPU de consumo, pero no hay confirmacion en la informacion proporcionada.
- **Opciones de despliegue**: libreria `transformers` con `custom_code` (requiere `trust_remote_code`). Integracion con vLLM, llama.cpp, Ollama o TGI: no disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

Comparacion con otros modelos de difusion de la misma categoria disponibles en Hugging Face:

| Modelo | Arquitectura / parametros | Contexto / resolucion | Licencia | Benchmark publicado |
|---|---|---|---|---|
| `AbstractPhil/lucia-diffusion-chicken-run-v2` | `UnifiedFlowDiT-706M` (flujo rectificado) | 1024 px multi-aspecto | Apache-2.0 | Auditoria core v2 / Audit v2.3 (ver tabla anterior) |
| `black-forest-labs/FLUX.2-klein-4B` (modelo base) | DiT | no disponible | FLUX (no confirmada en esta informacion) | no disponible |
| `Qwen/Qwen3.5-2B` (modelo base, LLM) | Transformer denso 2B | no disponible | no disponible | no disponible |
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain` | `UnifiedFlowDiT-706M` | 1024 px | Apache-2.0 | no disponible |

Nota: los modelos base declarados (`FLUX.2-klein-4B` y `Qwen/Qwen3.5-2B`) son componentes de inicializacion, no alternativas equivalentes; la informacion disponible no incluye otros modelos de difusion de 706M con los que comparar objetivamente.

## Limitaciones y advertencias

- **Modelo en promocion pendiente**: la raiz del repositorio sirve `v2.1-r3` mientras que el hito mas reciente (`stage_1024px_v21_r4_full_ft`) esta archivado; consumir la raiz puede no dar acceso a la version mas reciente.
- **Codigo personalizado**: requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del autor (etiqueta `custom_code`).
- **Dependencias fragiles**: la model card cita `triton_normuon_ns8_fp16`, `Triton-SAMuon-16` y entorno Triton especifico; puede requerir GPU NVIDIA y versiones concretas de CUDA/Triton.
- **Idiomas no declarados**: la ficha de Hugging Face indica `Idiomas: no disponibles`; el comportamiento con prompts en idiomas distintos del ingles no esta documentado.
- **Deriva de distribucion**: la propia card reconoce una deriva del 24,2 % en el prior de manos tras `R4`, reducida a 4,24 % en el ultimo estadio, lo que evidencia la dificultad de mantener el equilibrio entre categorias.
- **Riesgo de alucinacion visual**: como todo generador de imagen, puede producir artefactos anatomicos; queda evidencia de 2/24 manos derretidas y 1/24 dedos defectuosos incluso en el mejor estadio.
- **Repositorio muy grande (114,6 GB)**: la descarga completa incluye estadios historicos y adaptadores; para produccion conviene descargar solo el safetensors `g8` o `g16` especifico.
- **Licencia Apache-2.0**: permisiva para uso comercial, pero conviene verificar las licencias de los modelos base (`FLUX.2-klein-4B`, `Qwen/Qwen3.5-2B`) si se redistribuye en produccion.
- **Benchmarks no estandar**: las metricas publicadas proceden de un pipeline de auditoria propio; no son comparables directamente con FID, GenEval o CLIPScore.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2
- Checkpoint base preentrenado: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base simbolico: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Modelo base de difusion: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio de archivo completo (estadios, adaptadores, logs): https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2
- SHA-256 del checkpoint `g8`: `b4e9c5f1639e34bd5240796e9fb8e857bbadd36129da426377dcc1346677bdf8`
- SHA-256 del padre `R4 (OP-LoRA Merge)`: `f34846350321ebbd2496433f8f7243c29c40d4a46d6d58b80023d25c37647af6`
