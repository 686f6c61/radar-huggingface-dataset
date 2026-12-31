# karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4

## Resumen

BX-NemoChonk-Nano-95B-Uncensored-MXFP4 es una cuantización GGUF v3 en formato MXFP4 creada por el usuario karwin7664 a partir de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un modelo derivado de la arquitectura Mistral 5 (mistral5) con capacidad image-text-to-text. El modelo original es un MoE de 95B de parámetros totales con 7B activos (A7B), 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo mixer), 512 expertos enrutados con 10 activos, dimensión latente D_lat de 768, exp_ff de 4096 y una ventana de contexto de 1M tokens. Esta versión ha sido "abliterated" y "uncensored", es decir, se ha eliminado total o parcialmente la alineación de rechazo para permitir respuestas sin filtros.

La relevancia de esta ficha radica en que el autor ha realizado una conversión sin recuantización de los expertos MoE: los 14.848 expertos (28 capas MoE × 512 expertos + 1 capa MTP × 512) se convierten bit a bit desde el formato OCP MXFP4 original (E2M1 intercalado + UE8M0) a GGML MXFP4 (tipo 39, SplitHalf32 E2M1 + UE8M0) mediante reordenamiento exacto de nibbles, con errores máximos de 0.0 y coseno de salida mínimo de 1.00000. El backbone denso se cuantiza a Q8_0 y las matrices sensibles se mantienen en precisión completa. Está orientado a GPUs Blackwell (sm_120/sm_120a) con Tensor Cores FP4 nativos, aunque también es cargable en Ampere y Volta mediante los motores CUDAXceed.

El repositorio ocupa 58,6 GB y acumula 2.517 descargas desde su creación el 25 de diciembre de 2026. La licencia es la mistral-5-ecosystem-open-weight-license, que impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral5), 40 capas de tronco: 28 MoE, 4 FFN densas, 8 solo mixer |
| Parametros totales | 95B (según nomenclatura del modelo); metadatos del Hub: 1.669.615.616 tensores de pesos |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos MoE, tipo GGML 39), Q8_0 (backbone denso), BF16 (tensores sensibles) |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) de 40 capas de tronco: 28 capas MoE con 512 expertos enrutados y 10 activos por token, 4 capas de FFN densas y 8 capas solo mixer. La dimensión latente D_lat es de 768 y la dimensión de feed-forward de expertos (exp_ff) es de 4096. Incluye una capa MTP (multi-token prediction) adicional con 512 expertos, lo que habilita decodificación especulativa. El modelo base es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview.

La cuantización realizada por karwin7664 es técnicamente destacable: los 14.848 expertos MoE (14.336 de las 28 capas MoE más 512 de la capa MTP) se convierten directamente desde OCP MXFP4 (E2M1 intercalado + UE8M0) a GGML MXFP4 (tipo 39, SplitHalf32 E2M1 + UE8M0) en disposición 3D uniforme (768, 4096, 512) / (4096, 768, 512) mediante reordenamiento exacto de nibbles, con w1_max_err = 0.0, exact_w2 = 14.848/14.848 y min_out_cos = 1.00000, es decir, sin pérdida por recuantización. Las 323 matrices de proyección densas (attention, dense_ffn, gdn/gdp, shared_expert, token) se mantienen en BF16 o Q8_0 según sensibilidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Razonamiento multi-paso y conversación multi-turno.
- Soporte de decodificación especulativa mediante la capa MTP incluida en la arquitectura.
- Capacidades multilingües en inglés, coreano, chino y japonés.
- Modelo "uncensored" y "abliterated": sin alineación de rechazo, lo que permite respuestas sin filtros de seguridad.
- Compatible con motores de inferencia CUDAXceed, BlackwellXceed, HopperXceed, AdaXceed, AmpereXceed, TuringXceed y VoltaXceed.
- No se ha documentado en la información disponible el soporte de tool calling, function calling ni agentes.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos abliterated frente a sus versiones alineadas, comparando tasas de rechazo y calidad de respuesta en dominios sensibles.
- Generación de código y análisis técnico: con 7B de parámetros activos y 1M de contexto, puede procesar repositorios completos o documentación extensa en una sola pasada, útil para revisión de código y generación de parches.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la capacidad image-text-to-text permiten analizar informes extensos con figuras, tablas o capturas integradas.
- Atención al cliente multilingüe en inglés, coreano, chino y japonés: el contexto largo permite mantener historiales de conversación extensos sin truncamiento.
- Despliegue en GPUs Blackwell con Tensor Cores FP4: el formato MXFP4 nativo maximiza el rendimiento en B200, B300, RTX PRO 6000 y RTX 50, adecuado para inferencia de alto throughput en entornos de investigación.
- Generación de datos sintéticos sin restricciones: para entrenamiento de modelos en dominios donde los filtros de seguridad bloquean contenido legítimo (por ejemplo, literatura, guiones o datasets de red teaming).
- Experimentación con decodificación especulativa: la capa MTP integrada permite medir ganancias de latencia en motores compatibles sin necesidad de un modelo draft externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 58,6 GB en disco; la inferencia requiere aproximadamente esa cifra más overhead de KV cache. Con contexto de 1M tokens, el KV cache puede añadir decenas de GB adicionales según la configuración.
- GPUs recomendadas: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) con soporte nativo sm_120a/121a para Tensor Cores FP4. También compatible con Hopper (H100 SXM5, H100 PCIe, H100 NVL, H200, GH200) y, en modo portable, con Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), Ampere (A100, RTX 30) y Volta (V100).
- No cabe en GPUs de consumo con menos de 64 GB de VRAM; las RTX 4090 (24 GB) y RTX 5090 (32 GB) no son suficientes para el modelo completo sin offload a CPU.
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura (BlackwellXceed, HopperXceed, AdaXceed, AmpereXceed, TuringXceed, VoltaXceed). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BX-NemoChonk-Nano-95B-Uncensored-MXFP4 | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF MXFP4 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | 1M | no disponible | Hugging Face (modelo base) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | 1M | no disponible | Hugging Face (modelo base original) |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido dañino, sesgado o ilegal. No es adecuado para despliegues orientados al público sin una capa de moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el contexto de 1M tokens puede aumentar el riesgo de degradación en posiciones intermedias si no se gestiona correctamente.
- Idiomas limitados a inglés, coreano, chino y japonés; no hay soporte documentado para español.
- Licencia mistral-5-ecosystem-open-weight-license: impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de cualquier despliegue en producción.
- Dependencia de motores CUDAXceed: no se documenta compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- La cuantización MXFP4 de los expertos es bit-exacta respecto al original, pero el backbone denso en Q8_0 introduce una pérdida mínima no cuantificada en la información disponible.
- El modelo está orientado a GPUs Blackwell; en arquitecturas anteriores el rendimiento puede degradarse al no aprovechar los Tensor Cores FP4 nativos.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla cloud Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- RunPod: https://runpod.io?ref=f5b5tjov
- Template y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
