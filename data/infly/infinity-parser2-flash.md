# infly/Infinity-Parser2-Flash

## Resumen

Infinity-Parser2-Flash es un modelo de vision-lenguaje especializado en el parseo y la comprensión de documentos, desarrollado por infly (INF-MLLM). Forma parte de la familia Infinity-Parser2, presentada junto a la variante Pro y al conjunto de datos Infinity-Doc2-5M. El modelo convierte imágenes de documentos (PDF, páginas escaneadas, capturas) en Markdown estructurado, reconociendo texto, tablas, gráficos, fórmulas matemáticas y fórmulas químicas, además de realizar análisis de layout y VQA sobre documentos.

La variante Flash está optimizada para inferencia de baja latencia: según la model card, ofrece un aumento de throughput de 3,68x respecto al modelo anterior Infinity-Parser-7B (de 441 a 1.624 tokens/s). Con aproximadamente 2.213 millones de parámetros (2,2B), se posiciona como una alternativa compacta frente a la variante Pro, manteniendo un rendimiento cercano en los benchmarks de parseo (86,0 en olmOCR-bench y 72,2 en ParseBench).

El modelo se apoya en la arquitectura Qwen3.5 (tag `qwen3_5`) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Está pensado para pipelines de digitalización documental, extracción estructurada y automatización de procesos donde el coste y la latencia de inferencia son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen3.5 (tag `qwen3_5`) |
| Parametros totales | 2.213.241.664 (≈2,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el repo ocupa 4,5 GB) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Infinity-Parser2-Flash es un modelo multimodal image-text-to-text construido sobre la familia Qwen3.5, con un codificador visual y un decodificador de lenguaje que genera directamente Markdown estructurado a partir de imágenes de documentos. La model card no detalla la configuración exacta de capas, dimensión oculta ni resolución de entrada del codificador visual.

El entrenamiento se apoya en un motor de datos sintéticos mejorado que cubre formatos de documento de layout fijo y flexible, con cerca de 5 millones de muestras de parseo documental (dataset Infinity-Doc2-5M) y una estrategia de muestreo adaptativo dinámico para equilibrar el aprendizaje multitarea. La innovación principal es un sistema de recompensa verificable para aprendizaje por refuerzo conjunto (Joint RL), que cooptimiza simultáneamente parseo de documentos, parseo de elementos, parseo de gráficos, parseo de fórmulas químicas, VQA documental y comprensión multimodal general. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO al margen del RL con recompensas verificables.

## Capacidades

- Parseo de documentos completos a Markdown estructurado (texto, encabezados, listas, orden de lectura).
- Reconocimiento y reconstrucción de tablas (formato PubTabNet) y conversión de gráficos a tablas (Chart2Table).
- Reconocimiento de fórmulas matemáticas (evaluado en UniMERNet) y de fórmulas químicas.
- Análisis de layout documental con salida de regiones (evaluado como mIoU en DocLayNet, D4LA y OmniDocBench-Layout).
- Parseo de elementos individuales (bloques de texto, tablas, ecuaciones) además del documento completo.
- VQA documental y comprensión multimodal general, fruto del entrenamiento multitarea.
- Capacidades multilingües con foco en inglés y chino, y soporte declarado multilingüe.
- Conversacional (tag `conversational`) e integración con `transformers` y endpoints compatibles.
- No se documenta en la información disponible soporte explícito de tool calling ni de modo thinking.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo convierte páginas escaneadas en Markdown listo para indexar, con orden de lectura correcto, lo que lo hace adecuado para pipelines de ingesta documental a gran escala.
- Extracción de tablas financieras: reconoce tablas complejas y las serializa en formato estructurado (PubTabNet), útil para alimentar bases de datos o hojas de cálculo desde informes anuales.
- Procesamiento de literatura científica: al reconocer fórmulas matemáticas y químicas, permite extraer ecuaciones y estructuras químicas de papers para su reutilización en repositorios LaTeX o bases de datos.
- Análisis de layout para sistemas RAG: la salida de regiones y la segmentación por bloques facilita el chunking semántico de documentos antes de la indexación vectorial.
- Conversión de gráficos a datos: la capacidad Chart2Table permite transformar gráficos de informes en tablas numéricas para análisis posterior.
- Automatización de back-office: con 2,2B parámetros y un throughput de 1.624 tokens/s, es viable desplegarlo en infraestructura modesta para procesar facturas, formularios y contratos con baja latencia.
- VQA sobre documentos: responder preguntas sobre el contenido de una página (importes, fechas, cláusulas) sin pipeline OCR separado.

