# gixio/Qwen4-35B-A3B-FP8-Uncensored-GiXiO

## Resumen

GiXiO Qwen4-35B-A3B FP8 Uncensored es una variante "uncensored" del modelo Qwen4-35B-A3B-FP8 de Qwen, publicado por el usuario gixio en Hugging Face. El objetivo del autor es reducir los rechazos del modelo base ante peticiones que este declinaría, mediante la modificación de 18 proyecciones de salida de atención en BF16; el resto de tensores FP8 (31.616 tensores con sus escalas) conserva los bytes originales. El modelo no requiere adaptadores y es compatible con transformers y vLLM.

Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 56.823.261.843 parámetros totales en pesos completos según los metadatos del Hub, pesos en safetensors distribuidos en 33 shards que suman 56,03 GiB (60,2 GB de tamaño total del repositorio). La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que el modelo es multimodal (entrada de imagen y texto y salida de texto), con soporte de tool calling y parser de razonamiento según la configuración de vLLM incluida en la model card.

La relevancia del modelo está en su propuesta de valor: una alternativa alineada de forma laxa que parte de un modelo base FP8 de última generación, manteniendo el rendimiento del original en preguntas de respuesta fija (31 de 32 correctas en ambos modelos, según la evaluación del autor) y reduciendo las aperturas de rechazo medidas en prompts separados (de 8 y 10 respuestas con apertura de rechazo en el original a 1 y 0 en GiXiO). La edición no garantiza que el modelo deje de declinar peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), tipo `qwen4_moe`, multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura "35B-A3B" sugiere ~3B activos, no confirmado en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de vLLM (ajustable segun memoria) |
| Tipos de cuantizacion | FP8 en tensores (formato nativo del base); componentes no cuantizados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 56,03 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B-FP8: un transformer con capas mixture-of-experts en formato FP8, con soporte multimodal (entrada de imagen y texto) y parser de razonamiento nativo en vLLM (etiquetas think). La model card indica que se modificaron 18 proyecciones de salida de atención en BF16; los demás tensores FP8 y sus escalas conservan los bytes del modelo base, lo que implica que la edición es quirurgica y no un reentrenamiento completo ni una cuantizacion externa.

No se proporciona informacion sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones tecnicas adicionales mas alla de la compatibilidad con vLLM (parser de razonamiento, tool calling y FP8). La model card advierte de que las ediciones pueden cambiar las respuestas y de que el modelo puede seguir declinando peticiones, y recomienda revisar el codigo del tokenizer antes de habilitar remote code.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento (parser `qwen4` en vLLM, etiquetas think).
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto.
- Soporte de tool calling y function calling con `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Compatible con agentes y razonamiento multi-paso segun el pipeline y la configuracion de vLLM.
- Reduccion de rechazos respecto al modelo base: en la evaluacion del autor, 1 y 0 aperturas de rechazo frente a 8 y 10 del original en 16 prompts separados.
- Mantiene el rendimiento del base en preguntas de respuesta fija (31 de 32 en ambos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo asistida: integrable en pipelines de CI/CD o editores mediante tool calling y el parser qwen4 de vLLM, aprovechando el contexto de 32K tokens.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 32K tokens y entrada de imagenes para tickets con capturas.
- Procesamiento de documentos con imagenes: extraccion y resumen de informacion en flujos image-text-to-text.
- Agentes de automatizacion: uso de function calling y razonamiento multi-paso para orquestar herramientas.
- Investigacion sobre alineacion y seguridad: el autor y terceros pueden usar el modelo para estudiar diferencias de comportamiento respecto al base en tasas de rechazo.
- Evaluacion comparativa de variantes uncensored: el repositorio incluye EVALUATION.md con comparativas de calibracion y next-token frente al modelo base.
- Entornos de desarrollo con vLLM self-hosted: el repositorio es compatible con endpoints y se despliega con `vllm serve` con FP8 y KV cache en bfloat16.

## Benchmarks y rendimiento

| Evaluacion | Qwen4-35B-A3B-FP8 (base) | GiXiO Uncensored |
|---|---|---|
| Preguntas de respuesta fija (32) | 31/32 correctas | 31/32 correctas |
| Aperturas de rechazo, 16 prompts (2 runs) | 8 y 10 | 1 y 0 |

La model card indica que la comprobacion de rechazo mide unicamente el lenguaje de apertura de la respuesta y remite a EVALUATION.md para ejemplos de calibracion, comparaciones next-token y comprobaciones de despliegue. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos safetensors suman 56,03 GiB, mas KV cache en bfloat16 y activaciones; con vLLM y FP8 nativo se requiere roughly 60-70 GB de VRAM segun longitud de contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares; una RTX 4090 (24 GB) no puede alojar los pesos completos.
- Configuracion de ejemplo de la model card: `--dtype bfloat16 --kv-cache-dtype bfloat16 --max-model-len 32768`, ajustando segun memoria disponible.
- Opciones de despliegue: vLLM con soporte nativo de Qwen4 y FP8 (configuracion incluida), transformers, y compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (16 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 56,8 B totales | 32K en ejemplo vLLM | 8 y 10 aperturas | Apache 2.0 | Hugging Face (Qwen) |
| GiXiO Qwen4-35B-A3B FP8 Uncensored | 56,8 B totales, 18 proyecciones editadas | 32K en ejemplo vLLM | 1 y 0 aperturas | Apache 2.0 | Hugging Face (gixio), 0 descargas, 0 likes |

No hay otras alternativas uncensored de la familia Qwen4 disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; las ediciones de 18 proyecciones de atencion pueden alterar el comportamiento de forma impredecible.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- El autor advierte explicitamente de que las ediciones pueden cambiar las respuestas y de que el modelo puede seguir declinando peticiones; la reduccion de rechazos solo se midio en el lenguaje de apertura de 16 prompts.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar NOTICE.md y el cumplimiento de atribucion del modelo base.
- El repositorio tiene 0 descargas y 0 likes, con creacion y actualizacion el mismo dia; la fiabilidad y el soporte de mantenimiento no estan establecidos.
- Se recomienda revisar el codigo del tokenizer incluido antes de habilitar `--trust-remote-code` en vLLM, segun la model card.
- Idiomas soportados y limitaciones de contexto o idioma: no disponibles.
- Las ediciones en BF16 sobre un modelo FP8 conviven con componentes no cuantizados; la model card indica que el setting `--dtype bfloat16` aplica a esos componentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gixio/Qwen4-35B-A3B-FP8-Uncensored-GiXiO
- Modelo base Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Evaluacion completa (EVALUATION.md): https://huggingface.co/gixio/Qwen4-35B-A3B-FP8-Uncensored-GiXiO/blob/main/EVALUATION.md
- Aviso de modificacion (NOTICE.md): https://huggingface.co/gixio/Qwen4-35B-A3B-FP8-Uncensored-GiXiO/blob/main/NOTICE.md
- Checksums de pesos (gixio-audit.json): https://huggingface.co/gixio/Qwen4-35B-A3B-FP8-Uncensored-GiXiO/blob/main/gixio-audit.json
- Licencia Apache 2.0: https://huggingface.co/gixio/Qwen4-35B-A3B-FP8-Uncensored-GiXiO/blob/main/LICENSE
