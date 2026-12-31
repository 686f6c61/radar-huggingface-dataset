# Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf

## Resumen

NemoChonk-Nano-95B-A7B-Preview-faf es una cuantización pre-compilada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Cheblan en formato binario `.faf` v6 para el motor de inferencia faf, específicamente optimizada para memoria unificada AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533).

El modelo base es un Mixture of Experts híbrido de 95,2 mil millones de parámetros totales con aproximadamente 6,7 mil millones de parámetros activos por token. Combina 40 bloques híbridos (32 bloques Gated Delta Product y 8 bloques DSA MQA NoPE), 512 expertos enrutados con top_k igual a 10 más un experto compartido, y una ventana de contexto nativa de 1 millón de tokens. Incluye visión Pixtral en BF16 y soporte de decodificación especulativa mediante MTP con una capa.

La relevancia de esta publicación radica en que demuestra que un modelo de 95B puede ejecutarse en un equipo de consumo de gama alta con memoria unificada gracias a la cuantización de los expertos a MXFP4 sin pérdida y al cuerpo denso en HT4 o Q8_G64, manteniendo la precisión cercana al modelo original. Se ofrecen dos packs: `weights_speedy_ht4.faf` (50,34 GiB, orientado a velocidad) y `weights_near_native.faf` (52,01 GiB, orientado a precisión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts híbrida: 40 bloques (32 Gated Delta Product + 8 DSA MQA NoPE), 512 expertos enrutados top_k=10 + 1 experto compartido, vision Pixtral |
| Parametros totales | 95,2B |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | MXFP4 nativo sin pérdida en expertos; cuerpo denso en HT4-LDLQ (Block-16) o Q8_G64; tok_embeddings en BF16; vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | .faf v6 (formato binario propio del motor faf) |

## Arquitectura y entrenamiento

La arquitectura combina bloques de Gated Delta Product (un mecanismo de atención lineal/SSM híbrido) con bloques DSA MQA NoPE en una proporción de 32 a 8 sobre 40 bloques totales. El componente de mezcla de expertos tiene 512 expertos enrutados con top_k de 10 más un experto compartido, lo que da un ratio de activación de aproximadamente 7% del total de parámetros. Incluye una cabeza MTP de una capa (mtp_n_layers = 1) que habilita decodificación especulativa y un encoder de visión Pixtral en BF16 (276 tensores, 3,11 GiB) para entrada de imágenes mediante `image_url` e `input_image`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización HT4-LDLQ se calibró sobre un corpus v3.1 de 1.048.576 tokens (2.827 registros, sin solapamientos de 50 caracteres con el conjunto OOD) renderizado con el tokenizador Tekken v15 y el plantilla de chat nativa. La cuantización se realizó con beam 128 y damp 0.01 sobre 929 tensores totales.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con soporte nativo de imágenes mediante tokens `[IMG]`, `[IMG_BREAK]` e `[IMG_END]`.
- Razonamiento avanzado con modo de pensamiento (etiquetas think gestionadas por el plantilla de chat).
- Llamada a herramientas (tool calling) con marcadores `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]`, `[ARGS]` y `[TOOL_RESULTS]`.
- Uso en agentes multi-turno y razonamiento multi-paso con contexto extendido de hasta 1M tokens.
- Capacidades de programación y matemáticas heredadas del modelo base (sin benchmarks publicados en la información disponible).
- Decodificación especulativa mediante MTP para mayor velocidad de generación.
- Modo `--uncensor` integrado en el servidor faf (ablación ortogonal rank-2 de khimaros/hierophant, sin modificación de pesos) que permite servir el modelo con y sin ablación desde una única carga.
- Soporte multilingüe: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes autónomos de larga duración: con 1M de tokens de contexto, el modelo puede mantener el estado de una sesión agéntica extensa con decenas de llamadas a herramientas y resultados intermedios sin truncar el historial, adecuado para flujos de automatización de tareas complejas.
- Atención al cliente multimodal: el modelo acepta imágenes y texto, lo que permite atender consultas con capturas de pantalla, documentos escaneados o fotografías de producto con conversaciones multi-turno.
- Generación y revisión de código en pipelines de CI/CD: el soporte de tool calling y la ventana de contexto extensa permiten integrar el modelo en flujos que leen ficheros, ejecutan comandos y validan cambios en múltiples pasos.
- Procesamiento de documentos extensos con visión: análisis de contratos, informes o documentación técnica con imágenes integradas en una sola pasada gracias al contexto de 1M y al encoder Pixtral.
- Prototipado de aplicaciones en hardware de escritorio AMD Strix Halo: el formato .faf y los packs incluidos permiten desplegar un modelo de 95B en un equipo con 128 GB de memoria unificada sin GPU dedicada con VRAM independiente.
- Evaluación de cuantizaciones y estudios de degradación: los dos packs (HT4 y Q8_G64) con métricas KLD detalladas frente a un profesor BF16 permiten estudiar el impacto de la cuantización en tareas específicas de tool/think u OOD.
- Búsqueda de código y recuperación semántica en repositorios grandes: la ventana de 1M permite indexar y razonar sobre ficheros extensos completos en una sola inferencia.

## Benchmarks y rendimiento

La información disponible no incluye benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base. Sí incluye métricas de degradación por cuantización (KLD frente al profesor BF16 con expertos MXFP4 nativos):

| Suite | Pack | Mean KLD | p50 KLD | p95 KLD | Max KLD | Top-1 | Top-5 | PPL (ΔPPL) |
|---|---|---|---|---|---|---|---|---|
| WT2-4K (n=4095) | v3.1 1M (speedy_ht4) | 0,00936 | 0,00447 | 0,03183 | 0,2501 | 95,46% | 99,95% | 5,9008 (+0,0374) |
| WT2-4K (n=4095) | near_native (Q8_G64) | 0,00121 | 0,00043 | 0,00420 | 0,1012 | 98,12% | 100,00% | 5,8662 (+0,0029) |
| OOD-v3-4K (n=4095) | v3.1 1M (speedy_ht4) | 0,34921 | 0,02225 | 1,79467 | 13,6466 | 83,32% | 95,29% | 221,5039 (+31,1389) |
| OOD-v3-4K (n=4095) | near_native (Q8_G64) | 0,15587 | 0,00457 | 0,65030 | 12,4441 | 89,16% | 97,70% | 189,9365 (-0,4286) |
| S4K (n=260, tool/think) | v3.1 1M (speedy_ht4) | 0,00959 | 0,00562 | 0,03121 | 0,1212 | 93,46% | 100,00% | 8,4908 (+0,0789) |
| S4K (n=260, tool/think) | near_native (Q8_G64) | 0,00190 | 0,00078 | 0,00699 | 0,0431 | 98,08% | 100,00% | 8,4356 (+0,0237) |

El pack HT4 v3.1 mejora el pack antiguo (calibrado sobre 32K wiki) en la suite OOD-v3-4K en un 31,4% de KLD medio y 4,69 puntos porcentuales de Top-1. En la suite S4K de tool think, la mejora es del 41,6% en KLD medio y 1,92 puntos porcentuales en Top-1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU/plataforma objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, rdna3.5) con 128 GB de memoria unificada LPDDR5X-8533.
- Los packs ocupan 50,34 GiB (speedy_ht4) y 52,01 GiB (near_native), más 3,11 GiB para el vision encoder y la caché KV; el total cabe en 128 GB unificados con margen amplio para el sistema operativo y el entorno de ejecución.
- No cabe en GPUs de consumo con VRAM dedicada de 24 GB o menos (RTX 4090, RTX 5090), dado que el cuerpo y los expertos requieren aproximadamente 50 GiB.
- Motor de despliegue: exclusivamente faf (faf-server) en la información disponible; no se mencionan versiones GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles numéricamente en la información, aunque el pack speedy_ht4 se orienta a "máxima velocidad de decodificación y multi-agente".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-faf (este) | 95,2B totales, ~6,7B activos | 1M | .faf v6 | mistral-5-ecosystem-open-weight-license | Hugging Face, motor faf |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales, ~6,7B activos | 1M | safetensors (BF16+MXFP4) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Qwen 3.8 / Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única referencia directa es el modelo base del que deriva esta cuantización, con los mismos parámetros y arquitectura, pero esta versión reduce el espacio en disco a ~50 GiB para ejecución en memoria unificada. No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las métricas de degradación muestran aumento notable de perplejidad en el conjunto OOD-v3-4K, especialmente en el pack HT4 (ΔPPL de +31,1 frente a -0,4 en Q8_G64); para tareas fuera de distribución se recomienda el pack near_native.
- No se especifican sesgos conocidos, idiomas soportados ni resultados de benchmarks estándar del modelo.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia "other" propietaria de Mistral; conviene revisar los términos de uso comercial en el archivo LICENSE.md antes de producción.
- El modelo es una cuantización producida por un tercero (Cheblan) no afiliado a Mistral; la calidad final depende del corpus de calibración y del motor faf.
- La librería faf y el formato .faf v6 son específicos del proyecto del autor; no hay interoperabilidad declarada con ecosistemas estándar (GGUF, safetensors, vLLM).
- El modo `--uncensor` es opcional y su uso puede alterar el comportamiento del modelo respecto al modelo base; su activación en producción debe evaluarse con cuidado.
- La arquitectura híbrida GDP (atención lineal/SSM) puede presentar comportamientos distintos al transformer clásico en tareas que requieren atención global precisa, aunque la información no detalla estudios al respecto.
- Riesgo de alucinación: no disponible específicamente, pero inherente a modelos de lenguaje de esta escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor faf: https://github.com/Cheblan/faf
- Colección de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
- Referencia del componente de ablación: khimaros/hierophant (mencionado en la model card, sin URL directa en la información)
