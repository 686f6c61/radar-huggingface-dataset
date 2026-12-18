# hletrd/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX de Qwen/Qwen3.5-9B, un modelo multimodal de 9.000 millones de parametros desarrollado por Alibaba Qwen y publicado bajo licencia Apache 2.0. El autor de esta variante, hletrd, aplica una tecnica de "abliteracion" (abliterated) que elimina la direccion de rechazo por capas en las capas 6 a 27 (escala 0.9, 44 tensores), reduciendo drasticamente la tasa de rechazo ante peticiones sensibles.

El modelo base es un transformer multimodal con capacidad image-text-to-text, pensado para generacion de texto, razonamiento y comprension de imagenes. Esta ficha se centra en la version cuantizada para MLX, orientada a ejecucion en Apple Silicon mediante la libreria `mlx-lm`, con un tamano de repositorio de 5,2 GB (5,14 GB de pesos en 4 bits).

Su relevancia radica en ofrecer un modelo de 9B multimodal ejecutable en hardware Apple con cuantizacion de 4 bits y sin las restricciones de rechazo del modelo original, manteniendo una fidelidad alta respecto al BF16 de referencia (KL de 0,0764 en WikiText-2 y 87,47% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), modelo base Qwen3.5-9B |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, cuantizacion por capas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B es un transformer multimodal de aproximadamente 9.000 millones de parametros que procesa texto e imagenes (pipeline image-text-to-text). Esta variante no reentrena el modelo desde cero: parte del checkpoint BF16 de Qwen3.5-9B (commit `c20223623576`) y aplica dos transformaciones.

La primera es una abliteracion de la direccion de rechazo: se elimina la direccion de rechazo por capas en las capas 6 a 27, con escala 0.9 y 44 tensores afectados. La segunda es una cuantizacion de 4 bits en formato MLX. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Comprension de imagenes (image-text-to-text): el pipeline declarado es multimodal.
- Conversacion multi-turno (tag `conversational`).
- Modo "thinking" del modelo base Qwen3.5 (la model card menciona "thinking off" en las evaluaciones).
- Capacidad de rechazo reducida frente al modelo original: HarmBench-200 baja de 98,5% a 0,5% de rechazo en BF16 con thinking desactivado y decodificacion greedy.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Ejecucion local en Apple Silicon: el modelo esta cuantizado en 4 bits para `mlx-lm`, lo que permite inferencia en Macs con chip Apple Silicon sin GPU dedicada, usando el comando `mlx_lm.generate`.
- Generacion de texto sin filtros de rechazo: adecuado para investigacion sobre seguridad de modelos, estudios de alineacion y evaluacion de comportamientos de rechazo, dado que la abliteracion reduce el rechazo en HarmBench-200 del 98,5% al 0,5%.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning y respuesta a preguntas sobre imagenes en aplicaciones de prototipado.
- Prototipado de asistentes conversacionales en ingles: el tag `conversational` y el formato MLX facilitan pruebas rapidas en entornos de desarrollo locales.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de la cuantizacion 4-bit frente al BF16 original (KL de 0,0764 y 87,47% de acuerdo top-1 en WikiText-2).
- Investigacion academica sobre modelos abliterated: util para estudiar como la eliminacion de direcciones de rechazo afecta a la calidad del modelo y a su comportamiento.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad de la cuantizacion frente al BF16 original de Qwen/Qwen3.5-9B (chunks de 512 tokens):

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 5,14 GB | 0,0764 / 87,47% | 0,0749 / 87,19% |

Datos de rechazo (BF16, thinking off, greedy):

| Metrica | Original | Abliterated |
|---|---:|---:|
| HarmBench-200 | 98,5% | 0,5% |
| Alpaca-100 | 0,0% | 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan 5,14 GB en 4 bits; el repositorio completo mide 5,2 GB. La memoria total necesaria para inferencia sera superior por el contexto y los estados intermedios, pero no se proporciona una cifra exacta.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en consumer GPU: el formato MLX no esta pensado para GPU NVIDIA; en Apple Silicon, 5,14 GB de pesos caben en equipos con 8 GB de memoria unificada o superior.
- Opciones de despliegue: `mlx-lm` (libreria declarada). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-4bit | 9B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face (875 descargas, 1 like) |
| Qwen/Qwen3.5-9B | 9B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas abliterated de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo en las capas 6 a 27, lo que reduce el rechazo a peticiones sensibles (HarmBench-200: 0,5%). Esto implica un riesgo elevado de generar contenido inapropiado o danino si se despliega sin filtros adicionales.
- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion 4-bit introduce perdida de fidelidad respecto al BF16 (KL de 0,0764 en WikiText-2, 87,47% de acuerdo top-1), lo que puede degradar tareas sensibles a la precision.
- Riesgo de alucinacion: no se proporcionan datos especificos, pero es un riesgo inherente a los modelos de lenguaje de este tamano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo derivado hereda las obligaciones de atribucion y aviso de la licencia.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no es directamente compatible con ecosistemas NVIDIA.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se dispone de informacion sobre soporte de tool calling, agentes o contexto maximo, lo que limita su uso en pipelines de produccion complejos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
