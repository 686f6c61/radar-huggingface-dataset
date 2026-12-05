# nakanokensetsu/Qwen4-35B-A3B-hybrid-vllm-tp2

## Resumen

Qwen4-35B-A3B-hybrid-vllm-tp2 es un ensamblaje de despliegue publicado por el usuario nakanokensetsu que combina dos cuantizaciones públicas del modelo base Qwen/Qwen4-35B-A3B: los expertos enrutados en formato trellis (2-5 bits) de trymirai/Qwen4-35B-A3B-S y el resto de tensores (atención, GDN, expertos compartidos, hyper-connections y visión) en INT8 W8A16 con compressed-tensors de halofx/Qwen4-35B-A3B-INT8-W8A16-GPTQ. No se trata de un modelo entrenado desde cero ni de una nueva cuantización, sino de un paquete listo para servir con vLLM sobre dos GPU de 12 GB mediante tensor-parallel y offload a SSD.

El interés de esta ficha es práctico: demuestra que un MoE de 35B con 256 expertos repartidos en 40 capas puede servirse en hardware de consumo (2× RTX 5070) gracias a una combinación de expertos trellis, tensores densos INT8, embeddings y tabla n-gram (PLE) en int4 descargados de disco, y un pool de KV de aproximadamente 312K tokens sobre una ventana de 131.072 tokens. El autor reporta unas 123 tok/s en decodificación con una petición y hasta ~734 tok/s con 16 peticiones simultáneas.

