# AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int8-G128-P256-CTX2048

## Resumen

LightOnOCR-3-0.8B-AX650-GPTQ-Int8-G128-P256-CTX2048 es una conversión cuantizada del modelo de visión y lenguaje lightonai/LightOnOCR-3-0.8B, publicada por AXERA-TECH para su despliegue sobre los SoC de inferencia de IA de la serie AX650 (AX650N, AX650A, AX8850 y compatibles, tanto con backend en chip como con backend AXCL por PCIe). El paquete combina pesos GPTQ en Int8 con tamaño de grupo 128, un bloque de prefill de 256 tokens y una ventana máxima de contexto de 2048 tokens, y está pensado para ejecutarse con el framework de inferencia ax-llm del propio fabricante.

El modelo base es un sistema OCR y de comprensión documental de extremo a extremo basado en la arquitectura Qwen3.5 VL, con 24 capas de atención híbrida (intervalo de atención completa de 4) y 0.8B parámetros. Convierte páginas de documentos, tablas, recibos, formularios, fórmulas matemáticas, maquetación multicolumna y gráficos en contenido estructurado Markdown o HTML, y en modo grounding añade etiquetas de clase y cajas delimitadoras normalizadas para cada bloque de la página.

Su relevancia actual radica en que permite ejecutar OCR documental avanzado en hardware de borde con NPU dedicada en lugar de GPU, con una huella de memoria reducida gracias a la cuantización Int8 y una interfaz compatible con OpenAI servida por axllm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 VL, 24 capas de atención híbrida (full_attention_interval = 4) |
| Parametros totales | 0.8B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 2048 tokens (CTX2048) |
| Tipos de cuantizacion | GPTQ Int8, group size 128 (G128) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos cuantizados para AX650/ax-llm (repositorio de 1.5 GB); safetensors/GGUF no disponible |

Parámetros adicionales de despliegue: tamaño de bloque de prefill 256 (P256, kv_block_size = 256), resolución de entrada visual 512 × 512 (patch_size = 16, spatial_merge_size = 2), modo think desactivado por defecto (enable_thinking = false).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 VL del modelo base lightonai/LightOnOCR-3-0.8B: un transformer de 24 capas con atención híbrida, donde solo una de cada cuatro capas emplea atención completa (full_attention_interval = 4) y el resto usa atención lineal o de ventana reducida, lo que disminuye el coste de memoria y cómputo durante el prefill y la decodificación. La torre visual procesa imágenes de 512 × 512 píxeles con parches de 16 × 16 y un factor de fusión espacial de 2, y el modelo está especializado en tareas de OCR y comprensión de documentos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La conversión publicada por AXERA-TECH no reentrena el modelo: aplica cuantización GPTQ a Int8 con grupo de 128 sobre los pesos del modelo base y fija parámetros de ejecución propios del runtime ax-llm (prefill de 256 tokens, contexto máximo de 2048, decodificación greedy con repetition_penalty = 1.15 en ventana de 64 y frequency_penalty = 0.1). El modelo solo está entrenado para dos modos de prompt: cadena vacía (transcripción) y la palabra "grounding" (localización visual); cualquier otra instrucción en texto libre queda fuera de distribución.

## Capacidades

