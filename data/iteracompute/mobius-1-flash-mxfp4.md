# IteraCompute/mobius-1-flash-MXFP4

## Resumen

mobius-1-flash-MXFP4 es la cuantizacion OCP MXFP4 (formato FP4 con escala de bloque E8M0, grupo 32) del modelo vllm-sr/mobius-1-flash, un modelo de decision multimodal construido sobre Qwen/Qwen3.5-9B con arquitectura de loop transformer e hibrida DeltaNet + atencion completa. La publica IteraCompute, que no desarrolla el modelo original sino que produce la version cuantizada para reducir su huella en memoria. El modelo resuelve tareas de clasificacion zero-shot, decision multimodal (image-text-to-text) y extensiones de tarea adicionales mediante cabezas y adaptadores especificos.

La relevancia de esta version es practica: el backbone en BF16 ocupa 14,78 GiB y esta cuantizacion lo reduce a 5,33 GiB, un 64,0 % menos, con lo que la inferencia pasa a caber en una sola GPU de 12-16 GB (RTX 3060 12G, RTX 4060 Ti 16G) tanto en CUDA (Ampere, Hopper, Blackwell) como en ROCm. Los modulos criticos para la precision (puertas DeltaNet, embeddings, lm_head y normalizaciones, 1,91 GiB en total) permanecen en BF16, y los ficheros de vision, readout y las 6 extensiones se conservan sin tocar.

Se publica con licencia Apache 2.0 heredada del modelo base, soporta ingles, chino y multilingue, y se distribuye en formato safetensors con `compressed-tensors` para servir con vLLM y transformers. Es una release de cuantizacion reciente (diciembre de 2026) sin descargas ni valoraciones registradas y sin benchmarks end-to-end publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop transformer hibrido: DeltaNet + atencion completa, 32 capas indexadas en bucle; cabezas de lectura y vision anejas |
| Parametros totales | No disponible (recuento no verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE; la ficha del autor no indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 con escala de bloque E8M0, grupo 32) mediante `compressed-tensors`; 200 matrices lineales cuantizadas, resto en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards del backbone + `vision/model.safetensors`, `readout.safetensors`, 6 adaptadores en `extensions/*`) |

## Arquitectura y entrenamiento

El modelo base es un loop transformer hibrido de 32 capas que combina capas DeltaNet (atencion lineal con compuertas) y capas de atencion completa, segun la descripcion del autor. Sobre ese backbone se anaden un modulo de vision, un modulo de lectura (readout) y seis extensiones de tarea con sus adaptadores y cabezas, lo que convierte al modelo en un sistema de decision multimodal y de clasificacion zero-shot mas que en un generador de texto puro. La ficha del autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

De la parte de entrenamiento no hay informacion disponible. La cuantizacion propiamente dicha se hizo con `compressed-tensors` aplicando OCP MXFP4 con busqueda MSE entre tres candidatos de escala sobre 200 matrices lineales del backbone (3,42 GiB empaquetados); las puertas DeltaNet, `embed_tokens`, `lm_head` y las normalizaciones (1,91 GiB) se mantuvieron en BF16, al igual que todos los ficheros auxiliares. La reconstruccion de pesos medida frente al BF16 fijado en `vllm-sr/mobius-1-flash@975affae` da una SQNR media de 18,935 dB (minima 18,23 dB, RMSE equivalente del 11,30 %) sobre 626 tensores de salida. La integridad se verifico con SHA256SUMS y ausencia de NaN/Inf.

## Capacidades

- Clasificacion zero-shot (pipeline declarado: `zero-shot-classification`).
- Razonamiento multimodal image-text-to-text mediante el modulo de vision preservado en BF16.
- Modelo de decision: lectura y puntuacion de candidatos a traves del modulo readout y las 6 extensiones de tarea.
- Procesamiento iterativo en bucle: las 32 capas hibridas DeltaNet + atencion completa se recorren repetidamente, lo que habilita razonamiento de varios pasos sobre la misma representacion.
- Conversacion multilingue en ingles y chino, con soporte multilingue declarado.
- Integracion con transformers (>= 4.51.0) y vLLM mediante `compressed-tensors`; requiere `trust_remote_code` por el codigo propio del modelo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No hay declaracion de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Clasificacion zero-shot de documentos en produccion: el pipeline declarado permite asignar categorias arbitrarias sin reentrenar; el modelo evalua textos o pares imagen-texto con contexto y devuelve etiquetas, adecuado para triaje de tickets o moderacion.
- Enrutado de decisiones con imagen y texto: gracias al modulo de vision intacto, se puede usar para clasificar capturas, formularios o fotos junto a una instruccion textual, por ejemplo en revision documental automatizada.
- Razonamiento multi-paso con loop transformer: las 32 capas recorridas en bucle permiten refinar una respuesta en varias iteraciones sobre la representacion, util en tareas de decision compleja donde una sola pasada no basta.
- Despliegue en GPU de consumo: con 5,33 GiB de backbone cuantizado cabe en una RTX 3060 12G o RTX 4060 Ti 16G, por lo que sirve para prototipado local, demos en portatil o entornos de investigacion con una sola GPU.
- Servicio multi-instancia en un servidor: al reducir la huella un 64 %, se pueden levantar varias replicas en GPUs de 24 GB o usar las mismas GPUs para otros servicios, con vLLM como servidor.
- Extensiones de tarea especificas: las 6 extensiones incluidas permiten especializar el modelo a tareas de decision concretas sin tocar el backbone, reutilizando los adaptadores tal como se publican.
- Evaluacion comparativa de cuantizacion: util para investigadores que quieran medir el impacto de MXFP4 frente a BF16 o NVFP4 en un loop transformer multimodal con kernels personalizados.
- Asistente de escritorio o local: el ecosistema del autor (IteraBot) sugiere su uso como motor de decision local en cliente, donde la memoria reducida evita depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor declara un unico modelo con la lista `results` vacia. El unico dato cuantitativo es la fidelidad de reconstruccion de pesos: SQNR media de 18,935 dB (minima 18,23 dB, RMSE equivalente del 11,30 %) frente al BF16 upstream, medida sobre 626 tensores. El propio autor advierte que la precision end-to-end del Decision Bench no se ha vuelto a ejecutar con los kernels CUDA personalizados de `mobius` en este proceso de release.

