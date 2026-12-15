# loom-draft/MaziyarPanahi-gemma-3-12b-it-loom

## Resumen
`loom-draft/MaziyarPanahi-gemma-3-12b-it-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-3-12b-it.Q4_K_M.gguf` de MaziyarPanahi, derivado de Gemma 3 12B Instruct de Google. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una conversión del GGUF a programas `.loom` y una tarjeta `model.json`, generada automáticamente con `loom-port` (sin LLM en el bucle) para su ejecución en GPUs AMD, en particular Strix Halo (gfx1151).

El interés del paquete es de infraestructura: permite servir Gemma 3 12B Instruct cuantizado en Q4_K_M sobre hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición y 4.096 tokens máximos de salida. Es un runtime en estado de borrador (draft): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

La ficha es relevante para desarrolladores que evalúan alternativas de inferencia local en GPUs AMD y quieren saber qué ofrece este paquete frente a llama.cpp u otras rutas de despliegue, y qué limitaciones tiene hoy (sin tool calling, sin visión, sin decodificación especulativa y con las puertas de corrección aún sin remedir en Strix Halo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 3 12B Instruct; no se detalla en la información disponible) |
| Parametros totales | 12B (según el nombre del modelo base `gemma-3-12b-it`) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT (según la model card del paquete) |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `MaziyarPanahi/gemma-3-12b-it-GGUF` @ `0e7c92b` |

## Arquitectura y entrenamiento
El paquete no entrena ni modifica el modelo: toma el checkpoint GGUF `gemma-3-12b-it.Q4_K_M.gguf` de `MaziyarPanahi/gemma-3-12b-it-GGUF` (revisión `0e7c92b`) y lo compila a programas Loom mediante `loom-port` en el commit `40c6eb6cf9`, construido contra ROCm/hrx-system `4804a0259e` con backports del runtime. La generación es puramente mecánica (el generador solo, sin LLM en el bucle), por lo que la arquitectura subyacente es la de Gemma 3 12B Instruct: un transformer de 12.000 millones de parámetros en cuantización Q4_K_M.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la documentación proporcionada; corresponden al modelo base de Google y no se detallan aquí. Tampoco se documentan innovaciones técnicas propias del paquete más allá del propio runtime Loom: ejecución en GPUs AMD con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificación especulativa soportada.

## Capacidades
- Generación de texto y conversación multi-turno mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por petición, apto para documentos largos.
- Salida máxima de 4.096 tokens por respuesta.
- Concurrencia de 1 petición simultánea.
- Tool calling: no aplicable en este paquete.
- Razonamiento / modo thinking: no aplicable en este paquete.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado no determinado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Servicio de chat local en GPUs AMD: desplegar Gemma 3 12B Instruct cuantizado en Q4_K_M sobre Strix Halo y exponer un endpoint `/v1/chat/completions` compatible con OpenAI para integrarlo con clientes existentes sin reescribir código.
- Asistente de documentación con contexto largo: aprovechar la ventana de 40.960 tokens para resumir o responder preguntas sobre documentos extensos en una sola petición, con salidas de hasta 4.096 tokens.
- Prototipado de aplicaciones de IA en hardware AMD: usar el paquete como banco de pruebas para validar el runtime Loom frente a llama.cpp antes de adoptarlo en producción, dado su carácter de borrador.
- Evaluación comparativa de runtimes: ejecutar las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) sobre Strix Halo para medir la fidelidad numérica de Loom frente a la referencia de llama.cpp.
- Generación de texto offline en equipos con Ryzen AI Max+ 395: servir un modelo de 12B en cuantización Q4_K_M sin depender de GPUs NVIDIA ni de servicios en la nube.
- Integración en pipelines de desarrollo con Lemonade: una vez que una versión publicada de hrx-loom incluya el commit necesario, usar `lemonade pull` para distribuir el paquete en entornos de desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han vuelto a medir todavía", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay comparativa de rendimiento frente a llama.cpp para este paquete.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 12B, pero la model card no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según las etiquetas y la sección de rendimiento.
- GPU recomendadas: no disponible (el paquete está orientado a AMD/ROCm, no a NVIDIA).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con Bazel) y Lemonade (`lemonade pull`), con la advertencia de que hrx-loom 0.3.0 publicado aún no puede servir estos programas.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-gemma-3-12b-it-loom` | 12B | 40.960 tokens | Loom (`.loom`, `weights.loom`) | MIT | Borrador, requiere `loom-serve` del commit `40c6eb6cf9` |
| `MaziyarPanahi/gemma-3-12b-it-GGUF` | 12B | no disponible | GGUF (Q4_K_M) | no disponible | Checkpoint de origen |
| Gemma 3 12B Instruct (Google) | 12B | no disponible | safetensors / GGUF | no disponible | Modelo original, con visión |

No se dispone de datos de rendimiento de ninguno de los tres en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, formato, licencia y disponibilidad.

## Limitaciones y advertencias
- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin tool calling, sin modo thinking y sin decodificación especulativa en este paquete.
- Sin soporte de entrada de imagen en Loom, aunque el modelo Gemma 3 original sí la tiene.
- Concurrencia limitada a 1 petición simultánea.
- Estado del muestreo (temperature, top_k, seed, penalizaciones) no determinado.
- Todas las puertas de corrección están sin remedir en Strix Halo: no hay evidencia publicada de fidelidad numérica frente a llama.cpp.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no se detalla en la información proporcionada; conviene verificar las condiciones de uso comercial de Gemma 3 antes de producción.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; son los propios de Gemma 3 12B Instruct y no se documentan aquí.
- Idiomas soportados: no disponibles.
- Tamaño del repositorio: 0,0 GB según los metadatos, lo que no refleja el contenido real del paquete.

## Enlaces
- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-gemma-3-12b-it-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/gemma-3-12b-it-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
