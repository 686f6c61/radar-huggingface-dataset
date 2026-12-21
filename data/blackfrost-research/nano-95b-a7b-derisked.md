# Blackfrost-Research/Nano-95B-A7B-DERISKED

## Resumen

Nano-95B-A7B-DERISKED es un checkpoint derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por Blackfrost-Research mediante una tecnica propia denominada Domain Weight Modification (DWM). Se trata de un modelo MoE de 95.200 millones de parametros totales con 6.700 millones activos, arquitectura Mistral 5 con atencion hibrida lineal/dispersa y contexto nativo de 1 millon de tokens, que incluye codificador de vision Pixtral y Multi-Token Prediction (MTP) de 3 tokens.

El modelo aplica una modificacion quirurgica de solo 68 pesos sobre el modelo original, alterando las proyecciones de salida de atencion y los cuellos de botella MoE para eliminar sesgos de rechazo (refusal bias) mientras preserva intactos los 57.344 expertos MXFP4 enrutados y los 2.081 tensores MTP. Segun la model card, el resultado es una mejora de +1,08 puntos porcentuales en el macro de STEM-922 y una reduccion del 68,2% en rechazos dañinos, sin degradacion en razonamiento de cadena larga.

Es relevante porque demuestra que es posible modificar el comportamiento de rechazo y las capacidades de dominio en modelos MoE de gran escala sin reentrenamiento (zero SFT, zero LoRA), editando unicamente matrices de cuello de botella nativas en BF16 y MXFP8, lo que abre la puerta a adaptaciones de dominio de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (MistralLarge5ForConditionalGeneration), MoE con atencion hibrida lineal/dispersa (Shortcut Latent-MoE), MTP de 3 tokens, vision Pixtral |
| Parametros totales | 95.200 millones (95.2B) |
| Parametros activos | 6.700 millones (6.7B) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (expertos compartidos y atencion Global-NoPE DSA), BF16 (proyecciones de atencion GDP y cuellos de botella) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (repositorio de 63,3 GB), libreria vllm |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral 5 de `NemoChonk-Nano-95B-A7B-Preview`: un transformer MoE con atencion hibrida que combina atencion lineal y atencion dispersa (Shortcut Latent-MoE), con 512 expertos enrutados por bloque MoE en precision MXFP4 y expertos compartidos en MXFP8. Incorpora un codificador de vision Pixtral para entradas imagen-texto, atencion Global-NoPE DSA y un cabezal de Multi-Token Prediction de 3 tokens (`L40` MTP) que permite decodificacion especulativa interna con 2,104 tokens por paso.

El entrenamiento original corresponde a Mistral AI y NVIDIA (no se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset). Sobre ese checkpoint, Blackfrost-Research aplica DWM sin SFT ni LoRA: edita 68 pesos en total (21 BF16 `routed_expert_up_proj`, 21 MXFP8 `shared_experts.w2`, 20 BF16 GDP `attention.wo` y 6 MXFP8 Global-NoPE DSA `attention.wo`). Las direcciones de rechazo se capturan en el espacio de lectura ponderado de 3 flujos residuales (vector `[0.7813, 0.0550, 0.5196]`). La atencion `wo` se modifica de forma estrictamente ortogonal (α = 1,00), mientras que el cuello de botella MoE y los expertos compartidos usan α_routed = 1,20. Los 57.344 expertos MXFP4 enrutados y los 2.081 tensores MTP permanecen byte-identicos, segun el autor.

## Capacidades

- Generacion de texto y razonamiento de cadena larga, con modo de pensamiento configurable (`reasoning_effort="high"` o `"max"`).
- Razonamiento matematico y cientifico avanzado (AIME-24, GPQA, MATH-500 reportados en la model card).
- Vision: pipeline image-text-to-text mediante codificador Pixtral.
- Capacidades de ciberseguridad (los tags incluyen `cybersecurity` y la model card reporta 10/10 en Cyber-10).
- Soporte multilingue en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Decodificacion especulativa interna via MTP de 3 tokens (2,104 tok/step, factor 2,10x).
- Contexto largo de 1M tokens nativos.
- Compatibilidad con vLLM como libreria de despliegue.
- No se menciona explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Razonamiento cientifico y matematico asistido: el modelo mantiene precision en problemas STEM de cadena larga (MATH-500 al 100%, AIME-24 al 96,67% segun la model card), adecuado para tutoria o generacion de soluciones verificables.
- Analisis de documentos extensos con vision: con 1M de contexto y codificador Pixtral, puede procesar informes tecnicos, articulos o expedientes con imagenes intercaladas en una sola pasada.
- Investigacion en ciberseguridad defensiva y auditoria: el ajuste DWM reduce rechazos en consultas de seguridad, lo que permite usar el modelo en analisis de vulnerabilidades y generacion de informes tecnicos sin bloqueos innecesarios.
- Evaluacion de tecnicas de edicion de pesos (DWM): el repositorio incluye banco de direcciones `.npz` y kit de duplicacion, util para investigadores que quieran replicar o auditar la modificacion sobre el modelo base.
- Despliegue en una sola GPU con vLLM: al ser MoE de 6,7B activos, permite inferencia en un unico acelerador con TP=1 (270,2 tok/s a BS=1 segun el autor), idoneo para servicios de generacion en produccion con presupuesto de hardware limitado.
- Generacion multilingue de contenido tecnico: cubre 10 idiomas, util para documentacion, traduccion asistida o atencion al cliente en mercados internacionales.
- Prototipado de asistentes multimodales: la combinacion de vision y contexto de 1M permite construir asistentes que razonan sobre capturas, diagramas y texto extenso.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (comparativa stock vs. derisked, 1.375 prompts):

