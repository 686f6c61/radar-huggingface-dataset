# AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished

## Resumen

`lucia-diffusion-chicken-run-v2-1024-polished` es un checkpoint de generacion de imagen texto-a-imagen de 706 millones de parametros desarrollado por AbstractPowered (autor del Hub: AbstractPhil), publicado el 25 de diciembre de 2026 y actualizado el 27 de diciembre de 2026. Se trata del segundo hito de la familia `chicken-run-v2` a 1024 px: un modelo de difusion basado en transformer (DiT) con formulacion de flujo rectificado (`rectified-flow`), entrenado sobre latentes del VAE de `black-forest-labs/FLUX.2-klein-4B` y condicionado por un codificador de texto derivado de `Qwen/Qwen3.5-2B` con un LoRA especifico (`AbstractPhil/qwen3.5-2b-think-symbolic-image`).

La relevancia tecnica del modelo no esta en el tamano, sino en el mecanismo de control del razonamiento visual: incorpora un conmutador de fuerza de razonamiento de cuatro niveles (`0=off, 1=quick, 2=medium, 3=deep`) mas un valor continuo `reasoning_strength` en `[0, 1]`, junto con un desglose en cinco facetas (`ENTITY/LAYOUT/OPTICS/AFFECT/VERIFY`) denominado Pentachoron. El checkpoint activo es `v2.1-r3`, con 10.000 pasos adicionales de refinado sin mascara a 1024 px sobre `v2.1-r1`, y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para generacion de imagenes de alta resolucion en cinco cubos de aspecto nativos (de 1024x1024 a 1280x768), con soporte de prompting negativo entrenado mediante dropout `uncond` real, y forma parte de una cadena de checkpoints cuya siguiente pieza anunciada es una variante de edicion de imagen de doble fotograma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT-706M`: 24 capas, `d=1024`, `h=16`, RoPE axial 2D `GoldenIrrational`, atencion alterna `[chordal, softmax]` (`Golden_HybridChordal`), `Rotary FIND` en capas impares |
| Parametros totales | 711.333.421 (metadatos del Hub: 711.333.421) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en tokens de texto; 4.096 tokens latentes por vista a 1024 px en el entrenamiento de refinado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | safetensors (libreria `transformers`, `custom_code`) |
| VAE | `black-forest-labs/FLUX.2-klein-4B` (`subfolder="vae"`, latentes de 32 canales en fp32, parches 2x2 a tokens de 128 dimensiones) |
| Codificador de texto | `Qwen/Qwen3.5-2B` + LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (`cond_dim=2048`) |
| Resoluciones nativas | 1024x1024, 1152x896, 896x1152, 1280x768, 768x1280 |
| Tamano del repositorio | 8,7 GB |
| Pipeline | `text-to-image` |
| Descargas / likes | 117 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un DiT de flujo rectificado con 711.333.405 parametros, 24 capas, dimension de modelo 1024 y 16 cabezas. El posicionamiento espacial usa RoPE axial bidimensional con un esquema `GoldenIrrational`, y la atencion alterna entre variantes `chordal` y `softmax` bajo la denominacion `Golden_HybridChordal`, con `Rotary FIND` aplicado en las capas impares. La generacion opera sobre latentes de 32 canales producidos por el VAE de `black-forest-labs/FLUX.2-klein-4B`, convertidos a tokens de 128 dimensiones mediante parches 2x2. La condicion de texto proviene de `Qwen/Qwen3.5-2B` con el LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` y una dimension de condicionamiento de 2048.

El entrenamiento sigue un esquema progresivo de preentrenamiento en tres etapas, partiendo de ruido gaussiano sin ascendencia del modelo v1: `256px` con 14.000 pasos (`B_eff=256`, 3,58 millones de vistas, `shift=1.5`), `512px` con 16.000 pasos (`B_eff=128`, 2,05 millones de vistas, `shift=2.5`) y `1024px` con 14.000 pasos (`B_eff=128`, 1,79 millones de vistas, `shift=3.0`). Sobre la etapa base se aplico un refinado sin mascara a 1024 px (`v2.0`, 8.000 pasos, 1,02 millones de vistas) y posteriormente `v2.1-r1` (+3.800 pasos, 486.000 vistas) y `v2.1-r3` (+10.000 pasos, 1,28 millones de vistas de 4.096 tokens a 1024 px, con `lr=4.5e-5`, `x0_weight=0.25`, `roi_power=1.0`, `bg_teacher_weight=0.0` y un ancla de maestro solo de rejuego de 0,12) sobre 48.925 filas de rasgos limpios bajo Apache 2.0 mas un 30 % de rejuego de preservacion Core v2.

