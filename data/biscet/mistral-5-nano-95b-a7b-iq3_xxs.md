# biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS

## Resumen

Mistral-5-Nano-95B-A7B-IQ3_XXS es una cuantización GGUF de 3 bits (37,95 GiB, 3,423 bits por peso) del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario biscet (Egor Prokhorov). El modelo original es un mixture-of-experts de 95.192.439.439 parámetros totales con 7B activos por token (denominación A7B), diseñado para inferencia local y despliegue en hardware de gama media-alta mediante offload a CPU.

La cuantización emplea precisión mixta: IQ3_XXS e IQ3_S para los pesos enrutados del MoE (14.336 expertos enrutados y 28 expertos compartidos) y mantiene 992 tensores en su precisión original Q8_0, BF16 o F32, generada con imatrix. Incluye además un módulo opcional de Multi-Token Prediction (MTP) en MXFP4 para decodificación especulativa, y una ventana de contexto declarada de 256K.

Su relevancia radica en hacer viable un modelo de ~95B parámetros totales en GPUs de 12-32 GiB combinando offload a CPU, y en el soporte de vision-language mediante mmproj, tool calling, razonamiento y generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer; soporte de Multi-Token Prediction (MTP) |
| Parametros totales | 95.192.439.439 (14.336 expertos enrutados + 28 compartidos) |
| Parametros activos | ~7B (denominación A7B del modelo base) |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | GGUF IQ3_XXS + IQ3_S (3,423 BPW); tensores no enrutados en Q8_0, BF16 o F32; MTP en MXFP4 |
| Idiomas soportados | 49: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (texto) + GGUF MTP opcional + mmproj para vision |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token. Según los metadatos del autor de la cuantización, conserva los 14.336 expertos enrutados y los 28 expertos compartidos del modelo original, lo que indica un diseño MoE de gran granularidad. El modelo base pertenece a la familia Mistral 5 Nano (prefijo NemoChonk), con soporte nativo de MTP para decodificación especulativa y capacidad multimodal image-text-to-text mediante proyector mmproj.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alignment como RLHF o DPO. La cuantización se generó con imatrix y precisión mixta: las capas MoE enrutadas se comprimieron a IQ3_XXS/IQ3_S, mientras que 992 tensores críticos se conservaron en Q8_0, BF16 o F32. El autor reporta pruebas en un Tesla V100 32 GiB (Volta) junto con una RTX 3060 12 GiB, y generación de texto verificada en la RTX 3060 a solas con offload a CPU.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat incluida.
- Razonamiento (tag reasoning en la model card) y resolución de problemas paso a paso.
- Generación de código.
- Tool calling / function calling.
- Capacidades multilingües en 49 idiomas, incluidos castellano, catalán-adyacentes europeos, asiáticos y de Asia meridional.
- Capacidades multimodales image-text-to-text (vision-language) mediante el archivo mmproj.
- Decodificación especulativa con MTP (Multi-Token Prediction) en MXFP4 como módulo opcional.
- Contexto largo de hasta 256K tokens para documentos extensos y conversaciones multi-turno.
- Ejecución en llama.cpp y backend ThunderLLM, con soporte de CUDA (Volta), multi-GPU y CPU offload.

## Casos de uso

- Asistencia conversacional en contexto largo: con 256K tokens de ventana, el modelo puede gestionar hilos de conversación extensos o analizar documentos completos sin truncar, manteniendo coherencia multi-turno.
- Generación de código asistida en IDE: el soporte de tool calling permite integrarlo en flujos de autocompletado y refactorización, y la cuantización 3-bit reduce los requisitos de memoria para despliegues locales.
- Agentes con razonamiento multi-paso: las capacidades de razonamiento y tool calling permiten construir agentes que planifican, invocan herramientas y verifican resultados dentro de un presupuesto de 256K de contexto.
- Atención al cliente multilingüe: los 49 idiomas soportados permiten atender usuarios en castellano, inglés, árabe, hindi y otras lenguas sin modelos separados por idioma.
- Análisis de imágenes en pipelines de extracción: con mmproj, el modelo puede convertir documentación visual o capturas en texto estructurado, útil en clasificación y extracción de datos.
- Inferencia local con hardware mixto: gracias al offload a CPU y a la cuantización IQ3, es posible ejecutar un MoE de 95B en configuraciones como V100 32 GiB + RTX 3060 o incluso solo RTX 3060 con offload.
- Despliegue en entornos con GPU antiguas: el soporte CUDA Volta (Tesla V100) permite reutilizar infraestructura de centros de datos con GPUs no-Ampere.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona mediciones de velocidad en su configuración ThunderLLM (V100 + RTX 3060) para contexto de 256K, pero no se incluyen cifras concretas de throughput ni latencia en la información proporcionada.

## Requisitos de hardware

- VRAM mínima estimada: ~38 GiB para el archivo GGUF Q3 completo (37,95 GiB), más overhead de contexto KV cache. Con offload a CPU, la VRAM requerida puede reducirse por debajo de 12 GiB.
- GPUs recomendadas: Tesla V100 32 GiB (Volta, probada por el autor), RTX 3060 12 GiB (probada junto con la V100 y de forma aislada con CPU offload), H100/A100 para despliegues sin offload.
- Cabe en GPU consumer: sí, con la RTX 3060 12 GiB usando offload a CPU; el archivo completo de 37,95 GiB no cabe en una única GPU consumer de gama alta sin offload o multi-GPU.
- Opciones de despliegue: llama.cpp (backend con soporte nemochonk), ThunderLLM, multi-GPU y CPU offload; no se indica soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles numéricamente; el autor señala mediciones de 256K en su configuración V100 + RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-IQ3_XXS (esta ficha) | 95.192.439.439 | ~7B | 256K | GGUF 3-bit | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.192.439.439 | ~7B | 256K | safetensors (precisión original) | mistral-5-ecosystem-open-weight-license |
| Otros MoE 3-bit de tamaño similar | no disponible | no disponible | no disponible | GGUF | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia es el modelo base sin cuantizar, del que esta ficha es una versión comprimida.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un modelo multilingüe de 49 idiomas, es previsible un rendimiento desigual entre idiomas de alto y bajo recurso.
- Alucinación: no hay evaluación de tasas de alucinación publicada; el modelo de razonamiento y el modo conversacional pueden generar contenido plausible pero incorrecto.
- Limitación de contexto: aunque declara 256K, no se documenta la degradación de calidad en contextos muy largos.
- Cuantización 3-bit: IQ3_XXS/IQ3_S introduce pérdida de precisión frente al modelo base; los 992 tensores en Q8_0/BF16/F32 mitigan pero no eliminan este efecto.
- Licencia: mistral-5-ecosystem-open-weight-license; es necesario revisar las condiciones de uso comercial antes de producción, ya que no es una licencia permisiva estándar (Apache/MIT).
- Soporte de backend: requiere un runtime con soporte nemochonk (llama.cpp/ThunderLLM); vLLM, TGI y otros motores no están verificados.
- MTP opcional: el módulo MXFP4 debe cargarse aparte y su compatibilidad depende del runtime.
- Modelo preview: el modelo base está marcado como Preview, por lo que puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- SOURCES.md: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS/blob/main/SOURCES.md
- USAGE.md: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS/blob/main/USAGE.md
- Licencia: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS/blob/main/LICENSE.md
- Archivo Q3 GGUF: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS/resolve/main/Q3/Mistral-5-Nano-95B-A7B-Preview-Q3-IQ3_XXS.gguf
- MTP MXFP4: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_XXS/resolve/main/MTP/mtp-Mistral-5-Nano-95B-A7B-Preview-MXFP4.gguf
