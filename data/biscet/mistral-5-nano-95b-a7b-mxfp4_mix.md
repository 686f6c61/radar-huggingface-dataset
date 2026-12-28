# biscet/Mistral-5-Nano-95B-A7B-MXFP4_MIX

## Resumen

Mistral-5-Nano-95B-A7B-MXFP4_MIX es una cuantización GGUF en precisión mixta del modelo Mistral 5 Nano 95B A7B Preview, publicado por el usuario biscet (Egor Prokhorov) y basado en el checkpoint original de Mistral AI. Se trata de un modelo de lenguaje de tipo Mixture of Experts con 95.192.439.439 parámetros totales y 7B activos por token (denominación A7B), lo que permite ejecutar un modelo de gran tamaño manteniendo el coste computacional de un 7B.

La cuantización propuesta es singular: mantiene las 28 proyecciones "up" enrutadas y cinco proyecciones "down" en el formato MXFP4 original, mientras que cuantiza las otras 23 proyecciones "down" a IQ3_XXS mediante una matriz de importancia (imatrix). El resultado ahorra 5,12 GiB frente a la exportación MXFP4 completa y conserva los 14.336 expertos enrutados y los 28 expertos compartidos del modelo original.

Es relevante porque demuestra que es posible reducir el peso de un MoE de casi 100B de parámetros hasta unos 44,60 GiB en un único GGUF, con soporte de contexto de 256k, capacidades multimodales vía proyector Pixtral, multi-token prediction y decodificación especulativa. Todo esto dentro del ecosistema de inferencia local (llama.cpp y forks con soporte de cuantización MXFP4 e IQ3_XXS).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer, con 28 expertos compartidos y 14.336 expertos enrutados; soporte de Multi-Token Prediction (MTP) |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | Aproximadamente 7B por token (denominación A7B) |
| Longitud de contexto | 256k tokens (según etiquetas del repositorio) |
| Tipos de cuantización | MXFP4 (28 proyecciones up y 5 down), IQ3_XXS (23 proyecciones down); proyector vision en Q8_0; draft MTP en MXFP4 |
| Idiomas soportados | 53 idiomas, entre ellos inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi, bengalí, búlgaro, croata, checo, danés, neerlandés, estonio, finés, griego, húngaro, gaélico irlandés, letón, lituano, maltés, eslovaco, esloveno, tailandés, hebreo, tamil, telugu, kannada, malayalam, maratí, guyaratí, urdu, odia |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF, con archivos separados para el modelo de texto, el draft MTP, el proyector de visión y el tokenizador y plantilla de chat embebidos |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano 95B A7B Preview, un Mixture of Experts de Mistral AI con 95B de parámetros totales y 7B activos. Los metadatos del repositorio indican 14.336 expertos enrutados y 28 expertos compartidos, además de una arquitectura que admite MTP (multi-token prediction) para decodificación especulativa y una ventana de contexto de 256k tokens. La componente multimodal se añade mediante un proyector Pixtral, que permite entrada de imágenes (image-text-to-text).

No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre métodos posteriores de alineación (RLHF, DPO) en la documentación proporcionada. La cuantización de biscet se realiza con precisión mixta: conserva en MXFP4 las 28 proyecciones "up" enrutadas y cinco proyecciones "down", y rebaja las otras 23 proyecciones "down" a IQ3_XXS usando una matriz de importancia (imatrix). El resultado total de los tres archivos serían 49,59 GiB, frente a los 44,60 GiB del GGUF de texto principal, los 3,29 GiB del draft MTP y los 1,70 GiB del proyector de visión.

## Capacidades

- Generación de texto y razonamiento multi-step, con modo de razonamiento (etiquetas think) según las etiquetas del repositorio.
- Generación de código y soporte de tool calling / function calling.
- Capacidades de agente y planificación multi-turno.
- Multilingüismo amplio: 53 idiomas listados, incluyendo 16 idiomas indios y varios europeos.
- Vision-language (image-text-to-text) mediante el proyector Pixtral Q8_0.
- Decodificación especulativa con el módulo draft MTP de 3,29 GiB.
- Contexto de 256k tokens, adecuado para documentos extensos y conversaciones muy largas.
- Compatible con llama.cpp y runtimes con soporte de cuantización MXFP4 e IQ3_XXS (etiqueta "nemochonk").

## Casos de uso

