# johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-loom

## Resumen

Orcarouter-Inkling-2-Mini-abliterated-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Inkling-2-Mini-abliterated-UD-Q4_K_XL.gguf`, publicado por el usuario johnlockejrr. No se trata de un modelo entrenado desde cero, sino de un empaquetado optimizado para el runtime Loom sobre hardware AMD, concretamente una APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El modelo subyacente es una variante "abliterated" (sin rechazos por alineamiento) del modelo base Inkling-2-Mini, cuantizada en UD-Q4_K_XL.

La relevancia de este paquete es doble: por un lado, demuestra el funcionamiento del ecosistema Loom, un runtime alternativo a llama.cpp orientado a GPUs AMD vía ROCm; por otro, ofrece mediciones de rendimiento comparativas sobre el mismo GGUF y la misma máquina, con mejoras declaradas de hasta +112 % en decodificación de contexto corto y +889 % en prefill de documentos de 8k tokens frente a llama.cpp ROCm. Incorpora decodificación especulativa DFlash con profundidad 3 activada por defecto.

El modelo expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling, modo de razonamiento configurable y una ventana de contexto de 262.144 tokens por petición con 4 peticiones concurrentes. La licencia es MIT. No se dispone de información sobre el número de parámetros, la arquitectura interna del modelo base ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; el paquete es un runtime Loom sobre GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la documentación menciona "mixture-of-experts" en la metodología de roofline, pero sin cifras) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete sirve un preset fijo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como `.loom` + `model.json` |
| Libreria / runtime | loom (hrx-loom 0.3.0, hrx-system e2c41a7) |
| Modelo base | johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF |
| Hardware de referencia | AMD Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151) |
| Concurrencia | 4 peticiones simultáneas |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Inkling-2-Mini ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). La documentación del paquete Loom únicamente indica que el modelo es un "mixture-of-experts" (mencionado en la metodología de cálculo del roofline para 4 streams) y que se trata de una variante "abliterated", es decir, con el comportamiento de rechazo eliminado respecto al modelo original. El checkpoint servido es una cuantización UD-Q4_K_XL de tipo GGUF, sin modificaciones adicionales ("unmodified GGUF checkpoint").

La innovación técnica destacable no reside en el modelo sino en el runtime: Loom sirve el GGUF con un preset preconfigurado, decodificación especulativa DFlash (con el drafter `unsloth/Inkling-2-Mini-GGUF`), espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete incluye programas `.loom` generados mediante el flujo `loom-skills`. No se documentan detalles de atención (lineal, flash, etc.) ni de la plantilla de chat más allá de las etiquetas think y el parámetro `enable_thinking`.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento / modo thinking activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Control granular del esfuerzo de razonamiento mediante `reasoning_effort` con valores none, minimal, low, medium, high, xhigh y max (por defecto high).
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa DFlash integrada (profundidad 3) para acelerar la generación.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Concurrencia de 4 peticiones simultáneas con pool de memoria fijo.
- Ventana de contexto de 262.144 tokens por petición.
- Entrada de imagen: no determinada ("not determined" en la model card).
- Entrada/salida de audio: no determinada ("not determined" en la model card).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens por petición, el modelo puede mantener conversaciones multi-turno sobre documentos extensos (manuales, contratos, bases de código) sin truncar el contexto, algo útil en atención al cliente técnica o análisis documental.
- Despliegue en estaciones de trabajo AMD con GPU integrada: el paquete está optimizado para Strix Halo (gfx1151) y permite servir un LLM localmente en una APU sin GPU dedicada, útil para entornos de desarrollo sin acceso a la nube.
- Evaluación comparativa de runtimes: al incluir mediciones reproducibles frente a llama.cpp ROCm sobre el mismo GGUF y máquina, sirve como banco de pruebas para decidir el motor de inferencia en producción sobre hardware AMD.
- Procesamiento por lotes de documentos largos: el prefill de 2.205 tok/s en documentos de 8k tokens (frente a 223 tok/s de llama.cpp en la misma prueba) lo hace adecuado para pipelines de resumen o extracción sobre lotes de documentos medianos.
- Agentes con tool calling: la API OpenAI-style con `tools`/`tool_calls` y el modo de razonamiento configurable permiten integrarlo en flujos agénticos de varios pasos, ajustando `reasoning_effort` según la complejidad de la tarea.
- Prototipado de aplicaciones con razonamiento controlado: los siete niveles de `reasoning_effort` permiten equilibrar latencia y calidad en tareas de clasificación, extracción estructurada o generación de código, reduciendo el coste computacional en tareas simples.
- Servicio multiusuario ligero: con 4 peticiones concurrentes y 99,5 tok/s agregados en decodificación (medidos en la máquina de referencia), puede atender pequeños equipos de desarrollo en una única estación AMD.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del runtime (no benchmarks de calidad del modelo como MMLU o HumanEval). Se comparan Loom frente a llama.cpp ROCm `unsloth-llama.cpp/b13602` sobre el mismo GGUF, misma máquina y mismas prompts, con fecha 2026-11-25.

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,7 | 48,1 | +112 % | 98,5 | 49 % |
| Decode tok/s, contexto 2k | — | — | — | 93,8 | — |
| Decode tok/s, contexto 32k | — | — | — | 78,0 | — |
| Prefill tok/s, documento 1k | — | — | — | 9583,4 | — |
| Prefill tok/s, documento 2k | — | — | — | 9283,9 | — |
| Prefill tok/s, documento 8k | 223,0 | 2205,0 | +889 % | 8991,6 | 25 % |
| Prefill tok/s, documento 16k | — | — | — | 8642,8 | — |
| Prefill tok/s, documento 32k | — | — | — | 8020,5 | — |
| 4 streams, decode agregado tok/s | 44,0 | 99,5 | +126 % | 379,1 | 26 % |
| Tokens draftados aceptados | — | — | — | n/a | n/a |

Notas metodológicas: la fila de decodificación de un stream usa DFlash profundidad 3 en Loom y sin drafting en llama.cpp (no es la misma configuración en ambos motores); los 4 streams se ejecutan sin drafting en ambos. Los valores son la mediana de 1 sesión (4 streams: mediana de 4). Loom se cronometra desde el cliente y llama.cpp desde su servidor. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. El paquete está generado y validado para esta APU.
- VRAM estimada: no disponible. La documentación no indica el tamaño del GGUF ni el consumo de memoria del preset; el pool de memoria se reserva de forma fija con `--pool_backing=fixed`.
- GPU recomendadas: AMD Radeon 8060S (integrada en Ryzen AI Max+ 395) es la plataforma validada. No se documenta compatibilidad con otras GPU AMD o NVIDIA.
- GPU de consumo: no hay datos sobre RTX 4090, RTX 3090 u otras GPU de consumo. El runtime Loom está orientado a ROCm/AMD.
- Opciones de despliegue: `hrx-loom` (instalación vía `pipx install "hrx-loom[hf]==0.2.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` para servirlo. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este paquete concreto (el GGUF base sí podría usarse con llama.cpp, como muestra la comparativa).
- Latencia y throughput: decode de 48,1 tok/s en contexto corto y prefill de 2.205 tok/s en documentos de 8k tokens, medidos en la máquina de referencia con espera activa de GPU. En 4 streams concurrentes, 99,5 tok/s agregados.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada. La única comparación disponible es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm |
|---|---|---|
| Modelo servido | Mismo GGUF UD-Q4_K_XL | Mismo GGUF UD-Q4_K_XL |
| Decode (prompt corto) | 48,1 tok/s | 22,7 tok/s |
| Prefill 8k | 2.205 tok/s | 223 tok/s |
| 4 streams agregado | 99,5 tok/s | 44,0 tok/s |
| Drafting por defecto | DFlash profundidad 3 | No |
| API | OpenAI-style | Servidor llama.cpp |

