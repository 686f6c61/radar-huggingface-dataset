# loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom

## Resumen

LiquidAI-LFM2.5-1.2B-Thinking-loom es un paquete de despliegue para AMD Loom (`.loom` y `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-1.2B-Thinking-GGUF`, concretamente el fichero `LFM2.5-1.2B-Thinking-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es un empaquetado de inferencia producido con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el modelo base en GPUs AMD mediante el runtime `hrx-system`/`loom-serve`.

El modelo subyacente es LFM2.5-1.2B-Thinking, un modelo de 1.200 millones de parámetros de LiquidAI con modo de razonamiento ("thinking"). El paquete está orientado a hardware AMD, en particular Strix Halo (gfx1151), y expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por petición y un máximo de 4.096 tokens de salida. Su relevancia es de nicho: permite ejecutar el checkpoint en el ecosistema Loom/ROCm, aunque el propio autor lo marca como runtime en borrador y las mediciones de rendimiento y corrección aún no se han vuelto a realizar.

La ficha describe tanto el paquete de despliegue como las características conocidas del modelo base, indicando explícitamente qué datos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de LiquidAI; no se detalla en la información proporcionada) |
| Parametros totales | 1.200 millones (según el nombre del checkpoint, 1.2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (según la tabla de características del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye pesos en formato Loom (`weights.loom`) derivados de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas/weights Loom (`program/*.loom`, `weights.loom`) |
| Tamano del paquete | no disponible |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD (amdgpu), probado/orientado a Strix Halo gfx1151 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni del proceso de entrenamiento del modelo base en la documentación proporcionada. El paquete Loom no modifica el checkpoint: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF `LFM2.5-1.2B-Thinking-Q4_K_M.gguf` (revisión `b719458` de `LiquidAI/LFM2.5-1.2B-Thinking-GGUF`), y `loom-fetch` verifica los ficheros fuente por sha256.

Sí se detalla la infraestructura de ejecución: los programas se generaron con `loom-port` en el commit `40c6eb6cf9`, compilados contra `ROCm/hrx-system` en el commit `4804a0259e` con backports del runtime. El autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, y que hasta que exista una release con esa revisión hay que compilar `loom-serve` desde el mismo commit de `loom-port`. El servidor se lanza con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (memoria del pool reservada por adelantado en lugar de crecimiento elástico).

## Capacidades

- Generación de texto en modo chat mediante API compatible con OpenAI.
- Modo de razonamiento ("thinking") presente en el modelo base por su nombre; el paquete marca esta capacidad como "no determinada" (`?`), es decir, no verificada en esta integración.
- Tool calling / function calling: marcado como "no determinado" en la tabla de características del paquete.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): marcado como "no determinado".
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de LFM2.5-1.2B-Thinking en GPUs AMD: el paquete permite lanzar el checkpoint Q4_K_M en `amdgpu` con `loom-serve` y consumirlo con un cliente OpenAI estándar, útil para equipos que quieran probar el modelo en hardware ROCm sin pasar por llama.cpp.
- Prototipado de asistentes conversacionales ligeros: con 40.960 tokens de contexto por petición y un modelo de 1,2B en Q4_K_M, encaja en escenarios de chat de un solo usuario con documentos de hasta decenas de miles de tokens.
- Pruebas de integración de la API OpenAI: el endpoint `/v1/chat/completions` permite sustituir un backend existente por este servidor para validar pipelines de cliente (curl, SDKs) sin cambiar el contrato de la API.
- Desarrollo de herramientas del ecosistema Loom: el paquete sirve como caso de prueba para `loom-fetch`, `loom-serve` y las compuertas de corrección (`loom-benchmark`), ya que el autor documenta el esquema de gates y el proceso de medición.
- Experimentación con modelos de razonamiento pequeños en local: el modelo base "Thinking" de 1,2B es adecuado para estudiar el comportamiento de cadenas de razonamiento en un tamaño que cabe en memoria de GPU de consumo, siempre que se valide el soporte de thinking en el runtime.
- Referencia para empaquetado de modelos: el repositorio documenta el formato `model.json`, `model.json.lock`, `info.json` y `REPORT.md`, útil como plantilla para generar paquetes Loom de otros GGUF con `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las compuertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 1,2B en Q4_K_M, el peso ronda el orden de 1 GB, pero el paquete no publica cifras de memoria del pool.
- GPU recomendadas: el paquete está orientado a AMD con `amdgpu`; el autor menciona Strix Halo (gfx1151, Ryzen AI Max+ 395) como plataforma de referencia, aunque sin mediciones registradas.
- GPU de consumo: no hay confirmación en la información proporcionada; el soporte depende de que la GPU sea compatible con el runtime `hrx-system`/ROCm usado.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `40c6eb6c` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom`), con la advertencia de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete ni del modelo base en la información proporcionada, por lo que no es posible una comparativa cuantitativa fiable. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-1.2B-Thinking-loom (este paquete) | 1,2B | 40.960 tokens | MIT | Loom (`.loom`, `weights.loom`) sobre GGUF Q4_K_M | Runtime en borrador; sin mediciones |
| LiquidAI/LFM2.5-1.2B-Thinking-GGUF (modelo base) | 1,2B | no disponible | MIT | GGUF | Checkpoint de origen, sin modificar |
| Alternativas de ~1,2B en GGUF | no disponible | no disponible | no disponible | GGUF | No se aportan datos comparativos |

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`; las releases publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de corrección: todas las compuertas (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) aparecen como "not yet re-measured"; el autor indica que una compuerta sin ejecución registrada no muestra evidencia.
- Rendimiento sin medir en Strix Halo (gfx1151).
- Capacidades sin determinar en este paquete: tool calling, reasoning/thinking y sampling figuran como "no determinado".
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en producción con múltiples usuarios.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- El ajuste `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU en vuelo.
- Sesgos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del runtime `hrx-system` por separado.
- El paquete no modifica el checkpoint; cualquier limitación del modelo base LFM2.5-1.2B-Thinking se hereda.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-GGUF
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Herramienta `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
