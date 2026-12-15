# nbKPS/gpt-oss-120b-Loomed-GGUF

## Resumen

gpt-oss-120b Loomed es un fine-tune derivado de openai/gpt-oss-120b, desarrollado por Kith Precision Services (publicado bajo el usuario nbKPS en Hugging Face). Se distribuye en formato GGUF nativo MXFP4 dividido en dos shards (59,91 GiB en total) y añade un sidecar de bucle con compuerta ("gated loop sidecar") de 45,18 MiB que repite las capas 16 a 19 dos o tres veces por token, de modo que el modelo "piensa" algo más antes de emitir cada token. Es un derivado independiente, no producido ni respaldado por OpenAI.

El modelo conserva intacta la mayor parte de los pesos originales: 639 de 687 tensores son idénticos byte a byte a la conversión Q8_0 de stock, incluidos los 108 tensores de expertos enrutados MXFP4 de las 36 capas. Los 48 tensores modificados corresponden a tres adaptadores de atención de rango 8 fusionados en las capas 24 a 35 (razonamiento y código, alineación de registro y sistemas de IA/ML), más el sidecar de bucle. La licencia es Apache 2.0 y el modelo está orientado a inglés, código, razonamiento matemático y flujos agénticos con tool calling.

Su relevancia radica en que demuestra una técnica de bajo coste (adaptadores fusionados en F32 más un sidecar de bucle externo) para incrementar el razonamiento por token sin reentrenar el modelo base, manteniendo la compatibilidad con llama.cpp mediante un parche publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptadores de atención fusionados y sidecar de bucle con compuerta (loop-transformer) |
| Parametros totales | No disponible (el autor no declara el recuento; el nombre del base sugiere ~120B, dato no verificado en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131K en la arquitectura base; verificado por el autor hasta 32K; receta de servicio Annul 28 × 128K |
| Tipos de cuantizacion | MXFP4 nativo (expertos), tensores de atención en F32; GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: 46,56 GiB + 13,34 GiB) + sidecar loop-gated-16-20.gguf (45,18 MiB) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-120b y mantiene su arquitectura MoE con expertos enrutados cuantizados en MXFP4. Sobre esa base se fusionan tres adaptadores de atención de rango 8 en las capas 24 a 35: un adaptador de razonamiento general y código en las capas 32-35 (4 tensores `attn_output`, entrenado con 62 prompts multidisciplinares), un adaptador de alineación de registro en las capas 24-31 (8 tensores `attn_output`, destilado sobre 4.525 secuencias depuradas) y un adaptador de sistemas de IA/ML en las capas 24-35 (36 tensores `attn_q`, `attn_k`, `attn_v`, entrenado con 498 filas de Q&A sobre kernels de GPU, motores de servicio, cuantización, PEFT/destilación y RAG). Todos se fusionan en F32 exacto, sin error de redondeo.

El componente distintivo es el sidecar `loop-gated-16-20.gguf` (52 tensores en las capas 16-19), entrenado con 142 turnos de razonamiento, código y agentes en tres niveles (44 alto, 67 medio, 31 bajo) destilados de un derivado Apache 2.0 de thinkingmachines/Inkling-2-Small. El sidecar ejecuta las capas 16 a 19 dos o tres veces por token de forma condicionada por compuerta. El autor audita solapamiento cero entre los 5.227 ejemplos de entrenamiento y una suite de evaluación de 904 preguntas. No se realizó ablación de rechazos ni "uncensoring"; en pruebas con 3 pasadas se rechazaron 5/5 prompts de daño severo y se respondieron 3/3 prompts benignos. Incluye una plantilla de chat Harmony corregida que separa mensajes `system` y `developer`, conserva instrucciones intermedias y renderiza salidas de herramientas sin doble escape JSON.

## Capacidades

