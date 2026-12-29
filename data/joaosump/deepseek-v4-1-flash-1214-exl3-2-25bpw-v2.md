# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2 es una cuantización EXL3 de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo MoE (mixture of experts) multimodal de DeepSeek publicado por el usuario joaosump. El artefacto empaqueta los pesos completos de 80.537.055.600 parámetros (según metadatos del Hub) en un formato de bajo ancho de bit destinado a ejecutar el modelo íntegro con los expertos en memoria, sin lecturas de NVMe, incluso a 1M de contexto.

La ficha de modelo describe un presupuesto de cuantización por experto: 152,5 GB de expertos enrutados con 2,244 bpw efectivos, repartidos entre expertos de 3 bpw, 2 bpw y 1,5 bpw según su participación de routing y su sensibilidad medida. El resto de componentes (atención, expertos compartidos, LM head, embeddings, router y torre de visión) se mantiene en 6 bpw o BF16 sin cambios respecto a la versión anterior.

Es relevante porque ofrece una vía para ejecutar un MoE de gran tamaño en hardware de consumo y semiconsumo combinando VRAM y RAM DDR, con calidad medida frente al modelo MXFP4 oficial (KL top-256 de 0,0816) y sin pérdida de throughput apreciable frente a la versión previa del autor. No obstante, la compatibilidad end-to-end solo está validada en el motor propietario del autor (Luma), no en ExLlamaV3 ni TabbyAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados, expertos compartidos y torre de visión); etiqueta `deepseek_v41` |
| Parametros totales | 80.537.055.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M de tokens (mencionado en la model card como escenario de ejecución) |
| Tipos de cuantizacion | EXL3 (`mul1` codebook): expertos enrutados a 1,5 / 2 / 3 bpw; atención, expertos compartidos y LM head a 6 bpw; embeddings, router y normas sin cuantizar; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (42 shards propios; el repo pesa 161,2 GB) |
| Libreria | exllamav3 |
| Pipeline | image-text-to-text |
| Tamano efectivo de expertos | 152,5 GB de expertos enrutados (2,244 bpw efectivos) |
| Requisito de ejecucion declarado | 56 GB de VRAM + 110 GB de RAM (arena de 109,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con expertos enrutados, expertos compartidos y una torre de visión. Esta ficha es únicamente un proceso de cuantización: no hay entrenamiento nuevo, sino calibración de los pesos existentes. Los expertos enrutados se cuantizaron con el cuantizador de ExLlamaV3 1.7.4 usando su calibración MoE por defecto (cada experto ve todos los tokens de calibración, con una Hessiana compartida gate/up por capa y una Hessiana down por experto) sobre 229.264 tokens: 65.504 del mix por defecto de ExLlamaV3 más 163.760 tokens de conversaciones de programación agéntica.

La asignación de bits por experto se decide con un planificador presupuestado que combina la participación de routing, la sensibilidad medida por capa y el error por experto de cada candidato, con como máximo dos pares de anchos por capa: 4.003 expertos a 3/3 bpw (capas 6-39, los más enrutados), 9.752 a 2/2 bpw (todas las capas) y 809 a 1,5/1,5 bpw (capas 0-5, los menos enrutados). Además se reutilizan 796 expertos de 2/2 bpw de la cuantización de lucataco (capas 18-22), verificados byte a byte. El mapa completo está en `expert_map.json`.

En términos de error medido frente a los expertos MXFP4 oficiales sobre activaciones de decodificación de codificación agéntica, los expertos de 2 bits de este repo arrojan un error de 3,25 y los de 3 bits 0,74, frente a 3,42 y 0,90 de la cuantización de lucataco (2,9 bpw) y 4,16 en 2 bits de la versión v1 del propio autor. Frente al modelo MXFP4 sin pérdida, el KL top-256 (8 × 1024 tokens) baja de 0,0962 a 0,0816.

## Capacidades

- Generación de texto y conversación multi-turno (chat template incluido en el repo).
- Capacidades multimodales de imagen a texto: el pipeline declarado es `image-text-to-text` y la torre de visión se conserva en BF16.
- Razonamiento y codificación agéntica: la calibración de los expertos se hizo parcialmente con conversaciones de programación agéntica, orientada a ese caso de uso; las conversaciones de decodificación reales a 15K tokens de prompt alcanzan 74,1 tok/s.
- Contexto largo: el autor dimensiona la ejecución para 1M de tokens sin lecturas de NVMe.
- No hay datos en la información disponible sobre soporte explícito de tool calling, function calling o modos de pensamiento; no se puede confirmar.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación agéntico: el modelo se calibró y validó con conversaciones de codificación agéntica y decodifica a 74,1 tok/s tras prompts de 15K tokens, por lo que es adecuado para editar código y ejecutar bucles de herramientas en local.
- Análisis de documentos extensos: con 1M de tokens de contexto y los expertos residentes en VRAM y RAM, se puede procesar un repositorio o un expediente completo en una sola pasada sin paginación en disco.
- Asistente multimodal de escritorio: el pipeline image-text-to-text permite subir captures o diagramas y pedir explicaciones o código asociado, todo en hardware local.
- Revisión de código y auditorías en CI: aunque solo está validado en Luma, se puede integrar como servidor local para revisar diffs y señalar regresiones en un pipeline, aislado de la red.
- Generación de texto de largo alcance en investigación: útil para experimentos sobre el efecto de la cuantización por experto en calidad frente al MXFP4 oficial (KL top-256 de 0,0816).
- Inferencia en estaciones de trabajo con VRAM limitada: con 56 GB de VRAM y 110 GB de RAM DDR5 se evita el uso de NVMe para los expertos, lo que hace viable el modelo en una RTX 5090 + RTX 3090 o configuraciones equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la información disponible. Sí hay métricas internas de cuantización y velocidad frente a modelos comparables:

| Metrica | Este repo (v2) | v1 / referencia |
|---|---:|---:|
| KL top-256 vs MXFP4 oficial | 0,0816 | 0,0962 (mix previo) |
| Error de expertos de 2 bits (vs MXFP4) | 3,25 | 4,16 (v1); 3,42 (lucataco 2.9bpw); 3,77 (Avifenesh 2.8bpw) |
| Error de expertos de 3 bits (vs MXFP4) | 0,74 | 0,90 (lucataco); 0,95 (LibertAIDAI, Avifenesh) |
| Decodificacion agéntica en caliente | 80,5 tok/s | 84,7 tok/s (v1) |
| Decodificacion en conversaciones de código reales (tras 15K tokens) | 74,1 tok/s | 72,8 tok/s (v1) |
| Prefill en frio de 2,8K tokens | 1,79-2,08 s | 1,74-2,05 s (v1) |
| Expertos en NVMe | 0 | 0 |

Medición con Luma sobre RTX 5090 32 GB + RTX 3090 24 GB + 128 GB DDR5, a 1M de contexto, con 3.637 expertos en VRAM y 11.723 en una arena de RAM de 109,5 GB.

## Requisitos de hardware

- VRAM y RAM: el autor dimensiona 56 GB de VRAM más 110 GB de RAM (arena de 109,5 GB) para mantener todos los expertos residentes sin lecturas de NVMe a 1M de contexto.
- Configuración medida: RTX 5090 (32 GB) + RTX 3090 (24 GB) + 128 GB DDR5.
- No cabe en una sola GPU de consumo: el repo pesa 161,2 GB y los pesos de expertos, 152,5 GB en cuantización efectiva de 2,244 bpw.
- GPU recomendadas: no hay recomendaciones oficiales para datacenter en la información disponible; el uso declarado es el de la configuración de dos RTX de gama alta con RAM del sistema.
- Despliegue: validado en Luma (motor del autor). No probado end-to-end en ExLlamaV3 ni en TabbyAPI, pese a usar el formato de ExLlamaV3 1.7.4. No hay indicios de compatibilidad con vLLM, llama.cpp u Ollama.
- Throughput estimado: 80,5 tok/s en decodificación agéntica en caliente, 74,1 tok/s en conversaciones reales de código y prefill de 2,8K tokens en 1,79-2,08 s.

## Comparativa con modelos similares

| Modelo | Tamano / cuantizacion | Contexto | Calidad (error 2 bits / 3 bits vs MXFP4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (joaosump, 2.25bpw v2) | 161,2 GB repo; expertos 152,5 GB | 1M tokens | 3,25 / 0,74 | MIT | Hugging Face (148 descargas) |
| lucataco 2.9bpw | EXL3 2,9 bpw; 796 expertos reutilizados aquí | no disponible | 3,42 / 0,90 | MIT | Hugging Face |
| LibertAIDAI 2.9bpw | EXL3 2,9 bpw | no disponible | 3,65 / 0,95 | no disponible | Hugging Face |
| Avifenesh 2.8bpw | EXL3 2,8 bpw | no disponible | 3,77 / 0,95 | no disponible | Hugging Face |
| diffbot 3bpw 2x RTX PRO 6000 | EXL3 3 bpw | no disponible | referencia 3 bits | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | MXFP4 oficial, 1214 | no disponible | referencia sin pérdida | MIT | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad limitada: solo está validado en Luma; el autor indica explícitamente que no se ha probado end-to-end en ExLlamaV3 ni en TabbyAPI. Usarlo en otros servidores es asumir un riesgo no verificado.
- Dependencia externa de archivos: hay que descargar las tablas Engram (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`) del repositorio base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en el commit 8108c1f4 y colocarlas junto a los shards; sin ellas el modelo no se puede montar.
- Existe una versión más reciente publicada por el mismo autor (`joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3`); la v2 no es la punta de serie.
- La decodificación agéntica en caliente es un 5% más lenta que v1 porque los expertos de 3 bits ocupan más y caben menos en VRAM.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una cuantización agresiva (2,244 bpw efectivos), existe degradación adicional frente al modelo MXFP4 oficial, cuantificada en el KL top-256 de 0,0816, pero no se reportan evaluaciones de sesgo.
- Idiomas soportados: no disponible.
- Licencia MIT declarada en la model card y en las etiquetas del Hub, lo que permite uso comercial, pero la documentación de DeepSeek sobre el modelo base no se ha verificado en esta búsqueda.
- No se puede confirmar el soporte de tool calling, function calling ni modos de razonamiento extendido, aunque el pipeline es conversacional y multimodal.
- Los datos de velocidad proceden de una única configuración de hardware y del motor propietario del autor, por lo que no son extrapolables sin medir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2
- Versión anterior (v1): https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw
- Versión posterior (v3): https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit del modelo base usado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Contribución de expertos (lucataco): https://huggingface.co/lucataco/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Cuantización de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
- Motor Luma: https://github.com/joaosump/luma
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Apoyo al autor: https://ko-fi.com/joaosump
