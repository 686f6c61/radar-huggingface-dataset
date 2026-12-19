# loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje en el sentido habitual, sino un paquete de ejecución Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir de un checkpoint GGUF ajeno: `mradermacher/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated.Q4_K_M.gguf`. El autor del paquete es el usuario `loom-draft`, y el objetivo es permitir la inferencia del modelo base sobre GPUs AMD mediante el runtime ROCm/hrx-system, en concreto en hardware Strix Halo (gfx1151).

El modelo subyacente es un Qwen de 9.000 millones de parámetros destilado a partir de DeepSeek-V4.1-Flash y posteriormente "abliterated" (una modificación de los pesos que elimina la dirección de rechazo para reducir las negativas del modelo), cuantizado en Q4_K_M. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y concurrencia de una sola petición.

Su relevancia es acotada y experimental: se trata de un borrador de runtime (el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo), con cero descargas y cero "likes" en el momento de la consulta, y sin mediciones de rendimiento ni de corrección registradas para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen de 9B según el nombre del checkpoint; detalles de arquitectura no publicados en la información disponible) |
| Parametros totales | 9B (según el nombre del checkpoint `Qwen-9B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Backend | ROCm/hrx-system + loom-serve (borrador, commit `85a695125d`) |
| Hardware objetivo | AMD Strix Halo (gfx1151) |
| Esquema de tarjeta | loom-card/3 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo subyacente más allá de lo que sugiere su nombre: un modelo de la familia Qwen con 9.000 millones de parámetros, destilado a partir de DeepSeek-V4.1-Flash (etiqueta `1017` en el nombre) y sometido a una modificación de tipo "abliteration" que elimina la dirección de rechazo en el espacio de activaciones. No se publican datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

Lo que sí está documentado es la capa de ejecución: `loom-port` genera, sin intervención de un LLM en el bucle, un conjunto de programas `.loom` y un fichero `weights.loom` a partir del GGUF original sin modificar. El paquete incluye `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `info.json` (mediciones y evidencias de gates) y `REPORT.md` (metodología de medición). El runtime se construye contra ROCm/hrx-system en el commit `cffb8e5e85` con backports propios de loom-port.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la propia tarjeta.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento: no aplicable en este preset.
- Decodificación especulativa: no aplicable en este preset.
- Entrada de imagen: no soportada por Loom, aunque el modelo de origen sí la tiene según la tarjeta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en equipos con APU AMD Strix Halo (Ryzen AI Max+ 395): el paquete está pensado para servir el modelo cuantizado Q4_K_M directamente sobre gfx1151 mediante `loom-serve` o Lemonade, sin depender de CUDA.
- Pruebas de integración de runtimes alternativos: útil para desarrolladores que quieran validar la paridad de Loom frente a llama.cpp sobre el mismo GGUF, ejecutando los gates de corrección (`golden`, `compare`, `kl`, `sampling`).
- Chat conversacional de un solo usuario: con concurrencia de 1 petición y 40.960 tokens de contexto, encaja en escenarios de asistencia personal o prototipado de chatbots en local.
- Evaluación de modelos "abliterated": permite probar en local el comportamiento de un Qwen 9B destilado y sin dirección de rechazo, por ejemplo para estudiar tasas de negativa o sesgos en entornos controlados.
- Generación de texto con contexto largo: documentos de hasta 40k tokens por petición, adecuado para resumen o preguntas sobre documentos extensos en un entorno de escritorio.
- Banco de pruebas para futuras versiones de hrx-loom: el paquete actúa como caso de prueba de un runtime en borrador, de modo que los resultados de los gates sirven para validar revisiones posteriores del backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo "no se han vuelto a medir" y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint es Q4_K_M de un modelo de 9B, pero no se publica el tamaño del repo (figura como 0.0 GB, probablemente por no haberse cargado los ficheros).
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Otras GPU: no se documentan; el runtime es específico de ROCm/hrx-system.
- Despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que esa versión publicada no sirve el paquete y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel) o Lemonade (`lemonade pull ...`).
- Opciones de configuración relevantes: `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete ni de comparativas publicadas. A nivel de modelo subyacente, las alternativas razonables de la misma categoría (Qwen de 9B cuantizado en GGUF) serían:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated (este paquete) | 9B | 40.960 tokens (preset Loom) | MIT | GGUF Q4_K_M empaquetado en Loom | no disponible |
| Qwen 9B base (familia Qwen) | 9B | no disponible | no disponible | GGUF / safetensors | no disponible |
| Alternativas de 9B en GGUF para AMD | no disponible | no disponible | no disponible | GGUF | no disponible |

No hay números de benchmarks que permitan establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Runtime en borrador: hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto de loom-port. No es apto para producción.
- Sin mediciones de corrección ni de rendimiento: todos los gates figuran como "not yet re-measured"; no hay evidencia registrada de paridad con llama.cpp.
- Concurrencia limitada a una petición y salida máxima de 4.096 tokens.
- El modelo es "abliterated": la eliminación de la dirección de rechazo puede aumentar la probabilidad de respuestas inapropiadas o de contenido sensible, y no se han publicado evaluaciones de seguridad.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad ni de razonamiento.
- Idiomas soportados no disponibles.
- La licencia MIT del paquete aplica a los ficheros Loom; la licencia del checkpoint GGUF de origen no se detalla en la información disponible.
- La entrada de imagen del modelo de origen no está soportada por Loom.
- Repositorio sin descargas ni "likes" y con tamaño informado de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o no haberse medido correctamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-Abliterated-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
