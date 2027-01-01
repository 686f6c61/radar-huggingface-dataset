# cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-FLARE es un paquete de runtime firmado para Flare, el motor de inferencia nativo en Rust de NVIDIA (`NVIDIA/hyperflare-inference`), derivado del checkpoint `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, una variante "abliterated" (sin las capas de rechazo habituales) de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El paquete lo publica el usuario `cshorino` y está preparado específicamente para un clúster de 4× NVIDIA DGX Spark (GB10, SM121) con tensor-parallel 4 sobre RoCEv2.

No es un checkpoint en el sentido tradicional: contiene pesos preparados, kernels compilados, grafos de ejecución capturados y metadatos firmados, además de cuantización MXFP4. Según la model card, Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato. La única revisión operativa es `gb10`, con despliegue `gb10-tp4-cluster` y nombre servido `DeepSeek-V4.1-Flash`.

La relevancia de esta ficha radica en que documenta un caso de empaquetado de inferencia de largo contexto (1.048.576 tokens, texto e imágenes) orientado a hardware Blackwell de NVIDIA en un formato propietario y cerrado a otros runtimes. El modelo subyacente es multimodal image-text-to-text y está bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (checkpoint derivado de DeepSeek-V4.1-Flash-1214 con el mismo layout tensorial) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (texto e imagenes) |
| Tipos de cuantizacion | MXFP4 (tag `mxfp4`); pesos preparados en formato Flare con kernels compilados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare de `NVIDIA/hyperflare-inference` (pesos preparados, kernels compilados, grafos de ejecucion capturados y metadatos firmados); no compatible con safetensors, GGUF, vLLM, SGLang, llama.cpp ni Transformers |

## Arquitectura y entrenamiento

La model card no proporciona detalles de la arquitectura interna del modelo base (`DeepSeek-V4.1-Flash-1214`), salvo que este paquete mantiene la misma arquitectura y layout tensorial que su fuente. El checkpoint de origen es `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` en el commit `2d1d634fd464e987ab41fbe4ce073468192d064b`, una variante modificada ("uncensored"/abliterated) del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