- Transcripción de documentos completos a Markdown a partir de una imagen, en modo de prompt vacío.
- Localización visual (grounding): salida de etiquetas de clase y cajas delimitadoras normalizadas en el rango 0-1000 con el formato `![label](x1,y1,x2,y2)`.
- Etiquetas de bloque reconocidas: text, title, list, header, footer, page_number, footnote, caption, formula, code, table, image, chart, header_image, footer_image, aside_text, con sufijo `+` para bloques que continúan en otra región.
- Extracción de datos de gráficos a tablas HTML (`<table>`).
- Descripción breve de imágenes y figuras dentro de la página.
- Reconocimiento de fórmulas matemáticas y fragmentos de código.
- Comprensión de maquetación multicolumna, formularios, recibos y tablas.
- Interfaz de servicio compatible con OpenAI (`/v1/chat/completions`) mediante `axllm serve`, con entrada de imagen en base64.
- No dispone de tool calling, razonamiento multi-paso ni modo think activado (enable_thinking = false por defecto).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización masiva de archivo administrativo en el borde: el modelo transcribe páginas escaneadas a Markdown en un SoC AX650, sin GPU ni conexión a la nube, lo que permite desplegar equipos de escaneo con procesado local y privacidad de datos.
- Extracción estructurada de recibos y facturas: en modo grounding, el modelo devuelve las cajas delimitadoras y las etiquetas de cada campo (cabecera, pie, número de página, tabla), lo que facilita el recorte y la posterior extracción de importes y fechas.
- Procesado de formularios y documentos con maquetación compleja: la ventana de 2048 tokens y la salida en Markdown permiten reconstruir el orden de lectura de documentos multicolumna y con notas al pie.
- Conversión de gráficos e informes a tablas HTML: los bloques etiquetados como chart o table se exportan como `<table>`, listos para ingestión en un pipeline de análisis de datos.
- Digitalización de documentación técnica con fórmulas y código: las etiquetas formula y code permiten separar expresiones matemáticas y fragmentos de código del texto corrido para su tratamiento posterior.
- Servicio OCR interno con API compatible con OpenAI: `axllm serve` expone `/v1/chat/completions` en el puerto 8000, de modo que aplicaciones existentes escritas contra la API de OpenAI pueden apuntar al endpoint local sin cambios de código.
- Indexación de documentos para RAG en entornos con requisitos de soberanía de datos: al ejecutarse en hardware local, el contenido sensible no sale de la infraestructura del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: SoC de la serie AX650 de Axera (AX650N, AX650A, AX8850 y compatibles), con backend en chip o backend AXCL por PCIe (también con builds para x86 y aarch64 con AXCL).
- Huella de memoria: el repositorio ocupa 1.5 GB; en la ejecución de ejemplo, el log de axllm muestra `remain_cmm(8945 MB)` tras la inicialización de los axmodel, lo que indica que el runtime reserva memoria del CMM del SoC para pesos y caché KV.
- Caché KV: el log de ejemplo muestra `kv_cache_size: 512, kv_cache_num: 2047` y `max_token_len: 2047`, coherente con el contexto máximo de 2048 tokens.
- GPU: no aplica; el modelo está convertido para NPU Axera, no para CUDA. No se proporcionan requisitos de VRAM para GPU.
- Despliegue: framework ax-llm (`axllm run` para modo interactivo y `axllm serve` para servicio compatible con OpenAI); scripts de instalación para backend en chip y backend AXCL PCIe, además de builds manuales `build_ax650.sh`, `build_axcl_x86.sh` y `build_axcl_aarch64.sh` y soporte de Docker.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B-AX650-GPTQ-Int8 (este) | 0.8B | 2048 | GPTQ Int8 G128 | apache-2.0 | Hugging Face, para AX650/ax-llm |
| lightonai/LightOnOCR-3-0.8B (modelo base) | 0.8B | no disponible | pesos originales | no disponible en la información | Hugging Face |
| Otros modelos OCR de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo entre el modelo base y esta conversión cuantizada no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado para dos entradas de prompt: cadena vacía (transcripción) y "grounding". Cualquier instrucción en texto libre es fuera de distribución y no se recomienda.
- La ventana de contexto está limitada a 2048 tokens, lo que restringe la longitud de las transcripciones de páginas muy densas; el modo interactivo recomienda ejecutar `/reset` para limpiar la caché KV entre imágenes.
- La resolución de entrada visual es fija en 512 × 512, por lo que el texto muy pequeño puede perder detalle.
- La cuantización GPTQ Int8 con grupo de 128 puede introducir degradación de precisión frente a los pesos originales; no se han publicado métricas de dicha degradación.
- El modo think está desactivado por defecto y no se documenta su comportamiento si se activa.
- Sesgos conocidos y riesgos de alucinación: no disponibles en la información proporcionada, aunque conviene validar las salidas en documentos críticos.
- La licencia apache-2.0 permite uso comercial, pero la información de licencia del modelo base no figura en los datos proporcionados y debe verificarse antes de su explotación comercial.
- El despliegue está atado al runtime ax-llm y al hardware AX650/AXCL; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Los idiomas soportados no están documentados; la model card está en chino e inglés, pero no se especifica la cobertura lingüística del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/LightOnOCR-3-0.8B-AX650-GPTQ-Int8-G128-P256-CTX2048
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Framework ax-llm: https://github.com/AXERA-TECH/ax-llm
- Documentación de configuración de ax-llm: https://github.com/AXERA-TECH/ax-llm/blob/axllm/docs/configuration.md
- Script de instalación de ax-llm: https://raw.githubusercontent.com/AXERA-TECH/ax-llm/axllm/install.sh
- Referencia arXiv citada en los tags: arxiv:2601.14251
- Web de Axera Semiconductor: https://www.axera-tech.com/en
- Sobre Axera: https://www.axera-tech.com/en/about
