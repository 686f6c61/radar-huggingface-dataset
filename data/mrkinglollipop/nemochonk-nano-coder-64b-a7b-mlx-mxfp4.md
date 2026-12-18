# MrKingLollipop/NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4

## Resumen

NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4 es una conversión nativa a Apple Silicon (formato MLX) del modelo mistralai/NemoChonk-Nano, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con aproximadamente 64.300 millones de parámetros totales y 6.700 millones activos por token. Lo publica el usuario MrKingLollipop como puerto comunitario orientado a codificación y flujos agénticos, manteniendo los pesos en cuantización MXFP4 para los expertos enrutados y 4 bits para el tronco compartido.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño en Macs con memoria unificada mediante un runner incluido de un solo archivo que combina inferencia MLX pura con offloading de expertos a NVMe mediante `os.preadv` y una caché de slots con expulsión por frecuencia. Destaca por su ventana de contexto de 1 millón de tokens, su arquitectura híbrida con atención lineal Gated DeltaProduct y atención dispersa SparseMQA, y una cabeza de decodificación especulativa MTP de profundidad 3 integrada.

Es relevante ahora porque demuestra que modelos MoE de decenas de miles de millones de parámetros pueden ejecutarse de forma local en hardware Apple Silicon con memoria unificada de 48-128 GB, manteniendo precisión bit a bit en los expertos cuantizados y una caché KV muy reducida (unos 0,25 GiB para más de 106.000 tokens de contexto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 3-stream WideResidual, atención lineal Gated DeltaProduct (3 Householder), NoPE SparseMQA con DSA top-2048 lightning indexer, MistralLatentMoE con 336 expertos top-10, cabeza MTP de profundidad 3 |
| Parametros totales | ~64,3B (modelo base NemoChonk-Nano) |
| Parametros activos | ~6,7B (top-10 de 336 expertos) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (E2M1 + escalas E8M0 por bloque de 32) en expertos enrutados; 4 bits MLX (group_size=64) en el tronco compartido; FP32/BF16 en routers, compuertas WideResidual, GDP, normas e indexer DSA |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), checkpoint de 33,0 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido con innovaciones específicas del ecosistema Mistral 5: un tronco compartido con tres flujos de residuales anchos (WideResidual), atención lineal Gated DeltaProduct con 3 transformaciones de Householder que aporta estado recurrente de coste O(1), y atención dispersa SparseMQA con NoPE (sin codificación posicional) y un indexer DSA top-2048. La capa MoE, denominada MistralLatentMoE, dispone de 336 expertos con top-10 activos, y se acompaña de una cabeza de decodificación especulativa MTP (Multi-Token Prediction) de profundidad 3 integrada en el propio modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión a MLX preserva de forma bit-idéntica los expertos enrutados en MXFP4 mediante slabs `QuantizedSwitchLinear` apilados de forma `[512, out, in]` con `group_size=32` y `bits=4`, mientras que el tronco compartido BF16 se cuantiza a 4 bits MLX con `group_size=64`. El checkpoint resultante ocupa 33,0 GiB.

## Capacidades

- Generación de texto y razonamiento en modo cadena de pensamiento, con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max).
- Generación y edición de código en múltiples lenguajes, orientado explícitamente a tareas de codificación (etiqueta "coding").
- Flujos agénticos y razonamiento multi-paso (etiqueta "agentic").
- Contexto largo real de hasta 1 millón de tokens con caché KV reducida gracias a las capas GDP y SparseMQA con un único cabezal KV (`n_kv_heads=1`, `head_dim=256`).
- Decodificación especulativa integrada mediante la cabeza MTP de profundidad 3, que acelera la generación en contextos largos.
- Ejecución nativa en Apple Silicon mediante MLX, con offloading opcional de expertos a NVMe para modelos que no caben completos en memoria unificada.
- Capacidades multilingües: no disponible (no se especifican idiomas en la model card).

## Casos de uso

