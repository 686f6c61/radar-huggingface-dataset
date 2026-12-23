# IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4

## Resumen

IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4 es una cuantización NVFP4 (W4A16) del modelo multimodal Mistral-Small-3.2-24B-Instruct-2506 de Mistral AI, publicada por IteraCompute. El modelo base es un transformer de 24B parámetros con arquitectura Mistral3ForConditionalGeneration: un backbone de lenguaje de 40 capas y una torre de visión Pixtral de 24 capas (218 tensores), con tokenizador nativo Tekken v7. La cuantización reduce el checkpoint de 44,73 GiB en BF16 a 14,96 GiB (-66,5 %), lo que permite desplegarlo en una única GPU de 16-24 GB como RTX 5090, RTX 4090 o L4.

La relevancia de esta build radica en que cuantiza las 280 proyecciones elegibles con NVFP4 E2M1 (group_size=16) y escalas FP8-E4M3 por bloque, manteniendo en BF16 nativo todos los módulos sensibles: los 218 tensores de la torre de visión Pixtral, el proyector multimodal, el patch merger, los embeddings, el lm_head y las RMSNorm. El resultado es una fidelidad de pesos de 20,453 dB de SQNR medio (mínimo 20,42 dB, RMSE ≈ 9,49 %), superior a la variante MXFP4 del mismo autor (18,963 dB). Está pensada para despliegue con vLLM en hardware NVIDIA Blackwell, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer de 40 capas + torre de visión Pixtral de 24 capas) |
| Parametros totales | 24B (según el modelo base; recuento sin verificar en esta build) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con group_size=16 y escalas FP8-E4M3 por bloque; módulos sensibles en BF16 nativo |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 shards, 1.145 tensores), compatible con compressed-tensors y vLLM |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Mistral3, un transformer de 40 capas para el backbone de lenguaje combinado con una torre de visión Pixtral de 24 capas y 218 tensores, más un proyector multimodal y un patch merger. El tokenizador es Tekken v7 (tekken.json), con embeddings y lm_head no atados de 131K entradas. La build NVFP4 cuantiza las 280 proyecciones lineales elegibles (11,65 GiB) y conserva 3,32 GiB en BF16/FP32 nativo para los módulos sensibles, distribuidos en 4 shards.

La cuantización se realizó mediante quantización en streaming reproducible desde el commit fijado 95a6d26c4bfb886c58daf9d3f7332c857cb27b43 del modelo base, con validación estructural previa (scripts/validate_artifact.py), SHA256SUMS exactos y un archivo quantization-run.json. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Comprensión de imágenes, documentos, gráficos y diagramas mediante la torre de visión Pixtral preservada en BF16.
- Soporte de function calling / tool calling (etiqueta function-calling en la model card).
- Capacidades multilingües: inglés, chino y otros idiomas.
- Modo instruct con etiquetas think del modelo base (no se detalla en la información disponible).
- Integración con vLLM para inferencia de alto rendimiento.
- No se mencionan capacidades de audio ni de generación de imágenes.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o documentos adjuntos por el usuario y responder en conversaciones multi-turno, gracias a la torre de visión en BF16 y al backbone de 24B parámetros.
- Extracción de información de documentos: digitalización y extracción estructurada de datos de facturas, contratos o formularios escaneados, aprovechando la preservación nativa de los tensores de visión para mantener la precisión en OCR y layout.
- Análisis de gráficos y dashboards: interpretación de gráficas, tablas e infografías en informes empresariales, con salida en texto o JSON estructurado.
- Asistentes de código con visión: revisión de capturas de errores, diagramas de arquitectura o interfaces de usuario para generar código o diagnósticos, combinando visión y function calling.
- Automatización de agentes con herramientas: pipelines que requieren llamadas a funciones externas (APIs, bases de datos) en varios pasos, con el modelo como planificador central.
- Despliegue en edge o estaciones de trabajo: inferencia local en una RTX 4090 o RTX 5090 de 16-24 GB para aplicaciones con requisitos de privacidad, al caber el checkpoint de 14,96 GiB en una sola GPU.
- Evaluación comparativa de cuantizaciones: uso como referencia NVFP4 frente a la variante MXFP4 del mismo autor para medir impacto de fidelidad en tareas de visión y lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 20,453 dB |
| SQNR mínimo | 20,42 dB |
| RMSE | ≈ 9,49 % |
| Tamano del checkpoint | 14,96 GiB (-66,5 % vs 44,73 GiB BF16) |
| Proyecciones cuantizadas | 280 (11,65 GiB) |
| Modulos preservados en BF16/FP32 | 3,32 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 14,96 GiB; con overhead de KV cache y activaciones, se recomienda una GPU de 16-24 GB.
- GPU recomendadas: NVIDIA RTX 5090, RTX 4090 o L4 (16-24 GB). La build está orientada a NVIDIA Blackwell (RTX 5090, PRO 6000, B200) por el formato NVFP4.
- Cabe en GPU consumer: sí, en RTX 4090 y RTX 5090.
- Opciones de despliegue: vLLM (librería declarada en la model card), con soporte de compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El modelo base en BF16 requiere 44,73 GiB (48,02 GB), por lo que necesita una L40S de 48 GB o una A100 de 80 GB; esta cuantización reduce ese requisito a una sola GPU de 16-24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | GPU objetivo |
|---|---|---|---|---|---|---|
| IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4 | 24B | No disponible | NVFP4 W4A16 | 14,96 GiB | Apache-2.0 | 1x 16-24 GB (Blackwell) |
| IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4 | 24B | No disponible | MXFP4 | 14,32 GiB | Apache-2.0 | 1x 16-24 GB (Blackwell, Marlin, ROCm) |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 (BF16) | 24B | No disponible | BF16 | 44,73 GiB | Apache-2.0 | 1x 48 GB L40S / 80 GB A100 |

La variante NVFP4 ofrece mayor fidelidad (20,453 dB SQNR frente a 18,963 dB de MXFP4) a costa de un checkpoint ligeramente mayor (14,96 GiB frente a 14,32 GiB) y de requerir hardware Blackwell. La versión BF16 es la referencia sin pérdida de cuantización, pero exige GPUs de 48-80 GB.

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, existe pérdida de precisión frente al modelo BF16 original, aunque acotada a 20,453 dB de SQNR medio.
- El formato NVFP4 está optimizado para NVIDIA Blackwell; en GPUs anteriores puede requerir kernels específicos o no estar soportado por vLLM.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta build; el rendimiento downstream no está verificado en la información disponible.
- La longitud de contexto no está especificada en la información proporcionada.
- Los idiomas soportados declarados son inglés, chino y multilingüe; no se detalla la cobertura del castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje de 24B, no cuantificado en la model card.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI.
- El recuento de parámetros de esta build no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Variante MXFP4: https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4
- Colección FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
