# mlboydaisuke/Unlimited-OCR-CoreAI

## Resumen

Unlimited-OCR-CoreAI es un port a Apple Core AI del modelo baidu/Unlimited-OCR, un sistema de OCR de documentos de extremo a extremo que convierte imagenes de documentos en markdown estructurado. Lo desarrolla mlboydaisuke y se distribuye con licencia MIT. El modelo resuelve el problema de la extraccion de contenido estructurado a partir de documentos: no solo transcribe texto, sino que preserva tablas como HTML, formulas como LaTeX, el orden de lectura y cajas de layout mediante marcadores det. Esta pensado para ejecutarse integramente en dispositivo (on-device) sobre el runtime Core AI de Apple en iOS 27 y macOS 27.

El modelo base es un MoE de 3B parametros totales con 0,5B activos, e incluye un codificador visual en cascada (SAM-ViT + CLIP-ViT) que produce 100 tokens visuales por imagen, mas un decodificador DeepseekV2 con atencion R-SWA. El port mantiene la fidelidad numerica respecto a la referencia fp32 (0 flips en el decodificador, coseno 1.000000 en el codificador visual) y consigue una decodificacion plana de aproximadamente 12,7 ms/token (unos 79 tok/s en un M4 Max).

Su relevancia actual radica en que permite ingerir facturas, contratos, formularios y articulos cientificos sin que los datos salgan del dispositivo, con salida lista para pipelines RAG. Segun la model card, el modelo fuente lidera OmniDocBench v1.6 con 93,92 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador DeepEncoder (SAM-ViT + CLIP-ViT en cascada) + decodificador DeepseekV2 R-SWA MoE |
| Parametros totales | 3B (modelo base baidu/Unlimited-OCR) |
| Parametros activos | 0,5B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Decodificador sym8 (int8 simetrico), vision fp16, embeddings fp16 |
| Idiomas soportados | Ingles, japones, multilingue |
| Licencia | MIT |
| Formato de pesos | Bundles `.aimodel` (Core AI) con assets fp16 (.f16) e int32 (.i32); tokenizer fast |
| Tamano del repositorio | 8,7 GB |
| Tamano de descarga en primer uso | ~4.532 MB (Mac) |
| Entrada | Imagen de documento (preprocesado a 640x640, normalizacion media=desv=0,5) |
| Salida | Markdown estructurado con tablas HTML, formulas LaTeX, cajas det y orden de lectura |

## Arquitectura y entrenamiento

El modelo combina un codificador visual en cascada DeepEncoder (SAM-ViT seguido de CLIP-ViT) que comprime cada imagen de documento en 100 tokens visuales, con un decodificador de tipo DeepseekV2 que emplea atencion R-SWA (sliding window attention restringida) y arquitectura MoE de 3B parametros totales y 0,5B activos. El decodificador se exporta en simetria int8 y comparte un unico conjunto de pesos y estado KV entre las funciones `prefill` y `decode`.

