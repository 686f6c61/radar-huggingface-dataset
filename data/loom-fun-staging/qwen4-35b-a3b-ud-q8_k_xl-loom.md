# loom-fun-staging/Qwen4-35B-A3B-UD-Q8_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q8_K_XL-loom es un paquete de despliegue en formato Loom publicado por el usuario loom-fun-staging, derivado del checkpoint GGUF `unsloth/Qwen4-35B-A3B-GGUF` (concretamente del fichero `MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`). No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original a programas `.loom` y una tarjeta `model.json` generados con el flujo loom-skills sobre un AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El objetivo es ejecutar el modelo Qwen4-35B-A3B cuantizado en Q8_0 sobre GPUs AMD integradas mediante el runtime `loom-serve` y el ecosistema Lemonade.

El modelo subyacente es un Qwen4 de 35B parámetros totales con arquitectura MoE (la nomenclatura A3B indica aproximadamente 3B parámetros activos por token), capacidad multimodal de entrada de imagen y soporte de decodificación especulativa vía MTP (multi-token prediction). La ficha del paquete declara contexto de 1.048.576 tokens por petición, hasta 4 peticiones concurrentes y un máximo de 65.536 tokens de salida, con tool calling estilo OpenAI y modo de razonamiento siempre activo.

La relevancia de este paquete es acotada: es un artefacto de staging con 0 descargas y 0 likes, orientado a validar el pipeline Loom sobre hardware Strix Halo. La información técnica disponible proviene casi exclusivamente de la model card del paquete y del checkpoint base; los benchmarks y las puertas de corrección aparecen como "no re-measured", por lo que no hay evidencia numérica publicada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (multi-token prediction, multimodal image-text-to-text) |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | Q8_0 (checkpoint base); el paquete se etiqueta UD-Q8_K_XL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` |
| Proyector multimodal | `mmproj-BF16.gguf` |
| Salida maxima | 65.536 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| Decodificacion especulativa | MTP, profundidad 2, activada por defecto |
| Modo razonamiento | siempre activo; `reasoning_effort` low/high/xhigh (por defecto high) |

## Arquitectura y entrenamiento

El paquete no incluye información sobre el entrenamiento del modelo base. Lo que sí se deduce de la tarjeta y del checkpoint referenciado es que Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, con soporte de decodificación especulativa basada en multi-token prediction (MTP) a profundidad 2. La modalidad es image-text-to-text, con un proyector separado `mmproj-BF16.gguf` que se carga junto con los pesos principales para procesar entradas de imagen.

El paquete Loom en sí no modifica los pesos: `loom-fetch` descarga el GGUF original desde `unsloth/Qwen4-35B-A3B-GGUF` (commit `85a5118`) y lo compila a programas `.loom` mediante el generador de loom-skills. La tarjeta declara versiones concretas (card schema `loom-card/3`, loom-skills `333e581`) y ficheros de soporte (`model.json`, `model.json.lock` con hashes sha256, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`). No se documentan detalles sobre dataset, número de tokens de entrenamiento, RLHF/DPO ni innovaciones de atención más allá del MTP.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" siempre activo y control de esfuerzo (`reasoning_effort`: low, high, xhigh).
- Entrada de imágenes vía partes `image_url` estilo OpenAI, con proyector BF16 dedicado.
- Tool calling / function calling con esquema OpenAI (`tools` y `tool_calls`).
- Agentes multi-turno con reutilización de historial y renderizado exacto de prompts (según la puerta `agent` de la tarjeta).
- Decodificación especulativa MTP integrada, con la garantía declarada de que su salida coincide con la de decodificación especulativa desactivada.
- API compatible con OpenAI en `/v1/chat/completions`.
- Concurrencia de hasta 4 peticiones simultáneas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Audio: no aplicable según la tarjeta.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre un Ryzen AI Max+ 395, permitiendo servir un modelo de 35B en Q8_0 en una plataforma integrada sin GPU discreta.
- Asistente multimodal en escritorio: al aceptar entradas `image_url`, puede emplearse para describir capturas, analizar diagramas o responder preguntas sobre imágenes en herramientas de productividad local.
- Agente con tool calling en flujos de automatización: la API OpenAI y el soporte de `tools`/`tool_calls` permiten integrarlo en orquestadores de agentes existentes sin adaptadores propietarios.
- Razonamiento con contexto muy largo: la ventana de 1.048.576 tokens por petición habilita análisis de documentos extensos, revisiones de código completas o resúmenes de corpus largos en una sola llamada.
- Evaluación de la cadena Loom: útil para validar la corrección de kernels generados, la paridad con llama.cpp y el comportamiento de la decodificación especulativa antes de adoptar el runtime en producción.
- Prototipado de servidores compatibles OpenAI en entornos de desarrollo: al exponer `/v1/chat/completions`, se puede conectar a clientes y SDKs estándar para pruebas de integración.
- Investigación sobre decodificación especulativa MTP: el paquete incluye puertas de corrección (`spec`) para comparar salidas con y sin especulación, lo que facilita estudios de rendimiento y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "no se han re-medido todavía", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni latencia/throughput verificables.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q8_0 de un modelo de 35B, lo que implica del orden de decenas de GB de pesos en memoria, pero la tarjeta no publica la cifra.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU consumer: no se documenta compatibilidad con RTX 4090, A100 ni H100; el paquete está generado específicamente para el backend AMD `amdgpu://`.
- Opciones de despliegue: `loom-serve` (runtime Loom), Lemonade (`lemonade pull loom-fun-staging/Qwen4-35B-A3B-UD-Q8_K_XL-loom`) y `loom-fetch` para descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Ajustes recomendados en la tarjeta: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria fijo).
- Latencia y throughput: no disponibles; las mediciones están pendientes de re-ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q8_K_XL-loom (este paquete) | 35B totales / ~3B activos | 1.048.576 | MIT | Hugging Face (staging, 0 descargas) | Paquete Loom para Strix Halo, sin benchmarks publicados |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales / ~3B activos | no disponible en esta ficha | MIT (según herencia) | Hugging Face | Checkpoint GGUF de referencia; el paquete Loom deriva de él |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- Artefacto de staging: 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación comunitaria.
- Ausencia total de benchmarks y de puertas de corrección re-medidas: no se puede afirmar paridad funcional con llama.cpp ni rendimiento real en Strix Halo.
- Dependencia de hardware específico: el paquete está generado para `amdgpu://` en gfx1151; no se declara compatibilidad con CUDA ni con GPUs discretas.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan mitigaciones específicas en la tarjeta.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Licencia MIT declarada, pero conviene verificar la licencia efectiva del checkpoint base y de los ficheros derivados antes de uso comercial.
- El modo de razonamiento está siempre activo, lo que puede incrementar latencia y consumo de tokens frente a modos no razonadores.
- La tarjeta advierte de que una puerta sin ejecución registrada "no muestra evidencia"; varias de ellas están en ese estado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-UD-Q8_K_XL-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
