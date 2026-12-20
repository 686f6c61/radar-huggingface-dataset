# mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por Mistral bajo su línea Mistral 5, en una version preview. El checkpoint base cuenta con 95.2 mil millones de parametros totales y 6.7 mil millones activos por token, junto con una ventana de contexto de 1 millon de tokens. Esta ficha corresponde a una coleccion de cuantizaciones GGUF producidas por el usuario mrfakename para ejecutar el modelo con llama.cpp.

El modelo introduce una arquitectura propietaria denominada `mistral5`, que combina atencion lineal Gated DeltaProduct con pasos Householder (P=3), conexiones residuales anchas de tres flujos (3-stream Wide Residual), atencion NoPE Sparse MQA con DSA Lightning Indexer, MoE con Latent Shortcut y activacion Clamped ReLU al cuadrado. Los expertos enrutados se almacenan de forma nativa en MXFP4.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 95B con solo 6.7B activos en hardware local, aunque requiere compilar una bifurcacion especifica de llama.cpp (rama `nemochonk` de fakerybakery), ya que la arquitectura no esta integrada en el repositorio upstream. La cuantizacion recomendada, MXFP4_MOE, ocupa 53.41 GB repartidos en 2 shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral5 (MoE con atencion lineal Gated DeltaProduct, NoPE Sparse MQA + DSA Lightning Indexer, Latent Shortcut MoE) |
| Parametros totales | 95.192.439.007 (95.2B) |
| Parametros activos | 6.7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4_MOE (recomendada, 53.41 GB), Q3_K_M (47.67 GB), Q4_K_M (59.15 GB), Q6_K (78.32 GB), Q8_0 (101.32 GB) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (dividido en shards de <=40 GB) |

## Arquitectura y entrenamiento

La arquitectura `mistral5` es una variante MoE que sustituye la atencion estandar por atencion lineal Gated DeltaProduct con P=3 pasos Householder, lo que reduce el coste computacional en contextos muy largos (hasta 1M tokens). Incorpora conexiones residuales anchas de tres flujos, atencion NoPE Sparse MQA con un DSA Lightning Indexer para seleccionar tokens relevantes, y un bloque MoE con Latent Shortcut donde los expertos enrutados usan cuantizacion MXFP4 nativa y los tensores de control/enrutamiento (`indexer.*`, `wide_res*`, `ssm_alpha`, `ssm_beta`, `ssm_conv1d`, `ffn_gate_inp`) se mantienen sin cuantizar en F32/BF16.

Las cuantizaciones GGUF de esta ficha se han generado a partir de los expertos MXFP4 nativos y el tronco BF16 del checkpoint original. En MXFP4_MOE los expertos se preservan sin perdida y el resto se cuantiza a Q8_0; en Q3_K_M, Q4_K_M y Q6_K los expertos se recuantizan desde MXFP4; en Q8_0 se de-cuantizan los expertos y se almacenan en 8 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se incluyen en estos GGUF el proyector de vision (`mmproj`) ni la cabeza de decodificacion especulativa (`mtp_*`).

## Capacidades

