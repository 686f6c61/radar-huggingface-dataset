# loom-draft/unsloth-Ornith-1.0-9B-loom

## Resumen

Ornith-1.0-9B (UD-Q4_K_XL) para AMD Loom es un paquete de despliegue en formato `.loom` que empaqueta el checkpoint GGUF no modificado `Ornith-1.0-9B-UD-Q4_K_XL.gguf` de Unsloth, generado con la herramienta loom-port (sin LLM en el bucle) y publicado por el usuario loom-draft. No es un modelo nuevo ni un fine-tuning: es una conversión del GGUF original a programas Loom y una tarjeta `model.json` para ejecutarlo sobre el runtime ROCm/hrx-system, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El modelo subyacente es un multimodal de 9.000 millones de parámetros con pipeline `image-text-to-text`, licencia MIT y una ventana de contexto de 40.960 tokens por petición según la configuración del paquete. Su relevancia es de infraestructura más que de investigación: demuestra que un checkpoint GGUF de un modelo multimodal puede servirse con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD mediante Loom, una alternativa a llama.cpp en ese ecosistema.

Advertencia importante: se trata de un runtime en borrador. Los programas se generaron contra una revisión concreta de ROCm/hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos; además, las mediciones de rendimiento y las puertas de corrección de Strix Halo aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal `image-text-to-text`; el paquete no detalla la arquitectura interna) |
| Parametros totales | 9B (según el nombre del checkpoint `Ornith-1.0-9B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete Loom es una conversión de ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en el origen (`Ornith-1.0-9B-UD-Q4_K_XL.gguf`); empaquetado como programas `.loom` y `weights.loom` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream sí la tiene) |
| Tool calling | no determinado |
| Modo razonamiento / thinking | no determinado |
| Decodificación especulativa | no aplicable |
| Entrada/salida de audio | no aplicable |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Ornith-1.0-9B: solo se sabe que es un modelo de 9B con pipeline `image-text-to-text` y que el checkpoint publicado por Unsloth está en GGUF con cuantización dinámica UD-Q4_K_XL. No hay datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO.

Lo que sí documenta la tarjeta es la capa de despliegue: loom-port genera, a partir del GGUF sin modificar, kernels y programas Loom compilados contra ROCm/hrx-system. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencias de gates, y `REPORT.md` con la metodología. El servidor `loom-serve` expone una API compatible con OpenAI y permite ajustes como `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Capacidad multimodal de imagen en el modelo upstream (pipeline `image-text-to-text`), pero **no soportada** en este paquete Loom.
- Tool calling: no determinado en la tarjeta.
- Modo razonamiento / thinking: no determinado.
- Decodificación especulativa: no aplicable en este paquete.
- Audio: no aplicable.
- Capacidades multilingües: no disponibles (no se listan idiomas).
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado; existe una puerta de corrección `sampling` definida pero sin medición registrada.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente conversacional local sobre GPU AMD: desplegar el modelo con `loom-serve` o Lemonade y exponer un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o expedientes que no caben en modelos con contexto de 8k o 16k.
- Evaluación de la pila Loom sobre Strix Halo: usar este paquete como banco de pruebas para comparar latencia, throughput y corrección frente a llama.cpp en la misma GPU (gfx1151), una vez se publiquen las mediciones pendientes.
- Prototipado de agentes y tool calling: la puerta `agent` y `agent_think_off` están definidas para validar bucles multi-turno con llamadas a herramientas, aunque el estado actual es "no determinado"; es un caso a explorar cuando se complete la evidencia.
- Generación de código y texto técnico en estaciones de trabajo con Ryzen AI Max+ 395: el modelo de 9B en Q4_K_XL cabe en la memoria unificada de Strix Halo y permite asistencia de código sin depender de la nube.
- Chat de atención al cliente con contexto largo: 40.960 tokens permiten arrastrar historial de conversación e información de producto en una sola petición, con la limitación de una única petición concurrente.
- Integración en pipelines de CI/CD o herramientas internas: al exponer una API OpenAI-compatible, se puede sustituir un endpoint remoto por uno local en scripts de documentación, revisión de textos o generación de changelogs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) **no se han vuelto a medir**, y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia del checkpoint, un modelo de 9B en Q4_K_XL ocupa aproximadamente 5-6 GB de pesos, pero el paquete no publica el consumo real de memoria del runtime Loom.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395. El runtime es ROCm/hrx-system, por lo que no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es un APU con memoria unificada; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que la versión 0.3.0 publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `bbb57cca9bfc4f265a3c8a32208d6b870b5eb941` de loom-port con Bazel) y Lemonade (`lemonade pull loom-draft/unsloth-Ornith-1.0-9B-loom`), con la misma advertencia de compatibilidad.
- Latencia y throughput: no disponibles; las mediciones están pendientes de repetir.
- Ajustes relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa y `--pool_backing=fixed` para reserva fija de memoria.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.0-9B (paquete Loom, este) | 9B | 40.960 tokens | `.loom` sobre ROCm/hrx-system | MIT | Runtime en borrador; sin mediciones publicadas; sin visión en Loom |
| Ornith-1.0-9B-GGUF (Unsloth) | 9B | no disponible | GGUF (llama.cpp y derivados) | MIT | Checkpoint de origen; soporta imagen según el pipeline upstream |
| Alternativas de 9B en GGUF (p. ej. familias Qwen/Llama de 8-9B) | ~8-9B | variable, típicamente 32k-128k | GGUF | variable | No hay datos comparativos en la información proporcionada |

No se dispone de benchmarks ni de comparativas publicadas en la información disponible para establecer diferencias de rendimiento con modelos de la misma categoría. La comparación relevante aquí es de formato y runtime: este paquete es una reempaquetado del GGUF de Unsloth para Loom, por lo que su calidad de salida depende del checkpoint original, no del empaquetado.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra ROCm/hrx-system `4804a0259e` con backports de loom-port; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavía. Es necesario compilar `loom-serve` desde el commit indicado.
- Sin mediciones: todas las puertas de corrección y las cifras de rendimiento en Strix Halo están marcadas como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Sin visión: aunque el modelo upstream acepta imagen, Loom no la soporta en este paquete.
- Tool calling y modo razonamiento sin determinar: no se ha verificado su funcionamiento.
- Concurrencia limitada a 1 petición: no es adecuado para servir a varios usuarios simultáneos sin escalado horizontal.
- Salida máxima de 4.096 tokens por petición, inferior al contexto total de 40.960.
- Idiomas no declarados: no se puede asumir un buen rendimiento multilingüe sin evaluarlo.
- Riesgo de alucinación: no hay datos específicos del modelo; aplican las precauciones habituales de un modelo de 9B cuantizado a 4 bits.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones del checkpoint de origen y de las dependencias de ROCm/hrx-system.
- Hardware restringido: orientado a AMD Strix Halo (gfx1151); no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Repositorio con 3 descargas y 0 likes: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Página en Hugging Face: https://huggingface.co/loom-draft/unsloth-Ornith-1.0-9B-loom
- Checkpoint de origen (Unsloth): https://huggingface.co/unsloth/Ornith-1.0-9B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