## Benchmarks y rendimiento

Resultados publicados en la model card (Infinity-Parser2-Flash frente a alternativas):

| Tarea / Benchmark | Infinity-Parser2-Flash | PaddleOCR-VL-1.5 | DeepSeek-OCR-2 | MinerU2.5 | Gemini-3-Pro |
|---|---|---|---|---|---|
| olmOCR-bench | 86,0 | 78,5 | 76,3 | 75,2 | - |
| ParseBench | 72,2 | 66,0 | 41,2 | 45,9 | 69,1 |
| OmniDocBench-v1.6 | 91,98 | 94,87 | 90,17 | 92,98 | 92,85 |
| DocLayNet (mIoU) | 64,97 | 71,05 | 45,62 | 67,74 | - |
| D4LA (mIoU) | 46,05 | 50,21 | 33,03 | 51,62 | - |
| OmniDocBench-v1.5-Layout | 73,07 | 74,80 | 55,28 | 76,28 | - |
| OmniDocBench-v1.5-TextBlock | 94,31 | 94,97 | 84,13 | 86,00 | - |
| PubTabNet (val) | 92,41 | 84,60 | 89,53 | 89,07 | 91,40 |
| UniMERNet | 96,5 | 95,8 | 79,8 | 96,5 | 96,4 |

Throughput de inferencia: 1.624 tokens/s, un 3,68x superior a Infinity-Parser-7B (441 tokens/s). Los resultados de Chart2Table no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 4,5-5 GB para los pesos de 2,2B parámetros, más el overhead del codificador visual y del contexto.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, así como en GPUs de datacenter (A100, H100, L40S) para mayor throughput.
- Cuantización a 8 bits o 4 bits permitiría reducir el requisito por debajo de 3 GB, aunque la model card no documenta cuantizaciones oficiales.
- Despliegue: soporte nativo en `transformers`; endpoints compatibles según tags. No se confirma en la información disponible soporte oficial en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1.624 tokens/s según la model card en su configuración de referencia; la latencia por página depende de la resolución de entrada y del número de tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | olmOCR-bench | ParseBench | Licencia |
|---|---|---|---|---|---|
| Infinity-Parser2-Flash | ≈2,2B | no disponible | 86,0 | 72,2 | Apache 2.0 |
| Infinity-Parser2-Pro | no disponible | no disponible | 87,6 | 74,3 | Apache 2.0 |
| PaddleOCR-VL-1.5 | no disponible | no disponible | 78,5 | 66,0 | no disponible |
| DeepSeek-OCR-2 | no disponible | no disponible | 76,3 | 41,2 | no disponible |
| MinerU2.5 | no disponible | no disponible | 75,2 | 45,9 | no disponible |

La variante Flash se sitúa por encima de PaddleOCR-VL-1.5, DeepSeek-OCR-2 y MinerU2.5 en los dos benchmarks principales de parseo, y muy cerca de la variante Pro con un coste de inferencia presumiblemente menor. En benchmarks de layout (DocLayNet, D4LA) queda por debajo de PaddleOCR-VL-1.5 y MinerU2.5.

## Limitaciones y advertencias

- Los resultados de layout (mIoU) son inferiores a los de competidores como PaddleOCR-VL-1.5 y MinerU2.5; si el caso de uso es segmentación fina de regiones, conviene evaluar alternativas.
- El modelo está entrenado principalmente en inglés y chino; el rendimiento en otros idiomas, incluido el castellano, no está documentado y debe validarse empíricamente.
- Como modelo generativo, puede alucinar contenido en documentos con baja resolución, ruido o layouts atípicos; es recomendable validar la salida en flujos críticos.
- No se documentan sesgos específicos ni la composición demográfica del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los componentes base (Qwen3.5) y de los datasets derivados.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos de muchas páginas en una sola pasada.
- No hay confirmación de soporte en frameworks de inferencia de alto rendimiento (vLLM, TGI), lo que puede limitar el despliegue a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infly/Infinity-Parser2-Flash
- Variante Pro: https://huggingface.co/infly/Infinity-Parser2-Pro
- Dataset: https://huggingface.co/datasets/infly/Infinity-Doc2-5M
- Paper: https://arxiv.org/pdf/2607.07836
- Repositorio GitHub: https://github.com/infly-ai/INF-MLLM
- Demo: https://huggingface.co/spaces/infly/Infinity-Parser2-Demo
