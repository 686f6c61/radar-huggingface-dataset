# amd/gpt-oss-120b-BF16-reap-50-llmcompressor

## Resumen

El modelo `amd/gpt-oss-120b-BF16-reap-50-llmcompressor` es una variante podada del modelo gpt-oss-120b de OpenAI, publicada por AMD. Se ha generado aplicando la técnica REAP (Router-weighted Expert Activation Pruning) sobre el checkpoint BF16 de `unsloth/gpt-oss-120b-BF16`, reduciendo a la mitad el número de expertos en cada capa MoE. El resultado conserva la precisión BF16 en todos los tensores: no es una cuantización, sino una poda estructural de los pesos.

La motivación principal es abaratar la inferencia en CPU sobre plataformas AMD EPYC, usando la pila ZenDNN/ZenTorch. El checkpoint pasa de 217,6 GiB a 110,8 GiB en disco (un 49 % menos), con 59.471.719.488 parámetros totales reales según safetensors. La arquitectura subyacente es GptOssForCausalLM, un transformer MoE con 36 capas decodificadoras, en el que cada capa tenía 128 expertos y ahora conserva 64.

Es relevante porque demuestra un flujo de poda MoE reproducible con LLM Compressor y porque ofrece una vía práctica de servir un modelo tipo gpt-oss de gran tamaño en infraestructura CPU, sin GPUs, manteniendo el formato de checkpoint estándar de gpt-oss. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (transformer MoE, 36 capas decodificadoras) |
| Parametros totales | 59.471.719.488 |
| Parametros activos | no disponible (top-4 de 64 expertos por capa tras la poda) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin cuantizacion; poda estructural, sin `quantization_config`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, checkpoint compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base gpt-oss es un transformer denso en atención pero totalmente MoE en las capas MLP: cada una de las 36 capas decodificadoras contiene 128 expertos enrutados, sin experto compartido ni MLP denso. El router selecciona top-4 expertos por token. AMD aplicó REAP con `sparsity=0.50`, que puntúa cada experto por su contribución real a la salida de la capa (magnitud de activación ponderada por la probabilidad del router) y elimina el 50 % con menor puntuación. Se podan los expertos enrutados con sus sesgos (`mlp.experts.gate_up_proj`, `mlp.experts.down_proj` y sus `*_bias`) y las filas correspondientes del router (`mlp.router.weight`, `mlp.router.bias`), que pasan de `[128, 2880]` a `[64, 2880]`. Se mantienen intactos `self_attn.{q,k,v,o}_proj`, los attention sinks (`self_attn.sinks`), `lm_head`, `embed_tokens` y las layer norms.

La calibración usó 128 muestras de `allenai/tulu-3-sft-personas-math`, renderizadas con la plantilla de chat del modelo y truncadas a 1024 tokens, con `batch_size=1` y `moe_calibrate_all_experts=False` para medir cada experto solo con los tokens que realmente le llegan. Como gpt-oss almacena los expertos como tensores 3D fusionados, el proceso usa `load_context()` para desplegarlos en lineales por experto durante la poda y `repack_moe()` para volver a fusionarlos antes de guardar; los índices supervivientes se registran en `retained_experts.json`. No hay datos de entrenamiento adicional ni de RLHF/DPO específicos de esta variante.

## Capacidades

- Generación de texto conversacional, con plantilla de chat propia de gpt-oss.
- Razonamiento multi-paso y matemáticas, heredado del modelo base (el set de calibración es de temática matemática).
- Generación de código, según las capacidades del gpt-oss original.
- Soporte de tool calling y function calling propio de gpt-oss.
- Capacidades de agente y razonamiento multi-paso.
- Modo de razonamiento con etiquetas think (según la model card del base).
- Multilingüe limitado: el checkpoint declara únicamente inglés.
- Inferencia optimizada en CPU AMD EPYC mediante ZenDNN y ZenTorch.
- No se documentan capacidades de visión ni audio en esta variante.

## Casos de uso

- Inferencia en CPU a gran escala: desplegar el modelo en servidores AMD EPYC sin GPU, aprovechando ZenDNN y la reducción del 49 % en tamaño de pesos para bajar requisitos de memoria.
- Atención al cliente automatizada: conversaciones multi-turno en inglés con un modelo de gran capacidad servido en infraestructura CPU ya existente.
- Generación de código en pipelines internos: integrar el modelo como servicio de autocompletado o revisión en entornos donde no hay GPUs disponibles.
- Razonamiento matemático y resolución de problemas: usar el modelo para tareas de cálculo y justificación paso a paso, apoyándose en el modo de razonamiento.
- Agentes con tool calling: construir flujos de agente que invoquen APIs externas, aprovechando el soporte nativo de function calling del base.
- Procesamiento por lotes en servidores de datos: ejecutar tareas de generación y clasificación de texto en clústeres CPU, con vLLM sobre ZenDNN.
- Evaluación comparativa de poda: usar este checkpoint como referencia para estudiar la pérdida de calidad respecto al gpt-oss-120b completo en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible; el modelo está orientado a CPU.
- Memoria de sistema estimada: en torno a 110,8 GiB de pesos BF16 en disco, por lo que se necesita un servidor con al menos ~128 GiB de RAM para cargarlo completo en CPU.
- GPU recomendadas: no aplica; el hardware objetivo es AMD EPYC (CPU).
- Consumer GPU: no cabe en GPUs de consumo por tamaño; no está pensado para ello.
- Opciones de despliegue: vLLM v0.34.0 con ZenDNN, PyTorch 2.14.0+cpu, Transformers 5.20.2, LLM Compressor 0.14.0, Python 3.12.16, sistema Linux.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| amd/gpt-oss-120b-BF16-reap-50-llmcompressor | 59,47 B | no disponible | apache-2.0 | Poda REAP 50 %, BF16, orientado a CPU AMD |
| unsloth/gpt-oss-120b-BF16 | no disponible (base de 120 B) | no disponible | apache-2.0 | Modelo base sin podar, 217,6 GiB |
| gpt-oss-120b original (OpenAI) | 120 B (nominal) | no disponible | apache-2.0 | Modelo de referencia completo |

## Limitaciones y advertencias

- La poda del 50 % de expertos puede degradar la calidad respecto al modelo base; no se publican métricas que cuantifiquen la pérdida.
- Solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran tamaño.
- Sesgos heredados del corpus de entrenamiento del gpt-oss original, no evaluados en esta variante.
- La calibración de la poda usó un dataset de temática matemática, lo que puede sesgar qué expertos sobreviven hacia ese dominio.
- Requiere pila software concreta (vLLM 0.34.0, ZenDNN, PyTorch CPU); no es un checkpoint genérico listo para cualquier runtime.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenAI.
- El checkpoint no incluye `quantization_config`; no es una cuantización y no se beneficia de kernels de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/amd/gpt-oss-120b-BF16-reap-50-llmcompressor
- Modelo base: https://huggingface.co/unsloth/gpt-oss-120b-BF16
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://docs.vllm.ai/en/latest/
- Dataset de calibración: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-math
