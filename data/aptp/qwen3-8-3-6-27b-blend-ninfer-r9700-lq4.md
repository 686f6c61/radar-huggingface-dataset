# aptp/Qwen3.8-3.6-27B-blend-ninfer-R9700-LQ4

## Resumen

Qwen3.8-3.6-27B-blend-ninfer-R9700-LQ4 es un artefacto cuantizado en formato LQ4 del modelo JetBrains/Qwen3.8-3.6-27B-blend, publicado por el usuario aptp. El modelo base es una fusión lineal 50/50 de Qwen3.6-27B y Qwen3.8-27B, es decir, un merge de pesos de dos modelos de la familia Qwen de 27.000 millones de parámetros. Este artefacto no es un modelo nuevo entrenado desde cero, sino una conversión a un formato de producción específico para hardware AMD.

La conversión emplea el formato LQ4 del proyecto ninfer-amd-r9700 y está optimizada para una única GPU AMD Radeon AI PRO R9700 (arquitectura gfx1201, 32 GB de VRAM). El objetivo declarado por el autor es maximizar el throughput paralelo en cargas de trabajo agénticas de contexto largo: muchos agentes de programación e ingeniería inversa ejecutándose simultáneamente, cada uno con hasta 112.000 tokens de contexto repletos de salida de herramientas.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de despliegue de un LLM de 27B en GPU AMD de consumo profesional con ROCm, incluyendo decodificación especulativa con un drafter acoplado. Por otro lado, ilustra una tendencia práctica: la cuantización y el empaquetado específico por hardware como vía para servir modelos grandes en una sola tarjeta con requisitos de concurrencia elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: fusión lineal 50/50 de Qwen3.6-27B y Qwen3.8-27B); detalles internos del base no disponibles |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 114.688 tokens configurados en el servidor de referencia (112k por agente); longitud nativa del base no disponible |
| Tipos de cuantizacion | LQ4 (formato propietario de ninfer); KV cache en TQ-K4-V3, NVFP4, FP8/INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .ninfer (formato propietario de ninfer); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es una fusión lineal de pesos (model merging) al 50/50 entre Qwen3.6-27B y Qwen3.8-27B, publicada por JetBrains. No hay información en la model card sobre el proceso de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. El autor del artefacto cuantizado no aporta datos adicionales sobre el entrenamiento; su contribución es la conversión de formato y el ajuste del servidor de inferencia.

La innovación técnica de este artefacto reside en el stack de servicio, no en el modelo. Se emplea decodificación especulativa con un drafter acoplado (JetBrains/Qwen3.8-3.6-27B-blend-DFlash2), MTP con 4 borradores y la opción `--lm-head-draft`, que redirige el borrador a una cabeza de 131k tokens en lugar de la cabeza completa de 248k. Según el autor, esta cabeza de borrador es sin pérdida porque el modelo objetivo verifica cada token, y reporta la misma aceptación por ronda con un 4% más de velocidad a 12 agentes y un 10% más para una sola sesión. El KV cache TQ-K4-V3 almacena 15,1 KiB por token, frente a 19,1 del NVFP4 por defecto y 27,6 de FP8/INT4.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de propósito general de la familia Qwen, orientado a tareas de razonamiento y código.
- Razonamiento agéntico multi-paso: el servidor expone `/v1/chat/completions` con soporte de herramientas, `/v1/responses` y el endpoint Anthropic `/v1/messages`.
- Tool calling / function calling: soportado a través de la API compatible con OpenAI.
- Contexto largo: hasta 112k tokens por agente en la configuración recomendada, con salida de herramientas acumulada.
- Control de esfuerzo de razonamiento: el chat template admite `reasoning_effort` (por defecto xhigh en este blend); el autor recomienda `low` para agentes.
- Decodificación especulativa: incorpora un drafter acoplado para acelerar la generación.
- Capacidades multilingües, de visión o de audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación concurrentes: el escenario central del artefacto. Con 12 agentes simultáneos y 112k tokens de contexto cada uno, el servidor mantiene sesiones de codificación autónoma con salida de herramientas acumulada, suspendiendo y reanudando sesiones cuando el pool de KV se agota.
- Ingeniería inversa asistida por LLM: el benchmark del autor emplea 48 tareas de reverse engineering con agentes opencode y un límite de 90 minutos por tarea; el blend resuelve aproximadamente tantas tareas como el base Qwen3.8-27B pero en la mitad de tiempo por tarea.
- Pipelines de CI/CD con agentes de código: la API compatible con OpenAI y el endpoint Anthropic permiten integrar el servidor en herramientas existentes sin adaptadores propios.
- Atención al cliente con contexto largo: la ventana de 112k tokens permite mantener historiales multi-turno extensos con documentación y trazas de herramientas, aunque el artefacto está optimizado para cargas agénticas más que conversacionales.
- Análisis de repositorios y documentación técnica: la velocidad de prefill (2.602 tok/s a 8k, 1.968 tok/s a 64k) hace viable procesar prompts largos con código y documentación en una sola pasada.
- Despliegue en hardware AMD con ROCm: caso de uso de infraestructura para equipos que quieren servir un LLM de 27B en una R9700 de 32 GB sin depender de CUDA.
- Evaluación de merges de modelos: útil para investigadores que quieran comparar el comportamiento del blend frente a los Qwen base en tareas agénticas con límite de tiempo.