El empaquetado se realizó con la receta `deepseek41` del repositorio `local-inference-lab/hyperflare-blackwell-recipes` (commit `2bbdfb347d726d26f37083049ef38ed71ca7cbae`), usando `NVIDIA/hyperflare-inference` (commit `73a95ac8c240535f869a648079dcdf17b6620189`) y `local-inference-lab/flashinfer` (commit `9d3763e91776df5762e4cef6bd63b273a67e8d3e`). La receta es idéntica a la usada en el despliegue `gb10-tp4-cluster` de `local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE`; solo cambia el checkpoint de origen. No se detallan en la información proporcionada datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline `image-text-to-text`).
- Contexto de 1.048.576 tokens, tanto para texto como para imagenes.
- Modelo "uncensored"/"abliterated": las capas de rechazo del modelo original han sido modificadas.
- Inferencia distribuida con tensor-parallel 4 (TP=4) sobre 4 rangos, uno por DGX Spark.
- Compatible con el runtime Flare de NVIDIA, que captura grafos de ejecución y usa kernels precompilados.
- Capacidades de tool calling, agentes, código, matemáticas, razonamiento o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en clúster propio con 4× NVIDIA DGX Spark (GB10) conectados por RoCEv2 a 200 Gb/s: el paquete está precompilado para esa topología y evita el trabajo de exportar y compilar kernels, que requeriría conocer la receta `deepseek41` y las versiones exactas de `hyperflare-inference` y `flashinfer`.
- Procesamiento de documentos largos con imagenes intercaladas: la ventana de 1.048.576 tokens y el soporte image-text-to-text permiten pasar informes completos con figuras y tablas en una sola pasada sin chunking, siempre que el caso no requiera las capacidades de seguridad eliminadas del modelo.
- Experimentacion con modelos sin filtros de rechazo: útil en entornos de investigación controlados donde se necesita estudiar el comportamiento del modelo cuando no aplica capas de seguridad, con la responsabilidad de uso exclusivamente del operador.
- Reproduccion de benchmarks sobre DeepSeek-V4.1-Flash-1214: el paquete sirve como referencia de inferencia determinista al haber capturado los grafos de ejecución y fijado las versiones de las herramientas.
- Integracion en pipelines internos concretos de NVIDIA Blackwell: para equipos con acceso a DGX Spark y que ya usan `sparkrun`, el comando `sparkrun run @spark-arena/9ba30c60-2df0-40ed-8eb8-0c131eb65d3c` levanta el servicio sin trabajo adicional de compilación.
- Despliegue con nombre de modelo fijo `DeepSeek-V4.1-Flash`: clientes que esperan ese identificador pueden conectarse sin cambios, aunque conviene verificar con el author del paquete las garantías de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: **4× NVIDIA DGX Spark** (GB10, SM121), Linux ARM64, interconexión RoCEv2 a 200 Gb/s.
- Tensor-parallel: TP=4 obligatorio (un rango por DGX Spark). No hay paquete TP=3, `gb202` ni `gb300` en este repositorio.
- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 515,3 GB (incluye pesos, kernels y grafos), lo que orienta sobre el almacenamiento necesario.
- GPU recomendadas: exclusivamente la topología GB10/TP=4 indicada; no se contemplan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, el paquete no está pensado ni compilado para ese escenario.
- Opciones de despliegue: únicamente `NVIDIA/hyperflare-inference` (runtime Rust) con el cliente `sparkrun`; Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Compatibilidad runtime |
|---|---|---|---|---|---|
| `cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE` (este) | No disponible | 1.048.576 | MIT | Paquete Flare, 515,3 GB, revisión `gb10` | Solo `hyperflare-inference` en 4× DGX Spark |
| `local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE` | No disponible | No disponible | MIT (segun fuente) | Paquete Flare, despliegue `gb10-tp4-cluster` | Solo `hyperflare-inference` en 4× DGX Spark |
| `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` | No disponible | No disponible | MIT | Checkpoint fuente (formato no especificado) | Depende del formato publicado |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | No disponible | No disponible | No disponible | Checkpoint original de DeepSeek | Segun el pipeline del modelo base |

Los modelos comparados comparten el mismo linaje arquitectónico; las diferencias relevantes son el checkpoint de origen (uncensored vs. original), la variante de empaquetado Flare y el subconjunto de hardware soportado.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: se han modificado las capas de rechazo del modelo original; el operador es responsable del uso y del cumplimiento normativo en su jurisdicción.
- Formato no portable: solo funciona con `hyperflare-inference` sobre la topología exacta 4× DGX Spark (GB10); no es cargable por Transformers, vLLM, SGLang ni llama.cpp.
- Una única revisión (`gb10`): la revisión `main` del repositorio contiene solo la model card, la licencia y el perfil del publicador; hay que descargar la revisión `gb10` para servir el modelo.
- Sin datos publicados de benchmarks ni de evaluación de calidad, sesgo o tasa de alucinación.
- Idiomas soportados no especificados: no se puede garantizar calidad multilingüe.
- La receta, el runtime y `flashinfer` están fijados a commits concretos; cambiar de versión puede romper la compatibilidad del paquete.
- El tamaño del repositorio (515,3 GB) y el requisito de 4 nodos DGX Spark implican un coste de infraestructura elevado y una latencia de arranque no trivial.
- No se especifica el proceso de cuantización MXFP4 ni su impacto en la precisión respecto al checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete Flare de referencia: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE
- README de la revisión `gb10`: https://huggingface.co/cshorino/DeepSeek-V4.1-Flash-1214-Uncensored-FLARE/blob/gb10/README.md
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas Blackwell: https://github.com/local-inference-lab/hyperflare-blackwell-recipes
- Comando de despliegue con `sparkrun`: `sparkrun run @spark-arena/9ba30c60-2df0-40ed-8eb8-0c131eb65d3c`