## Requisitos de hardware

- VRAM de inferencia: 5,33 GiB (5,72 GB) de backbone cuantizado mas 1,91 GiB de modulos protegidos en BF16, mas los ficheros de vision, readout y extensiones; en la practica el autor indica que encaja en una GPU de 12-16 GB.
- GPU recomendadas: NVIDIA Ampere, Hopper y Blackwell (RTX 3060 12G, RTX 4060 Ti 16G, A100, H100) y AMD ROCm.
- GPU de consumo: si, cabe en RTX 3060 12G y RTX 4060 Ti 16G; las de 8 GB no se contemplan en la informacion disponible.
- Despliegue: vLLM con soporte `compressed-tensors`, transformers >= 4.51.0 (con codigo propio del modelo), safetensors para carga directa; no se menciona llama.cpp, Ollama ni TGI, y el formato MXFP4 no es GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Huella del backbone | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobius-1-flash-MXFP4 (IteraCompute) | OCP MXFP4 (grupo 32) | 5,33 GiB (2 shards) | No disponible | Apache 2.0 | Hugging Face, vLLM |
| mobius-1-flash (vllm-sr) | BF16 nativo | 14,78 GiB (4 shards) | No disponible | Apache 2.0 | Hugging Face |
| mobius-1-flash-NVFP4 (IteraCompute) | NVFP4 | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (Qwen) | BF16 | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |

La ventaja de MXFP4 frente a NVFP4 es la portabilidad: MXFP4 con `compressed-tensors` cubre tanto CUDA (Ampere, Hopper, Blackwell) como ROCm, mientras que NVFP4 esta atado al ecosistema NVIDIA. Frente al BF16 reduce la huella un 64 %. No hay datos de rendimiento que permitan comparar calidad entre variantes.

## Limitaciones y advertencias

- Riesgo de alucinacion y sesgos: no hay evaluacion publicada de sesgos, toxicidad o alucinacion; al derivar de Qwen3.5-9B con adaptadores propios, los sesgos del modelo base se trasladan.
- Idiomas: cobertura fuerte declarada solo para ingles y chino; el castellano no aparece en la lista de idiomas, por lo que su rendimiento no esta garantizado.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar tareas de ventana larga sin medirla primero.
- Codigo propio: el modelo exige `trust_remote_code` y los kernels CUDA personalizados de `mobius` no se han validado end-to-end en esta release; el autor reconoce que la precision del Decision Bench no se ha reejecutado.
- Prejision numerica: la SQNR media de 18,935 dB equivale a un RMSE del 11,30 % en los pesos cuantizados, degradacion no despreciable en matrices del backbone; conviene evaluar en el caso de uso antes de produccion.
- Licencia: Apache 2.0 permite uso comercial, pero las extensiones, cabezas y ficheros de vision conservan la licencia del modelo base; revisar sus avisos por separado.
- Madurez: cero descargas y cero valoraciones en el momento de la ficha; no hay informes de terceros sobre estabilidad en produccion.
- Aviso de ecosistema: la model card menciona una comision del 8 % no reembolsable en el servicio API del autor; no afecta al uso del modelo, solo a su plataforma de pago.
- No hay datos de tool calling ni de soporte de agentes; no debe asumirse para integraciones que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/mobius-1-flash-MXFP4
- Modelo base (vllm-sr/mobius-1-flash): https://huggingface.co/vllm-sr/mobius-1-flash
- Revision fijada del modelo base: `975affaee21d6f93d6e87b07006d71fb7def7691`
- Modelo base en Qwen (referencia): https://huggingface.co/Qwen/Qwen3.5-9B
- Edicion NVFP4: https://huggingface.co/IteraCompute/mobius-1-flash-NVFP4
- Coleccion de cuantizaciones FP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/53_colab_mobius_1_flash_nvfp4_mxfp4.ipynb
