# mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantización de precisión mixta en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicada por la comunidad mlx-community el 18 de diciembre de 2026 y actualizada el 22 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B activos, que combina capas de atención lineal con compuertas y atención multi-query dispersa, enruta 512 expertos por capa MoE y acepta entradas de texto e imagen mediante un codificador de visión propio.

La relevancia de esta ficha está en que permite ejecutar un modelo de 95B en hardware Apple Silicon con un checkpoint de unos 46,5 GiB de almacenamiento efectivo (3,992 bits por peso de media), gracias a la cuantización oQ3e de oMLX, que aplica 3 bits a los expertos enrutados y precisión variable al resto de proyecciones según su sensibilidad medida. Incluye el modelo de lenguaje, el codificador de visión y la cabeza de predicción multi-token (MTP).

Se requiere oMLX v0.8.6 o superior, la primera versión con soporte para Mistral 5; versiones anteriores no pueden cargar el checkpoint. La licencia es la Mistral 5 Ecosystem Open-Weight License, heredada del modelo origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal con compuertas y atención multi-query dispersa, más codificador de visión y cabeza MTP |
| Parametros totales | 95,2B (modelo base); 100,162B lógicos en el checkpoint cuantizado, incluyendo visión (1,670B) y cabeza MTP (3,300B) |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e de precisión mixta: affine 3-bit grupo 64 (90,048% de los pesos), MXFP4 grupo 32 (3,216%), affine 8-bit grupo 64 (4,989%) y BF16 (1,747%); media efectiva de 3,992 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en Hugging Face) |
| Formato de pesos | MLX, safetensors (46,548 GiB de almacenamiento total; repositorio de 99,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral 5 (familia Mistral Large 5) que alterna capas de atención lineal con compuertas y atención multi-query dispersa, y enruta 512 expertos por capa MoE con 6,7B parámetros activos de 95,2B totales. El checkpoint integra tres componentes: el modelo de lenguaje (95,192B lógicos, 41,748 GiB), el codificador de visión (1,670B, 3,110 GiB) y la cabeza de predicción multi-token (3,300B, 1,690 GiB), que permite decodificación especulativa nativa.

La cuantización oQ3e se realizó desde el checkpoint original de Mistral mediante oQ (oMLX), con 3 bits para los expertos enrutados, asignación de precisión por sensibilidad medida por capa para las demás proyecciones y refinamiento de los códigos de expertos contra activaciones de calibración con una matriz de importancia (128 muestras). En la actualización del 22 de diciembre de 2026 los pesos del tronco se redondean a FP8 antes de cuantizar, replicando la forma en que se sirve la publicación oficial. No se han publicado detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional y entrada combinada de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generación de código: la divergencia KL frente al original redondeado a FP8 es de 0,018 en 64 prompts de código, con un 98,97% de coincidencia top-1.
- Capacidad multilingüe: divergencia KL de 0,60 en 304 prompts del conjunto aya, con un 74,3% de coincidencia top-1.
- Predicción multi-token (MTP) para decodificación especulativa mediante la cabeza MTP incluida.
- Procesamiento de imágenes mediante el codificador de visión incluido en el checkpoint.
- No se ha documentado en la información disponible el soporte de tool calling, function calling ni de flujos agénticos multi-paso.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta texto e imagen en un mismo checkpoint y puede desplegarse en un Mac con Apple Silicon usando oMLX, lo que permite asistencia con fotografías o capturas de pantalla sin enviar datos a la nube.
- Autocompletado y generación de código en estaciones de trabajo: el 98,97% de coincidencia top-1 con el original en prompts de código lo hace adecuado para completado y revisión de código en entornos donde no se puede usar API externa.
- Atención al cliente multilingüe: los 304 prompts multilingües de aya con un 74,3% de coincidencia top-1 indican capacidad razonable en varios idiomas, útil para respuestas de soporte en un único modelo local.
- Investigación sobre cuantización extrema: el checkpoint publica la distribución de bits por componente, lo que permite reproducir experimentos de precisión mixta y medir el impacto de 3 bits en expertos enrutados frente al modelo de referencia.
- Decodificación especulativa experimental: la cabeza MTP incluida permite evaluar técnicas de predicción multi-token y medir aceleraciones reales frente a decodificación autorregresiva estándar.
- Prototipado de modelos MoE de 95B en equipos de desarrollo con macOS: con 46,5 GiB de almacenamiento y 6,7B parámetros activos, es viable probar arquitecturas de gran tamaño en máquinas de desarrollo que no disponen de GPUs de datacenter.

## Benchmarks y rendimiento

| Metrica | Antes (2026-12-18) | Ahora (2026-12-22) | Notas |
|---|---|---|---|
| Divergencia KL (multilingüe, aya, 304 prompts) | 0,62 (73,5% top-1) | 0,60 (74,3% top-1) | Frente al original redondeado a FP8; menor es mejor |
| Divergencia KL (código, 64 prompts) | 0,021 (98,90% top-1) | 0,018 (98,97% top-1) | Frente al original redondeado a FP8; menor es mejor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 46,548 GiB para los pesos del checkpoint (el repositorio completo ocupa 99,1 GB, presumiblemente por versiones duplicadas); la actualización del 22 de diciembre supone volver a descargar unos 49 GB.
- VRAM o memoria unificada estimada: aproximadamente 47 GiB de pesos más la caché KV y los buffers de activación, por lo que se requieren equipos con al menos 64 GiB de memoria unificada; el requisito exacto no está disponible.
- Cabe en GPU de consumo: no en GPUs NVIDIA de 24 GiB; sí en Apple Silicon de gama alta con 64 GiB o más (Mac Studio M2 Ultra, M3 Ultra) y, en el límite, en MacBook Pro de 64 GiB.
- Opciones de despliegue: exclusivamente MLX mediante oMLX v0.8.6 o superior, con los parches de Mistral 5 (jundot/omlx#6567 y jundot/omlx#6837). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95,2B totales, 6,7B activos | no disponible | MLX oQ3e, 3,992 bits/peso | Mistral 5 Ecosystem Open-Weight License | Hugging Face, requiere oMLX ≥ v0.8.6 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B totales, 6,7B activos | no disponible | FP8 (servido oficialmente) | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras cuantizaciones MLX del mismo modelo base | no disponible | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible.
- Riesgo de alucinación: no cuantificado; la cuantización a 3 bits en los expertos introduce divergencia medible (KL de 0,60 frente al original en multilingüe y 0,018 en código).
- Idiomas soportados: no se detallan; la métrica multilingüe indica capacidad, pero no una lista oficial de idiomas, y la coincidencia top-1 en multilingüe cae al 74,3%, considerablemente por debajo del 98,97% en código.
- Longitud de contexto: no disponible; no se puede asumir capacidad de contexto largo sin confirmación.
- Licencia: Mistral 5 Ecosystem Open-Weight License; puede imponer restricciones al uso comercial, por lo que hay que revisar LICENSE.md antes de desplegar en producción.
- Compatibilidad: la carga depende de oMLX v0.8.6 o superior; versiones anteriores fallan al cargar el checkpoint.
- Redondeo a FP8 del tronco antes de cuantizar: cualquier despliegue con precisión distinta a la versión del 22 de diciembre puede diferir ligeramente en la salida.
- Repositorio de 99,1 GB para 46,5 GiB de pesos; planificar el espacio y el ancho de banda de descarga.
- Soportes de tool calling y agentes no documentados: no asumirlos en producción sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR de soporte de Mistral 5: https://github.com/jundot/omlx/pull/6567
- PR de redondeo a FP8 previo a cuantización: https://github.com/jundot/omlx/pull/6837
- Commit de referencia de oMLX: https://github.com/jundot/omlx/commit/a1df4a17
