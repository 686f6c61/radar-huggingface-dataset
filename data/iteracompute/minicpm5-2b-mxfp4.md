# IteraCompute/MiniCPM5-2B-MXFP4

## Resumen

MiniCPM5-2B-MXFP4 es la cuantizacion OCP MXFP4 del modelo openbmb/MiniCPM5-2B, publicada por IteraCompute el 27 de diciembre de 2026. El modelo base es un transformer de tipo Llama con 2.000 millones de parametros nominales, orientado a generacion de texto en ingles y chino con soporte de contexto largo y tool calling. La cuantizacion reduce el peso en disco de 4,69 GiB en BF16 a 1,98 GiB (-57,8 %), manteniendo en BF16 los modulos sensibles (embeddings de 130.560 entradas, lm_head sin atar y 85 RMSNorm).

La relevancia de esta ficha radica en que se trata de la primera version MXFP4 con formato compressed-tensors del MiniCPM5-2B publicada en Hugging Face, que permite ejecutar el modelo en GPUs edge de 2-4 GB o en portatiles, tanto en NVIDIA Blackwell con FP4 nativo como en Ampere, Ada y Hopper mediante Marlin W4A16, y en AMD ROCm. La licencia Apache-2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) |
| Parametros totales | No disponible con precision; el nombre comercial indica ~2B y el repo ocupa 2,1 GB |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en `--max-model-len 32768` en el ejemplo de vLLM) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, group_size=32, escala E8M0 compartida seleccionada por busqueda MSE sobre 3 candidatos); modulos sensibles en BF16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (vLLM, transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de tipo Llama desarrollado por OpenBMB, con 42 capas, vocabulario de 130.560 tokens, `lm_head` desacoplado del embedding y normalizacion RMSNorm en cada bloque. La cuantizacion aplicada por IteraCompute afecta a 294 matrices lineales del decodificador (0,98 GiB empaquetados), usando el formato OCP MXFP4: pesos en E2M1 con tamaño de grupo 32 y una escala E8M0 compartida por grupo, elegida mediante una busqueda de 3 candidatos que minimiza el error cuadratico medio. El resto de pesos (embeddings, lm_head y las 85 RMSNorm, en total 1,00 GiB) permanecen en BF16 para limitar la perdida de precision.

No hay informacion en la model card sobre el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo base fue afinado con RLHF o DPO. El autor indica que la reconstruccion de pesos medida alcanza un SQNR medio de 18,889 dB (minimo 16,39 dB, equivalente a un RMSE del 11,37 %) sobre 675 tensores de salida, verificado con un preflight offline de integridad (SHA256SUMS y ausencia de NaN e Inf) frente a la revision `d51d4c66` del modelo upstream.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de varios pasos y soporte de contexto largo hasta 32.768 tokens.
- Tool calling y function calling (indicado en los tags del repositorio).
- Uso en despliegues de agentes sobre GPU edge y dispositivos on-device.
- Compatible con transformers, vLLM y text-generation-inference (tags del repositorio) y con endpoints compatibles con la API de OpenAI.
- Capacidad multimodal, de vision o de audio: no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Asistente conversacional embebido en portatiles o mini-PCs con GPU integrada de 2-4 GB: el peso MXFP4 de 1,98 GiB permite cargar el modelo en memoria de video junto con una ventana de 32.768 tokens, manteniendo conversaciones multi-turno sin depender de la nube.
- Atencion al cliente en dispositivos edge: la ventana de contexto larga admiten historiales extensos de conversacion y el soporte de tool calling permite conectar con APIs internas de pedidos o cuentas.
- Agente local en IDE o editor de codigo: con function calling y una ventana de 32K, el modelo puede invocar herramientas de busqueda de codigo, ejecutar linters o consultar documentacion en un flujo multi-paso siempre que el rendimiento de codigo del modelo base sea suficiente (no hay benchmarks publicados).
- Clasificacion y extraccion de informacion en pipelines locales bilingues ingles-chino: el contexto largo permite procesar documentos completos sin troceado agresivo.
- Prototipado de asistentes para entornos ROCm: al soportar AMD ROCm y Marlin W4A16, es adecuado para validar despliegues sobre GPUs AMD de gama media sin conversiones adicionales.
- Evaluacion de cuantizacion MXFP4 en pipelines de vLLM: sirve como referencia para medir el impacto del formato OCP MXFP4 frente a BF16 en tareas de generacion de texto con SQNR documentado (18,889 dB medio).
- Servidores de inferencia con requisitos de baja huella de memoria: el repo de un solo shard (2,1 GB) simplifica el arranque en contenedores y entornos con disco limitado.

## Benchmarks y rendimiento

La model card publica un campo `model-index` con la lista de resultados vacia y no incluye resultados de MMLU, HumanEval, GSM8K ni de otras tareas de evaluacion.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para los pesos en MXFP4; con contexto activo y buffers de inferencia, entre 2 y 4 GB segun la longitud de la secuencia.
- GPU recomendadas: Blackwell (SM100 o superior) para FP4 nativo; Ampere, Ada y Hopper mediante Marlin W4A16; GPUs AMD ROCm.
- Compatibilidad con GPU de consumo: si, el autor indica que cabe en GPUs edge o portatiles con 2-4 GB de VRAM (por ejemplo, gamas RTX de entrada de mobil); no se detallan modelos concretos.
- Opciones de despliegue: vLLM (>= 0.8.5) con `transformers>=4.53.0` y `compressed-tensors`; tambien se cita text-generation-inference en los tags. No se menciona soporte de llama.cpp ni de Ollama en la documentacion del repositorio.
- Latencia y throughput: no disponible.
- Integridad: el repositorio incluye un fichero `SHA256SUMS` con hashes verificados y el autor confirma ausencia de NaN e Inf tras un preflight offline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| MiniCPM5-2B-MXFP4 (esta ficha) | ~2B | 32.768 | OCP MXFP4 (group 32) | Apache-2.0 | Publicado |
| openbmb/MiniCPM5-2B (base) | ~2B | No disponible | BF16 | Apache-2.0 | Publicado |
| IteraCompute/MiniCPM5-2B-NVFP4 | ~2B | 32.768 | NVFP4 | Apache-2.0 | Publicado (enlazado en la model card) |

No hay datos de rendimiento comparado entre variantes en la informacion disponible. La diferencia documentada entre BF16 y MXFP4 se limita al tamaño del artefacto (4,69 GiB frente a 1,98 GiB) y al SQNR medio (18,889 dB).

## Limitaciones y advertencias

- Solo se declaran soporte de ingles y chino; el rendimiento en otros idiomas no esta garantizado ni documentado.
- La cuantizacion introduce una distorsion medible en los pesos (RMSE del 11,37 % respecto a BF16); el impacto sobre la calidad de generacion no se ha cuantificado con benchmarks publicados.
- Riesgo de alucinacion: no hay evaluacion publicada sobre factibilidad o seguridad; conviene aplicar validacion adicional en produccion.
- Sesgos conocidos: no disponibles en la documentacion.
- Contexto maximo de 32.768 tokens segun el ejemplo de despliegue en vLLM; no se garantiza comportamiento estable por encima de esa longitud.
- La licencia Apache-2.0 permite uso comercial, siempre que se cumplan los terminos de distribucion y atribucion del upstream.
- En GPUs sin soporte FP4 nativo, la inferencia depende de Marlin W4A16, lo que puede alterar la latencia respecto a Blackwell; no se han publicado mediciones.
- El modelo es un derivado cuantizado y no sustituye a la version BF16 para tareas que requieran maxima fidelidad numerica.

## Enlaces

- Repo del modelo MXFP4: https://huggingface.co/IteraCompute/MiniCPM5-2B-MXFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Version NVFP4: https://huggingface.co/IteraCompute/MiniCPM5-2B-NVFP4
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/44_colab_minicpm5_2b_nvfp4_mxfp4.ipynb
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Coleccion de cuantizaciones FP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Plataforma de API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Aplicacion IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