Entre los mecanismos especificos de razonamiento destaca el conmutador de fuerza: cuatro niveles nacidos a cero (`0` desactivado, `1` rapido, `2` medio, `3` profundo) mas el valor continuo `reasoning_strength` en `[0, 1]`, y un Pentachoron de cinco facetas (`ENTITY`, `LAYOUT`, `OPTICS`, `AFFECT`, `VERIFY`). Ademas incorpora `CoreImprint3D` y `SceneBlobBridge` con `w_3d=0.03`, que alimentan un subpredictor 3D ciego que en `v2.1-r3` alcanza una correlacion `r = 0.9264`, frente a 0.9103 en `v2.0`. El prompting negativo se entrena con dropout `uncond` real, lo que habilita guiado negativo desacoplado (variantes `3Br-Std Neg` y `x0-APG Neg`). No se documenta el uso de RLHF o DPO, ni la composicion detallada del dataset de entrenamiento.

## Capacidades

- Generacion de imagen texto-a-imagen a 1024 px en cinco relaciones de aspecto nativas, con funcionamiento multi-aspecto sin cambio de arquitectura.
- Control de esfuerzo de razonamiento mediante conmutador de cuatro niveles y valor continuo en `[0, 1]`, con monotonia estricta verificada sobre el conjunto de holdout de 256 muestras.
- Descomposicion de la condicion en cinco facetas (entidades, disposicion, optica, afecto, verificacion) mediante el mecanismo Pentachoron, orientada a prompts complejos con requisitos de composicion espacial e iluminacion.
- Subpredictor 3D ciego (`CoreImprint3D` + `SceneBlobBridge`) que actua como senal latente de consistencia de profundidad y volumen, con correlacion 0,9264.
- Prompting negativo real, entrenado con dropout `uncond`, con dos esquemas de guiado documentados.
- Inicializacion desde un codificador de lenguaje derivado de Qwen3.5-2B con LoRA de razonamiento simbolico, lo que permite alimentar descripciones estructuradas ademas de texto libre.
- Soporte de resolucion progresiva derivada del propio entrenamiento (el autor archiva los checkpoints de 256 px y 512 px como etapas intermedias).
- No se documenta soporte de tool calling, function calling, ni capacidades de audio o vision de entrada.

## Casos de uso

- Generacion de ilustracion editorial en produccion a 1024 px: el modelo produce imagenes en cinco relaciones de aspecto nativas, lo que permite cubrir cabeceras, formatos cuadrados y formatos verticales sin reencuadres.
- Control de calidad de prompts complejos: los cinco facetas del Pentachoron y el conmutador de razonamiento de cuatro niveles permiten escalar el esfuerzo de generacion en prompts con multiples entidades y restricciones de disposicion.
- Iteracion con guiado negativo: al estar entrenado con dropout `uncond` real, se puede usar prompting negativo para eliminar artefactos, estilos no deseados o elementos recurrentes.
- Investigacion sobre razonamiento en modelos de difusion: las metricas de monotonia estricta y las verificaciones contrafactuales del conjunto de holdout de 256 muestras hacen del modelo una base reproducible bajo Apache 2.0 para estudiar el efecto de la profundidad de razonamiento sobre el MSE de flujo.
- Prototipado de coherencia 3D y composicion espacial: el subpredictor 3D ciego con `r = 0.9264` permite evaluar si el modelo representa de forma implicita la profundidad de la escena.
- Generacion de imagenes de gran formato: los cubos de 1280x768 y 768x1280 cubren banners y formatos editoriales amplios a partir de 1024 px nativos.
- Entrenamiento futuro de edicion de imagen: el checkpoint es el punto de partida anunciado para `lucia-diffusion-chicken-run-v2-1024-edit`, un modelo de edicion de doble fotograma bajo Apache 2.0 y sobre datos `SynthEdit`.
- Reproducibilidad de investigacion: los checkpoints historicos (`stage_256px`, `stage_512px`, `stage_1024px`, `v2.0`, `v2.1-r1`, `v2.1-r2`, `v2.1-r3`) y los registros de entrenamiento estan archivados publicamente.