El port a Core AI es una exportacion pura: el decodificador se ejecuta directamente sobre `inputs_embeds` en el runtime estandar `coreai.runtime`, sin parche de motor. La innovacion tecnica principal es un grafo de decodificacion de forma estatica (escritura KV guiada por datos y mascara R-SWA de buffer fijo) que mantiene constante la forma de todos los tensores, de modo que el runtime compila una sola vez y evita las paradas por recompilacion a medida que crece la cache. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Conversion de imagenes de documentos a markdown estructurado de extremo a extremo.
- Extraccion de tablas preservando la estructura como HTML (`<table><tr><td>`).
- Reconocimiento de formulas matematicas y salida en LaTeX.
- Deteccion de layout con cajas delimitadoras mediante marcadores det.
- Preservacion del orden de lectura del documento.
- OCR multilingue con soporte principal de ingles y japones, y cobertura multilingue adicional.
- Ejecucion integramente on-device (GPU o Neural Engine de Apple) sin salida de datos a la nube.
- Procesamiento por pagina: una llamada `read(imageAt:)` por pagina; los PDF se trocean previamente en imagenes.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion privada de facturas y recibos: el modelo extrae lineas de concepto, importes y tablas como HTML sin que los documentos financieros salgan del dispositivo, lo que facilita el cumplimiento de requisitos de privacidad.
- Ingesta de contratos para RAG: al preservar el orden de lectura y las cajas de layout, el markdown generado se puede fragmentar y vectorizar manteniendo la coherencia estructural de clausulas y anexos.
- Conversion de articulos cientificos: la salida en LaTeX para formulas y en HTML para tablas permite reconstruir publicaciones con ecuaciones y resultados tabulados sin postprocesado manual intensivo.
- Procesamiento de formularios y documentos administrativos en japones e ingles: el soporte nativo de ambos idiomas cubre entornos corporativos con documentacion mixta.
- Aplicaciones macOS de escritorio para lectura de documentos: mediante CoreAIKit 0.8.0 y el runner ReadDoc se puede integrar en una app Swift con una sola llamada `CoreAI.read(documentAt:)`.
- Pipelines headless en macOS: el CLI `readdoc-cli` permite procesar lotes de imagenes en flujos automatizados de agentes o servidores sin interfaz grafica.
- Archivado y busqueda documental en dispositivo: la salida markdown estructurada alimenta indices de busqueda locales sin necesidad de infraestructura en la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| OmniDocBench v1.6 (modelo fuente baidu/Unlimited-OCR) | 93,92 (lider) |
| Fidelidad del decodificador vs referencia fp32 | 0 flips en los pasos muestreados |
| Fidelidad del codificador visual vs referencia fp32 | coseno 1.000000 |
| Latencia de decodificacion (M4 Max) | ~12,7 ms/token |
| Throughput de decodificacion (M4 Max) | ~79 tok/s |
| Referencia comparativa (Qwen3-8B 4-bit en M4 Max GPU) | 94 tok/s (Core AI) frente a 90 tok/s (MLX) |

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Plataforma: Apple Core AI en iOS 27 o macOS 27 (sucesor de Core ML); requiere Xcode 27 (build 27A266a segun el pin del release).
- VRAM o memoria unificada estimada: descarga de ~4.532 MB en Mac; el conjunto de bundles ocupa 762 MB (vision fp16), 3,2 GB (decodificador sym8) y 316 MB (embeddings fp16), mas tokenizer y assets menores.
- GPU recomendadas: Apple Silicon con GPU o Neural Engine; el rendimiento medido corresponde a un M4 Max.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA ni AMD.
- Opciones de despliegue: runtime `coreai.runtime` con bundles `.aimodel`, CoreAIKit 0.8.0 (SPM, producto CoreAIKit), runner ReadDoc (GUI y CLI) y `readdoc-cli` para uso headless.
- Latencia y throughput: ~12,7 ms/token y ~79 tok/s en M4 Max; medir en Release, ya que Debug es aproximadamente 3 veces mas lento en el trabajo de host por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-CoreAI (este) | 3B totales / 0,5B activos | no disponible | OCR de documentos a markdown, on-device Apple | MIT | Hugging Face, runtime Core AI |
| baidu/Unlimited-OCR (fuente) | 3B totales / 0,5B activos | no disponible | OCR de documentos a markdown | MIT | Hugging Face |
| Qwen3-8B (referencia de runtime en la model card) | 8B | no disponible | LLM general, no especializado en OCR | no disponible en la informacion | Core AI y MLX |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otros sistemas OCR comparables.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple Core AI (iOS 27 / macOS 27); no es desplegable en Linux, Windows ni GPU NVIDIA con este formato.
- Requiere Xcode 27 y una version concreta (build 27A266a segun el pin); cambios de toolchain pueden romper la exportacion.
- El procesamiento es por pagina: los PDF deben trocearse previamente en imagenes, lo que anade un paso de preprocesado.
- La salida conserva el marcado estructural del modelo (tablas HTML, LaTeX, cajas det); la aplicacion debe eliminarlo o renderizarlo segun convenga.
- Cobertura idiomatica principal limitada a ingles y japones, con soporte multilingue adicional no detallado.
- Riesgo de alucinacion inherente a los modelos vision-language en documentos de baja calidad, manuscritos o layouts atipicos; no se documentan tasas de error por tipo de documento.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento (datos, RLHF/DPO), lo que limita la evaluacion de riesgos.
- La licencia MIT permite uso comercial, pero la fidelidad del port se ha verificado solo en los pasos muestreados indicados, no de forma exhaustiva.
- El rendimiento medido (~79 tok/s) corresponde a un M4 Max; en equipos Apple Silicon de gama inferior el throughput sera menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Unlimited-OCR-CoreAI
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR
- CoreAIKit 0.8.0: https://github.com/john-rocky/coreai-kit#readme
- Ejemplo ChatDemo: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ChatDemo
- Cookbook de operaciones: https://github.com/john-rocky/coreai-kit/blob/0.8.0/docs/COOKBOOK.md
- Runner ReadDoc: https://github.com/john-rocky/coreai-kit/tree/0.8.0/Examples/ReadDoc
- QuickStart del ejemplo: https://github.com/john-rocky/coreai-kit/blob/0.8.0/Examples/ReadDoc/Sources/QuickStart.swift
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Leaderboard DeviceMark: https://devicemark.github.io/
