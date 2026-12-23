# loom-draft/LiquidAI-LFM2.5-VL-3B-loom

## Resumen

LiquidAI-LFM2.5-VL-3B-loom es un paquete de despliegue para la plataforma Loom (runtime de ROCm sobre GPUs AMD) que empaqueta el checkpoint GGUF ya existente de LiquidAI, `LiquidAI/LFM2.5-VL-3B-GGUF`, en concreto la cuantizacion `LFM2.5-VL-3B-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es una conversión generada automaticamente con la herramienta `loom-port` (sin LLM en el bucle) que produce programas `.loom` y una tarjeta `model.json` para servir el modelo con `loom-serve` o Lemonade.

El modelo subyacente es un modelo de 3.000 millones de parametros de LiquidAI con capacidad de vision-lenguaje (VL), distribuido bajo licencia MIT. Este repositorio concreto es relevante porque permite ejecutar el checkpoint en GPUs AMD (specificamente Strix Halo, gfx1151) mediante el stack Loom/hrx-system, una alternativa a llama.cpp en hardware AMD.

El repo ocupa 0,0 GB y tiene 76 descargas y 0 likes. Es un paquete en estado de borrador (draft runtime): los programas se generaron contra una revision concreta de ROCm/hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos, por lo que requiere compilar `loom-serve` desde el mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base LFM2.5-VL-3B) |
| Parametros totales | 3B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `weights.loom` (formato del paquete) |

Datos adicionales del paquete: `max_tokens` de salida 4.096 (preset), concurrencia de 1 peticion simultanea, API compatible con OpenAI en `/v1/chat/completions`.

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente no se detalla en la informacion disponible; el nombre indica un modelo de la familia LFM2.5-VL de LiquidAI con 3.000 millones de parametros y capacidad de vision-lenguaje. Este repositorio no contiene entrenamiento ni fine-tuning: es un artefacto de portabilidad generado por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`) a partir del GGUF `LFM2.5-VL-3B-Q4_K_M.gguf` (revision `6f730e9`).

Las innovaciones tecnicas del paquete son de runtime, no de modelo: generacion automatica de kernels/programas `.loom`, pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). No hay datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion via API OpenAI-style (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Tool calling: no determinado (`?` en la tarjeta).
- Razonamiento / modo thinking: no determinado (`?`).
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom en este paquete (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: desplegar el modelo con `loom-serve` y consumirlo via `/v1/chat/completions` para asistentes de texto en entornos donde no se dispone de GPU NVIDIA.
- Prototipado de aplicaciones con API compatible OpenAI: usar Lemonade o `loom-serve` como backend local para desarrollo de clientes de chat sin coste de API externa.
- Evaluacion de rendimiento en hardware AMD: comparar el paquete Loom frente a llama.cpp sobre el mismo GGUF (aunque las mediciones de este paquete aun no estan re-medidas en Strix Halo).
- Procesamiento de documentos de hasta 32k tokens: resumen o consulta sobre textos largos (1k-32k) en una unica peticion, dentro del limite de contexto.
- Generacion de respuestas con limite de 4.096 tokens: tareas de redaccion y Q&A de longitud media con control de salida.
- Integracion en pipelines de investigacion sobre runtimes alternativos: validar la generacion de programas `.loom` con `loom-port` y las gates de correctitud (`golden`, `kl`, `logits`, `sampling`) frente a la referencia de llama.cpp.
- Nota: el uso con imagenes no es posible en este paquete porque Loom no soporta entrada de imagen, aunque el modelo upstream si la tiene.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay numeros de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- VRAM estimada: no disponible (el checkpoint es Q4_K_M de 3B; no se publica cifra).
- GPU recomendadas: AMD Strix Halo (gfx1151). No se mencionan NVIDIA (A100, H100, RTX 4090).
- Cabe en GPU consumer: si, en Strix Halo (iGPU con memoria unificada), segun el proposito del paquete.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-VL-3B-loom`) y `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`). Requiere compilar `loom-serve` desde el commit de loom-port `85a695125d` porque las versiones publicadas no sirven estos programas.
- Latencia y throughput: no disponibles (no re-medidos).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-VL-3B-loom (este) | 3B | 32.768 | MIT | Paquete Loom (draft) | Solo texto en Loom; vision no soportada |
| LiquidAI/LFM2.5-VL-3B-GGUF (base) | 3B | no disponible | MIT | GGUF en HF | Modelo upstream con vision |
| llama.cpp (runtime de referencia) | — | — | — | Multiplataforma | Referencia de correctitud usada por Loom |
| Otros modelos 3B VL | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Paquete en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correctitud: todas las gates de correctitud estan "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo.
- Entrada de imagen no soportada por Loom en este paquete, pese a que el modelo upstream es vision-lenguaje.
- Tool calling, razonamiento/thinking y muestreo: estado no determinado.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens.
- Riesgo de alucinacion: no documentado en la informacion disponible; aplica el comportamiento estandar de modelos de 3B.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia MIT permite uso comercial, pero el estado draft del runtime limita el uso en produccion.
- El repo ocupa 0,0 GB en la informacion proporcionada, lo que puede indicar que los artefactos pesados no estan incluidos o no se contabilizan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-VL-3B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-VL-3B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de pantalla) y a la marca textil Loom, no al runtime Loom de ROCm/hrx-system; no se han usado como fuente de datos tecnicos.
