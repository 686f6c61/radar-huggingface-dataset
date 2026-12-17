# loom-draft/turintech-Qwen3.5-2B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-2B-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `turintech/Qwen3.5-2B-Artemis-GGUF`, en concreto de la cuantizacion `Qwen3.5-2B-Artemis-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` dentro del ecosistema Loom, orientado a ejecutar modelos en GPUs AMD, y esta etiquetado para el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

No es un modelo nuevo ni un fine-tuning adicional: es un artefacto de portabilidad que traduce un checkpoint Qwen3.5 de 2.000 millones de parametros a un runtime propio (`hrx-loom` / `loom-serve`) con API compatible con OpenAI. Su relevancia es acotada pero practica: permite servir el modelo en hardware AMD sin depender de llama.cpp, con una ventana de contexto declarada de 40.960 tokens por peticion y un limite de 4.096 tokens de salida.

El paquete se publica como borrador: el runtime que lo ejecuta corresponde a un commit concreto de `loom-port` (`c78994a957`) y no funciona aun con la version publicada `hrx-loom 0.3.0` ni con Lemonade. Ademas, el repositorio ocupa 0,0 GB y no tiene descargas ni likes, lo que sugiere un estado muy temprano de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.5-2B; familia transformer, detalle no especificado) |
| Parametros totales | 2B (segun nombre del checkpoint base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Repo | 0,0 GB, 0 descargas, 0 likes |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al checkpoint `turintech/Qwen3.5-2B-Artemis-GGUF`, un modelo de 2.000 millones de parametros de la familia Qwen3.5 en su variante "Artemis", cuantizado en Q4_K_M. La model card de este paquete no documenta detalles de arquitectura, numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO; toda esa informacion pertenece al modelo base y no se reproduce aqui.

La innovacion tecnica del paquete es de infraestructura, no de modelado: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir del GGUF sin intervencion de un LLM en el bucle, y los ejecuta sobre `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. El rendimiento declarado usa `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, con consumo de CPU) y `--pool_backing=fixed` (pool de memoria comprometido por adelantado en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional mediante endpoint compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos o historiales extensos.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI, de modo que cualquier cliente compatible (SDK de OpenAI, interfaces tipo chat) puede conectarse sin cambios de codigo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir contratos, informes o expedientes completos en una sola peticion, sin trocear el texto.
- Prototipado de aplicaciones sobre GPU AMD: util para desarrolladores que quieran validar flujos de inferencia en hardware Strix Halo sin montar llama.cpp ni CUDA.
- Evaluacion comparativa de runtimes: el paquete incluye una bateria de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `agent`) pensada para medir paridad frente a llama.cpp, lo que lo hace util como banco de pruebas de `hrx-loom`.
- Generacion de texto en entornos de baja concurrencia: al soportar 1 peticion simultanea, encaja en escenarios de un solo usuario o de cola secuencial (asistentes personales, herramientas CLI, scripts batch).
- Integracion en pipelines de desarrollo con requisitos de licencia permisiva: al ser MIT, puede embeberse en productos internos o comerciales sin restricciones de copyleft.
- Experimentacion con cuantizacion Q4_K_M en hardware de consumo: permite medir calidad y velocidad de un modelo de 2B cuantizado a 4 bits en un SoC con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir todavia", y que todos los gates de correccion figuran como "not yet re-measured". Tampoco hay datos de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del checkpoint (2B en Q4_K_M) es esperable un consumo del orden de 1,5-2 GB de pesos, pero la model card no lo confirma.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el paquete esta generado contra `ROCm/hrx-system` y el dispositivo se selecciona como `amdgpu://`.
- Opciones de despliegue:
  - `loom-serve` (build desde el commit `c78994a957` de `loom-port` con Bazel; la version publicada `hrx-loom 0.3.0` no sirve estos programas).
  - Lemonade (`lemonade pull loom-draft/turintech-Qwen3.5-2B-Artemis-loom`), aunque la model card advierte de que Lemonade todavia no puede servirlos.
  - `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: no disponibles; las mediciones de rendimiento estan pendientes de repetir.
- Nota de configuracion: el rendimiento declarado usa `completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/turintech-Qwen3.5-2B-Artemis-loom` | 2B (Q4_K_M) | 40.960 tokens | Paquete Loom (`.loom`) | MIT | Borrador, sin mediciones |
| `turintech/Qwen3.5-2B-Artemis-GGUF` | 2B (Q4_K_M) | no disponible | GGUF | MIT (heredada) | Checkpoint de origen |
| Qwen3.5-2B (upstream) | 2B | no disponible | safetensors/GGUF | no disponible | Modelo base de la familia |

La comparativa se limita al propio linaje del modelo: este paquete es un envoltorio de ejecucion del checkpoint `turintech/Qwen3.5-2B-Artemis-GGUF`, no una variante con pesos distintos. No se dispone de datos de rendimiento para comparar contra alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen del commit `c78994a957` de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit; `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay garantia documentada de paridad con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Sin soporte de imagen en Loom, aunque el modelo upstream si lo tenga.
- Tool calling y modo thinking sin determinar: no se puede asumir su funcionamiento en produccion.
- Salida limitada a 4.096 tokens, lo que restringe respuestas muy largas aunque el contexto de entrada sea de 40.960.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion: inherente a un modelo de 2B; no hay evaluaciones publicadas en este paquete.
- Sesgos conocidos: no disponibles.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint base y de los componentes de runtime (`hrx-loom`, `loom-port`) por separado.
- Repositorio vacio en apariencia (0,0 GB, 0 descargas): posible publicacion incompleta o en curso.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-2B-Artemis-loom
- Modelo base (GGUF): https://huggingface.co/turintech/Qwen3.5-2B-Artemis-GGUF
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
