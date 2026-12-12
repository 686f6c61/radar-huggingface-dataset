# MyEcoria/olala-VL-GGUF

## Resumen

olala-VL es un modelo de lenguaje y visión (VLM) multimodal desarrollado por MyEcoria, resultado de un ajuste fino multimodal sobre el modelo de lenguaje OVHaiLLM/Olala-v1.0-mini-7A1B combinado con el codificador visual google/siglip2-so400m-patch16-naflex. El modelo emplea una arquitectura híbrida poco convencional que combina Mamba-3 MIMO, atención Differential-TPA y una capa MoE de 256 expertos con activación ReLU², además de 36 bloques dedicados VisionFFN para el procesamiento visual. Con aproximadamente 6.775 millones de parámetros totales y alrededor de 1.000 millones activos por token (dada su naturaleza MoE), está diseñado para tareas de image-text-to-text con licencia Apache 2.0.

Esta ficha cubre específicamente la versión cuantizada en GGUF publicada por el mismo autor, que incluye 23 cuantizaciones del modelo de lenguaje (desde 1 bit hasta 6 bits) más 3 proyectores multimodales `mmproj` (BF16, F16 y Q8_0). Las cuantizaciones emplean una matriz de importancia calibrada de 120 fragmentos y protección dinámica de tensores para evitar los NaN que produciría una cuantización ingenua en las capas MoE de cuello de botella de 384 columnas y en las capas de valores atípicos.

La relevancia de esta publicación radica en que permite ejecutar un VLM multimodal con arquitectura híbrida Mamba+MoE en hardware de consumo, gracias a cuantizaciones de tan solo 2,72 GiB en 1 bit. Sin embargo, requiere un fork específico de llama.cpp, ya que el llama.cpp upstream, Ollama y LM Studio todavía no soportan la arquitectura olala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba-3 MIMO + Differential-TPA Attention + MoE (256 expertos ReLU²) + 36 bloques VisionFFN + codificador SigLIP2-SO400M-NaFlex |
| Parametros totales | 6.775.272.608 (~6,78 mil millones) |
| Parametros activos | ~1.000 millones (aproximado, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_S, UD-IQ4_NL, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K (y superiores); mmproj en BF16, F16, Q8_0 |
| Idiomas soportados | inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

olala-VL combina varias innovaciones arquitectónicas. Por un lado, el backbone de lenguaje emplea Mamba-3 MIMO (multiple-input multiple-output) junto con atención Differential-TPA, una variante de atención que busca eficiencia en el cómputo. La capa de mezcla de expertos (MoE) contiene 256 expertos con activación ReLU², lo que permite un total de ~6,78 mil millones de parámetros pero solo ~1.000 millones activos por token, reduciendo el coste computacional en inferencia. El componente visual se compone de 36 bloques VisionFFN dedicados (~170 millones de parámetros) que procesan las características extraídas por el codificador SigLIP2-SO400M-NaFlex, con un MLP de unshuffle 2×2 y un token `image_newline` para la integración de la información visual en el flujo de texto.

El modelo base MyEcoria/olala-VL es un ajuste fino multimodal de OVHaiLLM/Olala-v1.0-mini-7A1B con SigLIP2. No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de esta versión GGUF se centra en el proceso de cuantización: se utilizó una matriz de importancia calibrada de 120 fragmentos (WikiText-2 + matemáticas + ciencia) y se aplicó protección dinámica de tensores, manteniendo en BF16 los tensores `ffn_latent_up`, `attn_output` y `ffn_down_shexp`, protegiendo las capas de valores atípicos (0, 1, 5, 19) con Q8_0/Q6_K, y preservando los 36 bloques VisionFFN en Q6_K/Q8_0/BF16 para mantener la calidad visual incluso en cuantizaciones bajas. Todas las cuantizaciones pasaron verificación automática de carga y generación sin NaN.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y francés.
- Comprensión de imágenes y texto (image-text-to-text) mediante el codificador SigLIP2-SO400M-NaFlex y los bloques VisionFFN.
- Razonamiento multimodal: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Procesamiento de lenguaje natural general (el backbone es un modelo de lenguaje con MoE).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y francés según los metadatos.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripción automática de imágenes en inglés o francés: el modelo puede generar descripciones textuales de fotografías o ilustraciones, útil para sistemas de accesibilidad o catalogación de contenido visual. La cuantización Q4_K_M (4,62 GiB) ofrece un equilibrio razonable entre calidad y tamaño para este fin.
- Respuesta a preguntas sobre documentos escaneados: combinando el codificador visual con el backbone de lenguaje, se puede extraer información de facturas, formularios o capturas de pantalla y responder preguntas concretas sobre su contenido.
- Moderación de contenido visual: el modelo puede analizar imágenes y generar juicios textuales sobre su contenido, integrándose en pipelines de revisión automatizada. La versión 1-bit (2,72 GiB) permite desplegarlo en entornos con recursos muy limitados.
- Asistente de atención al cliente con soporte de imágenes: un usuario puede enviar una captura de pantalla de un error y el modelo puede interpretarla y responder con pasos de solución, gracias a la pipeline image-text-to-text.
- Análisis de imágenes en investigación: investigadores que necesiten procesar lotes de imágenes con un VLM de licencia Apache 2.0 pueden usar las cuantizaciones Q5 o Q6 para obtener mayor fidelidad, o las versiones BF16/F16 del mmproj para máxima calidad visual.
- Prototipado rápido en hardware de consumo: las cuantizaciones de 2-4 bits (2,87-5,23 GiB) permiten ejecutar el modelo en GPUs consumer con 8-12 GB de VRAM, facilitando el desarrollo y las pruebas de aplicaciones multimodales sin necesidad de infraestructura de datacenter.
- Traducción asistida por imagen: el modelo puede leer texto en una imagen (en inglés o francés) y generar una traducción o reformulación, útil para aplicaciones de viaje o documentación bilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de lenguaje + mmproj):
  - 1-bit (UD-IQ1_S/M): ~2,72-2,78 GiB + mmproj Q8_0 (~550 MiB) → ~3,3-3,4 GiB totales.
  - 2-bit (UD-IQ2_XXS a UD-Q2_K_XL): ~2,87-4,34 GiB + mmproj → ~3,4-4,9 GiB.
  - 3-bit (UD-IQ3_XXS a UD-Q3_K_XL): ~3,83-4,65 GiB + mmproj → ~4,4-5,2 GiB.
  - 4-bit (UD-IQ4_XS a UD-Q4_K_XL): ~4,25-5,23 GiB + mmproj → ~4,8-5,8 GiB.
  - 5-bit (UD-Q5_K_S a UD-Q5_K_XL): ~4,96-6,23 GiB + mmproj → ~5,5-6,8 GiB.
  - 6-bit (UD-Q6_K): tamaño no disponible en la información proporcionada (la tabla de la model card se corta), pero superior a 6,23 GiB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, las cuantizaciones de 1-4 bits caben en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB), RTX 4080 (16 GB) o RTX 4090 (24 GB). Las versiones de 5-6 bits y superiores requieren al menos 8-12 GB de VRAM.
