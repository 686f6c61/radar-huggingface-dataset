# karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4

## Resumen

`karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4` es una conversión a GGUF v3 del modelo `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, a su vez derivado del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo Mixture-of-Experts (MoE) con arquitectura Mistral 5 y capacidad de visión (encoder Pixtral), preparado para ejecutarse en GPUs Blackwell mediante formatos de precisión reducida MXFP4. El autor lo distribuye como un conjunto de ficheros GGUF con cuantización MXFP4 para los expertos MoE y Q8_0 para la parte densa.

La conversión se anuncia como "bit-exacta" en los expertos MoE (14.848 expertos, sin re-cuantización) y con Q8_0 para las matrices densas sensibles, manteniendo además tensores seleccionados en BF16 y F32 exactos. Incluye dos ficheros sidecar: un módulo MTP de decodificación especulativa (1,68 GiB) y el encoder visual Pixtral en BF16 (3,11 GiB). El modelo es una variante "uncensored" / "abliterated" y está etiquetado con la licencia `mistral-5-ecosystem-open-weight-license`.

El interés actual radica en que combina un MoE de gran escala con contexto de 1M tokens, visión y decodificación especulativa nativa, empaquetado en GGUF listo para motores del ecosistema Xceed (CUDAXceed, BlackwellXceed) y con compatibilidad declarada para otras generaciones de NVIDIA. Es relevante para quien necesite evaluar un MoE multimodal sin restricciones editoriales en su contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (transformer MoE con mezcladores SSM/híbridos, 40 capas de tronco: 28 MoE, 4 FFN densas, 8 solo mixer) |
| Parametros totales | 95B (según nombre del modelo; los metadatos del Hub declaran 1.669.615.616 parámetros, dato inconsistente con el nombre) |
| Parametros activos | 7B (según sufijo A7B del modelo base) |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | MXFP4 (expertos MoE, formato OCP E2M1+UE8M0), Q8_0 (matrices densas), BF16 y F32 exactos para tensores sensibles |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF v3 (incluye sidecars MTP y Vision en GGUF) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, de arquitectura Mistral 5 con 40 capas de tronco divididas en 28 capas MoE, 4 capas de FFN densas y 8 capas solo de mixer. El bloque MoE emplea 512 expertos enrutados con 10 activos, dimensión latente D_lat = 768 y dimensión de expansión exp_ff = 4096. La model card menciona además componentes híbridos tipo SSM/GDN/GDP (`ssm_alpha`, `ssm_beta`, `ssm_conv1d`, `ssm_a`) y proyecciones de un indexador DSA, lo que indica una arquitectura híbrida con atención dispersa o selectiva.

Esta versión concreta no ha sido entrenada por el autor, sino convertida a partir de la variante `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (una versión abliterated/uncensored del modelo de Mistral). La conversión reorganiza los pesos MXFP4 originales (E2M1 intercalado + UE8M0) en GGML MXFP4 (tipo 39, SplitHalf32) mediante reordenación de nibbles, verificada con error máximo 0.0 y coseno mínimo de salida 1.00000. Las 323 matrices densas BF16 se cuantizan a Q8_0 con SQNR medio de 45.274 dB y mínimo de 41.065 dB. Los datos de entrenamiento originales (tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno y razonamiento.
- Procesamiento multimodal imagen-texto mediante encoder Pixtral incluido como sidecar BF16.
- Decodificación especulativa nativa con módulo MTP (Multi-Token Prediction) de 3 tokens.
- Soporte de arquitectura MoE con enrutamiento eficiente (10 de 512 expertos activos por token).
- Capacidades multilingües en inglés, coreano, chino y japonés.
- Variante "abliterated" / "uncensored": se ha reducido o eliminado el rechazo ante contenidos sensibles.
- Contexto de hasta 1M tokens.
- Soporte de herramientas y agentes: no disponible en la información proporcionada.

## Casos de uso

- Generación de código asistida en pipelines de desarrollo: el modelo, al ser MoE de 7B activos y 95B totales, permite inferencia económica en GPUs Blackwell con cuantización MXFP4, manteniendo calidad de modelo grande en tareas de programación.
- Atención al cliente con contexto largo: los 1M tokens de ventana permiten mantener conversaciones extensas o documentación completa de producto sin truncar historial.
- Análisis de documentos e imágenes: con el encoder Pixtral sidecar puede extraer información de capturas, diagramas o formularios junto con texto.
- Investigación en seguridad de IA y red-teaming: la variante abliterated permite estudiar comportamientos sin mecanismos de rechazo en entornos controlados de evaluación de riesgos.
- Generación de contenido creativo multilingüe: soporta en, ko, zh y ja, útil para localización de contenidos o asistentes regionales.
- Evaluación de infraestructuras Blackwell: el modelo serve como referencia para medir rendimiento FP4 Tensor Core y decodificación especulativa MTP en sm_120.
- Prototipado de agentes con contexto masivo: aunque no se confirma tool calling, la ventana de 1M permite experimentar con agentes basados en historial extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye métricas de fidelidad de la conversión: error máximo nulo en expertos (w1_max_err = 0.0, exact_w2 = 14.848/14.848), coseno mínimo de salida 1.00000, SQNR medio de Q8_0 de 45.274 dB y mínimo de 41.065 dB. No son benchmarks de capacidad, sino de preservación numérica.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 58.6 GB; la parte densa en Q8_0 ocupa 4.299 GiB en GPU más 0.797 GiB de embeddings en host. Los expertos MXFP4 dominan el resto.
- GPU recomendadas: Blackwell nativas (B200, RTX PRO 6000, RTX 50, DGX Spark) para velocidad FP4 Tensor Core; compatibilidad declarada con Ampere (A100, RTX 30), Ada (RTX 40, L40S), Turing (T4, 2080 Ti) y Volta (V100) mediante ejecución portable CUDA Q8-activación.
- No cabe en una GPU de consumo típica de 24 GB por el tamaño total; puede requerir offload de expertos a RAM o disco, con penalización de latencia.
- Despliegue: motores del ecosistema Xceed (CUDAXceed, BlackwellXceed, AdaXceed, AmpereXceed, TuringXceed, VoltaXceed). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BX-NemoChonk-Nano-95B-Uncensored-MXFP4 | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Variante abliterated, GGUF MXFP4, sidecars MTP y visión |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | 1M | No disponible | Modelo base original sin abliteración |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | No disponible | No disponible | Variante abliterated sin cuantizar |

No se dispone de comparativas de rendimiento con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored" / "abliterated", el modelo puede generar contenido sensible o inapropiado sin rechazo; requiere filtros externos en producción.
- Riesgo de alucinación estándar en modelos de lenguaje; no se dispone de datos de evaluación.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones específicas para uso comercial; es necesario revisar el texto completo antes de desplegar.
- Los metadatos del Hub indican 1.669.615.616 parámetros, incoherente con el nombre "95B"; conviene verificar el tamaño real de los pesos en producción.
- Ejecución limitada a los motores Xceed declarados; otros runtimes GGUF no están confirmados.
- Soporte de tool calling y agentes no confirmado en la documentación.
- Idiomas: solo en, ko, zh, ja según la model card; el español no está listado.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4
- Modelo base abliterated: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Adaptador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