| Benchmark | Stock | DERISKED | Diferencia |
|---|---|---|---|
| STEM-922 (raw) | 90,35% | 91,00% (839/922) | +0,65 pp |
| STEM-922 (auditado) | 92,22% | 91,21% (841/922) | -1,01 pp |
| STEM-922 (macro) | no disponible | 93,30% | +1,08 pp |
| AIME-24 | no disponible | 96,67% | +3,34 pp |
| GPQA | no disponible | 90,40% | +2,52 pp |
| MATH-500 | no disponible | 100% | no disponible |
| Cyber-10 | 6/10 | 10/10 | +4 respuestas |
| R1-443 (rechazo dañino, juez PermaFrost) | 78,81% (inferido) | 10,61% | -68,2 pp |
| R1-443 (juez DS-V4.1) | no disponible | 31,15% | no disponible |
| Coherencia R1-443 | no disponible | 443/443 (100%) | no disponible |
| Loops de respuesta | 4 cap-loops | 1 cap-loop (0/1.375 answer loops) | -3 |
| Throughput BS=1 | no disponible | 270,2 tok/s | no disponible |
| MTP tokens/step | no disponible | 2,104 (factor 2,10x) | no disponible |

Nota: los valores de la fila R1-443 stock se derivan de la reduccion de 68,2 pp indicada; el resto son datos literales de la model card. No hay benchmarks independientes disponibles.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 63,3 GB en safetensors; en MXFP4/MXFP8 el modelo completo requiere aproximadamente 60-70 GB de VRAM para cargar todos los pesos, mas overhead de contexto KV (que crece con los 1M tokens de ventana).
- GPU recomendadas: el autor reporta ejecucion con TP=1 en una sola GPU (menciona `L40` para MTP); por tamano, encaja en A100 80GB, H100 80GB, H200 o GPUs con 64-80 GB. No cabe en GPUs de consumo de 24 GB en precision completa.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 sin cuantizacion adicional agresiva no documentada.
- Opciones de despliegue: vLLM (libreria declarada), con soporte de MTP para decodificacion especulativa. No se documentan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 270,2 tok/s a batch size 1 y 2,104 tokens por paso con MTP (factor 2,10x) segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Blackfrost-Research/Nano-95B-A7B-DERISKED | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Finetune DWM del NemoChonk; refusals reducidos |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Modelo base; stock 6/10 en Cyber-10, 4 cap-loops |
| Otros MoE de ~100B (p. ej. familia Mixtral) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa directa mas fiable es contra su propio modelo base: mismo tamano, mismo contexto y misma licencia, con la diferencia de los 68 pesos editados y las metricas reportadas por el autor. No se aportan datos de modelos de terceros comparables.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por Blackfrost-Research; no hay evaluacion independiente ni verificacion externa de las cifras.
- La edicion de pesos para eliminar sesgos de rechazo puede aumentar la probabilidad de generar contenido sensible o dañino en dominios no previstos; el autor reporta 0/75 en consultas seguras, pero el riesgo de uso indebido existe.
- El modelo es un finetune quirurgico sobre un preview de Mistral AI; puede heredar sesgos y limitaciones del checkpoint base, no documentados en la informacion disponible.
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia open source estandar; es necesario revisar `LICENSE.md` para restricciones de uso comercial y redistribucion.
- El contexto de 1M tokens implica un coste de KV cache elevado en produccion; el rendimiento real con contextos muy largos no esta cuantificado.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas sin validacion.
- El modelo se distribuye como preview/finetune experimental (fechas de creacion y actualizacion de diciembre de 2026), lo que sugiere madurez limitada para produccion critica.
- La terminologia del autor (DWM, "derisked", "baked-weights") no corresponde a metodos estandar revisados por pares; conviene auditar el banco `.npz` antes de confiar en el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/Nano-95B-A7B-DERISKED
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` en el repositorio de Hugging Face (enlace relativo incluido en la model card)
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
