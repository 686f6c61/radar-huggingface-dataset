# loom-draft/LiquidAI-LFM2.5-VL-3B-loom

## Resumen

`loom-draft/LiquidAI-LFM2.5-VL-3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-VL-3B-GGUF`, en su variante Q4_K_M. El autor del paquete es `loom-draft`, y el modelo subyacente pertenece a LiquidAI. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce el GGUF original a un formato ejecutable por el runtime Loom sobre GPUs AMD (en concreto, Strix Halo / gfx1151).

Su relevancia es de infraestructura más que de modelado: permite servir un modelo de visión-lenguaje de 3B parámetros mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, sin depender de llama.cpp. El paquete se generó con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`.

Advertencia importante: se trata de un runtime en estado de borrador. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; además, la entrada de imagen no está soportada por Loom aunque el modelo original sí la tiene, y las mediciones de rendimiento y las puertas de corrección no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM2.5-VL-3B; arquitectura concreta no especificada en la informacion proporcionada) |
| Parametros totales | 3B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas Loom generados (`program/*.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo subyacente `LiquidAI/LFM2.5-VL-3B-GGUF` en la documentacion proporcionada. El nombre indica un modelo de vision-lenguaje de 3B parámetros de la familia LFM2.5 de LiquidAI, pero no se detallan capas, atencion, tokens de entrenamiento ni si hubo RLHF o DPO.

Lo que sí documenta la tarjeta es el proceso de generacion del paquete Loom: se parte del GGUF `LFM2.5-VL-3B-Q4_K_M.gguf` (revision `6f730e9`) y se generan programas `.loom` con `loom-port`, sin intervencion de un LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y `model.json` con bloqueo de ficheros fuente verificados por sha256. El runtime se compila contra ROCm/hrx-system con backports propios de loom-port.

## Capacidades

- Generacion de texto y conversacion multirronda mediante API compatible con OpenAI.
- Contexto de 32.768 tokens por peticion.
- Concurrencia: 1 peticion concurrente.
- Maximo de tokens de salida: 4.096 (preset `max_tokens`).
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.

## Casos de uso

- Servicio de chat de texto en GPUs AMD Strix Halo: el paquete expone `/v1/chat/completions` con contexto de 32k tokens, adecuado para asistentes conversacionales desplegados en hardware AMD Ryzen AI Max+ 395 sin pasar por llama.cpp.
- Integracion con Lemonade: `lemonade pull loom-draft/LiquidAI-LFM2.5-VL-3B-loom` permite incorporar el modelo a un entorno gestionado de servidores locales, util para prototipado rapido en estaciones de trabajo AMD.
- Evaluacion de la cadena de herramientas Loom: los ficheros `REPORT.md` e `info.json` y las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, etc.) sirven para validar la fidelidad numerica frente a llama.cpp antes de adoptar el runtime.
- Procesamiento de documentos largos de hasta 32k tokens: el contexto soportado permite tareas de resumen o extraccion sobre textos extensos, siempre que se acepte el limite de 4.096 tokens de salida.
- Desarrollo de aplicaciones con API OpenAI: al ser compatible con el esquema de OpenAI, se puede conectar a clientes y frameworks existentes cambiando solo la URL base.
- Banco de pruebas de portabilidad de GGUF: util para estudiar como se traduce un checkpoint GGUF a programas ejecutables y comparar su comportamiento con el runtime de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) no se han vuelto a medir, y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- VRAM estimada: no disponible. Con cuantizacion Q4_K_M y 3B parametros, el peso bruto ronda los 2 GB, pero la tarjeta no publica cifras de memoria.
- GPU recomendadas: no disponible; el paquete esta orientado a AMD con ROCm/hrx-system.
- Compatibilidad con GPU de consumo: no confirmada; el unico dispositivo mencionado es Strix Halo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilacion desde el commit de loom-port `40c6eb6cf9` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade.
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| `loom-draft/LiquidAI-LFM2.5-VL-3B-loom` | 3B | 32.768 | No soportada en Loom (si en el original) | MIT | Loom (programas `.loom`) |
| `LiquidAI/LFM2.5-VL-3B-GGUF` | 3B | no disponible | Si | MIT | GGUF (llama.cpp) |
| Alternativas de 3B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el propio checkpoint base en GGUF: el paquete Loom no modifica los pesos, pero anade un runtime alternativo y, por ahora, pierde la entrada de imagen.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- La entrada de imagen no esta soportada por Loom, aunque el modelo original es de vision-lenguaje; esto invalida los casos de uso multimodales.
- Tool calling, modo thinking y muestreo figuran como "no determinado"; no hay evidencia de que funcionen correctamente.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en produccion con carga real.
- Salida maxima de 4.096 tokens por peticion, inferior al contexto de entrada.
- Ninguna puerta de correccion tiene ejecucion registrada: no hay evidencia publicada de fidelidad frente a llama.cpp ni de comportamiento de los kernels.
- Rendimiento no medido en Strix Halo; no se puede estimar latencia ni throughput.
- Idiomas soportados no disponibles; no se puede asumir calidad multilingue.
- Licencia MIT del paquete; conviene verificar la licencia del modelo base antes de uso comercial.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-VL-3B-loom
- Checkpoint base GGUF: https://huggingface.co/LiquidAI/LFM2.5-VL-3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
