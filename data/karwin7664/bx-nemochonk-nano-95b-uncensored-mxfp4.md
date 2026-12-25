# karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4

## Resumen

BX-NemoChonk-Nano-95B-Uncensored-MXFP4 es una conversión a GGUF v3 del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un modelo MoE multimodal de arquitectura Mistral 5 derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 y su objetivo es ofrecer una versión cuantizada en MXFP4 (con el backbone denso en Q8_0) optimizada para GPUs Blackwell con Tensor Cores FP4 nativos (sm_120/sm_120a), manteniendo una conversión bit-exacta de los expertos MoE sin recuantización adicional.

El modelo combina 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo de mezclador), 512 expertos enrutados con 10 activos, dimensión latente de 768, FF de experto de 4096 y una ventana de contexto declarada de 1M tokens. Incluye un codificador de visión Pixtral como sidecar y un borrador MTP para decodificación especulativa de 3 tokens.

Su relevancia radica en que es una variante "uncensored/abliterated" orientada a usos sin restricciones de alineamiento y en la preservación de precisión de los pesos originales en cuantizaciones FP4 para hardware Blackwell, algo poco habitual en checkpoints GGUF. No obstante, las métricas de uso y descargas son cero en el momento de la ficha y la documentación disponible es predominantemente técnica sobre el proceso de conversión, no sobre rendimiento del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Mistral 5 / `mistral5`): 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo mezclador), 512 expertos enrutados con 10 activos, D_lat = 768, exp_ff = 4096, componente de visión Pixtral |
| Parámetros totales | 95.192.439.007 (95B), según el README; los metadatos del Hub informan de 1.669.615.616 (probablemente correspondiente a un sidecar o metadato parcial) |
| Parámetros activos | ~7B (la denominación A7B del modelo base indica aproximadamente 7.000 millones activos) |
| Longitud de contexto | 1M tokens (según el README) |
| Tipos de cuantización | MXFP4 (tipo GGML 39, SplitHalf32 E2M1 + UE8M0) en expertos MoE; Q8_0 en backbone denso; BF16 y F32 exactos en tensores sensibles; BF16 en el encoder de visión |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF v3 (3 shards principales de ~18,14 + 17,82 + 13,78 GiB, más sidecars MTP y Vision) |

## Arquitectura y entrenamiento

