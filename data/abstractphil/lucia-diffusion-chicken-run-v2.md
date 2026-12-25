# AbstractPhil/lucia-diffusion-chicken-run-v2

## Resumen

`AbstractPhil/lucia-diffusion-chicken-run-v2` es un modelo de generacion de imagen texto-a-imagen (pipeline `text-to-image`) desarrollado por AbstractPhil, publicado en Hugging Face con licencia Apache 2.0. Se trata de una ejecucion de entrenamiento progresivo "clean-room" del denominado `UnifiedFlowDiT-706M`, un Diffusion Transformer (DiT) de 711.333.405 parametros inicializado desde ruido gaussiano (sin pesos heredados de la version v1), entrenado en tres etapas de resolucion creciente: 256 px, 512 px y 1024 px.

El modelo combina un VAE de FLUX.2-klein-4B (latentes de 32 canales, parches 2x2 que producen tokens de 128 dimensiones) con un codificador de texto/escena basado en Qwen3.5-2B y un LoRA especifico (`qwen3.5-2b-think-symbolic-image`, `cond_dim=2048`). Su rasgo diferencial es un mecanismo de "Reasoning Strength Toggle" de cuatro niveles (off, quick, medium, deep) mas un control continuo `reasoning_strength` en [0, 1], junto con un Pentachoron de cinco facetas (ENTITY, LAYOUT, OPTICS, AFFECT, VERIFY) y condicionamiento 3D opcional (`CoreImprint3D`, `SceneBlobBridge`).