## Benchmarks y rendimiento

Los datos publicados corresponden a metricas internas de entrenamiento (error cuadratico medio de flujo y verificaciones contrafactuales), no a benchmarks estandar de generacion de imagen, y se evaluan sobre el mismo conjunto de holdout de 256 muestras con peso cero y digesto de ruido congelado (`2a2c9b61...`).

| Etapa | Resolucion | Pasos (vistas) | `shift` | 3d_off U / T / Q / M / D | 3d_on U / T / Q / M / D | CF3 OPTICS | CF5 Blind 3D r |
|---|---|---:|---:|---|---|---:|---:|
| Stage 1 | 256px | 14.000 (3,58M) | 1.5 | 0,7594 / 0,7497 / 0,7475 / 0,7469 / 0,7469 | 0,7184 / 0,7113 / 0,7079 / 0,7073 / 0,7073 | 95,31 % | 0,9267 |
| Stage 2 | 512px | 16.000 (2,05M) | 2.5 | 0,7017 / 0,6986 / 0,6978 / 0,6977 / 0,6976 | 0,6787 / 0,6762 / 0,6741 / 0,6739 / 0,6739 | 97,27 % | 0,9367 |
| Stage 3 (pretrain) | 1024px | 14.000 (1,79M) | 3.0 | 0,6669 / 0,6662 / 0,6658 / 0,6658 / 0,6658 | 0,6611 / 0,6606 / 0,6593 / 0,6593 / 0,6592 | 100,0 % | 0,8936 |
| Stage 3 (v2.0 polished) | 1024px | +8.000 (1,02M) | 3.0 | 0,6647 / 0,6641 / 0,6638 / 0,6638 / 0,6638 | 0,6587 / 0,6582 / 0,6571 / 0,6571 / 0,6571 | 100,0 % | 0,9103 |
| Stage 3 (v2.1-r1) | 1024px | +3.800 (486k) | 3.0 | 0,6649 / 0,6643 / 0,6639 / 0,6638 / 0,6638 | 0,6584 / 0,6578 / 0,6568 / 0,6568 / 0,6568 | 100,0 % | 0,9178 |
| Stage 3 (v2.1-r3, activo) | 1024px | +10.000 (1,28M) | 3.0 | 0,6635 / 0,6629 / 0,6625 / 0,6624 / 0,6624 | 0,6565 / 0,6559 / 0,6550 / 0,6550 / 0,6550 | 99,61 % | 0,9264 |