La arquitectura es Mistral 5 (`mistral5`), un transformer MoE con 40 capas de tronco divididas en 28 capas MoE, 4 capas FFN densas y 8 capas solo de mezclador. Cada capa MoE tiene 512 expertos enrutados con 10 activos y una dimensión de experto de 4096. Se menciona también un componente lineal recurrente (`gdn`/`gdp`, con tensores `ssm_alpha`, `ssm_beta`, `ssm_conv1d`, `ssm_a`), lo que sugiere una combinación de atención y capas recurrentes o de estado de espacio. El modelo base está entrenado por Mistral (mistralai/NemoChonk-Nano-95B-A7B-Preview) con un componente multimodal Pixtral.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni los métodos de alineamiento (RLHF, DPO) del modelo base o de la variante uncensored. La variante "Uncensored" se describe como abliterated, es decir, con las direcciones de rechazo eliminadas mediante técnicas de edición de pesos, pero no se detalla el procedimiento. La ficha técnica se centra en el proceso de conversión: los 14.848 expertos enrutados se convierten directamente desde OCP MXFP4 (E2M1 intercalado + UE8M0) a MXFP4 GGML en disposición 3D uniforme (768×4096×512) sin recuantización, con error máximo de w1 igual a 0,0, 14.848/14.848 w2 exactos y coseno mínimo de salida de 1,00000. Los 323 tensores densos BF16 se cuantizan a Q8_0 con un SQNR medio de 45,274 dB y mínimo de 41,065 dB. Se conservan en BF16 exacto `ssm_alpha`, `ssm_beta` y proyecciones del indexador DSA, y en F32 exacto normas RMS, routers, `ssm_conv1d`, `ssm_a`, `ssm_dt.bias` y `wide_res_*`. Se incluye un sidecar MTP de 3 tokens para decodificación especulativa (1,68 GiB) y un encoder de visión Pixtral en BF16 (3,11 GiB, 276 tensores).

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante el encoder Pixtral incluido.
- Razonamiento y generación de contenido sin las restricciones habituales de alineamiento (variante uncensored/abliterated).
- Decodificación especulativa nativa mediante el sidecar MTP de 3 tokens, lo que acelera la inferencia greedy.
- Contexto largo declarado de hasta 1M tokens.
- Arquitectura MoE con 10 de 512 expertos activos, lo que reduce el coste computacional de inferencia respecto a modelos densos de 95B.
- No se especifican en la documentación disponible el soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- No se menciona modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Inferencia local de alta capacidad en GPUs Blackwell: el formato MXFP4 con Tensor Cores FP4 nativos (sm_120/sm_120a) permite desplegar un MoE de 95B en un solo nodo con el rendimiento de FP4, reduciendo el coste frente a BF16.
- Generación de texto creativo y conversacional sin filtros: la variante abliterada evita rechazos en contenido sensible, útil en entornos editoriales o de investigación que requieren textos sin censura, con la responsabilidad legal correspondiente.
- Análisis multimodal de documentos: el encoder Pixtral permite procesar imágenes con texto asociado, como extracción de datos de capturas o diagramas, en aplicaciones donde el contenido no pase por filtros de moderación.
- Asistentes de código sin restricciones: útil para prototipos de seguridad y pruebas donde se necesita generar código sobre vulnerabilidades o malware controladamente, en entornos aislados.
- Experimentación con decodificación especulativa: el sidecar MTP integrado permite estudiar el rendimiento de técnicas de drafter de 3 tokens sobre arquitecturas MoE con hardware Blackwell.
- Evaluación de largos contextos: la ventana declarada de 1M tokens permite probar recuperación de información en documentos extensos, como transcripciones de horas de audio o informes técnicos de cientos de páginas, siempre que el backend soporte la ventana completa.
- Investigación sobre cuantización FP4: comparar el comportamiento de un MoE cuantizado sin recuantización en expertos frente a versiones densas en las mismas tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación solo aporta métricas internas de la conversión: error máximo de w1 de 0,0, 14.848/14.848 w2 exactos, coseno mínimo de salida de 1,00000, SQNR medio de 45,274 dB y mínimo de 41,065 dB para las matrices densas Q8_0. No hay datos de MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: los tres shards del núcleo suman 49,738 GiB en formato GGUF; el sidecar MTP añade 1,68 GiB y el encoder de visión 3,11 GiB. El README indica que el backbone denso ocupa 4,299 GiB en GPU más 0,797 GiB de embeddings en host.
- GPU recomendadas: Blackwell con Tensor Cores FP4 nativos (sm_120/sm_120a) para aprovechar el formato MXFP4; el README indica carga universal en CUDAXceed, BlackwellXceed, AmpereXceed y VoltaXceed, pero el rendimiento óptimo se asume en Blackwell.
- Compatibilidad con GPU de consumo: no se indica explícitamente que quepa en una RTX 5090 o similar; dado el tamaño de 49,7 GiB del núcleo, sería necesario al menos una GPU con más de 48 GiB de VRAM o un reparto multi-GPU/offload a CPU (se menciona offload híbrido con AVX2/FMA x86_64).
- Opciones de despliegue: el README recomienda `vx serve` (CUDAXceed/BlackwellXceed) con `--draft 3 --ctx 16384`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Formato | Licencia | Estado en el repositorio |
|---|---|---|---|---|---|---|
| BX-NemoChonk-Nano-95B-Uncensored-MXFP4 | ~95B | ~7B | 1M | GGUF MXFP4/Q8_0 | Mistral 5 Ecosystem Open Weight | 0 descargas, 0 likes (2026-12-25) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | ~95B | ~7B | 1M | BF16 (modelo base) | Mistral 5 Ecosystem Open Weight | Referenciado como base |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B | ~7B | 1M | BF16 | Mistral 5 Ecosystem Open Weight | Modelo original de Mistral |

No hay información sobre modelos alternativos de otros developedores en la documentación proporcionada; los tres modelos comparados son la cadena de derivación de este release.

## Limitaciones y advertencias

- Alucinación: no hay datos de evaluación que midan tasas de alucinación en esta variante cuantizada.
- Sesgos: la variante abliterated elimina las direcciones de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; se recomienda supervisión humana y filtros externos en producción.
- Idiomas: solo se declara soporte para en, ko, zh y ja; no se ha confirmado el rendimiento en castellano.
- Contexto: aunque se declara 1M, el ejemplo de uso del README usa `--ctx 16384`, lo que sugiere que la ventana amplia puede no estar operativa o no haber sido verificada en esas condiciones.
- Licencia: mistral-5-ecosystem-open-weight-license, con términos que deben revisarse en `LICENSE.md`; no es una licencia open source estándar, por lo que las restricciones de uso comercial y redistribución no están claras en la información disponible.
- Dependencia de ecosistema: el formato MXFP4 tipo GGML 39 es específico de CUDAXceed/BlackwellXceed; el despliegue en otros backends puede no funcionar sin conversión adicional.
- Reputación del repositorio: el autor tiene 0 descargas y 0 likes; no hay evidencia de validación por la comunidad.
- Riesgo de uso dual: la combinación de modelo uncensored, contexto largo y multimodalidad de visión aumenta el riesgo de generación de contenido no deseado.
- Tamaño: 49,7 GiB de núcleo más 4,8 GiB de sidecars; la inferencia requiere hardware fuera del rango de consumidor típico o técnicas de offload agresivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio y herramienta CUDAXceed/BlackwellXceed: no disponible
- Paper o blog del modelo: no disponible
- Demo: no disponible
