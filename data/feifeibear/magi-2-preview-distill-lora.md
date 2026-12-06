# feifeibear/MAGI-2-Preview-Distill-LoRA

## Resumen

MAGI-2-Preview-Distill-LoRA es un adaptador LoRA experimental para el modelo de generación de vídeo con audio MAGI-2-preview, desarrollado por el usuario feifeibear sobre los pesos base de sand-ai. El adaptador implementa una destilación de pasos que reduce la inferencia del profesor original de 100 pasos con CFG (classifier-free guidance) a un esquema de 8 NFE (evaluaciones de función neuronal) sin CFG, manteniendo una sola rama de cómputo. Se distribuye como un fichero de delta LoRA de 197.150.877 bytes (aproximadamente 188 MiB) con 448 tensores sobre 224 capas lineales objetivo, rango 32 y alpha 32, lo que supone 49,25 millones de parámetros adicionales.

El adaptador no es un modelo autónomo: requiere los pesos exactos del modelo base `sand-ai/MAGI-2-preview` en la revisión `2dea51b64db47ee5b4402d36fd90829a0c58913b` y el código upstream `SandAI-org/MAGI-2-preview` en el commit `f68a0f9b`, ambos bajo licencia Apache-2.0. La fusión debe realizarse mediante las herramientas del repositorio `feifeibear/MAGI-2-Preview-Distill`, que incluyen la función de merge in-place y la validación de huella canónica por bytes de las 224 capas.

Su relevancia radica en que reduce drásticamente el coste computacional de la generación de vídeo con audio (de 100 pasos CFG a 8 pasos sin CFG), un factor crítico para despliegues en producción. No obstante, el propio autor lo etiqueta como experimental y advierte que no ha sido verificado para carga directa con PEFT o Diffusers de Hugging Face, y que su calidad no equivale al profesor de 100 pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32, alpha 32) sobre modelo base de generación de vídeo con audio MAGI-2-preview; 448 tensores en 224 capas lineales objetivo, incluyendo objetivos por grupo de `CustomGroupedLinear` |
| Parámetros totales | 49,25 millones de parámetros en el adaptador (el modelo base no reporta cifra en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de generación de vídeo; ventana temporal de 10 s a 448×256 en el entrenamiento reportado) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en precisión completa; no se reportan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo base es de generación audiovisual; se menciona renderizado de texto en inglés en las limitaciones) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch state dict con deltas LoRA); no compatible con carga directa PEFT/Diffusers según el autor |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la arquitectura del modelo base MAGI-2-preview, del que no se detallan en la información disponible los pormenores internos (tipo de transformer, mecanismo de atención o diseño del decodificador audiovisual). Lo que sí se especifica es la estructura del delta LoRA: 448 tensores distribuidos en 224 capas lineales objetivo, con rango 32 y alpha 32, incluyendo objetivos por grupo en módulos `CustomGroupedLinear`. El fichero tiene un SHA256 completo (`65e25c351713937f58d981e1a896ff8ebf6126b1f110046c0ffdc03a82d807cd`) y un tamaño exacto de 197.150.877 bytes.

El entrenamiento consistió en destilación de pasos (step distillation) a partir de 36 trayectorias offline de un profesor de 100 pasos con CFG, empleando Self-Forcing rollout. La resolución de entrenamiento fue 448×256 con clips de 10 segundos. El esquema de inferencia resultante es de 8 NFE sin CFG, con una única rama y un calendario de sigmas de 9 nodos (`knots_8_sigmas`, shift=7.0) cuyos valores van de 0.9998570084571838 a 0.0. La innovación técnica principal es, por tanto, la reducción de 100 pasos CFG a 8 pasos sin CFG mediante destilación, con un esquema de ruido y merge in-place verificado por huella canónica por bytes.

## Capacidades

- Generación de vídeo con audio sincronizado (audio-video generation) a partir de prompts de texto, en el esquema de 8 NFE sin CFG.
- Destilación de pasos: inferencia en 8 evaluaciones de función neuronal frente a las 100 del profesor con CFG.
- Fusión in-place del adaptador sobre el modelo base mediante `merge_lora_into_base_model` o `merge_lora_into_state_dict`, con verificación opcional (`verify=True`) y manifiesto de sidecar entre procesos.
- Validación de integridad: comprobación de la huella canónica por bytes de las 224 capas fusionadas (`assert_merged_fingerprint`).
- Gestión de ciclo de vida de offload: backup de 3 tuplas con `OffloadUtils.offload()/load()` refrescado tras el merge.
- No se reportan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo; el adaptador es específico de generación audiovisual.

## Casos de uso

- Generación de vídeo corto con audio para prototipado rápido: el esquema de 8 NFE sin CFG permite iterar sobre prompts en 448×256 y 10 s con un coste de cómputo muy inferior al profesor de 100 pasos, adecuado para equipos que exploran ideas antes de renderizar en calidad final.
- Investigación en destilación de modelos generativos: el adaptador y su tooling de merge verificable sirven como caso de estudio reproducible de destilación de pasos con Self-Forcing y validación por huella de bytes, útil para grupos que investigan aceleración de difusión.
- Pruebas de integración en pipelines de generación audiovisual: al reducir los pasos de inferencia, puede integrarse en flujos automatizados de creación de clips con audio donde el throughput importa más que la fidelidad máxima.
- Evaluación comparativa de esquemas de muestreo: el calendario de 9 nodos y el merge in-place permiten a investigadores comparar 8 NFE sin CFG frente al profesor de 100 pasos CFG sobre los mismos prompts, con métricas proxy reportadas (MSE, coseno, STFT).
- Generación de material de previsualización para producción de vídeo: clips de 10 s a 448×256 con audio pueden emplearse como animáticas o previsiones antes del render final a mayor resolución.
- Desarrollo de herramientas de fusión y validación de LoRA: el repositorio de tooling (`merge_lora.py`, manifiestos, fingerprints) es reutilizable como referencia para otros adaptadores que requieran merge verificado sobre modelos base grandes.
- Despliegue en entornos con GPUs limitadas: el autor reporta entrenamiento en 4 GPUs de aproximadamente 72 GiB, y la reducción a 8 NFE disminuye la carga de inferencia, lo que facilita pruebas en configuraciones multi-GPU moderadas.

