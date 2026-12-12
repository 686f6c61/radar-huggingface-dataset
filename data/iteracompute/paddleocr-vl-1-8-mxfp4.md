# IteraCompute/PaddleOCR-VL-1.8-MXFP4

## Resumen

PaddleOCR-VL-1.8-MXFP4 es una cuantización de precisión mixta en 4 bits (OCP MXFP4) del modelo multimodal PaddleOCR-VL-1.8 de PaddlePaddle, orientado a OCR documental multilingüe. Lo publica IteraCompute, un proyecto que distribuye versiones comprimidas de pesos abiertos en formatos NVFP4 y MXFP4. El modelo resuelve el problema de desplegar un VLM de percepción documental en GPUs de gama media y consumer, reduciendo el peso del checkpoint un 19,5 % (de 1,79 GiB a 1,44 GiB) sin tocar el codificador visual.

La estrategia de cuantización es selectiva: solo se comprimen las 126 proyecciones lineales del decodificador de lenguaje (0,13 GiB), mientras que todo el front-end visual (`visual.vision_model.*`) y el proyector multimodal `mlp_AR` se conservan íntegros en BF16 (1,31 GiB). El resultado es un checkpoint de 958.588.736 parámetros (aproximadamente 0,96 mil millones) que mantiene la fidelidad tipográfica y de layout, algo crítico en OCR de tablas, fórmulas y sellos.