## Benchmarks y rendimiento

El autor publica un benchmark interno de agentes opencode sobre 48 tareas de ingeniería inversa, 90 minutos por tarea, esfuerzo de razonamiento bajo, en una R9700 a 210 W:

| Agentes x contexto | KV cache | Resueltas | Tiempo total (48 tareas) |
|---|---|---:|---:|
| 12 x 64k | NVFP4 | 37/48 | 2h42 |
| 12 x 64k | TQ-K4-V3 | 37/48 | 2h39 |
| 12 x 112k | TQ-K4-V3 | 37/48 | 2h26 |
| 14 x 64k (build anterior) | FP8/INT4 | 36/48 | 2h33 |
| 16 x 80k | TQ-K4-V3 | 35/48 | 2h48 |

El autor advierte que ejecuciones previas con ajustes idénticos puntuaron entre 36 y 39 tareas, por lo que diferencias de una o dos tareas son ruido.

Rendimiento de prefill (un prompt a la vez, GPU completa):

| Longitud del prompt | Velocidad de prefill | Tiempo total |
|---|---:|---:|
| 8k tokens | 2.602 tok/s | 3,1 s |
| 32k tokens | 2.279 tok/s | 14,1 s |
| 64k tokens | 1.968 tok/s | 32,6 s |

En decode, el autor reporta 371 tok/s sumados para 12 x 64k en los primeros 51 minutos, frente a 403 tok/s para 16 x 80k. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: una AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM) es el objetivo declarado. No hay información sobre funcionamiento en otras GPU.
- VRAM: el repo ocupa 33,5 GB, pero el artefacto está pensado para caber en 32 GB con el KV cache en VRAM; el autor indica que `--kv-capacity auto` reserva todo el VRAM restante tras pesos y runtime, unos 1,04M tokens de pool a 12 agentes.
- RAM del sistema: mínimo 32 GB, recomendado 48-64 GB. A 12 x 112k, ninfer fija unos 11 GiB de RAM para checkpoints de contexto, más la capa RAM (16 GiB en la configuración de referencia).
- Ajuste de kernel: para usar la capa RAM es necesario añadir `ttm.pages_limit=7340032` (28 GiB) a la línea de comandos del kernel, o bien omitir los flags `--kv-ram`.
- Software: stack ninfer-amd-r9700 sobre ROCm; no se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas compatibles con este formato.
- Consumo: el benchmark se ejecutó con un límite de potencia de 210 W.
- Throughput: ver tablas de prefill y decode en la sección anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-3.6-27B-blend-ninfer-R9700-LQ4 | 27B | 112k por agente (config.) | Apache 2.0 | Hugging Face, formato .ninfer | Cuantizado LQ4 para R9700; incluye drafter |
| JetBrains/Qwen3.8-3.6-27B-blend | 27B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar del que deriva este artefacto |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Uno de los dos modelos fusionados; el autor indica que el blend razona menos y tarda la mitad por tarea |
| Qwen3.6-27B | 27B | no disponible | no disponible | no disponible | El otro modelo fusionado |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está empaquetado exclusivamente para una AMD Radeon AI PRO R9700 con el stack ninfer; no es portable a CUDA ni a otros formatos de inferencia sin reconversión.
- El formato .ninfer es propietario y no se distribuyen pesos en safetensors ni GGUF en este repositorio.
- El modelo base es un merge de pesos, no un modelo entrenado de forma independiente; su comportamiento puede heredar inconsistencias de los dos modelos fusionados.
- El autor reconoce que el blend razona menos que Qwen3.8-27B base; para tareas que requieran razonamiento profundo puede ser inferior, aunque complete tareas similares en menos tiempo.
- El esfuerzo de razonamiento por defecto es xhigh, lo que puede consumir muchos tokens; el autor recomienda enviar `low` en cargas agénticas.
- El benchmark publicado es interno, con 48 tareas y variabilidad de ±1-2 tareas entre ejecuciones; no debe interpretarse como una evaluación estandarizada.
- La ventana de 112k tokens por agente depende de la sobrecarga del pool de KV (1,32x); si el pool se agota, ninfer suspende sesiones, lo que puede añadir latencia.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del stack ninfer por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aptp/Qwen3.8-3.6-27B-blend-ninfer-R9700-LQ4
- Modelo base: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend
- Drafter acoplado: https://huggingface.co/JetBrains/Qwen3.8-3.6-27B-blend-DFlash2
- Repositorio ninfer-amd-r9700: https://github.com/jmander11/ninfer-amd-r9700
- Rama con el cambio MTP pendiente: https://github.com/a-ptp/ninfer-amd-r9700/tree/perf/mtp-deferred-gdn-fold
