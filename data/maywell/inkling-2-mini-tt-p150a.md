# maywell/Inkling-2-Mini-TT-p150a

## Resumen

Inkling-2-Mini-TT-p150a es un checkpoint convertido de Inkling-2-Mini, el modelo base de Thinking Machines Lab, adaptado para ejecutarse en una única tarjeta Tenstorrent Blackhole p150a mediante el stack tt-metal y ttnn. El repositorio no contiene un modelo nuevo: los pesos son los de Inkling-2-Mini, desquantizados de NVFP4 y MXFP8 a BF16 con Transformers y divididos en un fichero safetensors por capa, sin modificar nada más del modelo original.

El interés de esta publicación es la receta de conversión reproducible (script, hashes SHA256 y entorno fijado con versiones concretas de torch, transformers y safetensors) y el hecho de que permite ejecutar un modelo MoE de gran tamaño en hardware de Tenstorrent en lugar de GPU. Según la model card, el port alcanza 18,2 ms/token en decodificación con batch 1 (54,9 tokens/s) y 15,8-16,1 ms/token en código y matemáticas con decodificación especulativa activada.

El modelo base Inkling-2-Mini es un MoE de Thinking Machines Lab publicado bajo Apache-2.0. La información disponible no detalla el número de parámetros totales ni activos del modelo base, aunque el tamaño del repo convertido (52,8 GB en BF16) y el requisito de unos 60 GB de RAM para la conversión indican que se trata de un modelo de decenas de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según tags del repo y del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (dense, atención y KV cache), BFP8_B (expertos enrutados) en dispositivo; checkpoint original en NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos), Apache-2.0 (conversor, hashes y model card) |
| Formato de pesos | safetensors (un fichero por capa en `hf_sd/`); checkpoint original en NVFP4/MXFP8 |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo de mezcla de expertos (MoE) desarrollado por Thinking Machines Lab. El checkpoint original se distribuye en formatos de baja precisión NVFP4 y MXFP8; la conversión de este repositorio lo desquantiza a BF16 en CPU mediante Transformers y lo reparte en shards de safetensors, uno por capa, con el layout que espera el port de tt-metal. En tiempo de carga, el port empaqueta los formatos de dispositivo (expertos en BFP8_B y tiles), por lo que no se distribuye ninguna caché de tensores de Tenstorrent y los shards convertidos no dependen de la versión de tt-metal.

La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí menciona que el modelo base dispone de un drafter oficial llamado DSpark, que permite decodificación especulativa voraz (greedy) sin pérdida y con mejoras notables en código y matemáticas. La conversión requiere aproximadamente 60 GB de RAM y unos minutos de cómputo en CPU, y produce 53 GB de pesos. El fichero `hf_sd/vision.safetensors` contiene una torre de visión no utilizada por el port y puede omitirse.

## Capacidades

- Generación de texto en un único turno de secuencia, con un máximo de 32.768 tokens de contexto.
- Razonamiento: el servidor devuelve el contenido de razonamiento del modelo en el campo `reasoning_content` de la API.
- Código y matemáticas: son los dominios donde la decodificación especulativa con el drafter DSpark aporta mayor ganancia (15,8-16,1 ms/token frente a 18,2 ms/token sin ella).
- Decodificación especulativa lossless mediante `--mtp --lmax 8192` con el drafter oficial.
- API compatible con OpenAI (chat completions y completions) servida por el contenedor `ghcr.io/stablefluffy/inkling-tt:0.1.1`.
- Sin soporte de visión: la torre de visión del modelo base no se usa.
- Sin parsing de tool calls ni logprobs en el servidor incluido.
- Una sola secuencia simultánea (sin batching).

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: el caso principal es ejecutar Inkling-2-Mini en una Blackhole p150a sin GPU, usando el contenedor listo para producción y la API compatible con OpenAI. Adecuado cuando se quiere evaluar o desplegar modelos MoE en aceleradores no-NVIDIA.
- Servicio local de chat con razonamiento: el servidor expone `reasoning_content`, lo que permite integrar el modelo en aplicaciones que separan la cadena de razonamiento de la respuesta final, con 32.768 tokens de contexto para conversaciones largas.
- Asistencia en código y matemáticas: con la decodificación especulativa activada (`--mtp --lmax 8192`), el throughput mejora hasta 15,8-16,1 ms/token, lo que lo hace apto para tareas de generación de código o resolución de problemas matemáticos en un entorno de un solo usuario.
- Reproducción y auditoría de la conversión: el repositorio incluye el script `convert_checkpoint.py`, listas de hashes SHA256 de origen y destino, y versiones fijadas de dependencias (torch 2.15.0, transformers 5.24.0, safetensors 0.8.0), lo que permite verificar byte a byte el checkpoint convertido en pipelines de integridad de modelos.
- Investigación en cuantización y formatos de dispositivo: la receta documenta la transición de NVFP4/MXFP8 a BF16 y el empaquetado posterior a BFP8_B para expertos, útil para estudiar el impacto de precisión en MoE (se reporta 380/384 top-1 y 384/384 top-5 de acuerdo con HF en BF16 CPU).
- Benchmarking de hardware Tenstorrent: los datos de latencia (18,2 ms/token en batch 1, 0,13 s de time to first token en prompt corto y 3,7 s a 7,8k tokens) sirven como referencia para comparar configuraciones de la p150a, incluida la diferencia entre 14 columnas Tensix y las 12 de serie.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decode, batch 1 | 18,2 ms/token (54,9 tokens/s) |
| Decode con `--mtp` (código y matemáticas) | 15,8-16,1 ms/token |
| Time to first token (prompt corto) | 0,13 s |
| Time to first token (7,8k tokens) | 3,7 s |
| Acuerdo con HF (BF16, CPU) | 380/384 top-1, 384/384 top-5 |
| Precisión | BF16 dense, atención y KV cache; BFP8_B expertos enrutados |