- Atención al cliente multi-turno en varios idiomas: con 256k de contexto y 53 idiomas, el modelo puede arrastrar historiales largos de conversación y atender usuarios en español, inglés, árabe, hindi o tamil sin reentrenamiento específico.
- Asistentes de código en pipelines de CI/CD: el soporte de tool calling y la generación de código permiten integrar revisiones automáticas de pull requests y ejecución de herramientas en un flujo de integración continua.
- Análisis documental multimodal: mediante el proyector Pixtral, el modelo puede procesar capturas de pantalla, escaneos y diagramas dentro de informes técnicos junto con texto largo.
- Agentes autónomos locales: con decodificación especulativa MTP y MoE de 7B activos es viable ejecutar agentes en máquinas de estación de trabajo con varias GPU o con offload a CPU.
- Razonamiento matemático y científico: modo de razonamiento (etiquetas think) y ventana de 256k admiten trazas de cálculo extensas, anotaciones y derivaciones.
- Traducción y localización entre los 53 idiomas soportados, especialmente útil para pares europeos y lenguas índicas.
- Despliegue en entornos con GPU de generaciones anteriores (Volta, Tesla V100, RTX 3060) gracias a que el formato GGUF y las cuantizaciones mixtas reducen el pie de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en el formato GGUF principal (44,60 GiB) se necesita al menos un modelo de texto de ~44,6 GiB más overhead de KV cache (256k de contexto puede requerir decenas de GiB adicionales en función del despliegue y del batch). Con los tres archivos completos son 49,59 GiB de pesos, más KV cache y buffers.
- GPU recomendadas: configuraciones de múltiples GPU con 48-80 GB (A100, H100, L40S, RTX 6000 Ada) o dos GPU de 24-48 GB en paralelo con offload a CPU.
- GPU consumer: el modelo completo no cabe en una RTX 4090 (24 GB); cabe con descargas parciales y offload si el runtime lo soporta. El repositorio menciona compatibilidad con Tesla V100, RTX 3060 y multi-GPU con offload a CPU.
- Opciones de despliegue: llama.cpp y runtimes que soporten cuantización MXFP4 e IQ3_XXS (referidos por las etiquetas "nemochonk" y "llama.cpp"). No se ofrece información de vLLM ni TGI en la documentación.
- Latencia y throughput: no disponibles. El draft MTP de 3,29 GiB (multi-token prediction) puede usarse como optional speculative decoding para reducir latencia de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-MXFP4_MIX | 95,2B totales / ~7B activos | 256k | Sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / ~7B activos | 256k (según etiquetas) | No disponible | Licencia Mistral ecosystem | Hugging Face |
| ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B totales / ~7B activos | 256k (según etiquetas) | No disponible | Licencia Mistral ecosystem | GGUF completo en MXFP4 (~5,12 GiB más) |

## Limitaciones y advertencias

- No se han publicado mediciones de calidad (perplejidad, benchmarks) de esta cuantización concreta. La rebaja de 23 proyecciones "down" a IQ3_XXS puede degradar la calidad frente al MXFP4 completo; se recomienda validar en la tarea concreta antes de producción.
- Requiere runtimes con soporte específico de kernels para MXFP4 e IQ3_XXS (etiqueta "nemochonk"). En despliegues estándar de llama.cpp actuales puede no funcionar sin compilación específica.
- Licencia propietaria de Mistral ("mistral-5-ecosystem-open-weight-license", etiquetada como "other"): revisar restricciones de uso comercial y redistribución antes de desplegar.
- Riesgo de alucinación inherente a modelos de lenguaje y agravado por la cuantización agresiva de parte de los expertos.
- Contexto efectivo de 256k en la etiqueta, pero el coste de KV cache en esta longitud puede ser prohibitivo en hardware consumer; en la práctica la ventana podrá verse reducida por memoria.
- Sesgos: no se documentan sesgos por parte del autor; el modelo hereda los del checkpoint base Mistral, no detallados en la información disponible.
- La cuantización afecta solo a los pesos del modelo de texto; el proyector de visión va en Q8_0 sin reportarse evaluación específica de calidad visual tras la cuantización.

## Enlaces

- Repositorio principal: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-MXFP4_MIX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF completo de referencia de ggml-org: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF/tree/f3fb9c7ea5b4f026692ac12c81666e7692a6ed2b
- Descarga del GGUF de texto Q4/MXFP4: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-MXFP4_MIX/resolve/main/Q4/Mistral-5-Nano-95B-A7B-Preview-MXFP4.gguf?download=true
- Descarga del draft MTP: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-MXFP4_MIX/resolve/main/MTP/mtp-Mistral-5-Nano-95B-A7B-Preview-MXFP4.gguf?download=true
- Descarga del proyector de visión (mmproj): https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-MXFP4_MIX/resolve/main/vision/mmproj-Mistral-5-Nano-95B-A7B-Preview-Q8_0.gguf?download=true
- Perfil del autor: https://huggingface.co/biscet
- Licencia: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-MXFP4_MIX/blob/main/LICENSE.md
