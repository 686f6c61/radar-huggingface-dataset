# AMAImedia/Hy4-Flash-BF16-GGUF

## Resumen

Hy4-Flash es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por Tencent, publicado originalmente bajo el identificador `tencent/Hy4-flash`. Acepta entradas de texto e imagen y genera texto, con una ventana de contexto de hasta 1M tokens. Su interés principal reside en la relación entre tamaño total y coste de inferencia: 220.000 millones de parámetros totales (de los cuales 64.000 millones corresponden a parámetros Engram) pero solo 12.000 millones activos por token, lo que lo sitúa en la liga de coste de modelos mucho más pequeños.

La ficha que nos ocupa, `AMAImedia/Hy4-Flash-BF16-GGUF`, no es el modelo original sino una republicación de cuantizaciones en formato GGUF (y pesos BF16) derivada de la cadena de dependencias `tencent/Hy4-flash` → `strata-engine/Hy4-Flash-Strata` → `peasantsmith/Hy4-Flash-Maya-GGUF`. El repositorio ocupa 1,098 TB y acumula 4.476 descargas, lo que refleja un uso orientado a despliegue local y a experimentación con cuantizaciones agresivas más que a producción a gran escala.

Arquitectónicamente combina atención híbrida (atención dispersa IndexPool intercalada con atención de ventana deslizante en proporción 1:3), LatentMoE con expertos en espacio latente de baja dimensión y un borrador integrado de decodificación especulativa (DFly2) de 0,85B parámetros que reutiliza la caché KV del modelo objetivo. Es relevante ahora porque demuestra que un MoE multimodal de 220B puede servirse con presupuestos de memoria y latencia propios de un modelo denso de ~12B, a costa de una licencia restrictiva y de una disponibilidad de pesos limitada al ecosistema GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (IndexPool + sliding-window), LatentMoE, iHC y encoder visual SigLIP2-So400m-Patch16-Res512 |
| Parametros totales | 220.251.201.958 (220B, incluye 64B de parámetros Engram) |
| Parametros activos | 12B por token (16 de 512 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | BF16 y GGUF (el repositorio incluye al menos Q4_K_M; no se detallan el resto de variantes) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Tencent Hy License (license: other, tencent-hy-license) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El backbone lingüístico tiene 42 capas: una capa feed-forward densa y 41 capas MoE. La innovación clave es LatentMoE, donde los expertos enrutados operan en un espacio latente de dimensión reducida; cada token activa 16 de 512 expertos enrutados más un experto compartido, lo que mantiene el coste computacional en ~12B parámetros activos pese a los 220B totales. El flujo de información entre capas se gestiona mediante identity Hyper-Connections (iHC).

La atención es híbrida: atención dispersa IndexPool y atención de ventana deslizante se intercalan en ratio 1:3, lo que permite sostener contextos de 1M tokens sin el coste cuadrático de una atención densa completa. El encoder visual, adaptado de SigLIP2-So400m-Patch16-Res512, se conecta al backbone mediante un proyector MLP. Adicionalmente incorpora DFly2, un borrador de 5 capas y 0,85B parámetros que reutiliza la caché KV y los índices dispersos del modelo objetivo para decodificación especulativa de bajo coste constante en contextos largos.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del detalle de las etapas de alineación (RLHF/DPO). La model card menciona secciones de "Pretrained model capability" y "Practicality and Cost Efficiency", pero no se han facilitado sus contenidos numéricos.

## Capacidades

- Generación de texto e instrucciones conversacionales multi-turno.
- Comprensión de imágenes (pipeline `image-text-to-text`) con encoder SigLIP2 y proyector MLP.
- Razonamiento de contexto largo: ventana de hasta 1M tokens.
- Decodificación especulativa integrada mediante DFly2, con reutilización de caché KV.
- Soporte de cuantización GGUF para despliegue en llama.cpp y entornos compatibles.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con API compatible con OpenAI según la model card original.
- Capacidades multilingües limitadas a chino e inglés.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.
- No se documenta modo thinking, audio ni otras modalidades beyond text+image.

## Casos de uso

- Procesamiento de documentos largos con imágenes intercaladas: informes financieros, contratos escaneados o manuales técnicos de cientos de páginas caben en la ventana de 1M tokens, permitiendo preguntas sobre el documento completo sin chunking ni recuperación externa.
- Análisis de imágenes en pipelines de accesibilidad: descripción automática de figuras, gráficos y capturas en publicaciones, aprovechando el encoder SigLIP2 y la generación de texto instructivo.
- Doblaje y localización automatizada: el repositorio se publica en el marco de la plataforma NOESIS de doblaje multilingüe de AMAImedia, por lo que encaja en flujos de traducción zh↔en con contexto conversacional largo y referencias visuales.
- Asistencia técnica bilingüe chino-inglés: atención al cliente con historiales de conversación extensos, donde el contexto de 1M tokens evita perder información de tickets anteriores.
- Investigación sobre cuantización extrema: el repositorio GGUF (Q4_K_M y variantes) sirve para estudiar la degradación de un MoE de 220B al reducir precisión, con gráficas KLD y de rendimiento publicadas por el autor.
- Despliegue en clústeres con presupuesto de VRAM ajustado: gracias a los 12B parámetros activos y a DFly2, se puede servir en configuraciones multi-GPU de gama alta sin necesidad de un nodo de 8×H100 exclusivo para 220B densos.
- Experimentación con decodificación especulativa: DFly2 permite medir ganancias de throughput en contextos largos reutilizando la caché KV, útil para benchmarking de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card original incluye un apéndice de resultados ("Appendix: Benchmark results") y gráficas de KLD y de rendimiento para Q4_K_M, pero sus valores numéricos no se han facilitado en el material de referencia. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada en BF16: ~440 GB solo para pesos (220B × 2 bytes), más caché KV y activaciones; requiere múltiples GPUs de 80 GB (por ejemplo, 6-8×H100/A100 80GB) o nodos con memoria unificada.
- VRAM estimada en Q4_K_M: ~110-130 GB para pesos, viable en 2×H100 80GB o en configuraciones de 4×A100 40GB con paralelismo tensorial.
- Cuantizaciones más agresivas (Q3, Q2) no están confirmadas en la información disponible; el autor menciona trabajo con imatrix.
- No cabe en GPUs de consumo individuales: una RTX 4090 (24 GB) o una RTX 3060 (6 GB, hardware del autor) no pueden alojar el modelo completo; solo cabría mediante offloading masivo a RAM del sistema, con latencia muy alta.
- Opciones de despliegue documentadas: vLLM y SGLang (secciones específicas en la model card), transformers, llama.cpp para GGUF y API compatible con OpenAI.
- Decodificación especulativa DFly2 disponible para reducir latencia en contextos largos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash (esta ficha) | 220B / 12B | 1M | Texto + imagen | Tencent Hy License | GGUF y safetensors vía repositorios de terceros |
| Hy4 (versión previa de Tencent) | No disponible en la información | No disponible | No disponible | Tencent Hy License | Repositorio oficial de Tencent |
| Alternativas MoE multimodales de la misma clase | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos verificables de modelos comparables (parámetros, contexto, rendimiento o licencia) más allá de la referencia a Hy4 como versión anterior. No se completa la tabla con cifras no confirmadas.

## Limitaciones y advertencias

- Licencia Tencent Hy License: no es una licencia open source estándar; pueden existir restricciones para uso comercial, redistribución o despliegue como servicio. Es obligatorio revisar el texto completo antes de producción.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas ni tasas de error.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- El repositorio es una republicación de terceros (AMAImedia) sobre una cadena de derivados (`strata-engine`, `peasantsmith`); no es el repositorio oficial de Tencent y puede no reflejar exactamente los pesos originales.
- El tamaño del repositorio (1,098 TB) implica costes de almacenamiento y descarga considerables.
- Las cuantizaciones GGUF pueden degradar la calidad, especialmente en un MoE con enrutamiento fino (16 de 512 expertos); las gráficas KLD publicadas por el autor son la única referencia disponible.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados que dependan de function calling.
- La fecha de creación del repositorio (2026-11-21) y la de publicación original (2026-11-18) son posteriores a la mayoría de referencias públicas; verificar la vigencia de los enlaces antes de desplegar.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/AMAImedia/Hy4-Flash-BF16-GGUF
- Modelo original: https://huggingface.co/tencent/Hy4-flash
- Repositorio Strata: https://huggingface.co/strata-engine/Hy4-Flash-Strata
- Repositorio GGUF Maya: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- README en chino: https://huggingface.co/tencent/Hy4-flash/blob/main/README_CN.md
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4-flash
- GitCode: https://ai.gitcode.com/tencent_hunyuan/Hy4-flash
- Organización del publicador: https://www.amaimedia.com
- X/Twitter del publicador: https://x.com/AMAImediacom
- LinkedIn del publicador: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del publicador: https://t.me/djbionicl
