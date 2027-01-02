# AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished

## Resumen

`AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished` es un modelo de generacion texto-a-imagen de tipo Diffusion Transformer (DiT) con flujo rectificado, denominado `UnifiedFlowDiT-706M`, publicado por el usuario AbstractPowered bajo licencia Apache 2.0. Es el segundo checkpoint de la familia `chicken-run-v2` a 1024 px y corresponde al estado pulido (`v2.1-r5`, `EP5 pHEMA g=16`) sobre el modelo de preentrenamiento progresivo de la misma familia.

El modelo combina un VAE de `black-forest-labs/FLUX.2-klein-4B` (latentes de 32 canales, parches 2x2 que producen tokens de 128 dimensiones) con un codificador de texto derivado de `Qwen/Qwen3.5-2B` mas un LoRA simbolico (`AbstractPhil/qwen3.5-2b-think-symbolic-image`) que proporciona condicionamiento de 2048 dimensiones. El bloque generativo tiene 24 capas, dimension 1024 y 16 cabezas, con RoPE axial 2D `GoldenIrrational` y atencion alterna `[chordal, softmax]` (`Golden_HybridChordal`).

Su interes practico reside en dos innovaciones: un conmutador de "fuerza de razonamiento" con cuatro niveles discretos monotorizados (`0=off, 1=quick, 2=medium, 3=deep`) mas un parametro continuo `reasoning_strength` en `[0, 1]`, y un predictor auxiliar 3D ciego (`CoreImprint3D` + `SceneBlobBridge`) que alcanza una correlacion `r = 0.9327` en el checkpoint `v2.1-r5`. Ademas, esta entrenado con dropout `uncond` real para permitir guiado negativo desacoplado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT-706M` (DiT con flujo rectificado; 24 capas, `d=1024`, `h=16`, RoPE axial 2D `GoldenIrrational`, atencion alterna `[chordal, softmax]`, Rotary `FIND` en capas impares) |
| Parametros totales | 711.333.421 (metadatos del Hub: 711.333.421) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens de texto/SceneDoc (vistas de entrenamiento `4,096`-token a 1024 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el VAE usa latentes en fp32 cacheados) |
| Idiomas soportados | no disponibles (el codificador de texto deriva de `Qwen/Qwen3.5-2B`, multilingue, pero la model card no declara lista de idiomas) |
| Licencia | Apache License 2.0 (`apache-2.0`) |
| Formato de pesos | safetensors (libreria `transformers`, `custom_code`; tamano del repo 11.6 GB) |

Resoluciones nativas (buckets de aspecto): `1024x1024`, `1152x896`, `896x1152`, `1280x768` y `768x1280`.

VAE: `black-forest-labs/FLUX.2-klein-4B` (`subfolder="vae"`, 32 canales, parches 2x2 -> tokens de 128 dimensiones). Codificador de texto: `Qwen/Qwen3.5-2B` + LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (`cond_dim=2048`).

## Arquitectura y entrenamiento

El bloque generativo es un Diffusion Transformer de 24 capas con `d=1024` y 16 cabezas que opera mediante flujo rectificado (`rectified-flow`) sobre los latentes del VAE de FLUX.2-klein-4B. La atencion alterna entre una variante `chordal` y una `softmax` clasica (`Golden_HybridChordal`), y las capas impares incorporan Rotary `FIND`. El condicionamiento proviene de un codificador `Qwen3.5-2B` adaptado con un LoRA simbolico que produce vectores de 2048 dimensiones, con soporte de `SceneDoc` y de un conmutador de razonamiento de cuatro niveles (`0=off` a `3=deep`) mas un parametro continuo `reasoning_strength` y un esquema de cinco facetas denominado Pentachoron (`ENTITY/LAYOUT/OPTICS/AFFECT/VERIFY`).

El entrenamiento fue progresivo: preentrenamiento de `14.000` pasos a 256 px (`3,58M` vistas, `shift=1.5`), `16.000` pasos a 512 px (`2,05M` vistas, `shift=2.5`) y `14.000` pasos a 1024 px (`1,79M` vistas, `shift=3.0`). Sobre ese checkpoint base se aplico un pulido de `8.000` pasos con 0 % de mascara (`1,02M` vistas), seguido de `v2.1-r1` (`+3.800` pasos, `486k` vistas), `v2.1-r3` (`+10.000` pasos, `1,28M` vistas con `lr=4.5e-5`, `x0_weight=0.25`, `roi_power=1.0`, `bg_teacher_weight=0.0`, anclaje de profesor solo para replay `0.12`, sobre `48.925` filas de rasgos limpios de licencia Apache 2.0 y con un 30 % de replay de preservacion Core v2), una fusion OP-LoRA (`+2,4k` pasos) y un ajuste fino completo (`+3,6k` pasos, `461k` vistas). El estado actual es `v2.1-r5` (`EP5 pHEMA g=16`, 5 epocas consolidadas, `2.45M` vistas, `6.737` filas en cuarentena excluidas).

## Capacidades

- Generacion texto-a-imagen a resolucion nativa de 1024 px en cinco buckets de aspecto (`1024x1024`, `1152x896`, `896x1152`, `1280x768`, `768x1280`).
- Condicionamiento enriquecido mediante `SceneDoc` y codificador `Qwen3.5-2B` con LoRA simbolico de 2048 dimensiones.
- Control de esfuerzo de razonamiento mediante cuatro niveles discretos (`0=off, 1=quick, 2=medium, 3=deep`) y un parametro continuo `reasoning_strength` en `[0, 1]`.
- Esquema de cinco facetas Pentachoron (`ENTITY/LAYOUT/OPTICS/AFFECT/VERIFY`) para descomponer la instruccion.
- Guiado negativo real: entrenado con dropout `uncond` que permite `3Br-Std Neg` y `x0-APG Neg` desacoplados.
- Predictor auxiliar 3D ciego (`CoreImprint3D` + `SceneBlobBridge`, `w_3d=0.03`) con correlacion `r = 0.9327` en `v2.1-r5` (`0.9330` con `g=8`).
- Conmutador de peso de 3D (`3d_off` / `3d_on`) con evidencia cuantitativa de monotonicidad estricta en las etapas finales.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones de producto a 1024 px: el modelo cubre buckets tanto horizontales (`1152x896`, `1280x768`) como verticales (`896x1152`, `768x1280`), lo que permite produccion directa sin recorte para fichas de e-commerce y banners.
- Creacion de escenas con control compositional: el esquema Pentachoron (`ENTITY/LAYOUT/OPTICS/AFFECT/VERIFY`) y la etiqueta `SceneDoc` permiten especificar entidades, disposicion y optica por separado, util para briefs de direccion de arte reproducibles.
- Control de coste por inferencia: el conmutador de razonamiento permite usar el nivel `0=off` para borradores rapidos y `3=deep` para piezas finales con el mismo checkpoint, ajustando el presupuesto de computo por muestra.
- Guiado negativo desacoplado en produccion: al estar entrenado con dropout `uncond` real, admite `3Br-Std Neg` y `x0-APG Neg` para eliminar artefactos concretos (manos, texto, marcas de agua) sin reentrenar.
- Consistencia de profundidad y perspectiva: el predictor 3D ciego con `r = 0.9327` permite activar `3d_on` en escenas con geometria exigente (interiores, arquitectura) y desactivarlo (`3d_off`) cuando se prioriza la fidelidad al estilo 2D.
- Reproduccion de evaluaciones y auditoria: el checkpoint conserva un holdout fijo de 256 muestras con digest de ruido congelado (`2a2c9b61...`), lo que facilita comparar variantes propias frente a las cifras publicadas.
- Flujos de edicion derivados: la familia anuncia un checkpoint `-edit` de doble fotograma bifurcado desde `-polished`, por lo que este modelo sirve como base para tareas de edicion de imagen en el mismo ecosistema.

## Benchmarks y rendimiento

Evaluacion sobre un holdout fijo de 256 muestras con digest de ruido congelado. Las metricas `U / T / Q / M / D` no se definen en la informacion disponible; se reproducen tal cual las publica el autor.

| Etapa | Resolucion | Pasos (vistas) | `shift` | `3d_off` `U / T / Q / M / D` | `3d_on` `U / T / Q / M / D` | `CF3` OPTICS `Abs vs Muted` | `CF4` Dose Min | `CF5` Blind 3D `r` |
|---|---|---|---:|---|---|---:|---|---:|
| Stage 1 | 256 px | 14.000 (`3,58M`) | 1.5 | `0.7594 / 0.7497 / 0.7475 / 0.7469 / 0.7469` | `0.7184 / 0.7113 / 0.7079 / 0.7073 / 0.7073` (`False`) | 95,31 % | 1,00 (convexo) | 0,9267 |
| Stage 2 | 512 px | 16.000 (`2,05M`) | 2.5 | `0.7017 / 0.6986 / 0.6978 / 0.6977 / 0.6976` (`True`) | `0.6787 / 0.6762 / 0.6741 / 0.6739 / 0.6739` (`True`) | 97,27 % | 1,00 (convexo) | 0,9367 |
| Stage 3 (`pretrain`) | 1024 px | 14.000 (`1,79M`) | 3.0 | `0.6669 / 0.6662 / 0.6658 / 0.6658 / 0.6658` (`False`, empate M/D) | `0.6611 / 0.6606 / 0.6593 / 0.6593 / 0.6592` (`True`) | 100,0 % | 1,00 (convexo) | 0,8936 |
| Stage 3 (`v2.0 polished`) | 1024 px | +8.000 (`1,02M`) | 3.0 | `0.6647 / 0.6641 / 0.6638 / 0.6638 / 0.6638` (`True`) | `0.6587 / 0.6582 / 0.6571 / 0.6571 / 0.6571` (`True`) | 100,0 % | 0,75-1,00 (convexo) | 0,9103 |
| Stage 3 (`v2.1-r1`) | 1024 px | +3.800 (`486k`) | 3.0 | `0.6649 / 0.6643 / 0.6639 / 0.6638 / 0.6638` (`True`) | `0.6584 / 0.6578 / 0.6568 / 0.6568 / 0.6568` (`True`) | 100,0 % (`-0.004992`) | 1,00 (convexo estricto) | 0,9178 |
| Stage 3 (`v2.1-r3`) | 1024 px | +10.000 (`1,28M`) | 3.0 | `0.6635 / 0.6629 / 0.6625 / 0.6624 / 0.6624` (`True`) | `0.6565 / 0.6559 / 0.6550 / 0.6550 / 0.6550` (`True`) | 99,61 % (`-0.005522`) | 1,00 (convexo estricto) | 0,9264 |
| Stage 3 (`R4 OP-LoRA` -> `R4-Full-FT`) | 1024 px | +2,4k OP-LoRA + 3,6k FT (`461k`) | 3.0 | `0.6619 / 0.6612 / 0.6608 / 0.6608 / 0.6607` (`True`) | `0.6548 / 0.6541 / 0.6533 / 0.6533 / 0.6532` (`True`) | 99,61 % (`-0.006833`) | 1,00 (convexo estricto) | 0,9231 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Parametros del bloque generativo: 711.333.421, equivalentes a unos 1,4 GB en fp16 o unos 0,7 GB en int8 (estimacion propia a partir del conteo de parametros; no publicada por el autor).
- Tamano del repositorio completo: 11,6 GB, lo que incluye pesos, VAE y artefactos auxiliares; el espacio en disco necesario para trabajar en local es sensiblemente mayor que la VRAM de inferencia.
- Componentes adicionales en memoria: VAE de `FLUX.2-klein-4B` (latentes de 32 canales) y codificador de texto `Qwen/Qwen3.5-2B` mas el LoRA simbolico. La model card indica que el VAE usa latentes en fp32 cacheados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del bloque DiT (706M) y del codificador de texto (2B), el conjunto es compatible con GPU de consumo de gama alta, pero el autor no publica requisitos de VRAM ni hardware minimo.
- Compatibilidad con consumer GPU: no confirmada por el autor; no se especifica ninguna tarjeta concreta (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: la model card declara libreria `transformers` con `custom_code` (requiere `trust_remote_code`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de difusion DiT estas herramientas no son directamente aplicables.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados con modelos comparables en la informacion proporcionada. Alternativas de la misma familia y del mismo ecosistema que si aparecen referenciadas como modelos base o relacionados:

| Modelo | Rol en la informacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished` | Checkpoint pulido en evaluacion | 711.333.421 | 4.096 tokens | Apache 2.0 | Hub de Hugging Face (137 descargas) |
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain` | Preentrenamiento progresivo 256 -> 512 -> 1024 px | no disponible | no disponible | Apache 2.0 (indicado en la familia) | Hub de Hugging Face |
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-edit` | Edicion de imagen de doble fotograma (anunciado) | no disponible | no disponible | Apache 2.0 (indicado en la familia) | Anunciado |
| `black-forest-labs/FLUX.2-klein-4B` | Proporciona el VAE (no es alternativa, es componente) | no disponible | no disponible | no disponible | Hub de Hugging Face |
| `Qwen/Qwen3.5-2B` | Codificador de texto (componente) | no disponible | no disponible | no disponible | Hub de Hugging Face |

