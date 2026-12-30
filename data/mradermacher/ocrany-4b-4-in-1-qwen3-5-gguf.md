# mradermacher/OCRany-4B-4-in-1-Qwen3.5-GGUF

## Resumen

OCRany-4B-4-in-1-Qwen3.5 en formato GGUF es una recuantización estática, realizada por mradermacher, del modelo base `prithivMLmods/OCRany-4B-4-in-1-Qwen3.5`. El modelo base es un merge experimental orientado a OCR y comprensión de documentos, construido sobre la familia Qwen3.5 (4 en 1 hace referencia a la combinación de cuatro variantes o ramas mediante técnicas de fusión como DARE-TIES, TIES y DAREx con mergekit). Cuenta con aproximadamente 4.326 millones de parámetros y etiquetas que indican capacidades multimodales (mmproj) y soporte de multi-token prediction (MTP), lo que lo orienta a decodificación especulativa.

Este repositorio no contiene pesos originales en safetensors, sino únicamente cuantizaciones GGUF estáticas pensadas para inferencia local con llama.cpp y similares. El interés práctico reside en que ofrece un modelo de visión-lenguaje especializado en digitalización y extracción de información documental con un tamaño (2-5 GB por cuantización) apto para GPUs de consumo, además de un archivo mmproj para el proyector multimodal.

Al tratarse de una cuantización de un modelo experimental y de reciente publicación (diciembre de 2026), con 0 descargas y 0 likes en el momento de la ficha, su madurez en producción es baja y debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con proyector visual (mmproj) y soporte de multi-token prediction (MTP); merge mediante DARE-TIES/TIES/DAREx con mergekit |
| Parametros totales | 4.326.350.848 (~4,33 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizaciones del modelo base; sin safetensors en este repo) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5, un transformer multimodal con proyector de visión. El merge fue realizado con mergekit aplicando métodos de fusión de pesos como DARE-TIES, TIES y DAREx, lo que sugiere la combinación de cuatro variantes (de ahí "4-in-1") entrenadas para tareas de OCR y document understanding. El repositorio incorpora además etiquetas de multi-token prediction (MTP) y "mtp-repacking", orientadas a acelerar la generación mediante decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor ha etiquetado el modelo como "experimental", y no se publican detalles técnicos del merge ni del entrenamiento de las ramas originales en la información disponible.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) y extracción de texto de imágenes de documentos.
- Comprensión de documentos (document understanding): interpretación de estructura, tablas y campos en capturas o escaneos, según las etiquetas del modelo.
- Generación de texto conversacional y multimodal (entrada de imagen + texto mediante el proyector mmproj).
- Soporte de multi-token prediction (MTP) para decodificación especulativa.
- Capacidades de razonamiento y generación de código: no confirmadas para este modelo específico; se heredarían de la familia Qwen3.5 pero no están documentadas aquí.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas: únicamente inglés.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen de la factura y devuelve el texto y los campos extraídos, con cuantizaciones Q4/Q5 ejecutables en una GPU de consumo.
- Extracción de datos de formularios escaneados: procesamiento por lotes de PDFs o imágenes para poblar bases de datos con campos estructurados mediante el modelo multimodal y mmproj.
- Lectura de documentos en pipelines RAG: alimentar un índice vectorial indexando texto e imágenes de documentos, aprovechando la capacidad de OCR para digitalizar corpus no textuales.
- Automatización de archivo documental: clasificación y transcripción de documentos administrativos en inglés en entornos con privacidad de datos, ejecutando el GGUF en local.
- Asistente de accesibilidad: descripción y lectura de texto de imágenes para usuarios con discapacidad visual, en aplicaciones de escritorio o móviles con llama.cpp.
- Evaluación de decodificación especulativa: usar el modelo y su soporte MTP como base para experimentos de generación acelerada en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q2_K ~2,1 GB; Q4_K_M ~2,9 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. Añadir ~0,5-0,8 GB si se usa el proyector mmproj en Q8_0 o f16.
- Con contexto y KV cache, sumar aproximadamente 0,5-2 GB adicionales según longitud de contexto (no especificada).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para Q4/Q5; una RTX 4090 (24 GB) permite f16 o Q8_0 con contexto amplio y la variante multimodal con holgura.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), GTX 1660 (6 GB) para cuantizaciones Q4/Q5; en GPUs de 4 GB solo Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF (por ejemplo, llama.cpp server). Etiqueta de endpoints compatibles en el Hub.
- Latencia y throughput: no disponibles. El soporte MTP apunta a mejora con decodificación especulativa, pero no hay medidas publicadas.

## Comparativa con modelos similares

No disponible. No hay datos de rendimiento ni de otros modelos comparables en la información proporcionada; las alternativas obvias serían otros modelos GGUF de OCR/document understanding de ~4B, pero sin cifras comparativas no se puede valorar aquí.

## Limitaciones y advertencias

- Modelo etiquetado como experimental y con 0 descargas/likes: robustez y estabilidad sin validar.
- Licencia "other": hay que consultar los términos del modelo base antes de uso comercial; no se detalla en lo disponible.
- Solo inglés: no soporta castellano ni otros idiomas de forma garantizada.
- Riesgo de alucinación en OCR, especialmente con documentos densos o de baja calidad; conviene validación humana en campos críticos.
- Contexto no documentado: planificar según los valores habituales de la familia Qwen3.5 y verificar en pruebas.
- Cuantizaciones Q2/Q3 de baja calidad; preferir Q4_K_M o superior para fiabilidad en tareas documentales.
- Requiere el archivo mmproj correspondiente para entrada multimodal; descargarlo con la cuantización elegida.
- Los identicos nombres de archivo de varias cuantizaciones pueden confundir en scripts de descarga; comprobar tipo y tamaño.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OCRany-4B-4-in-1-Qwen3.5-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5
- Índice de cuantizaciones del autor: https://hf.tst.eu/model#OCRany-4B-4-in-1-Qwen3.5-GGUF
- Solicitudes y preguntas del autor: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Proyecto nethype GmbH (patrocinador del autor): https://www.nethype.de/
