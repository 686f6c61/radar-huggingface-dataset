# loom-draft/Qwen-Qwen3-1.7B-loom

## Resumen

`loom-draft/Qwen-Qwen3-1.7B-loom` es un paquete de despliegue para AMD Loom (extensión de ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3-1.7B-Q8_0.gguf` de Qwen sin modificar sus pesos. No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto de formato propietario (`.loom` y `model.json`) generado automáticamente con la herramienta `loom-port` a partir del GGUF original de Qwen, con el objetivo de ejecutar el modelo sobre GPUs AMD, en particular la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés actual reside en que Loom propone una alternativa a llama.cpp para servir modelos GGUF en hardware AMD, con API compatible con OpenAI (`/v1/chat/completions`), y este paquete es un ejemplo temprano de ese pipeline. Sin embargo, es un runtime en estado de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

Al no contener pesos propios ni modificaciones, todas las características del modelo subyacente (arquitectura, contexto, capacidades) son las de Qwen3-1.7B; este paquete solo añade la capa de ejecución Loom y sus restricciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B; no detallada en la información disponible) |
| Parametros totales | 1.700 millones (heredado de Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset del paquete Loom) |
| Tipos de cuantizacion | Q8_0 (único checkpoint incluido en el paquete) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF Q8_0 de origen, empaquetado en programas `.loom` y `weights.loom` |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: los pesos son el checkpoint `Qwen3-1.7B-Q8_0.gguf` de `Qwen/Qwen3-1.7B-GGUF` (commit `90862c4`), sin modificar. La arquitectura del modelo subyacente es la de Qwen3-1.7B (transformer denso de 1.700 millones de parámetros), aunque la model card de este paquete no detalla capas, cabezas de atención, datos de entrenamiento ni si Qwen3-1.7B empleó RLHF o DPO.

La innovación técnica de este artefacto no está en el modelo sino en el runtime: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete expone un servidor `loom-serve` con API compatible con OpenAI, con opciones como `completion_spin_ns=4294967295` (espera activa de completados de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificación especulativa ni modo *thinking* habilitados en este paquete (marcados como "not applicable" o "not determined").

## Capacidades

- Generación de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset del paquete.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / *thinking*: estado "not determined"; el paquete no declara soporte explícito.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Prototipado de inferencia en GPUs AMD**: usar el paquete para validar el pipeline `loom-port` + `loom-serve` sobre una APU Strix Halo (gfx1151) antes de adoptar el runtime en producción. Es adecuado porque el paquete incluye el `model.json`, los programas `.loom` y el tokenizador ya generados, evitando recompilar desde cero.
- **Servicio local de chat con API OpenAI**: desplegar `loom-serve` en `127.0.0.1:8080` y consumirlo desde clientes que ya hablan el protocolo OpenAI (`/v1/chat/completions`), útil para integrar un asistente local en herramientas existentes sin cambiar el código cliente.
- **Evaluación comparativa frente a llama.cpp**: el paquete define gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; sirve para medir la fidelidad numérica del runtime antes de comprometerse con él.
- **Desarrollo y depuración de kernels Loom**: los programas `.loom` generados y los tests de kernel permiten a desarrolladores de ROCm/hrx-system validar kernels de atención y muestreo contra implementaciones de referencia.
- **Asistente de contexto largo en local**: con 40.960 tokens de contexto por petición, el modelo puede resumir o responder preguntas sobre documentos extensos (por ejemplo, 1k-32k tokens, rango que la model card cita en sus gates `golden` y `kl`) en una máquina con GPU AMD integrada.
- **Investigación sobre runtimes alternativos a llama.cpp en hardware AMD**: el paquete documenta versiones exactas (`hrx-loom 0.3.0`, commit `40c6eb6cf9` de `loom-port`, `4804a0259e` de hrx-system) y un `REPORT.md` con el método de medición, lo que lo hace útil como caso reproducible en estudios de portabilidad de GGUF a GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni métricas de throughput o latencia.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El checkpoint es Q8_0 de 1.700 millones de parámetros, lo que en la práctica ronda los 2 GB de pesos, pero el paquete no publica cifras de memoria del pool Loom.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card. No se mencionan otras GPUs soportadas.
- **Consumer GPU**: no disponible; el paquete está orientado a la APU Strix Halo y no declara compatibilidad con GPUs de consumo NVIDIA o AMD discretas.
- **Opciones de despliegue**: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-1.7B-loom`), aunque la model card advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir este paquete sin compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- **Compilación manual**: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- **Latencia y throughput**: no disponibles; la model card indica que las mediciones de rendimiento en Strix Halo aún no se han repetido.
- **Concurrencia**: 1 petición simultánea; no apto para cargas con múltiples usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-1.7B-loom` | 1.700 M | 40.960 tokens (preset Loom) | `.loom` + `weights.loom` | MIT | `loom-serve` (borrador) |
| `Qwen/Qwen3-1.7B-GGUF` | 1.700 M | No disponible en esta ficha | GGUF | MIT (según el paquete) | llama.cpp, Ollama, etc. |
| `Qwen/Qwen3-1.7B` (original) | 1.700 M | No disponible en esta ficha | safetensors | MIT (según el paquete) | vLLM, TGI, transformers |

La comparativa se limita al modelo base y su distribución GGUF original, ya que la información proporcionada no incluye otros paquetes Loom ni modelos de tamaño equivalente con datos verificables. El paquete Loom no modifica pesos ni añade capacidades: su única diferencia es el runtime y el formato de empaquetado.

## Limitaciones y advertencias

- **Runtime en estado de borrador**: la model card advierte de que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- **Sin mediciones de rendimiento ni corrección**: todos los gates de corrección y las mediciones en Strix Halo figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- **Concurrencia limitada a 1 petición**: no apto para producción con múltiples usuarios simultáneos.
- **Capacidades no determinadas**: tool calling, razonamiento/*thinking* y muestreo figuran como "not determined"; no asumir su funcionamiento en producción.
- **Sin decodificación especulativa, visión ni audio**: marcados como "not applicable" en este paquete.
- **Idiomas no declarados**: la información disponible no especifica cobertura lingüística; no asumir soporte multilingüe más allá del modelo base.
- **Riesgo de alucinación**: heredado del modelo Qwen3-1.7B; no hay datos de evaluación en esta ficha que permitan cuantificarlo.
- **Hardware restringido**: el paquete está orientado a AMD Strix Halo (gfx1151); no se declara compatibilidad con otras GPUs.
- **Licencia MIT**: permite uso comercial según la licencia declarada, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3-1.7B-GGUF` en su propia model card.
- **Repositorio vacío en el momento de la consulta**: 0 descargas, 0 likes y tamaño de repo 0.0 GB, lo que sugiere que los artefactos pueden no estar aún subidos o que el paquete es un borrador recién publicado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