- Asistencia de programación local en Mac: el modelo puede ejecutarse íntegramente en memoria unificada en equipos con 48-64 GB o más, ofreciendo generación de código sin depender de servicios en la nube y con la privacidad que ello implica.
- Refactorización de repositorios completos: gracias a la ventana de 1 millón de tokens y a una caché KV de unos 0,25 GiB para más de 106.000 tokens, es viable cargar un repositorio entero y pedir cambios coherentes entre archivos.
- Agentes de código autónomos: las etiquetas "agentic" y el soporte de `reasoning_effort` permiten orquestar bucles de planificación, edición y verificación en pipelines de desarrollo.
- Generación de código en producción con verificación: la decodificación especulativa MTP mantiene el throughput (unos 70,5 tok/s a 106.000 tokens según mediciones del autor en M5 Max 128 GB) incluso con contextos muy largos, lo que facilita integrarlo en herramientas de revisión o generación de tests.
- Análisis de documentación técnica extensa: la combinación de contexto de 1M tokens y bajo coste de KV permite resumir o consultar manuales, especificaciones y bases de código sin truncar.
- Prototipado de algoritmos y resolución de problemas: con prompts como implementaciones de algoritmos clásicos (por ejemplo, Tarjan o una LRU thread-safe en Rust), el modelo está orientado a tareas de razonamiento algorítmico y código.
- Despliegue en estaciones de trabajo Apple Silicon para equipos de investigación: el runner incluido permite ejecutar variantes más grandes (hasta 422B en modo Flash) con offloading a NVMe en Macs de 64-128 GB sin swap.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta mediciones de rendimiento de inferencia en un M5 Max de 128 GB: aproximadamente 72-81 tok/s en contexto corto y unos 70,5 tok/s a 106.000 tokens con MTP de profundidad 3, además de un tamaño de caché KV de unos 0,25 GiB para más de 106.000 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 33,0 GiB; el autor recomienda 48 GB o más de memoria unificada para ejecución completa en RAM (Mac de 64 GB o superior). Con offloading de expertos a NVMe, variantes mayores (hasta 422B en modo Flash) pueden ejecutarse en 47-75 GiB de memoria unificada en Macs de 64 o 128 GB sin swap.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series; el autor cita mediciones en M5 Max de 128 GB). No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta con 48-64 GB o más de memoria unificada; no aplica a GPUs de consumo convencionales por el formato MLX.
- Opciones de despliegue: `mlx-lm` (API compatible), el runner incluido `nemochonk_mlx_runner.py` con offloading NVMe y caché de slots, y el ecosistema MLX en general. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 72-81 tok/s en contexto corto y ~70,5 tok/s a 106.000 tokens con MTP de profundidad 3 en M5 Max 128 GB (datos del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4 | ~64,3B totales / ~6,7B activos | 1.000.000 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX, safetensors) |
| mistralai/NemoChonk-Nano (base) | ~64,3B totales / ~6,7B activos | 1.000.000 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. La única comparación posible es frente al modelo base mistralai/NemoChonk-Nano, del que esta ficha es un puerto MLX cuantizado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un derivado de un modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación: no se reportan evaluaciones de fiabilidad o tasas de alucinación; en tareas de código y razonamiento conviene validar las salidas.
- Limitaciones de contexto o idioma: aunque el contexto es de 1M tokens, no se especifican idiomas soportados ni evaluaciones multilingües.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; el uso comercial está sujeto a las condiciones de LICENSE.md, que no se detallan en la información proporcionada. Es imprescindible revisar el texto completo antes de un uso comercial.
- Caveat de producción: el modelo está empaquetado exclusivamente para MLX/Apple Silicon; no hay pesos GGUF ni safetensors estándar para otras plataformas en esta ficha. El runner incluido es de un solo archivo y dependiente de `mlx-lm`, `transformers`, `mistral-common` y `huggingface_hub`.
- El offloading a NVMe introduce latencia dependiente del almacenamiento; el rendimiento reportado asume SSD rápido y memoria unificada suficiente.
- La cuantización MXFP4 de los expertos es sin pérdida respecto al original, pero el tronco compartido sí se cuantiza a 4 bits, lo que puede afectar ligeramente a la calidad frente al modelo base en BF16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un puerto comunitario sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano
- Runner incluido (referenciado en la model card): `nemochonk_mlx_runner.py` dentro del repositorio
- Licencia (referenciada en la model card): `LICENSE.md` dentro del repositorio
