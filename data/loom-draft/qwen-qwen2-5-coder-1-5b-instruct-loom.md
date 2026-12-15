# loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom` es un paquete de despliegue para el runtime Loom (ecosistema de ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF` en su cuantizacion `q4_k_m`. No es un modelo nuevo ni un fine-tune: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin intervención de un LLM en el proceso).

El objetivo es servir el modelo Qwen2.5-Coder-1.5B-Instruct sobre GPU AMD, en concreto Strix Halo (gfx1151), mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque permite ejecutar un modelo de código de 1.5B en hardware AMD integrado con un runtime alternativo a llama.cpp, aunque el propio autor lo etiqueta como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

El modelo base es un transformer decoder-only de 1.5B parámetros especializado en código, con 32.768 tokens de contexto por petición, concurrencia de 1 petición y un máximo de 4.096 tokens de salida según el preset. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B, segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`qwen2.5-coder-1.5b-instruct-q4_k_m.gguf`) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Tool calling | no determinado |
| Sampling | no determinado |
| Vision / audio | no aplicable |
| Decodificacion especulativa | no aplicable |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: reutiliza el checkpoint `Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF` en su revisión `f86cb2c`, fichero `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf`. La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica del paquete está en el runtime, no en el modelo: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF, compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime. El despliegue usa `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía, y que hay que compilar `loom-serve` desde el mismo commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Capacidades

- Generación de texto y código en el modelo base Qwen2.5-Coder-1.5B-Instruct (capacidades de razonamiento y matemáticas no verificadas en esta ficha).
- API compatible con OpenAI `/v1/chat/completions`.
- Contexto de 32.768 tokens por petición.
- Máximo de 4.096 tokens de salida por preset.
- Tool calling: no determinado.
- Sampling (temperature, top_k, seed, penalizaciones): no determinado.
- Modo de razonamiento / thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Concurrencia: 1 petición concurrente.
- Multilingüismo: no disponible.

## Casos de uso

- Asistente de código en local sobre GPU AMD: el paquete permite servir Qwen2.5-Coder-1.5B-Instruct en Strix Halo con `loom-serve` y consumirlo desde un cliente compatible con OpenAI, útil para autocompletado y explicación de código en un equipo de desarrollo sin depender de la nube.
- Integración en Lemonade: `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom` permite descargar el paquete desde el gestor de Lemonade, aunque el autor advierte que las versiones publicadas de Lemonade todavía no pueden servirlo.
- Evaluación de runtime alternativo a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, etc.) pensadas para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Pruebas de cuantización Q4_K_M en hardware AMD: el peso `q4_k_m` reduce el tamaño en memoria y permite validar el comportamiento de la cuantización en gfx1151 con el preset de 32.768 tokens de contexto.
- Prototipado de agentes de código de un solo hilo: con 1 petición concurrente y 4.096 tokens de salida, encaja en flujos secuenciales de generación de parches o revisión de código donde no se necesita paralelismo.
- Benchmarking de latencia y throughput en Strix Halo: el paquete incluye `info.json` y `REPORT.md` con el método de medición, aunque las mediciones de rendimiento para este paquete aún no se han vuelto a medir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo de 1.5B, lo que en la práctica suele situarse en torno a 1-1,5 GB de pesos, pero el paquete no publica una cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- GPU recomendadas: no disponible (el paquete está orientado a AMD ROCm/hrx-system, no a NVIDIA).
- Cabe en GPU de consumo: no disponible; el único hardware mencionado es Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con Bazel), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull ...`), aunque el autor advierte que las versiones publicadas de Lemonade y hrx-loom 0.3.0 no pueden servir estos programas todavía.
- Latencia y throughput: no disponible; las mediciones en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom | 1.5B | 32.768 | MIT | GGUF empaquetado en `.loom`, runtime Loom (AMD) | Paquete draft; tool calling y sampling no determinados |
| Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF | 1.5B | 32.768 | MIT | GGUF, runtime llama.cpp | Checkpoint base sin modificar del que deriva este paquete |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 | MIT | safetensors, transformers | Versión original en PyTorch del mismo modelo |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `40c6eb6cf9` y requieren compilar `loom-serve` desde ese mismo commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos.
- Tool calling y sampling figuran como "not determined": no hay evidencia de que funcionen correctamente en este paquete.
- Todas las puertas de corrección están sin volver a medir en Strix Halo, por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición concurrente.
- Máximo de 4.096 tokens de salida por preset.
- Sin soporte de visión, audio, razonamiento explícito ni decodificación especulativa (no aplicables).
- Idiomas soportados no disponibles.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Licencia MIT declarada; el modelo base Qwen2.5-Coder-1.5B-Instruct se distribuye bajo MIT, pero conviene verificar los términos del checkpoint base antes de uso comercial.
- El paquete no publica mediciones de VRAM, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-1.5B-Instruct-loom
- Checkpoint base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