## Benchmarks y rendimiento

El autor reporta métricas proxy sobre 12 prompts de estrés retenidos (448×256, 10 s, 6 buckets), comparando v2 frente a v1. No se presentan comparaciones con otros modelos ni benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a este dominio).

| Métrica (proxy) | v1 | v2 | Mejora |
|---|---|---|---|
| MSE | 0.9680 | 0.8096 | 12/12 prompts mejoran |
| Coseno | 0.6918 | 0.7415 | 12/12 prompts mejoran |
| STFT coseno (audio 16 kHz mono) | 0.6352 | 0.7046 | 12/12 prompts mejoran |
| Ratio de flash frames | 1.61% | 0.67% | 12/12 prompts mejoran |
| Fotogramas negros | — | 0% | — |

Advertencias del autor sobre estas métricas: el SSIM reportado es un proxy de media/varianza de luminancia global por fotograma, no un SSIM estándar de ventana deslizante local; el STFT usa audio mono a 16 kHz; y los fallos de extracción con relleno de ceros pueden confundir fallo de decodificación con silencio real. Estas métricas no constituyen una aceptación de calidad perceptiva, sincronización labial ni especificación completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el adaptador; el autor reporta entrenamiento en 4 GPUs de aproximadamente 72 GiB cada una (BF16, multi-GPU).
- GPUs recomendadas: el rango reportado (aproximadamente 72 GiB) corresponde a A100 80 GB o H100 80 GB; no se confirma compatibilidad con GPUs de consumo.
- ¿Cabe en GPU de consumo? No confirmado; el adaptador en sí ocupa unos 188 MiB, pero requiere el modelo base completo y su proceso de merge, cuyo footprint no se detalla.
- Opciones de despliegue: el autor indica que no ha sido verificado para carga directa con PEFT ni Diffusers de Hugging Face; el despliegue debe hacerse mediante el tooling de `feifeibear/MAGI-2-Preview-Distill` (merge in-place u offline state_dict) junto con el código upstream `SandAI-org/MAGI-2-preview`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la reducción a 8 NFE frente a 100 pasos CFG implica una disminución del coste de inferencia, pero no se publican cifras de latencia ni de frames por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación más directa es con el propio profesor y con la versión anterior del adaptador:

| Modelo | Parámetros | Pasos de inferencia | CFG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-Preview-Distill-LoRA v2 (este) | 49,25 M en adaptador | 8 NFE | No | Apache-2.0 | Hugging Face (adaptador) |
| MAGI-2-Preview-Distill v1 | no disponible | 8 NFE | No | Apache-2.0 | Hugging Face |
| Profesor MAGI-2-preview (100 pasos CFG) | no disponible | 100 | Sí | Apache-2.0 | Hugging Face (`sand-ai/MAGI-2-preview`) |

No se han identificado en la información disponible otros adaptadores de destilación de pasos para generación de vídeo con audio con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es equivalente al profesor de 100 pasos CFG: la calidad es inferior, especialmente en texto pequeño en inglés (por ejemplo, rótulos de neón tipo "OPEN 24H") y en bordes finos en escenas oscuras o primeros planos, que quedan más suaves.
- No es un lanzamiento final de 15 s en tiempo real; el alcance verificado es 448×256 y 10 s.
- Los prompts de movimiento rápido pueden conservar aproximadamente un 1% de fotogramas con parpadeo residual.
- El adaptador no funciona de forma autónoma: requiere los pesos exactos del modelo base en la revisión indicada y el código upstream en el commit indicado; no ha sido verificado para carga directa con PEFT o Diffusers.
- No se debe fusionar dos veces sobre el mismo modelo base; el tooling incluye guardas de manifiesto entre procesos, pero el uso incorrecto puede corromper los pesos.
- Las métricas reportadas son proxies (SSIM de luminancia global, STFT mono 16 kHz) y no constituyen aceptación de calidad perceptiva ni de sincronización labial.
- Quedan abiertas la repetibilidad run-to-run en multi-GPU BF16, la evaluación conjunta de destilación y cuantización, y la evaluación humana ciega GSB.
- Las comprobaciones de múltiples duraciones (5 s/15 s, 12,5 fps nativo, 15 s = 185 fotogramas/14,80 s), resoluciones superiores (640×384, 896×512) y ejecuciones I2V sintéticas de 0,5 s son solo smoke checks históricos, no validaciones de calidad.
- Riesgo de sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo generativo audiovisual, la fidelidad al prompt no está garantizada.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución upstream indicada en el fichero NOTICE y las condiciones del modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/feifeibear/MAGI-2-Preview-Distill-LoRA
- Repositorio de tooling de destilación y merge: https://huggingface.co/feifeibear/MAGI-2-Preview-Distill
- Modelo base: https://huggingface.co/sand-ai/MAGI-2-preview
- Código upstream: https://github.com/SandAI-org/MAGI-2-preview (commit `f68a0f9b`)