El repositorio funciona como archivo consolidado de entrenamiento (45,6 GB) e incluye las etapas progresivas, checkpoints intermedios, hojas de evaluacion visual y las "receipts" cuantitativas sobre un holdout de 256 filas. Es relevante para investigadores interesados en DiT con rectified flow, guiado negativo desacoplado y control explicito de "esfuerzo de razonamiento" en generacion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT-706M`: 24 capas, `d=1024`, `h=16`, RoPE axial 2D `GoldenIrrational`, atencion alterna `[chordal, softmax]` (`Golden_HybridChordal`), `Rotary FIND` en capas impares |
| Parametros totales | 711.333.405 (711M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el documento menciona ventanas de 4.096 tokens para el pulido sin mascara en Stage 3; no se especifica longitud de contexto del codificador de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus y las evaluaciones se centran en texto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, `custom_code`) |

Datos adicionales: VAE `black-forest-labs/FLUX.2-klein-4B` (`subfolder="vae"`, 32 canales, latentes en fp32 cacheados, parches 2x2 a tokens de 128 dimensiones); codificador de texto Qwen3.5-2B + LoRA (`cond_dim=2048`); resoluciones nativas 1024x1024, 1152x896, 896x1152, 1280x768 y 768x1280.

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer con formulacion de rectified flow. El bloque principal tiene 24 capas de dimension 1024 con 16 cabezas de atencion, usa RoPE axial bidimensional con frecuencias `GoldenIrrational` y alterna atencion `chordal` y `softmax` (`Golden_HybridChordal`), aplicando `Rotary FIND` en las capas impares. El condicionamiento textual y de escena procede de Qwen3.5-2B con un LoRA de "pensamiento simbolico de imagen", proyectado a `cond_dim=2048`.

El entrenamiento se ejecuto desde inicializacion gaussiana (0 % de pesos de su predecesor `chicken-run` v1) sobre un corpus auditado de 417.207 filas (416.951 de entrenamiento y 256 de holdout con peso cero), dividido en 32 particiones Core v2 (`AbstractPhil/lucia-diffusion-train-set` y `AbstractPhil/synth-image`). Las tres etapas fueron: Stage 1 a 256 px con 14.000 pasos (`B_eff=256`, 3,58M vistas, `shift=1.5`); Stage 2 a 512 px con 16.000 pasos (`B_eff=128`, 2,05M vistas, `shift=2.5`); y Stage 3 a 1024 px con 14.000 pasos (`B_eff=128`, 1,79M vistas, `shift=3.0`), de los cuales los primeros 9.800 usaron `patch_mask=0.30` y los ultimos 4.200 fueron pasos sin mascara de 4.096 tokens.

Elementos tecnicos destacados: un mecanismo "Reasoning Strength Toggle" de cuatro niveles con embeddings `level_emb` (norma L2 1.274407) y `level_facet_gate` (norma L2 1.974884) mas el Pentachoron de cinco facetas; un subpredictor 3D ciego (`CoreImprint3D` + `SceneBlobBridge`, `w_3d=0.03`, 20 % de condicionamiento 3D activo); y entrenamiento con 10 % de dropout `uncond` real para permitir guiado negativo desacoplado (`3Br-Std Neg` y `x0-APG Neg`).

## Capacidades

- Generacion de imagen texto-a-imagen a resolucion nativa de 1024 px, con soporte de buckets de aspecto (cuadrado, horizontal y vertical).
- Condicionamiento guiado por descripciones estructuradas ("SceneDoc") ademas de texto plano en ingles.
- Control explicito del "esfuerzo de razonamiento" mediante toggle de 4 niveles (`off`, `quick`, `medium`, `deep`) y un parametro continuo `reasoning_strength` en [0, 1].
- Pentachoron de cinco facetas desacopladas: ENTITY, LAYOUT, OPTICS, AFFECT y VERIFY.
- Guiado negativo desacoplado (negative prompting) mediante dropout `uncond` del 10 %, con esquemas `3Br-Std Neg` y `x0-APG Neg`.
- Condicionamiento 3D opcional con un subpredictor 3D ciego retenido.
- Composicion de escena con control de ILUMINACION/OPTICA (rendimiento CF3 OPTICS del 100 % en Stage 3).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones de estilo anime con SceneDoc: el modelo produce resultados "nitidos y de calidad de estudio" cuando se le alimenta con una descripcion de escena estructurada (`R1` fila 3), lo que es adecuado para pipelines de produccion de arte conceptual donde se requiere consistentemente calidad visual y control de composicion.
- Edicion iterativa de conceptos mediante el toggle de razonamiento: variando `reasoning_strength` entre niveles quick/medium/deep el usuario puede obtener variantes mas refinadas sin cambiar el prompt base, util para exploracion de disenos en estudio.
- Generacion publicitaria con carteles y neon: segun la model card, el modelo produce layouts de poster grafico y carteles de neon nitidos (dentro de las limitaciones de tipografia), adecuado para borradores de campanas donde el texto final se sobremonta en postproduccion.
- Control de optica y ambiente (AFFECT/OPTICS): la faceta OPTICS obtenye ventaja del 100 % (CF3) frente a condiciones "muted", util para generar imagenes con iluminacion y atmosfera especificas sin cambiar el sujeto.
- Generacion multimultiformato (multi-aspect): los buckets nativos 1152x896, 896x1152, 1280x768 y 768x1280 permiten producir imagenes adaptadas a formatos de redes sociales, cabeceras y articulos sin post-recorte.
- Investigacion de metodos de difusion: el modelo y sus checkpoints consolidados sirven como baseline reproducible para estudiar rectified flow (shift 1.5/2.5/3.0), atencion hibrida chordal-softmax, RoPE irracional y guiado negativo desacoplado.
- Condicionamiento 3D en composicion de escena: el subpredictor 3D ciego (`w_3d=0.03`, 20 % activo) permite incorporar pistas de profundidad/geometria en la generacion, util en pipelines de VFX o prototipado de entornos.

## Benchmarks y rendimiento

Los datos de la model card no son benchmarks estandar tipo MMLU o HumanEval, sino metricas internas de la ejecucion de entrenamiento (holdout de 256 filas). Se reportan como gate cualitativo de las etapas:

| Metrica | Stage 1 (256px) | Stage 2 (512px) | Stage 3 (1024px) |
|---|---|---|---|
| `3d_off` U / T / Q / M / D | 0.7594 / 0.7497 / 0.7475 / 0.7469 / 0.7469 | 0.7017 / 0.6986 / 0.6978 / 0.6977 / 0.6976 | 0.6669 / 0.6662 / 0.6658 / 0.6658 / 0.6658 |
| `3d_on` U / T / Q / M / D | 0.7184 / 0.7113 / 0.7079 / 0.7073 / 0.7073 | 0.6787 / 0.6762 / 0.6741 / 0.6739 / 0.6739 | 0.6611 / 0.6606 / 0.6593 / 0.6593 / 0.6592 |
| Monotonicidad estricta | False | True | True |
| `CF3` OPTICS Abs vs Muted win | 95.31 % | 97.27 % | 100.0 % |
| `CF4` Dose min | 1.00 (convex) | 1.00 (convex) | 1.00 (convex) |
| `CF5` Blind 3D r | 0.9267 | 0.9367 | 0.8936 |

Adicionalmente, Stage 3 reporta: `CF1` (etiqueta de profundidad permutada sobre doc profundo fijo) `L3_deep=0.665782 < L2_medium=0.665790 <= L1_quick=0.665790 < L0_off=0.666237`, con IC95 `deep_lbl vs quick_lbl [-1.5e-5, -1.0e-6]` y tasa de victoria `deep_lbl vs off` del 78,91 %; `CF2` (deep truncado frente a quick/full): `full_deep (0.665782) < native_quick (0.665799) < trunc_deep (0.665825)`. No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 45,6 GB por albergar todas las etapas y checkpoints, no por los pesos de una unica inferencia; el modelo de difusion tiene 711M parametros y se acompana de un codificador de texto Qwen3.5-2B y del VAE de FLUX.2-klein-4B.
- GPU recomendadas: no disponibles. Por tamano del DiT y necesidad de decodificar a 1024 px, se requiere una GPU con VRAM suficiente para el VAE y latentes fp32; no se documentan modelos concretos.
- Si cabe en GPU consumer: no determinado; el repositorio completo (45,6 GB) no cabe en una consumer GPU tipica, pero las necesidades de inferencia de los 711M del DiT si son manejables en GPU de 16-24 GB siempre que el codificador Qwen3.5-2B y el VAE se carguen correctamente.
- Opciones de despliegue: libreria `transformers` con `custom_code` (requiere `trust_remote_code=True` para cargar la arquitectura `UnifiedFlowDiT`). No se documentan soportes especificos para vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponibles.
- Aspectos practicos: se menciona cacheo de latentes VAE fp32 y resoluciones nativas 1024x1024, 1152x896, 896x1152, 1280x768 y 768x1280; no se aportan tiempos por imagen.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. La model card solo identifica los modelos base utilizados (Qwen/Qwen3.5-2B, AbstractPhil/qwen3.5-2b-think-symbolic-image y black-forest-labs/FLUX.2-klein-4B), pero no incluye una comparativa de rendimiento con alternativas de texto-a-imagen. La comparativa con modelos como SDXL, FLUX.1 o modelos DiT de tamano similar queda como "no disponible".

## Limitaciones y advertencias

- Deriva en anime con texto plano a 1024 px: las retratos anime generados con texto plano en ingles (filas `S1` col 3 y `S2` col 2) salen mas blandos y con sombreado 3D respecto a la etapa de 512 px; se recomienda usar SceneDoc, descriptores estilo booru o un pulido opcional sin mascara.
- Tipografia: aunque los posters y carteles de neon tienen una composicion nitida, el texto en ingles exacto aparece como pseudolettras estilizadas, no como palabras legibles por OCR. El corpus contiene aproximadamente un 2,4 % de contenido de texto/glifos.
- Presupuesto de pulido sin mascara: Stage 3 uso `patch_mask=0.30` durante los primeros 9.800 pasos y solo 4.200 pasos sin mascara de 4.096 tokens, lo que provoca occasionales rarezas de estructura global en semillas individuales (por ejemplo, el zorro desnudo de `R4` o perros extra sobre el techo del autobus).
- Sesgos conocidos: no se documentan en la informacion disponible; el corpus es en su mayoria de dominio sintetico/artistico, lo que puede limitar la diversidad de sujetos y estilos reales.
- Riesgo de alucinacion: no cuantificado, aunque las rarezas estructurales en seeds individuales sugieren un riesgo no despreciable en composiciones complejas.
- Idiomas: las pruebas y descriptors del corpus estan en ingles; el rendimiento multilingue no esta verificado.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones de mantencion de avisos; no obstante, el modelo depende de FLUX.2-klein-4B (VAE) cuyo terminos de uso deben verificarse por separado.
- Producion: es un repositorio de archivo de entrenamiento, no una release oficial; el propio autor indica que la release "polished" y la "edit" estan pendientes (`AbstractPowered`), por lo que la version aqui disponible corresponde al checkpoint de preentrenamiento a 1024 px.
- Requiere `trust_remote_code=True` al usar `transformers` por el codigo personalizado (`custom_code`).
- Sin datos de adaptacion a cuantizaciones ni despliegue en entornos de produccion, la latencia y el throughput no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2
- Releases oficiales referenciadas:
  - https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain (publicada)
  - `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished` (en refinamiento, sin URL publicada en la informacion disponible)
  - `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-edit` (proxima, sin URL publicada en la informacion disponible)
- Modelos base:
  - https://huggingface.co/Qwen/Qwen3.5-2B
  - https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
  - https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Corpus de entrenamiento referenciado:
  - https://huggingface.co/AbstractPhil/lucia-diffusion-train-set
  - https://huggingface.co/AbstractPhil/synth-image
- Hojas visuales de evaluacion (disponibles en el repositorio del modelo): `sheet_R1_4level_toggle_1024px.png`, `sheet_R2_dose_and_strength_1024px.png`, `sheet_R3_counterfactuals_1024px.png`, `sheet_R4_uncond_and_neg_1024px.png`, `sheet_R5_optics_1024px.png`, `sheet_S1_multidomain_text_1024px.png`, `sheet_S2_multiaspect_1024px.png`
- Paper, blog, repos adicionales o demos: no disponibles en la informacion proporcionada.