No se han encontrado en la informacion proporcionada modelos texto-a-imagen directamente equivalentes en parametros, contexto y licencia para comparar rendimiento.

## Limitaciones y advertencias

- La model card no declara alturas de rendimiento (denominador de muestras) tipicas de evaluacion publica; las metricas `U / T / Q / M / D` y los indices `CF3`, `CF4`, `CF5` no se definen en el texto y no son interpretables sin documentacion adicional.
- Las comparativas por etapa con `v2.1-r5` aparecen truncadas en el fragmento de model card disponible, por lo que las cifras finales de `EP5` no se pueden verificar con el texto aportado.
- Requiere `custom_code` y `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo remoto arbitrario; hay que auditar el archivo de codigo personalizado antes de desplegar en entornos compartidos.
- Depende de pesos externos de terceros (`black-forest-labs/FLUX.2-klein-4B` para el VAE y `Qwen/Qwen3.5-2B` mas el LoRA de `AbstractPhil` para el codificador de texto); las condiciones de uso y los riesgos de alucinacion o sesgo de esos componentes se heredan.
- La model card reporta `6.737` filas en cuarentena excluidas del entrenamiento final, lo que indica la existencia de datos problemáticos detectados en el proceso; no se detalla el motivo de la exclusion.
- No se declara la lista de idiomas soportados; el comportamiento con prompts en castellano no esta documentado ni evaluado, pese a que el codificador de texto es multilingue.
- No se publican requisitos de VRAM ni benchmarks estandar, lo que dificulta planificar la capacidad antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero no cubre los componentes de terceros con licencias propias; revisar en particular las condiciones de FLUX.2-klein-4B.
- No hay menciones a mecanismos de seguridad o filtrado de contenido para el modelo de difusion; no se recomienda su uso en entornos publicos sin moderacion añadida.

## Enlaces

- Modelo en Hugging Face: [AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished](https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished)
- Checkpoint de preentrenamiento: [AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain](https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain)
- Repositorio de etapas historicas y logs de entrenamiento: [AbstractPhil/lucia-diffusion-chicken-run-v2](https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2)
- Codificador de texto (LoRA simbolico): [AbstractPhil/qwen3.5-2b-think-symbolic-image](https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image)
- Modelo base del codificador de texto: [Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- Modelo base del VAE: [black-forest-labs/FLUX.2-klein-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