Comparativa con otros modelos de la misma categoría: no disponible.

## Limitaciones y advertencias

- Variante "abliterated": el modelo base ha sido modificado para eliminar los rechazos por alineamiento, lo que implica un mayor riesgo de generar contenido inapropiado, dañino o sin las salvaguardas habituales. No es recomendable para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual ni de tasas de alucinación.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado en castellano u otros idiomas sin evaluación previa.
- Licencia MIT: permite uso comercial, pero el modelo subyacente (Inkling-2-Mini) y el drafter (`unsloth/Inkling-2-Mini-GGUF`) pueden tener condiciones propias que conviene verificar por separado.
- Rendimiento dependiente del hardware: las cifras están medidas exclusivamente en un Ryzen AI Max+ 395 con Pop!_OS 24.04; no hay datos para otras GPU, sistemas operativos o versiones de ROCm.
- Comparativa no homogénea: la fila de decodificación de un stream usa drafting en Loom y no en llama.cpp, por lo que el margen de +112 % no aísla el efecto del motor frente al del drafting.
- Concurrencia limitada a 4 peticiones simultáneas; para cargas mayores se desconoce el comportamiento.
- Entrada de imagen y audio: no determinadas; no asumir capacidades multimodales.
- Paquete con 0,0 GB de tamaño de repo reportado y solo 820 descargas y 1 like en el momento de la consulta: ecosistema pequeño y poca validación comunitaria.
- El modelo no se ha entrenado ni evaluado específicamente para tareas críticas (médicas, legales, financieras); requiere supervisión humana en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-loom
- Checkpoint GGUF base: https://huggingface.co/johnlockejrr/orcarouter-Inkling-2-Mini-abliterated-GGUF
- Drafter para decodificación especulativa: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