- Generacion de texto conversacional en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento multi-paso y cadenas de pensamiento (el checkpoint base soporta modo thinking; esta ficha GGUF no incluye la cabeza especulativa `mtp_*`).
- Contexto de hasta 1 millon de tokens, apto para documentos extensos y conversaciones de muy largo recorrido.
- Capacidad de vision en el modelo base, aunque no esta habilitada en estos GGUF al no incluirse el proyector `mmproj`.
- Compatibilidad con servidor OpenAI a traves de `llama-server` con plantilla de chat Jinja (`--jinja`).
- Soporte de tool calling y function calling heredado del checkpoint base (no se detalla en la model card de la cuantizacion).
- Ejecucion en CPU, Apple Silicon (Metal) y NVIDIA CUDA mediante la bifurcacion `nemochonk` de llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso, politicas internas y documentos de producto sin truncar. Los 6.7B parametros activos permiten latencias razonables para atencion en tiempo real.
- Analisis de documentos legales o tecnicos: la ventana de 1M tokens permite procesar contratos, normativas o manuales completos en una sola pasada, con la ventaja de la atencion lineal Gated DeltaProduct que evita el coste cuadratico.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como servidor OpenAI-compatible con `llama-server` y `--jinja` para revision de PR, generacion de tests o explicacion de errores, siempre que se compile la bifurcacion `nemochonk`.
- Asistente multilingue para soporte global: los diez idiomas soportados cubren los principales mercados europeos y asiaticos, lo que permite un unico modelo para atencion en varios paises.
- Despliegue en estaciones de trabajo con Apple Silicon: la cuantizacion MXFP4_MOE (53.41 GB) cabe en un Mac Studio con 64 GB o 128 GB de memoria unificada, permitiendo inferencia local de un modelo de 95B.
- Investigacion sobre arquitecturas lineales: el modelo sirve como referencia para estudiar atencion lineal Gated DeltaProduct, DSA Lightning Indexer y Latent Shortcut MoE en un checkpoint abierto de gran escala.
- Procesamiento de codigo base completo: con 1M de contexto se pueden analizar repositorios enteros para tareas de refactorizacion, documentacion o busqueda semantica asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una verificacion de fidelidad de la cuantizacion frente a la referencia PyTorch: `cos_sim = 0.99994` y `top1 = 8/8`, ademas de inferencia end-to-end del modelo de 95B en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de KV cache): 47.67 GB en Q3_K_M, 53.41 GB en MXFP4_MOE, 59.15 GB en Q4_K_M, 78.32 GB en Q6_K y 101.32 GB en Q8_0.
- La KV cache para 1M de contexto anade memoria adicional no cuantificada en la model card; para 32K de contexto (valor usado en los ejemplos de la model card) el overhead es mucho menor.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 141 GB o configuraciones multi-GPU para las cuantizaciones superiores a 60 GB. En consumer GPU, RTX 4090 (24 GB) no es suficiente para ninguna cuantizacion completa; se requeriria descarga parcial a RAM o configuraciones multi-GPU.
- Apple Silicon: Mac Studio con 64 GB o 128 GB de memoria unificada puede ejecutar MXFP4_MOE (53.41 GB) mediante Metal, activado automaticamente en macOS.
- Opciones de despliegue: `llama-cli` y `llama-server` de la bifurcacion `nemochonk` de fakerybakery/llama.cpp. No es compatible con vLLM, TGI, Ollama ni llama.cpp upstream hasta que se integre la arquitectura `mistral5`.
- Latencia y throughput: no disponibles. La model card solo confirma inferencia end-to-end en CPU del modelo de 95B.
- Compilacion: `cmake -B build -DCMAKE_BUILD_TYPE=Release` para CPU/Metal, o anadiendo `-DGGML_CUDA=ON` para NVIDIA CUDA.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF) | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | GGUF en HF, requiere fork llama.cpp |
| NemoChonk-Flash-422B-A24B-Preview (GGUF) | 422B / 24B | no disponible | Mistral 5 Ecosystem Open-Weight | GGUF en HF, hermano mayor de la misma familia |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | Pesos originales en HF |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (por ejemplo, Mixtral o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una bifurcacion no oficial de llama.cpp (rama `nemochonk` de fakerybakery); no funciona con llama.cpp upstream, vLLM, TGI ni Ollama.
- No incluye el proyector de vision (`mmproj`) ni la cabeza de decodificacion especulativa (`mtp_*`), por lo que las capacidades multimodales y de aceleracion especulativa del checkpoint base no estan disponibles en estos GGUF.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detalla en la informacion disponible si permite uso comercial sin restricciones; es necesario revisar el archivo LICENSE.md antes de usar en produccion.
- Las cuantizaciones Q3_K_M, Q4_K_M, Q6_K y Q8_0 recuantizan expertos que originalmente estaban en MXFP4, lo que introduce perdida adicional de precision respecto a MXFP4_MOE.
- El modelo esta en estado "Preview", por lo que puede haber cambios en la arquitectura, los pesos o la licencia en versiones posteriores.
- No se han publicado evaluaciones de sesgos, alucinacion o rendimiento en benchmarks estandar, lo que limita la evaluacion objetiva de su calidad.
- El contexto de 1M tokens requiere memoria adicional para la KV cache no cuantificada; el ejemplo de la model card usa 32K tokens, no 1M.
- El repo ocupa 339.9 GB en total porque contiene todas las cuantizaciones; cada cuantizacion individual debe descargarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio HF Transformers: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Bifurcacion llama.cpp (rama nemochonk): https://github.com/fakerybakery/llama.cpp/tree/nemochonk
- Hermano 422B Flash (GGUF): https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-GGUF