Notas adicionales de `v2.1-r3`: en `3d_off`, la secuencia estricta `U=0,663502 > T=0,662930 > Q=0,662473 > M=0,662447 > D=0,662443` con una mejora de `deep` frente a `text` de -0,000487 y tasa de acierto del 75,00 %; en `3d_on`, la secuencia `U=0,656474 > T=0,655892 > Q=0,655045 > M=0,655018 > D=0,654988` con -0,000904 y tasa de acierto del 80,08 %. El CF3 OPTICS de `v2.1-r3` se registra en 99,61 % con delta de -0,005522, y la dosis minima CF4 en 1,00 con convexidad estricta. La ganancia de `v2.1-r3` sobre `v2.1-r1` es de -0,001371 en MSE de flujo para `3d_off` y -0,001775 para `3d_on`, y la correlacion 3D ciega sube +0,0161 sobre `v2.0`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIPScore ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. A partir de los metadatos, el repositorio ocupa 8,7 GB y el modelo tiene 711,3 millones de parametros; el calculo exacto de VRAM depende de la precision de los pesos del DiT, del VAE de 32 canales en fp32 y del codificador `Qwen/Qwen3.5-2B` con su LoRA, datos que la ficha no detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible. El tamano del DiT (706M) sugiere que la carga del generador puede ser modesta, pero el repositorio de 8,7 GB y el codificador de 2B condicionan el requisito real.
- Opciones de despliegue: la model card declara `library_name: transformers` y la etiqueta `custom_code`, por lo que la via documentada es `transformers` con codigo personalizado del autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y tampoco se distribuye formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished` (v2.1-r3) | 711.333.421 | 4.096 tokens latentes por vista; 1024 px en 5 cubos de aspecto | MSE de flujo 0,6635 (3d_off) / 0,6565 (3d_on) en holdout de 256 muestras; CF5 r=0,9264 | Apache 2.0 | Hugging Face, 117 descargas, libreria `transformers` con `custom_code` |
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain` | no disponible (misma familia arquitectonica) | 1024 px, etapa base progresiva | MSE de flujo 0,6669 / 0,6611; CF5 r=0,8936 | Apache 2.0 | Hugging Face, archivo de etapas |
| `AbstractPowered/lucia-diffusion-chicken-run-v2-1024-edit` | no disponible | no disponible | no disponible (no publicado) | Apache 2.0 | Anunciado, no disponible aun |
| `black-forest-labs/FLUX.2-klein-4B` | ~4B (segun nomenclatura; cifra exacta no disponible) | no disponible | no disponible | no disponible en la informacion proporcionada | Usado como proveedor del VAE (`subfolder="vae"`) |

La comparacion directa con otros generadores texto-a-imagen de la misma categoria (por ejemplo, modelos de difusion de ~700M a 2B parametros) no se puede establecer con datos: no se dispone de FID, CLIPScore ni evaluaciones humanas del modelo, y las metricas publicadas son internas y no comparables con las de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. El entrenamiento se realizo sobre 48.925 filas de rasgos bajo Apache 2.0 cuyo origen y distribucion no se describen.
- Riesgo de alucinacion visual: el autor no publica evaluaciones de fidelidad semantica frente al prompt (distancias tipo CLIPScore o evaluaciones humanas), por lo que la adherencia al prompt no esta cuantificada.
- Idiomas: la ficha del Hub marca los idiomas como "no disponibles"; el codificador derivado de Qwen3.5-2B puede tener cobertura multilingue, pero el autor no documenta que idiomas soporta la generacion.
- Longitud de contexto: no se especifica la longitud maxima del prompt de texto; la unica cifra conocida es la de 4.096 tokens latentes por vista a 1024 px durante el refinado.
- Licencia: Apache 2.0 permite uso comercial, pero implica obligaciones de atribucion y aviso de cambios. El modelo depende del VAE de `black-forest-labs/FLUX.2-klein-4B` y del codificador `Qwen/Qwen3.5-2B`, cuyas licencias pueden imponer condiciones adicionales que el autor no detalla.
- Requiere `custom_code` y `trust_remote_code` en `transformers`, lo que implica ejecutar codigo del autor del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- Rendimiento no verificado frente a benchmarks de terceros: todas las cifras publicadas son internas del autor sobre un holdout de 256 muestras, con una sola semilla (digesto de ruido congelado), lo que limita la generalizacion estadistica.
- El checkpoint activo corresponde a `v2.1-r3`; las referencias a versiones previas (`v2.0`, `v2.1-r1`) deben apuntarse a las subcarpetas `stages/` para evitar confundir pesos.
- El modelo no dispone de version de edicion ni de funcionalidades de salida estructurada; la edicion de imagen queda anunciada en un checkpoint posterior no publicado.
- El repositorio ocupa 8,7 GB y solo registra 117 descargas con 0 likes, sin validacion de la comunidad ni informes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-polished
- Checkpoint de preentrenamiento base: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-v2-1024-pretrain
- Archivo de etapas y registros de entrenamiento: https://huggingface.co/AbstractPhil/lucia-diffusion-chicken-run-v2
- Codificador de texto base: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de razonamiento simbolico: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE de referencia: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
