# loom-draft/unsloth-Qwen3.5-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-27B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `Qwen3.5-27B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-27B-GGUF` en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervención de un LLM en el bucle. El objetivo es ejecutar Qwen3.5-27B en GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a través de la pila ROCm/hrx-system.

El interés del paquete es de infraestructura más que de modelado: ofrece una ruta de servicio compatible con la API de OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una concurrencia de una sola petición. Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección en Strix Halo están pendientes de volver a medirse.

La relevancia actual es acotada pero concreta: permite evaluar el modelo base Qwen3.5-27B en cuantización UD-Q4_K_XL sobre hardware AMD de consumo con memoria unificada, aunque el paquete no aporta todavía evidencia publicada de corrección ni de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.5-27B; el paquete no la describe) |
| Parametros totales | 27B (segun el nombre del checkpoint base; no confirmado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base: el paquete declara `base_model: unsloth/Qwen3.5-27B-GGUF` y no incluye detalles sobre tipo de transformer, número de capas, atención, datos de entrenamiento, número de tokens vistos ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación técnica del modelo en sí.

Lo que sí se documenta es la capa de ejecución: `loom-port` (commit `bbb57cca9b`) genera programas `.loom` a partir del GGUF, construidos contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de mediciones, comandos y versiones. El esquema de tarjeta es `loom-card/3`. No se menciona decodificación especulativa (marcada como "not applicable") ni effort de razonamiento (también "not applicable").

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y máximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed y penalizaciones): estado "not determined".
- Multilingüismo: no disponible.

## Casos de uso

- Servicio de chat local en Strix Halo: desplegar el paquete con `loom-serve` o Lemonade y exponer un endpoint compatible con OpenAI para un asistente de texto en una máquina con Ryzen AI Max+ 395, aprovechando la memoria unificada del APU para cargar el GGUF Q4_K_XL.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite pasar informes, contratos o ficheros de código extensos en una sola petición, siempre que la salida se mantenga por debajo de 4.096 tokens.
- Evaluación de la pila Loom frente a llama.cpp: usar las puertas de corrección (`golden`, `compare`, `kl`, `sampling`) para comparar la salida greedy y las probabilidades del siguiente token contra la referencia de llama.cpp sobre el mismo GGUF.
- Integración en pipelines internos con clientes OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un SDK existente al endpoint local sin reescribir el cliente, útil para prototipos y pruebas de integración.
- Banco de pruebas de cuantización: comparar la variante UD-Q4_K_XL con otras cuantizaciones del mismo checkpoint base para medir el impacto en calidad y en memoria en GPUs AMD.
- Uso como base para portar otros GGUF a Loom: el paquete sirve de referencia reproducible (`model.json`, `REPORT.md`, versiones fijadas) para generar y validar nuevos paquetes con `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint es de 27B en cuantización UD-Q4_K_XL (4 bits), lo que sitúa el peso en el orden de decenas de GB, pero la tarjeta no publica una cifra medida.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU de consumo NVIDIA: no documentada; el paquete está generado para el runtime AMD Loom sobre ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (pipx `hrx-loom[hf]==0.3.0`) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-27B-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `bbb57cca9b` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parámetros de ejecución recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-27B-loom | 27B (segun nombre del checkpoint base) | 40.960 tokens | Sin mediciones publicadas | MIT | Paquete `.loom` en Hugging Face; requiere runtime en borrador |
| unsloth/Qwen3.5-27B-GGUF (checkpoint base) | 27B (segun nombre) | no disponible | no disponible | no disponible en la informacion proporcionada | GGUF en Hugging Face; ejecutable con llama.cpp |
| Otras cuantizaciones del mismo checkpoint | 27B (segun nombre) | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con alternativas de otros desarrolladores; la única comparación documentada es frente a llama.cpp como referencia de corrección, sin resultados registrados todavía.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven el paquete; hay que compilar `loom-serve` desde un commit concreto.
- Sin evidencia de corrección: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) están sin re-medir en Strix Halo.
- Sin datos de rendimiento ni de latencia en el hardware objetivo.
- Tool calling y modo de razonamiento sin determinar; no apto para flujos de agentes en producción sin validación previa.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición simultánea.
- Máximo de 4.096 tokens de salida por petición, lo que restringe respuestas largas.
- Idiomas soportados no documentados.
- Licencia MIT declarada en la tarjeta; conviene verificar las condiciones del checkpoint base y de los componentes de runtime antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un empaquetado sin fine-tuning, hereda el comportamiento del checkpoint base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-27B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Repositorio de loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
