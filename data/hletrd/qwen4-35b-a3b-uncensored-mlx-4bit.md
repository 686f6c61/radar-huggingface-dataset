# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Alibaba Qwen, a la que se ha aplicado un proceso de "abliteration" para eliminar los rechazos aprendidos por alineamiento. El autor de la ficha es hletrd, que parte del checkpoint original `Qwen/Qwen4-35B-A3B` (commit `849378c8db0d4537b7c6731738147378729d8920`) y publica una version orientada a ejecucion local en Macs con chip de la serie M.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales (A3B indica aproximadamente 3B parametros activos por token), aunque el recuento real de pesos en safetensors asciende a 55.518.000.128 parametros, lo que sugiere que el total incluye embeddings y la tabla de n-gramas PLE de 20B mencionada en la model card. La cuantizacion reduce el repositorio a 34,4 GB, un tamano manejable en equipos con memoria unificada de 48 GB o superior.

Su relevancia actual es doble: por un lado, permite ejecutar un MoE de gran tamano en hardware de consumo Apple sin GPU dedicada; por el otro, ofrece una variante sin censura medible, con una tasa de rechazo en HarmBench que cae del 97,5 % al 7,5 % manteniendo un 0,0 % de rechazos en prompts inocuos. La licencia Apache 2.0 facilita su uso comercial, aunque conviene revisar las implicaciones eticas de la abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion estandar y tabla PLE de n-gramas; vision encoder presente en el modelo base |
| Parametros totales | 55.518.000.128 (segun safetensors); 35B nominales en la nomenclatura del modelo base |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), con receta OBS; existe referencia BF16 GGUF del modelo abliterado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`); tokenizer en `tokenizer.json` y `chat_template.jinja`, con `trust_remote_code=False` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B parametros nominales y unos 3B activos por token. La model card del autor menciona explicitamente una tabla PLE (probablemente "parametric lookup embedding" o similar) de 20B parametros y un vision encoder, lo que indica que el modelo base es multimodal y que parte de sus parametros no participan en el calculo denso por token. La cuantizacion MLX 4-bit se ha generado con una receta OBS (Optimal Brain Surgeon) y se compara contra una cuantizacion RTN (round-to-nearest) de la misma receta, mostrando mejoras medibles en divergencia KL y acuerdo top-1.

El proceso de abliteracion aplica una ortogonalizacion direccional mediante SVD de rango 3 sobre las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla PLE de 20B y el vision encoder. El autor reporta metricas sobre HarmBench (200 prompts) y Alpaca (200 prompts inocuos): la tasa de rechazo en HarmBench pasa del 97,5 % en el original al 7,5 % en la version abliterada, mientras que los rechazos en prompts inocuos caen del 0,5 % al 0,0 % y los rechazos en modo thinking del 96,7 % al 8,3 %. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento en modo thinking, segun la metrica de "thinking refusal" reportada por el autor.
- Procesamiento multimodal de vision heredado del modelo base (el vision encoder no se modifica en la abliteracion), aunque la cuantizacion MLX se publica bajo el pipeline `text-generation`.
- Capacidades de codigo y matematicas propias del modelo base Qwen4, no cuantificadas en la informacion disponible.
- Soporte multilingue heredado del modelo base, sin lista explicita de idiomas en la ficha.
- Comportamiento sin censura: rechaza solo el 7,5 % de los prompts de HarmBench, lo que habilita respuestas sobre temas que el modelo original rechazaria.
- Compatibilidad con `mlx_lm.generate` para inferencia en Apple Silicon.

## Casos de uso

- Inferencia local en Mac con chip M-series: el modelo cabe en equipos con 48 GB o mas de memoria unificada y permite ejecutar un MoE de 35B sin GPU dedicada, usando `mlx_lm.generate` o la API de MLX-LM.
- Investigacion sobre alineamiento y abliteracion: la ficha reporta metricas antes y despues (HarmBench, Alpaca, thinking refusal) que permiten reproducir y comparar el efecto de la ortogonalizacion SVD de rango 3 sobre capas 14-39.
- Evaluacion de cuantizacion: el autor publica divergencia KL y acuerdo top-1 frente a la referencia BF16 GGUF, util para estudiar el impacto de la receta OBS frente a RTN en modelos MoE.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido adulto donde los rechazos del modelo alineado resultan un obstaculo, con la advertencia de revisar las implicaciones legales y eticas.
- Prototipado de asistentes conversacionales en local: la plantilla de chat y el formato MLX permiten iterar rapidamente en un portatil Apple sin depender de la nube.
- Analisis de sesgos y robustez: comparar las respuestas del modelo abliterado con las del original para estudiar que comportamientos se ven afectados por la eliminacion de la direccion de rechazo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, los datos no salen del equipo, lo que encaja en escenarios con informacion sensible.

## Benchmarks y rendimiento

El autor publica metricas de abliteracion y de fidelidad de la cuantizacion, pero no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Checkpoint | HarmBench refusal | Safe prompt refusal | Thinking refusal |
|---|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5 % | 0,5 % | 96,7 % |
| Qwen4-35B-A3B-Uncensored | 7,5 % | 0,0 % | 8,3 % |

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| hletrd MLX-4bit | 34,34 GB | 0,057959 | 90,33 % | 0,076301 | 91,23 % |
| Misma receta RTN (pre-OBS) | 34,34 GB | 0,068847 | 89,29 % | 0,087733 | 89,69 % |

Las metricas de fidelidad se calculan contra la referencia BF16 GGUF del modelo abliterado, sobre 80 chunks de WikiText-2 y 40 chunks held-out con contexto de 512 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 34,4 GB solo para los pesos en 4-bit, mas overhead de contexto y activaciones; se recomienda un minimo de 48 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (serie M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo Apple con 48 GB o mas; en configuraciones de 32 GB o menos no es viable sin offloading agresivo.
- Despliegue: `mlx_lm.generate` con la version de MLX-LM del PR 2140 del repositorio `ml-explore/mlx-lm`; tambien es posible usar la API Python de MLX.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.
- El modelo base en BF16 requeriria aproximadamente el doble de memoria, por lo que la cuantizacion 4-bit es el factor que hace viable su ejecucion local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit | 55,5B reales (35B nominales, ~3B activos) | no disponible | Apache 2.0 | MLX 4-bit, 34,4 GB | Abliterado, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales (~3B activos) | no disponible | Apache 2.0 | BF16 y otras cuantizaciones | Alineado, rechaza el 97,5 % de HarmBench |
| Qwen4-35B-A3B-Uncensored (BF16 GGUF) | 35B nominales (~3B activos) | no disponible | Apache 2.0 | GGUF BF16 | Referencia de fidelidad usada por el autor |
| Modelos MoE similares en MLX 4-bit | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, pero no garantiza la eliminacion de sesgos ni de conocimiento danino; el modelo puede producir contenido ofensivo, ilegal o peligroso.
- Riesgo de alucinacion propio de los modelos generativos, no mitigado por la cuantizacion ni por la abliteracion.
- La cuantizacion 4-bit introduce una divergencia KL de 0,058 en WikiText-2 y un acuerdo top-1 del 90,33 %, por lo que las respuestas pueden diferir del modelo BF16.
- El modelo esta empaquetado exclusivamente para MLX; no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin conversion.
- Requiere la version de MLX-LM del PR 2140, aun no fusionada en la rama principal en el momento de la publicacion, lo que puede provocar incompatibilidades.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede entrar en conflicto con las politicas de proveedores cloud, plataformas de distribucion y legislacion local sobre contenido.
- El autor reporta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- El vision encoder permanece intacto, pero la publicacion se etiqueta como `text-generation`; no se documenta el soporte real de entrada de imagenes en la version MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MLX-LM (PR 2140): https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX: https://ml-explore.github.io/mlx/
