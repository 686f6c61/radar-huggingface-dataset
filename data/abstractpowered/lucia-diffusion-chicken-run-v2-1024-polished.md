# AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished

## Resumen

`AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished` es un modelo de difusion texto-a-imagen de 711 millones de parametros desarrollado por AbstractPowered, publicado el 25 de diciembre de 2026 bajo licencia Apache 2.0. Se trata del segundo checkpoint de la familia `chicken-run-v2` a resolucion nativa de 1024 px y corresponde a una pasada de refinamiento ("polish") de 8.000 pasos sobre el checkpoint de preentrenamiento progresivo `lucia-diffusion-chicken-run-v2-1024-pretrain`.

El modelo emplea una arquitectura DiT (Diffusion Transformer) denominada `UnifiedFlowDiT-706M` con formulacion de rectified flow, 24 capas y dimension de modelo 1024. Combina atencion hibrida alternando mecanismos chordal y softmax, RoPE axial 2D con parametrizacion de irracional dorado y un VAE de 32 canales heredado de FLUX.2-klein-4B. La codificacion de texto se apoya en Qwen3.5-2B con un LoRA simbolico para imagenes, e incorpora un mecanismo denominado "Reasoning Strength Toggle" de cuatro niveles con un vector continuo adicional.

Su relevancia actual radica en que el autor publica metricas cuantitativas detalladas sobre un holdout fijo de 256 muestras, con evaluaciones contrafactuales (CF1-CF5), curvas de monotonia estricta del razonamiento y recuperacion de profundidad 3D ciega (r = 0,9103), algo poco habitual en checkpoints de difusion de este tamano. El repositorio ocupa 2,9 GB y las descargas y likes registrados en el Hub son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT-706M (Diffusion Transformer, 24 capas, d=1024, h=16, RoPE axial 2D, atencion alterna chordal/softmax, Rotary FIND en capas impares) |
| Parametros totales | 711.333.405 (711,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (condicionamiento de texto/SceneDoc); sin contexto conversacional |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de flujo rectificado (`rectified-flow`) con 24 capas, dimension 1024 y 16 cabezas de atencion. La atencion alterna entre variantes chordal y softmax bajo la etiqueta `Golden_HybridChordal`, con RoPE axial 2D parametrizado con irracional dorado y un mecanismo `Rotary FIND` aplicado en las capas impares. El espacio latente lo aporta el VAE de `black-forest-labs/FLUX.2-klein-4B` (32 canales, latentes cacheados en fp32, parches 2x2 que producen tokens de 128 dimensiones). El condicionamiento textual usa `Qwen/Qwen3.5-2B` con el LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (dimension de condicionamiento 2048).

El entrenamiento es progresivo en tres etapas: 256 px (14.000 pasos, 3,58 M de vistas, shift 1,5), 512 px (16.000 pasos, 2,05 M de vistas, shift 2,5) y 1024 px (14.000 pasos, 1,79 M de vistas, shift 3,0). Sobre ese punto de control se aplica la pasada de "polish" que produce este modelo: 8.000 pasos adicionales con `patch_mask_ratio=0.0`, 1,024 M de vistas, `lr=2e-5`, `x0=0.30`, `grad=0.20` y reponderacion especifica de subconjuntos para anime, tipografia/texto, dibujo, 3D y manos. Se entreno con un 10 % de dropout de `uncond` verdadero para permitir guiado negativo desacoplado (`3Br-Std Neg` y `x0-APG Neg`). La variante de razonamiento `Arm R1` anade un conmutador de cuatro niveles (0=apagado, 1=rapido, 2=medio, 3=profundo), un valor continuo `reasoning_strength` en [0, 1] y un Pentachoron de cinco facetas (ENTITY/LAYOUT/OPTICS/AFFECT/VERIFY). Ademas, incluye un predictor 3D ciego `CoreImprint3D` con `SceneBlobBridge` (peso 0,03, activo en el 20 % del condicionamiento). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 px nativos con soporte de buckets de aspecto: 1024x1024, 1152x896, 896x1152, 1280x768 y 768x1280.
- Formulacion de flujo rectificado (`rectified-flow`) sobre latentes de 32 canales, compatible con guiado negativo por dropout de `uncond`.
- Conmutador de fuerza de razonamiento en cuatro niveles (`0=off`, `1=quick`, `2=medium`, `3=deep`) mas un valor continuo `reasoning_strength` en [0, 1].
- Pentachoron de cinco facetas (ENTITY, LAYOUT, OPTICS, AFFECT, VERIFY) para condicionamiento estructurado de la escena.
- Condicionamiento 3D implicito (`CoreImprint3D` + `SceneBlobBridge`) con predictor ciego de profundidad espacial (r = 0,9103).
- Guiado negativo con dos variantes documentadas (`3Br-Std Neg` y `x0-APG Neg`).
- Reponderacion específica de subconjuntos para anime, tipografia/texto, dibujo, 3D y manos, orientada a la fidelidad en esas categorias.
- No se documentan capacidades de vision-a-texto, audio, tool calling ni function calling: el modelo es de texto-a-imagen con `feature-extraction` como tarea secundaria.

## Casos de uso

- Generacion de ilustracion anime a 1024 px: el refinamiento recorta lineart facial, sombreado de ojos y brillos de pelo en retratos anime en ingles plano, por lo que se utiliza directamente como modelo de produccion para fondos de portada y keyframes estaticos con buckets 1152x896 o 896x1152.
- Creatividades publicitarias con tipografia integrada: el polish repondera el subconjunto de tipografia/texto y permite generar piezas con texto incrustado en 1024x1024 o 1280x768 sin paso posterior de retoque.
- Concept art 3D con control de profundidad: el predictor ciego `CoreImprint3D` (activo en el 20 % del condicionamiento) y su correlacion r = 0,9103 con la profundidad objetivo permiten generar vistas coherentes espacialmente para previsualizacion de escenarios 3D.
- Iteracion de grado de razonamiento en pipelines creativos: el conmutador de cuatro niveles y el valor continuo `reasoning_strength` permiten bajar a `off` para borradores rapidos y subir a `deep` cuando se requieren cumplir las cinco facetas del Pentachoron.
- Guiado negativo configurable: con el 10 % de dropout de `uncond` se puede aplicar `3Br-Std Neg` o `x0-APG Neg` para eliminar artefactos de manos o estilo no deseado sin recomponer la prompt.
- Generacion de ilustraciones 3D estilizadas: la metrica `CF3` de OPTICS (100 % de tasa de victoria frente a facetas silenciadas) indica que el modelo respeta instrucciones de iluminacion y aspecto cuando se proporciona el Pentachoron completo.
- Prototipado de bancos de imagenes multi-aspecto: los cinco buckets nativos permiten lanzar lotes mixtos con `min_side >= 768` sin recortar, apoyandose en los 392.063 registros nativos del conjunto de entrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre un holdout fijo de 256 muestras con semilla de ruido congelada (`2a2c9b61...`):

| Etapa | Resolucion | Pasos (vistas) | Shift | `3d_off` U / T / Q / M / D | `3d_on` U / T / Q / M / D | CF3 OPTICS (victoria) | CF5 Blind 3D r |
|---|---|---|---:|---|---|---:|---:|
| Stage 1 | 256 px | 14.000 (3,58 M) | 1,5 | 0,7594 / 0,7497 / 0,7475 / 0,7469 / 0,7469 | 0,7184 / 0,7113 / 0,7079 / 0,7073 / 0,7073 | 95,31 % | 0,9267 |
| Stage 2 | 512 px | 16.000 (2,05 M) | 2,5 | 0,7017 / 0,6986 / 0,6978 / 0,6977 / 0,6976 | 0,6787 / 0,6762 / 0,6741 / 0,6739 / 0,6739 | 97,27 % | 0,9367 |
| Stage 3 (pretrain) | 1024 px | 14.000 (1,79 M) | 3,0 | 0,6669 / 0,6662 / 0,6658 / 0,6658 / 0,6658 | 0,6611 / 0,6606 / 0,6593 / 0,6593 / 0,6592 | 100,0 % | 0,8936 |
| Stage 3 (polished) | 1024 px | +8.000 (1,02 M) | 3,0 | 0,6647 / 0,6641 / 0,6638 / 0,6638 / 0,6638 | 0,6587 / 0,6582 / 0,6571 / 0,6571 / 0,6571 | 100,0 % | 0,9103 |

Contrafactuales documentados para el checkpoint `polished`:

- `CF1` (etiqueta de profundidad permutada): `L3_deep=0,663776 < L2_medium=0,663782 <= L1_quick=0,663782 < L0_off=0,664100`; tasa de victoria `deep_lbl vs off` del 71,09 %.
- `CF2` (profundo truncado frente a rapido/completo): `full_deep (0,663776) < native_quick (0,663796) < trunc_deep (0,663824)`.
- `CF3` (Pentachoron OPTICS): `observed=0,663776`, `absent_inferred=0,663779`, `muted=0,668186`; `absent_inferred vs muted` = -0,004407 con 100,0 % de victorias.
- Pesos del conmutador `Arm R1`: `level_emb_l2_norm = 1,277336`, `level_facet_gate_l2_norm = 1,986244`.
- Mejora de MSE del paso `pretrain -> polished`: entre -0,0020 y -0,0024 en todas las ramas de condicionamiento (`3d_off` profundo 0,665782 -> 0,663776; `3d_on` profundo 0,659248 -> 0,657071).
- Recuperacion de la columna vertebral 3D ciega: `blind_3d_spine_r_detrend_mean` sube de 0,8936 a 0,9103 (+0,0167).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,9 GB, lo que sugiere pesos de 711 M en fp32 (aproximadamente 2,84 GB solo de parametros). Con cuantizacion a fp16 el checkpoint de difusion rondaria 1,5-2 GB y en int8 0,9-1,2 GB, pero el VAE (32 canales, fp32, de FLUX.2-klein-4B) y el encoder Qwen3.5-2B con LoRA (dimension de condicionamiento 2048) anaden carga significativa.
- GPU recomendadas: H100 o A100 para generacion en lote a 1024 px; L40S o RTX 6000 Ada como alternativa de centro de datos; RTX 4090 o RTX 5090 para uso individual.
- Cabida en GPU de consumo: el checkpoint principal por si solo cabe con holgura en cualquier GPU de 8 GB o superior en fp16, pero el pipeline completo con el VAE fp32 y el encoder de texto Qwen3.5-2B requiere al menos 16-24 GB para evitar descarga a CPU entre pasos.
- Opciones de despliegue: libreria `transformers` con `custom_code` (requiere `trust_remote_code`), no se documentan scripts de vLLM, TGI, llama.cpp u Ollama para este checkpoint de difusion.
- Latencia y throughput estimados: no disponibles; no se ha publicado ningun dato de velocidad ni de pasos de muestreo recomendados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tokens | Arquitectura | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| lucia-diffusion-chicken-run-v2-1024-polished | 711,3 M | 4096 | UnifiedFlowDiT rectified-flow | Apache 2.0 | MSE 0,6638 (`3d_off`), r=0,9103 3D |
| lucia-diffusion-chicken-run-v2-1024-pretrain | 711,3 M | 4096 | UnifiedFlowDiT rectified-flow | Apache 2.0 | MSE 0,6658 (`3d_off`), r=0,8936 3D |
| FLUX.2-klein-4B | No disponible | No disponible | Diffusion Transformer | No disponible en la informacion | No disponible |

El unico comparable con datos cuantitativos es el preentrenamiento de la misma familia, del que este checkpooint recorta 0,0020 de MSE en todas las ramas y recupera monotonia estricta del razonamiento en ambos modos (`3d_off` y `3d_on`). FLUX.2-klein-4B se referencia unicamente como proveedor del VAE (32 canales) y no se dispone de metricas propias para comparar. No se documentan modelos comparables de la misma categoria con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- El modelo tiene cero descargas y cero likes en el Hub en el momento de la ficha; el autor lo marca como checkpoint "milestone 2" de una familia de tres, por lo que se trata de un artefacto experimental y no de una version validada por la comunidad.
- El rendimiento se mide solo con MSE de flow-matching, tasas de victoria contrafactuales y una correlacion de profundidad ciega; no hay FID, CLIPScore ni evaluaciones HumanEval-style publicadas.
- Se requiere `trust_remote_code=True` y `custom_code` para cargar el modelo: hay que auditar el codigo remoto antes de ejecutarlo en produccion.
- Sesgos conocidos: no disponibles; el autor solo declara la reponderacion de subconjuntos de anime, tipografia, dibujo, 3D y manos, y sugiere que el resto de categorias estan menos representadas en el ajuste fino.
- Riesgo de alucinacion: no aplica en el sentido estricto de un LLM, pero el modelo puede ignorar facetas del Pentachoron si no se proporciona la codificacion estructural completa; la metrica `CF3` (100 % de victoria frente a facetas silenciadas) solo cubre las condiciones evaluadas.
- Limitaciones de contexto: 4096 tokens de condicionamiento de texto/SceneDoc, con 10 % de dropout de `uncond` en entrenamiento; prompt largos fuera de ese rango no estan garantizados. No se documentan todavia capacidades de edicion de imagen (la variante `-edit` esta anunciada como proxima).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la cadena de modelos base (FLUX.2-klein-4B, Qwen3.5-2B, `qwen3.5-2b-think-symbolic-image`) puede imponer terminos adicionales; conviene verificar la licencia de cada base antes de distribuir pesos derivados.
- Al ser un checkpoint de 711 M con 1024 px nativos, la fidelidad de texto tipografico y de manos es el punto debil declarado y solo se ha reponderado, no garantizado; no hay metrica objetiva de esos dos subconjuntos.
- No se ha publicado informacion sobre cuantizaciones legitimas ni scripts de despliegue optimizados (vLLM, TensorRT); la inferencia se limita al flujo de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished
- Checkpoint de preentrenamiento base: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain
- Archivo de checkpoints y logs de entrenamiento: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2
- LoRA de condicionamiento simbolico de imagenes: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Encoder de texto base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proveedor del VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
