# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen y post-entrenado por AnyuLabs para reforzar el bilingueismo ingles-chino. Esta version concreta empaqueta los pesos en el formato nativo de NVIDIA Blackwell (SM120/SM121) para su despliegue eficiente en vLLM y SGLang, reduciendo el peso total de los pesos a 64,90 GiB frente a los aproximadamente 87 GiB del maestro en BF16.

El modelo resuelve el problema de desplegar un MoE de gran tamano con capacidad multimodal (image-text-to-text) en infraestructura Blackwell de un solo nodo, manteniendo en BF16 los componentes mas sensibles (capas de atencion, routers, expertos compartidos, embeddings, cabeza LM, PLE y encoder de vision) y cuantizando solo las proyecciones de los expertos enrutados de las capas intermedias. Segun la model card, la perdida de fidelidad medida en KL es baja: un ΔKL medio de 0,0375 en cuatro dominios y una tasa de acuerdo top-1 del 94,09 %.

Es relevante ahora porque combina un MoE con contexto largo (131.072 tokens configurados en el ejemplo de despliegue), capacidades de codigo, tool calling, vision y modo de razonamiento, todo bajo licencia Apache-2.0 sin restricciones comerciales adicionales. El repositorio declara 43.435.062.931 parametros totales en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas de atencion lineal y encoder de vision; MTP head |
| Parametros totales | 43.435.062.931 (43,4 B) |
| Parametros activos | 3 B (denominacion A3B) |
| Longitud de contexto | 131.072 tokens (valor de `--max-model-len` en el ejemplo oficial) |
| Tipos de cuantizacion | NVFP4 (W4A16 nativo Blackwell); la familia incluye BF16, GGUF, MLX-4bit, MLX-3bit y MLX-2bit-24GB |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelopt_fp4) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 43,4 B de parametros totales y aproximadamente 3 B activos por token, lo que permite un coste de inferencia muy inferior al de un denso del mismo tamano. Incluye capas de atencion lineal junto a atencion estandar, un encoder de vision nativo (pipeline image-text-to-text), una cabeza MTP (multi-token prediction) y Per-Layer Embeddings (PLE) que ocupan 39,1 GiB en BF16. AnyuLabs realizo un post-entrenamiento bilingue (ingles y chino) sobre esta base.

La cuantizacion NVFP4 aplica solo a las proyecciones de los expertos enrutados de las capas intermedias; el resto de componentes (capas de frontera, atencion, routers, expertos compartidos, embeddings, LM head, PLE, MTP y vision) se conserva en BF16. La calibracion reportada en la model card muestra un ΔKL medio de 0,0375 y una similitud coseno de expertos de 0,9955. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking configurable (`enable_thinking=True` o `reasoning_effort="high"`).
- Generacion de codigo y manejo de estructuras JSON.
- Tool calling / function calling (el ejemplo de despliegue activa `--enable-auto-tool-choice`).
- Capacidades de agente y razonamiento multi-paso.
- Vision: entrada image-text-to-text mediante encoder nativo.
- Decodificacion con cabeza MTP (multi-token prediction) para acelerar la generacion.
- Contexto largo de hasta 131.072 tokens.

## Casos de uso

- Atencion al cliente bilingue: conversaciones multi-turno en ingles y chino con contexto de hasta 131.072 tokens, adecuado para historiales largos e integracion de base de conocimiento.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision o generacion de tests, con buena fidelidad en el dominio Code (ΔKL 0,0213).
- Extraccion y validacion de JSON: el dominio JSON es el que mejor conserva la cuantizacion (ΔKL 0,0083, acuerdo top-1 98,84 %), idoneo para pipelines de datos estructurados.
- Agentes autonomos multi-paso: el modo thinking y el soporte de herramientas permiten construir agentes que planifican, invocan APIs y razonan sobre resultados.
- Analisis de documentos con imagen: el encoder de vision permite procesar capturas, diagramas o formularios junto con texto para tareas de extraccion.
- Asistente de investigacion en contexto largo: lectura y sintesis de documentos extensos gracias a la ventana de 131.072 tokens.
- Despliegue en infraestructura Blackwell: el formato NVFP4 reduce el footprint a 64,90 GiB, habilitando servicio en un solo nodo de 72-80 GiB o en 2x48 GB con tensor parallel.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta metricas de fidelidad de la cuantizacion frente al maestro BF16:

| Dominio | ΔKL medio vs BF16 | Acuerdo top-1 | PPL NVFP4 / BF16 |
|---|---:|---:|---:|
| Code | 0,0213 | 95,86 % | 3,041 / 3,133 |
| JSON | 0,0083 | 98,84 % | 1,533 / 1,823 |
| English | 0,0398 | 94,70 % | 3,249 / 3,250 |
| Chinese | 0,0804 | 86,97 % | 8,116 / 7,421 |
| Media 4 dominios | 0,0375 | 94,09 % | Coseno expertos 0,9955 |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM: minimo 72-80 GiB en un solo nodo (footprint de pesos de 64,90 GiB, incluidos 39,1 GiB de PLE en BF16).
- Alternativa multi-GPU: `--tensor-parallel-size 2` sobre 2 GPU de 48 GB o mas.
- GPU recomendadas: arquitectura NVIDIA Blackwell (SM120/SM121) obligatoria para los kernels NVFP4 nativos; no es compatible con generaciones anteriores para el camino FP4 nativo.
- Consumer GPU: no cabe en GPU de consumo convencionales por el requisito de memoria y de arquitectura Blackwell.
- Despliegue: vLLM (recomendado, con `--trust-remote-code` y `tiktoken` instalado) y SGLang siguiendo la receta oficial de Qwen4-35B-A3B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 | 43,4 B (3 B activos) | 131.072 | NVFP4 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 43,4 B (3 B activos) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| AnyuLabs Edition1.0 BF16 | 43,4 B (3 B activos) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| AnyuLabs Edition1.0 GGUF | 43,4 B (3 B activos) | no disponible | GGUF | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas de fidelidad de cuantizacion recogidas arriba.

## Limitaciones y advertencias

- Solo soporta oficialmente ingles y chino; el rendimiento en castellano no esta validado.
- La cuantizacion degrada mas el chino (ΔKL 0,0804, acuerdo top-1 86,97 %) que el resto de dominios.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluacion publicada de tasas de alucinacion.
- Requiere hardware NVIDIA Blackwell (SM120/SM121); no funciona en GPU anteriores para el camino NVFP4 nativo.
- Necesita `tiktoken` y `--trust-remote-code` por el tokenizer nativo de Qwen4.
- El repositorio tiene muy pocas descargas (45) y cero likes, por lo que la validacion comunitaria es practicamente nula.
- Aunque la licencia es Apache-2.0 sin restricciones adicionales, conviene verificar la procedencia de los pesos post-entrenados antes de un uso comercial critico.
- No se detallan sesgos conocidos ni composicion del dataset de post-entrenamiento.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Maestro BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