La relevancia actual reside en la técnica de offload selectivo y en el uso de plugins específicos de vLLM (qwen4_s y qsa_oscar) que permiten leer los expertos trellis y los registros n-gram desde disco en cada paso. Es un artefacto muy especializado, con solo 14 descargas y sin likes, orientado a quien quiera reproducir el montaje descrito en el repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención/GDN, expertos compartidos, hyper-connections y visión; 256 expertos enrutados en 40 capas |
| Parametros totales | 35B nominales del modelo base; el repositorio safetensors reporta 2.369.137.299 tensores (dato del Hub, no equivale a parámetros del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según nomenclatura del modelo base) |
| Longitud de contexto | 131.072 tokens (configurado en el despliegue del autor); pool KV ~312K tokens |
| Tipos de cuantizacion | Expertos trellis 2-5 bits; tensores densos INT8 W8A16 (group 128, compressed-tensors); tabla n-gram PLE int4; embeddings BF16 con filas frecuentes en GPU; cabezas MTP en 4 bits (opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (trellis-*.safetensors, dense-*.safetensors, mtp-experts-w4.safetensors) más ngram-int4.rows y embed_ssd/ |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados distribuidos en 40 capas, complementado con capas de atención y GDN (gated delta network), expertos compartidos, hyper-connections y un codificador de visión. Esta ficha no reentrena ni modifica el modelo: el autor copia los tensores trellis e INT8 tal como se publicaron, y solo recuantiza a 4 bits las cabezas MTP (multi-token prediction) que se usan opcionalmente con decodificación especulativa, desactivada por defecto.

La innovación técnica del paquete es el particionado del modelo para tensor-parallel de 2 vías con parallelismo de expertos, junto con un esquema de offload a SSD: la tabla n-gram PLE en int4 (9,9 GB) se lee desde disco en cada paso con registros de 66 bytes, y los embeddings BF16 se sirven desde embed_ssd/ dejando en GPU las filas frecuentes. El despliegue requiere los plugins qwen4_s y qsa_oscar sobre vLLM 0.34.0 con la opción --engram-config '{"disk_offload": true}'. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de visión, ya que el paquete incluye los tensores del codificador visual dentro del bloque denso INT8.
- Decodificación especulativa opcional mediante cabezas MTP en 4 bits (desactivada por defecto).
- Soporte de contexto largo: ventana configurada de 131.072 tokens con pool KV de ~312K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la información disponible; depende del modelo base.
- Modo thinking / etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Despliegue de un MoE de 35B en hardware de consumo: el paquete permite servir el modelo en 2× RTX 5070 de 12 GB mediante TP=2 y offload a SSD, algo inviable con los pesos completos en BF16.
- Laboratorio de investigación sobre offload selectivo: útil para estudiar el impacto en latencia de leer la tabla n-gram PLE desde disco en cada paso y de mantener los embeddings en SSD.
- Servicio de inferencia con concurrencia moderada: con ~516 tok/s a 8 peticiones y ~734 tok/s a 16, encaja en entornos de prototipado o demos internas con varias sesiones simultáneas.
- Evaluación de cuantizaciones híbridas: sirve para comparar la calidad de expertos trellis 2-5 bits frente a INT8 en los tensores densos sobre una misma base.
- Procesamiento de documentos largos: la ventana de 131.072 tokens y el pool KV de ~312K permiten resumir o analizar contratos, informes o código extenso en una sola pasada.
- Reproducción de pipelines vLLM con plugins: referencia práctica para integrar plugins personalizados (qwen4_s, qsa_oscar) en versiones recientes de vLLM.
- Experimentación con decodificación especulativa: las cabezas MTP en 4 bits permiten probar el modo especulativo sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de serving medidas en 2× RTX 5070 12 GB (WSL2, PCIe x4 en la segunda tarjeta), contexto de 131.072 tokens y pool KV de ~312K tokens:

| Metrica | Valor |
|---|---|
| Decodificacion, 1 peticion | ~123 tok/s |
| Decodificacion, 8 peticiones (total) | ~516 tok/s |
| Decodificacion, 16 peticiones (total) | ~734 tok/s |
| Time to first token (~10K tokens de prompt con 4 peticiones decodificando) | ~2,7 s |

## Requisitos de hardware

- VRAM: el montaje de referencia usa 2× RTX 5070 de 12 GB (24 GB totales) con tensor-parallel de 2 vías y parallelismo de expertos.
- GPU recomendadas: el autor valida RTX 5070 12 GB; por capacidad, cabría esperar funcionamiento en GPUs de 16-24 GB por tarjeta (RTX 4090, A100 40 GB) con mayor margen, aunque no está verificado en la información disponible.
- Offload a SSD: imprescindible para la tabla n-gram PLE (9,9 GB) y los embeddings; se recomienda almacenamiento NVMe por el acceso en cada paso.
- Software: vLLM 0.34.0 con los plugins qwen4_s y qsa_oscar; el autor proporciona setup.sh, prepare_model.sh y serve.sh en su repositorio de GitHub.
- Carga del modelo: quantization_config.qwen4_s_package es ".", por lo que debe servirse desde una ruta local (hf download ... --local-dir).
- Throughput y latencia: ver tabla de benchmarks; el TTFT de ~2,7 s corresponde a un prompt de ~10K tokens con 4 peticiones concurrentes decodificando.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no disponibles para este formato trellis/INT8 híbrido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nakanokensetsu/Qwen4-35B-A3B-hybrid-vllm-tp2 | 35B (A3B) | 131.072 | Trellis 2-5 bits + INT8 W8A16 + PLE int4 | Apache-2.0 | Hugging Face, 14 descargas |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | BF16 original | Apache-2.0 | Hugging Face (modelo base) |
| trymirai/Qwen4-35B-A3B-S | 35B (A3B) | no disponible | Trellis 2-5 bits (expertos) | Apache-2.0 | Hugging Face |
| halofx/Qwen4-35B-A3B-INT8-W8A16-GPTQ | 35B (A3B) | no disponible | INT8 W8A16 GPTQ (group 128) | Apache-2.0 | Hugging Face |

La comparativa de rendimiento de calidad entre estas variantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es un ensamblaje de cuantizaciones de terceros; cualquier sesgo o alucinación del modelo base se hereda sin cambios.
- La licencia Apache-2.0 se mantiene, pero el uso comercial debe verificar también las condiciones de los repositorios de origen (Qwen, Mirai, halofx).
- El despliegue depende de plugins no oficiales (qwen4_s, qsa_oscar) y de una versión concreta de vLLM (0.34.0); cambios de versión pueden romper la compatibilidad.
- El offload a SSD de la tabla n-gram y los embeddings añade latencia y requiere almacenamiento rápido; sin NVMe el rendimiento puede degradarse de forma notable.
- El rendimiento medido (~123 tok/s en single request) corresponde a un hardware muy concreto (2× RTX 5070, WSL2, PCIe x4); no es extrapolable a otras configuraciones.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe sin evaluación.
- No hay benchmarks de calidad publicados para este ensamblaje, por lo que no se puede cuantificar la pérdida frente al modelo base en BF16.
- Repositorio con muy poca tracción (14 descargas, 0 likes) y creado recientemente; no hay evidencia de mantenimiento a largo plazo.
- La decodificación especulativa está desactivada por defecto; las cabezas MTP en 4 bits son la única parte recuantizada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakanokensetsu/Qwen4-35B-A3B-hybrid-vllm-tp2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Expertos trellis (Mirai S): https://huggingface.co/trymirai/Qwen4-35B-A3B-S
- Tensores densos INT8 W8A16 GPTQ: https://huggingface.co/halofx/Qwen4-35B-A3B-INT8-W8A16-GPTQ
- Repositorio de serving y plugins vLLM: https://github.com/Nakanokensetsu/qwen4-35b-a3b-wsl-tp2
- Artículo técnico del autor (japonés): https://qiita.com/nakanokensetsu/items/afcb96a28d9b9cae0e8b
