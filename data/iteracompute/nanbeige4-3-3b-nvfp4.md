# IteraCompute/Nanbeige4.3-3B-NVFP4

## Resumen

Nanbeige4.3-3B-NVFP4 es una cuantización de precisión mixta en formato NVFP4 (W4A16) del modelo base Nanbeige/Nanbeige4.3-3B, publicada por IteraCompute. El modelo original es un LLM compacto de aproximadamente 4.170 millones de parámetros orientado a generación de texto, conversación y razonamiento bilingüe (inglés y chino). Esta variante reduce el peso del checkpoint de 7,77 GiB a 3,55 GiB, un 54,3 % menos, manteniendo en precisión nativa BF16 las capas de embeddings, `lm_head` y normalización.

La cuantización se ha realizado con la librería `compressed-tensors` en el esquema `nvfp4-pack-quantized`, con `group_size=16` y escalas de bloque FP8-E4M3 más escalas globales FP32 compartidas. Se cuantifican las 154 matrices lineales del backbone Transformer (1,65 GiB), mientras que los tensores protegidos suman 1,90 GiB. El resultado es un artefacto de un solo shard con 509 tensores y un SQNR medio medido de 20,446 dB (mínimo 20,43 dB, ~9,50 % de RMSE relativo), registrado por capa en `quantization-run.json`.

Su relevancia actual radica en que permite ejecutar un modelo de razonamiento bilingüe en GPUs consumer de gama de entrada con soporte nativo de FP4, típicamente la arquitectura Blackwell (RTX 5060, 5070, 5080 y 5090), con margen para cachés KV extensas. La licencia Apache 2.0 del modelo base facilita el uso comercial, y el despliegue está pensado para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B), cuantizado en NVFP4 W4A16 |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16, `group_size=16`, escalas de bloque FP8-E4M3, escalas globales FP32; embeddings, `lm_head` y norms en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 509 tensores, 3,55 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only compacto de unos 4,17 mil millones de parámetros. Esta ficha describe la variante cuantizada, no un reentrenamiento: IteraCompute parte del commit fijado `e46ac262e4e8baad8ac4c34ea96e49ab4d3a81de` de Nanbeige/Nanbeige4.3-3B y aplica cuantización post-entrenamiento. Las 154 matrices lineales del backbone se comprimen a 4 bits con `compressed-tensors` en formato `nvfp4-pack-quantized`, con escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas, alineadas con la implementación de vLLM.

La innovación técnica principal es la preservación selectiva de precisión: los 1,90 GiB correspondientes a `embed_tokens`, `lm_head` y capas de normalización se mantienen byte a byte en BF16, mientras que los 1,65 GiB restantes se cuantizan. El proceso incluye validación estructural previa (`scripts/validate_artifact.py`) y sumas SHA256 (`SHA256SUMS`) para verificar la integridad del artefacto. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento (etiquetado como `reasoning` en el repositorio).
- Modelo compacto orientado a despliegue en entornos con recursos limitados (`compact-llm`).
- Compatible con vLLM para servir como API de generación de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking explícito: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional bilingüe en local: el modelo puede gestionar diálogos multi-turno en inglés y chino en portátiles con 6-8 GB de VRAM, gracias a su huella de 3,55 GiB, sin depender de servicios en la nube.
- Razonamiento en dispositivos de borde: su tamaño reducido permite desplegarlo en GPUs de borde con soporte FP4 para tareas de análisis y resumen de texto con margen para cachés KV extensas.
- Prototipado rápido de aplicaciones de generación de texto: al integrarse con vLLM, se puede levantar un endpoint compatible con la API de OpenAI en una sola GPU para pruebas de producto.
- Procesamiento de documentos en chino e inglés: útil para resumen, extracción y clasificación de contenido en ambos idiomas en pipelines locales.
- Educación e investigación: sirve como modelo de referencia compacto para estudiar el impacto de la cuantización NVFP4 frente al modelo base en tareas de razonamiento.
- Despliegue en estaciones de trabajo con RTX 50: aprovecha las instrucciones FP4 nativas de Blackwell para reducir el consumo de memoria frente al checkpoint BF16 de 7,77 GiB.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local, evita enviar datos sensibles a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es la fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (matrices lineales) | 20,446 dB |
| SQNR minimo | 20,43 dB |
| RMSE relativo aproximado | 9,50 % |
| Matrices lineales cuantizadas | 154 |
| Tamano del checkpoint | 3,55 GiB (frente a 7,77 GiB del base) |
| Reduccion de tamano | 54,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,55 GiB de pesos; con caché KV y overhead de runtime, se recomienda un mínimo de 6-8 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060, 5070, 5080, 5090) por el soporte nativo de NVFP4. Para GPUs sin soporte FP4 nativo, la variante MXFP4 del mismo autor amplía la compatibilidad a RTX 30/40, Hopper (Marlin) y ROCm.
- Cabe en GPU consumer: sí, en GPUs Blackwell de 6-8 GB o superiores.
- Opciones de despliegue: vLLM (soporte nativo de `compressed-tensors` y NVFP4); otras opciones como llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| IteraCompute/Nanbeige4.3-3B-NVFP4 | ~4,17 B | 3,55 GiB | no disponible | NVFP4 W4A16 | Apache 2.0 | SQNR 20,446 dB; requiere Blackwell |
| IteraCompute/Nanbeige4.3-3B-MXFP4 | ~4,17 B | 3,46 GiB | no disponible | MXFP4 | Apache 2.0 | SQNR 18,986 dB; mayor compatibilidad de GPU |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17 B | 7,77 GiB | no disponible | BF16 safetensors | Apache 2.0 | Referencia de precisión completa |

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: SQNR medio de 20,446 dB y RMSE relativo de ~9,50 %, que puede degradar tareas sensibles al detalle numérico o al razonamiento fino.
- Requiere GPUs con soporte nativo de NVFP4 (Blackwell); en otras arquitecturas no es desplegable directamente, debiendo recurrirse a la variante MXFP4.
- Solo se declaran los idiomas inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada en la información disponible; conviene validarla antes de usos con documentos largos.
- Riesgo de alucinación inherente a los LLM; no se han publicado evaluaciones de fiabilidad del modelo base ni de esta variante.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Nanbeige4.3-3B por si impusiera restricciones adicionales.
- El modelo es de diciembre de 2026 y cuenta con pocas descargas (218) y un solo like, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Nanbeige4.3-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante MXFP4: https://huggingface.co/IteraCompute/Nanbeige4.3-3B-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de verificación: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