- Cabe en consumer GPU: sí, especialmente las cuantizaciones de 1-4 bits.
- Opciones de despliegue: requiere un fork específico de llama.cpp (OVHai-LLM/llama.cpp) con el parche `olala-vl-llama-cpp.patch` incluido en el repositorio. El llama.cpp upstream, Ollama y LM Studio no soportan la arquitectura olala todavía. Para el modelo base en safetensors, no se dispone de información sobre otros frameworks (vLLM, TGI, etc.).
- Latencia y throughput estimados: no disponibles. Al tener ~1.000 millones de parámetros activos por token, se espera un throughput superior al de un modelo denso de 7B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MyEcoria/olala-VL-GGUF | ~6,78B / ~1B | no disponible | Apache 2.0 | GGUF | Híbrido Mamba-3 + MoE + SigLIP2; requiere fork de llama.cpp |
| Qwen2.5-VL-7B | ~7B / denso | 128K (típico en la familia Qwen2.5-VL) | Apache 2.0 (según versión) | safetensors, GGUF (soporte upstream) | VLM ampliamente soportado en llama.cpp y vLLM; multilingüe |
| LLaVA-1.5-7B | ~7B / denso | 4K (típico) | LLaMA 2 (no comercial en algunas versiones) | safetensors, GGUF | Referencia clásica en VLM de 7B; soporte comunitario amplio |
| InternVL2-8B | ~8B / denso | 8K-32K (según versión) | Apache 2.0 (según versión) | safetensors, GGUF | Buen rendimiento multimodal; soporte en frameworks populares |

La comparativa se basa en características generales de la categoría; no se dispone de benchmarks del modelo olala-VL para comparar rendimiento real. La principal diferencia de olala-VL es su arquitectura híbrida Mamba+MoE con solo ~1B de parámetros activos, lo que potencialmente ofrece mayor eficiencia computacional, a costa de un soporte de herramientas mucho más limitado (solo un fork de llama.cpp).

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con llama.cpp upstream, Ollama ni LM Studio. Requiere compilar el fork OVHai-LLM/llama.cpp con el parche incluido, lo que añade fricción para su adopción en producción.
- Idiomas limitados: solo inglés y francés según los metadatos; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo generativo, puede producir descripciones o respuestas inexactas sobre imágenes, especialmente en cuantizaciones de 1-2 bits donde la calidad se degrada.
- Sesgos conocidos: no se ha publicado información sobre sesgos específicos; al entrenarse con datos web, es probable que herede sesgos sociales y culturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base OVHaiLLM/Olala-v1.0-mini-7A1B y el codificador SigLIP2 deben verificarse individualmente para confirmar compatibilidad (SigLIP2 de Google suele tener licencia Apache 2.0, pero conviene comprobarlo).
- Cuantizaciones de 1-2 bits: aunque se protegen tensores críticos, la pérdida de calidad en tareas complejas de razonamiento visual puede ser significativa; se recomienda Q4 o superior para producción.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin conocer la ventana real.
- Soporte de tool calling y agentes no confirmado: no hay información que garantice su funcionamiento en pipelines de agentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria ni casos de éxito publicados.
- Fecha de creación futura (2026-12-12) en los metadatos: posible inconsistencia en la información del repositorio que conviene verificar.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/MyEcoria/olala-VL-GGUF
- Modelo base (safetensors): https://huggingface.co/MyEcoria/olala-VL
- Modelo de lenguaje base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Fork de llama.cpp con soporte olala: https://github.com/OVHai-LLM/llama.cpp
- Parche de compatibilidad: https://huggingface.co/MyEcoria/olala-VL-GGUF/blob/main/olala-vl-llama-cpp.patch
- Matriz de importancia: https://huggingface.co/MyEcoria/olala-VL-GGUF/blob/main/olala-vl.imatrix