- Generación de texto en inglés con razonamiento estructurado y matemáticas.
- Programación y ingeniería de software (etiqueta `coding`).
- Sistemas de IA/ML: kernels de GPU, motores de servicio, cuantización, PEFT y RAG.
- Tool calling y function calling con esquemas JSON estándar.
- Flujos agénticos y razonamiento multi-paso (etiqueta `agentic`).
- Modo de "pensamiento extendido" por token mediante el sidecar de bucle (2 o 3 pasadas sobre capas 16-19).
- Plantilla Harmony con soporte diferenciado de mensajes `system` y `developer`.
- Identidad configurable por petición mediante `chat_template_kwargs.model_identity` (por defecto se identifica como ChatGPT).
- Solo texto: no hay capacidades de visión ni audio.

## Casos de uso

- Asistencia en programación en producción: el modelo puede integrarse en pipelines de CI/CD y revisión de código gracias a su entrenamiento específico en ingeniería de software y su soporte de tool calling con esquemas JSON estándar.
- Agentes autónomos multi-paso: el sidecar de bucle permite razonamiento extendido por token, útil en tareas que requieren planificación antes de invocar herramientas.
- Q&A técnico sobre sistemas de IA/ML: el adaptador de sistemas cubre kernels de GPU, cuantización, PEFT y RAG, adecuado para asistentes internos de documentación técnica.
- Razonamiento matemático y analítico: el adaptador de razonamiento general y código mejora la estructuración de respuestas en problemas de varios pasos.
- Servicio de chat con contexto largo: con la receta Annul 28 × 128K y caché KV TQ4 puede atender conversaciones de hasta 128K tokens en memoria unificada de ~128 GiB.
- Evaluación de modelos y experiments de loop-transformer: el parche para llama.cpp b13042 y el sidecar permiten reproducir y comparar configuraciones de 2 y 3 pasadas.
- Despliegue local en estaciones de trabajo de alta gama: al estar en GGUF, puede ejecutarse con llama.cpp en equipos con ~64 GiB de VRAM o memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una suite de evaluación de 904 preguntas y pruebas de seguridad (5/5 rechazos en daño severo, 3/3 respuestas limpias en benignos), pero no se aportan métricas comparativas tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: ~64 GiB o más para cargar los shards de 59,91 GiB; ~128 GiB de memoria unificada recomendada para servicio concurrente 28 × 128K con caché KV TQ4 en Annul v6.
- GPU recomendadas: no especificadas por el autor; por tamaño, GPUs de 80 GiB (A100, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs consumer estándar (24 GiB o menos) por el tamaño de los pesos; requeriría cuantización adicional no incluida en esta release.
- Opciones de despliegue: llama.cpp con el parche `gpt-oss-pad-loop-b13042.patch` (tag b13042) para soporte `--loop-sidecar`; Annul v6 para la receta 28 × 128K.
- Latencia y throughput: no disponibles; el autor indica que `--passes 3` es el valor por defecto y `--passes 2` se usa para mayor throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gpt-oss-120b Loomed (este) | No disponible (base ~120B) | Hasta 131K (verificado 32K) | Apache 2.0 | GGUF en HF | Fine-tune con adaptadores y sidecar de bucle |
| openai/gpt-oss-120b | No disponible | Hasta 131K | Apache 2.0 | HF | Modelo base sin modificar |
| thinkingmachines/Inkling-2-Small | 327B MoE | No disponible | Apache 2.0 (derivado) | HF | Fuente de destilación del sidecar, no comparable en tamaño |

## Limitaciones y advertencias

- Solo texto e inglés: no soporta visión, audio ni otros idiomas.
- Contexto verificado por el autor hasta 32K; el uso de 128K depende de la receta de servicio Annul y de hardware muy específico.
- El modelo se identifica como ChatGPT por defecto; debe configurarse `model_identity` si se requiere otra identidad.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- El parche de llama.cpp es necesario para usar el sidecar de bucle; sin él, el modelo funciona pero pierde el razonamiento extendido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; el modelo es un derivado no oficial de OpenAI.
- Requiere hardware de ~64 GiB o más, lo que limita su despliegue en entornos consumer.
- La información de parámetros totales y activos no está verificada en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/gpt-oss-120b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fuente del sidecar (derivado): thinkingmachines/Inkling-2-Small (referenciado en la model card, sin URL directa en la información proporcionada)
