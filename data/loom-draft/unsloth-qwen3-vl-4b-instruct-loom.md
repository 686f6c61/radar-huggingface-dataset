# loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom` es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-VL-4B-Instruct-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-VL-4B-Instruct-GGUF`. El modelo subyacente es Qwen3-VL-4B-Instruct, un modelo multimodal de 4.000 millones de parámetros de la familia Qwen3-VL de Alibaba, orientado a tareas de imagen-texto a texto. El paquete ha sido generado con la herramienta `loom-port` (commit `40c6eb6cf9`) sin bucle de LLM y está pensado para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom` y la plataforma Lemonade.

El interés de esta publicación es fundamentalmente de infraestructura: demuestra la portabilidad del checkpoint GGUF original a un runtime propio de AMD (ROCm/hrx-system) con una API compatible con OpenAI (`/v1/chat/completions`). No obstante, el paquete se publica como borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección sobre Strix Halo (gfx1151) no se han vuelto a medir.

La relevancia actual radica en que permite evaluar un modelo de visión-lenguaje de 4B en hardware AMD integrado (Ryzen AI Max+ 395 "Strix Halo") con cuantización Q4_K_XL, si bien la entrada de imagen no está soportada por Loom en esta versión, lo que limita su uso práctico a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.000 millones (4B), segun el nombre del modelo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unsloth dynamic quant) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un modelo de la familia Qwen3-VL con capacidad de entrada de imagen y texto y salida de texto (pipeline `image-text-to-text`). La información proporcionada no detalla la arquitectura interna (número de capas, dimensión de atención, mecanismo de visión), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base.

Lo que sí describe la tarjeta es la capa de ejecución: el paquete Loom contiene programas generados (`.loom`) a partir de `llm_config.json`, un `tokenizer.json`, el fichero `weights.loom` y una tarjeta `model.json` con los ficheros fuente fijados por hash SHA-256. El generador `loom-port` produce estos programas sin intervención de un LLM. El runtime `loom-serve` expone una API compatible con OpenAI y soporta 1 petición concurrente, con un máximo de 4.096 tokens de salida por defecto (preset `max_tokens`). La decodificación especulativa, el modo de razonamiento y el "reasoning effort" se marcan como no aplicables en esta versión.

## Capacidades

- Generación de texto en formato conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Concurrencia de 1 petición simultánea.
- Límite de 4.096 tokens de salida por defecto (configurable vía preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: no aplicable en esta versión.
- Decodificación especulativa: no aplicable en esta versión.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de portabilidad de modelos GGUF a hardware AMD: el paquete permite probar el checkpoint Qwen3-VL-4B-Instruct en GPUs AMD (gfx1151) mediante `loom-serve`, comparando la salida frente a la referencia de llama.cpp en las puertas de corrección (`golden`, `compare`, `kl`).
- Integración en Lemonade: una vez que una versión de `hrx-loom` incluya el commit requerido, el paquete se puede instalar con `lemonade pull` y servir como endpoint compatible con OpenAI para aplicaciones de chat de texto.
- Asistentes conversacionales de texto en local: con 40.960 tokens de contexto, el modelo puede gestionar conversaciones multi-turno con documentos largos (1k-32k tokens según las pruebas descritas en la tarjeta).
- Desarrollo de kernels y pruebas de corrección: la tarjeta describe puertas de prueba (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) que permiten validar la implementación de kernels generados frente a implementaciones de referencia.
- Benchmarking de runtimes: el paquete sirve como caso de prueba para medir latencia y throughput de `loom-serve` frente a llama.cpp en Strix Halo, aunque las mediciones actuales no están disponibles ("not yet re-measured").
- Prototipado de agentes con tool calling: la tarjeta incluye puertas `agent` y `agent_think_off` para validar bucles multi-turno de tool calling, aunque el estado actual del soporte de tool calling es "no determinado".
- Uso como base para fine-tuning o cuantizaciones adicionales: al estar bajo licencia MIT y en formato GGUF, el checkpoint puede reutilizarse en pipelines de cuantización o ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es un GGUF Q4_K_XL de 4B parámetros; una estimación orientativa sería de aproximadamente 2,5-3 GB de pesos más overhead de contexto, pero no se confirma en la tarjeta.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que es el objetivo declarado del paquete. No se mencionan otras GPU.
- Compatibilidad con GPU de consumo: el paquete está orientado a AMD con ROCm/hrx-system; no se indica soporte para NVIDIA ni para GPU de consumo convencionales.
- Opciones de despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). La tarjeta advierte de que la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir este paquete todavía; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles ("not yet re-measured").
- Opciones de ejecución relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom | 4B | 40.960 tokens | MIT | Loom (`.loom`) + GGUF base | Hugging Face, borrador |
| unsloth/Qwen3-VL-4B-Instruct-GGUF | 4B | No disponible | MIT | GGUF | Hugging Face |
| Qwen3-VL-4B-Instruct (original) | 4B | No disponible | MIT | Safetensors (presumible) | Hugging Face / repositorio Qwen |

No se dispone de datos de rendimiento comparativos en la información proporcionada. La diferencia principal del paquete Loom frente al GGUF de unsloth es el runtime objetivo (AMD ROCm/hrx-system frente a llama.cpp) y la limitación de que Loom no soporta entrada de imagen en esta versión, mientras que el modelo upstream sí.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que el paquete procede de un runtime en desarrollo (`loom-port` `40c6eb6cf9`) y que `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía; es necesario compilar `loom-serve` desde un commit concreto.
- Entrada de imagen no soportada: aunque el modelo upstream es multimodal, Loom no soporta entrada de imagen en esta versión, por lo que el caso de uso real queda restringido a texto.
- Tool calling no determinado: el estado del soporte de tool calling es "no determinado", lo que impide garantizar su uso en agentes en producción.
- Muestreo no determinado: el comportamiento de `temperature`, `top_k`, `seed` y penalizaciones no está verificado en este paquete.
- Sin mediciones de rendimiento ni corrección: todas las puertas de corrección y las mediciones frente a llama.cpp en Strix Halo aparecen como "not yet re-measured"; no hay evidencia registrada de que el paquete pase las pruebas.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con carga concurrente.
- Límite de 4.096 tokens de salida por defecto (preset `max_tokens`), inferior al contexto total de 40.960 tokens.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al tratarse de un modelo de 4B, cabe esperar limitaciones propias de su tamaño, pero no hay datos específicos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct y del checkpoint GGUF de unsloth, ya que la tarjeta solo declara MIT para el paquete Loom.
- Dependencia de hardware AMD: el paquete está orientado a `amdgpu` y no se indica compatibilidad con NVIDIA ni con CPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-VL-4B-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
