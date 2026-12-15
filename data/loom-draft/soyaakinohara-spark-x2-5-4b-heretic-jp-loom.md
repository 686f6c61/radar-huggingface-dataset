# loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom

## Resumen

`loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf`, en su variante cuantizada Q4_K_M. El modelo subyacente es un transformer de 4.000 millones de parámetros orientado a japonés, publicado originalmente por el usuario `soyaakinohara` bajo licencia MIT.

El paquete no modifica los pesos: traduce el GGUF a programas Loom que `loom-serve` ejecuta sobre GPUs AMD mediante la pila ROCm/hrx-system, con especial atención a la APU Ryzen AI Max+ 395 («Strix Halo», gfx1151). Es relevante porque demuestra una vía alternativa a llama.cpp para servir modelos GGUF en hardware AMD integrado, aunque se trata de un runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden ejecutarlo sin compilar desde un commit concreto.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una sola petición concurrente. No hay mediciones de rendimiento ni evidencias de las puertas de corrección registradas para Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del nombre y del formato GGUF; no detallada en la información disponible) |
| Parametros totales | 4B (según el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible (el sufijo `-jp` sugiere japonés, sin confirmación en la ficha) |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones como decodificación especulativa o atención lineal. El nombre `Spark-X2.5-4B-Heretic-jp` apunta a un transformer de 4.000 millones de parámetros con especialización en japonés, pero estos extremos no están confirmados en la documentación proporcionada.

Lo que sí documenta el paquete es la capa de ejecución: `loom-port` (commit `40c6eb6cf9`) genera programas Loom a partir del GGUF sin intervención de un LLM en el bucle, compilados contra ROCm/hrx-system (`4804a0259e`) con backports de runtime. El paquete incluye `model.json` con hashes sha256 de los ficheros de origen, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de las puertas, y `REPORT.md` con la metodología. La tarjeta declara el esquema `loom-card/3`.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos en una sola llamada.
- Límite de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Concurrencia de una única petición simultánea.
- Tool calling: estado «no determinado» en la tarjeta; no hay evidencia registrada.
- Razonamiento o modo thinking: estado «no determinado»; el campo de esfuerzo de razonamiento figura como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen y entrada/salida de audio: no aplicables.
- Muestreo (temperature, top_k, seed, penalizaciones): estado «no determinado».

## Casos de uso

- Asistente conversacional en japonés sobre hardware AMD integrado: el paquete está pensado para ejecutarse en una APU Strix Halo con `loom-serve`, de modo que un equipo de sobremesa sin GPU discreta pueda servir un chat de 4B con 40.960 tokens de contexto.
- Procesamiento de documentos largos en una sola pasada: la ventana de 40.960 tokens permite resumir o extraer información de informes extensos sin troceado, siempre que la salida quepa en 4.096 tokens.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) diseñadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; es un caso de uso de ingeniería de runtime más que de aplicación final.
- Prototipado de servicios compatibles con OpenAI en local: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores propios.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom` está documentado para gestores de modelos locales, útil en entornos de desarrollo que ya usan Lemonade.
- Pruebas de regresión de kernels generados: las puertas `kernel_tests` comparan los kernels generados contra implementaciones de referencia, lo que sirve para validar cambios en `loom-port` antes de publicar paquetes.
- Despliegue en un único hilo de inferencia para demos y pruebas internas: con concurrencia 1 y sin datos de throughput, encaja en escenarios de un solo usuario, no en servicios con tráfico concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) «no se han vuelto a medir» y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin ejecución registrada. Tampoco hay comparativa de rendimiento frente a llama.cpp para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Un modelo de 4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, pero la tarjeta no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) mediante `--device=amdgpu://`. No se documentan otras GPU.
- GPU consumer: no se confirma compatibilidad con GPU NVIDIA ni con GPU AMD discretas; el runtime es específico de ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade. La tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía: hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecución recomendadas en la tarjeta: `--pool_backing=fixed` (reserva el pool de memoria por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo).
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, y no se han encontrado referencias externas al modelo base `Spark-X2.5-4B-Heretic-jp` en la búsqueda web (los resultados obtenidos corresponden a productos homónimos sin relación: Loom de grabación de vídeo y la marca de ropa Loom).

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Heretic-jp-loom (este) | 4B | 40.960 tokens | MIT | Loom (.loom) | Runtime en borrador, solo AMD Strix Halo documentado |
| Spark-X2.5-4B-Heretic-jp-gguf (base) | 4B | No disponible | MIT | GGUF Q4_K_M | Checkpoint de origen, ejecutable con llama.cpp |
| Alternativas de 4B | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ausencia total de evidencias de corrección: ninguna de las doce puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecución registrada para Strix Halo, por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados para este paquete.
- Concurrencia limitada a una petición simultánea, lo que impide su uso en servicios con varios usuarios concurrentes.
- Tool calling, razonamiento y muestreo figuran como «no determinado»: no deben asumirse en producción sin verificación previa.
- Idiomas no declarados en la ficha de Hugging Face; el sufijo `-jp` sugiere japonés, pero no hay confirmación ni evaluación multilingüe.
- Riesgo de alucinación y sesgos: no hay información específica sobre el modelo base; al tratarse de un modelo de 4B, la precisión en tareas de razonamiento y conocimiento factual será limitada en comparación con modelos de mayor tamaño.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar la licencia del checkpoint de origen (`soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf`), que la tarjeta declara también MIT.
- Dependencia de hardware muy concreta: la documentación solo cubre AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom
- Checkpoint base: https://huggingface.co/soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf (revisión `f01809e`)
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
