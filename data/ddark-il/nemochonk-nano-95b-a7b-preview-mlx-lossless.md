# ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless es un repack en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario ddark-il para el runtime oMLX (versión 0.8.7 o superior con soporte de Mistral Large 5). No se trata de un modelo nuevo ni de un ajuste fino: el autor reempaqueta el checkpoint original cambiando el layout de tensores, nombres, sharding, empaquetado del tokenizer y formato de configuración para que pueda servirse en oMLX, sin reentrenar, destilar, podar ni recuantizar.

El modelo base es un Mixture-of-Experts multimodal de 95.200 millones de parámetros totales con 6.700 millones activos, 512 expertos enrutados (top-10) más un experto compartido, torre de visión Pixtral y cabeza MTP de profundidad 3. Su contexto alcanza 1.048.576 tokens y admite entrada de texto e imagen con salida de texto.

La relevancia de esta ficha radica en que el repack conserva la precisión nativa del release: los expertos enrutados mantienen MXFP4 y el resto de pesos BF16, de modo que "lossless" significa que la conversión no introduce nuevas aproximaciones numéricas, no que el checkpoint haya sido validado exhaustivamente en inferencia. El repositorio ocupa 63,2 GB y está orientado a Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 Nano Preview (NemoChonk): MoE híbrida con atención lineal GDP y sparse-MQA, torre de visión Pixtral y cabeza MTP de profundidad 3 |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B (512 expertos enrutados, top-10, más un experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 nativo en bancos de expertos enrutados; BF16 en tronco, embeddings, LM head, FFN densas, torre de visión y proyector; F32 en sesgos de router y escalares auxiliares. No es una cuantización uniforme de 8 bits |
| Idiomas soportados | 48 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MLX safetensors, 13 shards, 1.263 tensores (809 BF16, 338 F32, 58 U32, 58 U8) |
| Tamano del repo | 63,2 GB (~58,8 GiB de tensores más tokenizer y configuración) |
| Pipeline | image-text-to-text |
| Libreria | mlx (oMLX 0.8.7 o superior) |
| Esfuerzo de razonamiento | low, high, max (por defecto high) |

## Arquitectura y entrenamiento

El modelo base combina atención lineal GDP con sparse-MQA en una arquitectura híbrida MoE. Los 28 bancos principales de expertos enrutados más un banco de expertos MTP se almacenan en MXFP4 nativo (pesos empaquetados en U32 con escalas U8: 58 tensores de peso y 58 de escala). El tronco, embeddings, LM head, FFN densas y pesos densos MTP se guardan en BF16; la torre de visión Pixtral y el proyector multimodal también en BF16. Los sesgos de router, A_log, dt_bias y logits de residuo ancho se promueven a F32 en este repack.

La conversión se realizó con el sanitizador de releases de Mistral de oMLX 0.8.7 y su writer en streaming. El predicado de cuantización se envolvió para que solo pasaran los tensores de expertos MXFP4 ya empaquetados; el resto se escribió tal cual. Se remapearon nombres de tensores de Mistral/vLLM al layout MLX de oMLX, se fusionaron proyecciones donde oMLX lo exige, se retuvo la cabeza MTP de profundidad 3, la torre Pixtral y la configuración de atención híbrida de 1M de tokens, y se reconstruyó el tokenizer Tekken, la plantilla de chat y el procesador. Se añadió un generation_config.json con los valores de muestreo recomendados por Mistral. El autor declara que no hubo reentrenamiento, fine-tuning, destilación, poda ni recuantización, y que las comprobaciones puntuales contra el release original (embeddings, LM head, mtp_linear, FFN densas, proyección wq y bytes muestreados de expertos MXFP4) fueron exactas.

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Procesamiento multimodal de entrada: texto e imagen, con salida de texto (pipeline image-text-to-text).
- Soporte multilingüe en 48 idiomas, incluidos español, inglés, francés, alemán, portugués, italiano, japonés, coreano, ruso, chino, árabe y una amplia lista de lenguas de Asia meridional y Europa del Este.
- Contexto extenso de 1.048.576 tokens para conversaciones y documentos largos.
- Cabeza MTP (multi-token prediction) de profundidad 3, orientada a decodificación especulativa.
- Plantilla de chat reconstruida que reproduce el formato de Mistral, incluyendo secciones de herramientas y etiquetas think.
- Capacidad de tool calling y function calling según la plantilla de chat de Mistral reconstruida en el repack.
- Razonamiento multi-paso y uso en agentes, gracias al contexto de 1M de tokens y a los modos de esfuerzo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede sostener conversaciones multi-turno con historial muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el contexto de incidencias previas sin truncar.
- Análisis de documentos extensos con imágenes: al aceptar entrada de texto e imagen, permite procesar informes, contratos o manuales con figuras y tablas en una sola pasada de contexto.
- Generación de código en producción: la plantilla de chat reconstruida incluye secciones de herramientas, lo que facilita integrarlo en pipelines de CI/CD con tool calling para tareas de revisión y generación de parches.
- Asistentes de razonamiento en agentes: los modos low, high y max permiten ajustar el coste computacional según la tarea, desde respuestas rápidas hasta cadenas de razonamiento largas con la cabeza MTP.
- Despliegue local en Apple Silicon: al estar empaquetado en MLX safetensors y orientado a oMLX, es adecuado para ejecución en estaciones Mac con memoria unificada, sin depender de GPUs dedicadas.
- Aplicaciones multilingües: con 48 idiomas soportados, sirve para traducción, resumen y atención al cliente en mercados europeos y asiáticos con un único modelo.
- Procesamiento de imágenes en flujos documentales: la torre Pixtral en BF16 permite extraer información de capturas, formularios y diagramas dentro de un pipeline image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El payload del checkpoint es de ~58,8 GiB (63,1 GB) de tensores; la VRAM o memoria unificada necesaria para inferencia debe ser al menos de ese orden, según la cuantización y el runtime.
- El autor no proporciona cifras de VRAM estimada por cuantización; no disponible.
- GPU recomendadas: no disponible. El repack está orientado a Apple Silicon mediante MLX y oMLX.
- No cabe en GPUs de consumo convencionales por el tamaño del checkpoint (63,2 GB); requiere hardware con memoria suficiente, como estaciones Apple Silicon de gama alta o GPUs con 80 GB o más, sin datos confirmados por el autor.
- Opciones de despliegue: oMLX 0.8.7 o superior con soporte de Mistral Large 5 (PR #6567). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repack.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless (este repack) | 95,2 B totales / 6,7 B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX para oMLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2 B totales / 6,7 B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, checkpoint original |
| Otras alternativas MoE multimodales de ~100 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- El término "lossless" solo indica que la conversión no introduce nuevas aproximaciones numéricas; el autor advierte explícitamente de que el checkpoint no ha sido validado exhaustivamente en inferencia.
- La etiqueta automática "8-bit" del repositorio es engañosa: el valor de quantization en config.json es un valor por defecto del writer y los shards no contienen pesos de tronco en 8 bits ni tripletas peso/escala/sesgo no-expertas.
- Se omiten 112 tensores qscale_weight (escalas de bloque F32 de la ruta de ejecución FP8 del release); los pesos densos que describen siguen en BF16.
- Algunos escalares auxiliares BF16 (A_log, dt_bias, logits de residuo ancho) se almacenan como F32 en el layout de oMLX, y algunas proyecciones están fusionadas, por lo que los recuentos de tensores y algunos dtypes no coinciden uno a uno con el release original.
- El repack está destinado exclusivamente a oMLX 0.8.7 o superior; no es compatible con otros runtimes sin conversión adicional.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de fiabilidad en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ddark-il/NemoChonk-Nano-95B-A7B-Preview-MLX-Lossless
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime oMLX: https://github.com/jundot/omlx
- PR de soporte de Mistral Large 5 en oMLX: https://github.com/jundot/omlx/pull/6567