Mediciones realizadas en una p150a con las 14 columnas Tensix habilitadas y un límite de placa de 380 W. Las p150a de serie (12 columnas) son compatibles pero no han sido probadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole p150a. Las p150a de serie con 12 columnas Tensix son compatibles pero no están probadas.
- Almacenamiento: 52,8 GB para el repo convertido (`hf_sd/`), más el tokenizer y la plantilla de chat del modelo base. `vision.safetensors` puede omitirse.
- RAM para conversión: aproximadamente 60 GB si se regenera el checkpoint en CPU.
- VRAM: no aplica, el modelo se ejecuta en memoria de la tarjeta Tenstorrent; no se dispone de cifra de memoria de dispositivo en la información.
- Despliegue: contenedor Docker `ghcr.io/stablefluffy/inkling-tt:0.1.1` con acceso a `/dev/tenstorrent` y hugepages de 1 GB. El primer arranque compila los kernels y tarda unos cuatro minutos.
- No se soporta vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput: 18,2 ms/token en batch 1 y 15,8-16,1 ms/token con decodificación especulativa en código y matemáticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TT-p150a | no disponible (MoE, base de Thinking Machines) | 32.768 | Tenstorrent Blackhole p150a | Apache-2.0 | Hugging Face, contenedor ghcr |
| Inkling-2-Mini (base) | no disponible | no disponible en esta ficha | GPU/CPU según el port | Apache-2.0 | Hugging Face |
| Otros modelos MoE de tamaño comparable | no disponible | no disponible | GPU | variable | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas verificadas.

## Limitaciones y advertencias

- Una sola secuencia a la vez: el servidor no soporta batching concurrente.
- Solo texto: la torre de visión del modelo base no se utiliza.
- Sin soporte de logprobs ni de parsing de tool calls en el servidor incluido.
- El servidor no tiene autenticación; debe exponerse solo en localhost o detrás de un proxy.
- Las limitaciones y notas de seguridad del modelo base Inkling-2-Mini aplican íntegramente.
- El modelo base se publica bajo Apache-2.0 con una política de uso aceptable adicional de Thinking Machines Lab; conviene revisarla antes de un uso comercial.
- Riesgo de alucinación: no se documenta en esta información; aplican las advertencias generales del modelo base.
- Los hashes de conversión solo son válidos para las versiones fijadas de torch, transformers y safetensors; con otras versiones los bytes pueden diferir y deben ejecutarse los tests de paridad del port.
- Las mediciones de rendimiento corresponden a una p150a con 14 columnas Tensix y límite de 380 W; el comportamiento en tarjetas de serie (12 columnas) no está verificado.
- El primer arranque requiere compilar kernels (unos cuatro minutos), lo que afecta a despliegues con arranques frecuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maywell/Inkling-2-Mini-TT-p150a
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Port y servidor (código, kernels y tests): https://github.com/StableFluffy/inkling-tt
- Documentación de benchmarks: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/benchmarks.md
- Documentación de hardware: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/hardware.md
- Documentación de precisión: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/precision.md
- Documentación de serving: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/serving.md
- Imagen de contenedor: ghcr.io/stablefluffy/inkling-tt:0.1.1
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