Es relevante ahora porque permite servir cargas de parsing documental de alta concurrencia en GPUs de 4–6 GB, con soporte para Blackwell, Marlin en RTX 30/40 y ROCm en AMD. El checkpoint se construye a partir del commit fijado `104b2c073daf3dd0fa96d2f1eca46c5002f0e6f5` del modelo base y publica telemetría de fidelidad por capa (SQNR medio de 18,927 dB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM multimodal (codificador visual + proyector `mlp_AR` + decodificador de lenguaje transformer); cuantización selectiva del backbone |
| Parámetros totales | 958.588.736 (~0,96 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (OCP MXFP4, `group_size=32`, escalas de bloque E8M0 `uint8` seleccionadas por búsqueda MSE de 3 candidatos); capas no cuantizadas en BF16 |
| Idiomas soportados | en, zh, multilingual (según etiquetas de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `compressed-tensors`, esquema `mxfp4-pack-quantized`); 1 shard, 746 tensores |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un VLM especializado en percepción documental: un codificador visual que procesa la imagen de la página, un proyector multimodal `mlp_AR` que alinea las representaciones visuales con el espacio del lenguaje y un decodificador de lenguaje que genera la salida estructurada (texto, tablas, fórmulas, coordenadas). Esta versión MXFP4 no reentrena ni hace fine-tuning: es una compresión post-entrenamiento que cuantiza únicamente las 126 matrices lineales del decodificador a 4 bits, dejando el 100 % de los pesos del codificador visual y del proyector en BF16 byte a byte.

La innovación técnica está en la política de cuantización y en la trazabilidad. Las escalas de bloque E8M0 se eligen mediante búsqueda MSE entre tres candidatos, y el proceso registra el SQNR por capa en `quantization-run.json` (mínimo 18,30 dB, RMSE relativo aproximado del 11,31 %). El artefacto se valida con un preflight estructural (`scripts/validate_artifact.py`) y se publican sumas SHA256. No se documentan en la información disponible detalles sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- OCR multilingüe de documentos: extracción de texto en inglés, chino y otros idiomas (etiqueta multilingual).
- Parsing de estructuras complejas: tablas, fórmulas matemáticas, gráficos y sellos, con fidelidad visual preservada por el codificador en BF16.
- Comprensión de imagen y texto conjunta (pipeline image-text-to-text, modalidad conversacional).
- Generación de salida estructurada orientada a document AI (layout, regiones, contenido).
- Despliegue de alta concurrencia: múltiples workers de parsing en una sola GPU de 4–6 GB.
- Compatibilidad de inferencia con vLLM (kernel Marlin en RTX 30/40 y Hopper, soporte Blackwell y ROCm).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, audio ni modo thinking.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo procesa páginas escaneadas y devuelve texto y layout; su reducido peso permite ejecutar varios workers en paralelo en una GPU de 6 GB para lotes grandes de facturas o expedientes.
- Extracción de tablas financieras: la preservación del codificador visual en BF16 mantiene la alineación de columnas y cifras, adecuada para pipelines contables que necesitan estructura fiable.
- Reconocimiento de fórmulas científicas: útil en repositorios académicos para convertir ecuaciones impresas a LaTeX, gracias a la fidelidad de los símbolos matemáticos.
- Procesamiento de documentos en chino e inglés: soporte nativo de ambos idiomas para empresas con operaciones en mercados asiáticos y anglosajones.
- Servicio OCR on-premise en GPUs consumer: desplegable en RTX 30/40 con Marlin o en GPUs AMD vía ROCm, sin depender de la nube para datos sensibles.
- Detección de sellos y firmas en documentos oficiales: el front-end visual íntegro permite localizar regiones gráficas además del texto.
- Enriquecimiento de bases de conocimiento internas: conversión de manuales y contratos a texto estructurado para sistemas RAG, con coste de hardware bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización:

| Métrica | Base (BF16) | NVFP4 (hermano) | MXFP4 (este repo) |
|---|---|---|---|
| Tamaño safetensors | 1,79 GiB | 1,44 GiB | 1,44 GiB |
| Reducción vs base | referencia | -19,1 % | -19,5 % |
| SQNR lineal medio | referencia | 20,472 dB | 18,927 dB |
| SQNR mínimo por capa | referencia | no disponible | 18,30 dB |
| RMSE relativo | referencia | no disponible | ~11,31 % |

## Requisitos de hardware

- VRAM estimada: 4–6 GB para inferencia según la model card; el checkpoint ocupa 1,44 GiB en disco y en memoria, más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), RTX 30/40 y Hopper mediante kernel Marlin, y GPUs AMD con ROCm.
- Cabe en GPU consumer: sí, en RTX 3060/4060 y superiores con 6 GB o más; también en GPUs de borde con 4 GB según el autor.
- Opciones de despliegue: vLLM (principal, con kernels Marlin/ROCm); no se documentan en la información disponible soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor orienta el modelo a servidores OCR multi-worker de alta concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-MXFP4 (este) | ~0,96 B | no disponible | MXFP4 selectiva (BF16 en visión) | Apache 2.0 | Hugging Face |
| PaddleOCR-VL-1.8-NVFP4 (IteraCompute) | ~0,96 B | no disponible | NVFP4 (`group_size=16`, escalas FP8-E4M3) | Apache 2.0 | Hugging Face |
| PaddleOCR-VL-1.8 (base) | ~0,96 B | no disponible | BF16 nativo | Apache 2.0 | Hugging Face |

Frente a la versión NVFP4, este checkpoint sacrifica 1,55 dB de SQNR a cambio de compatibilidad más amplia (RTX 30/40, Hopper, AMD ROCm). Frente al base, reduce el peso un 19,5 % manteniendo intacto el codificador visual.

## Limitaciones y advertencias

- El SQNR medio de 18,927 dB implica una pérdida de fidelidad en el decodificador de lenguaje; puede afectar a la generación de texto largo o estructuras muy densas frente al modelo base.
- Solo se cuantiza el backbone; el codificador visual y el proyector quedan en BF16, por lo que el ahorro de memoria es limitado (1,31 GiB permanecen sin comprimir).
- Requiere kernels específicos (Marlin, Blackwell o ROCm) en vLLM; no se documenta compatibilidad con otros runtimes.
- Riesgo de alucinación inherente a los VLM generativos en documentos degradados o con tipografías poco habituales; no se documentan tasas de error.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: la model card declara en, zh y multilingual, pero no se detalla la cobertura real por idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base PaddleOCR-VL-1.8.
- Modelo reciente (creado en diciembre de 2026) con solo 41 descargas: poca validación comunitaria en producción.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-MXFP4
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Versión NVFP4 hermana: https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de scripts de validación y sumas SHA256: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
