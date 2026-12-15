# loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom

## Resumen

OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario `loom-draft` a partir del checkpoint GGUF `Ornith-1.5-9B-OBLITERATED-Q4_K_M.gguf` del modelo base `OBLITERATUS/Ornith-1.5-9B-OBLITERATED`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una conversión de formato orientada a ejecutar el GGUF original sobre GPUs AMD mediante el runtime `loom-serve` (ecosistema ROCm/hrx-system), con soporte para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se generó con la herramienta `loom-port` (commit `40c6eb6cf9`) sin intervención de un LLM en el bucle, y expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es acotada: se trata de un runtime en estado de borrador que todavía no puede servirse con la versión publicada de `hrx-loom` 0.3.0 ni con Lemonade sin compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

El modelo subyacente es de 9B parámetros según el nombre del checkpoint, cuantizado en Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por petición y un máximo de 4.096 tokens de salida. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la informacion proporcionada; el modelo base es un transformer de 9B segun el nombre del checkpoint) |
| Parametros totales | 9B (segun el nombre del checkpoint `Ornith-1.5-9B-OBLITERATED`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado en formato Loom (`.loom` + `weights.loom`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Runtime | `loom-serve` (hrx-loom), backend AMD GPU (`amdgpu://`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El paquete Loom no altera los pesos: la model card indica explicitamente que se trata del checkpoint GGUF "unmodified" de `OBLITERATUS/Ornith-1.5-9B-OBLITERATED` (revision `82df470`), y que los programas `.loom` se generaron con `loom-port` en el commit `40c6eb6cf9`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: `loom-serve` compila kernels especificos para el backend `amdgpu://` y ofrece opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). Segun la model card, la decodificacion especulativa no aplica y el "reasoning effort" tampoco.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Maximo de 4.096 tokens de salida por respuesta.
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Decodificacion especulativa: no aplica.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 peticion concurrente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD: el paquete sirve para medir el rendimiento de `loom-serve` frente a `llama.cpp` sobre el mismo GGUF en Strix Halo (gfx1151), comparando tokens por segundo y latencia con las puertas de correccion de `loom-benchmark`.
- Despliegue local en APU Strix Halo: un Ryzen AI Max+ 395 con memoria unificada puede ejecutar el modelo cuantizado Q4_K_M con contexto de 40.960 tokens sin GPU discreta, usando `loom-fetch` y `loom-serve` con `--device=amdgpu://`.
- Integracion en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom`, aunque la model card advierte de que la version publicada de Lemonade todavia no puede servirlo.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer informacion de documentos de decenas de miles de tokens en un unico pase, siempre que la salida no supere 4.096 tokens.
- Chat de un solo usuario en estacion de trabajo: con concurrencia de 1 peticion, encaja en escenarios de asistente personal o prototipado interno donde no se requiere atender a varios usuarios simultaneamente.
- Banco de pruebas de kernels: los programas `.loom` generados permiten ejecutar las puertas `kernel_tests`, `golden`, `compare` y `kl` de `loom-benchmark` para validar la fidelidad numerica frente a `llama.cpp`.
- Prototipado de agentes con tool calling: aunque el soporte esta "no determinado", la API compatible con OpenAI permite integrarlo en frameworks de agentes para experimentar, asumiendo que las puertas `agent` y `agent_think_off` aun no tienen evidencia registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a `llama.cpp` en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de 9B en Q4_K_M, la estimacion habitual ronda los 5-7 GB de pesos, mas la memoria del contexto KV para 40.960 tokens, que depende de la arquitectura y no se detalla.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado; el backend es `amdgpu://`, por lo que se requiere hardware AMD con ROCm.
- Cabe en GPU de consumo: no hay datos especificos para GPUs de consumo; el paquete esta orientado a APUs Strix Halo con memoria unificada, no a tarjetas discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `40c6eb6cf9` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade como cliente (con la advertencia de que la version publicada aun no sirve estos programas).
- Latencia y throughput estimados: no disponibles; las mediciones frente a `llama.cpp` no se han vuelto a realizar.
- Nota de compilacion: hasta que una release de `hrx-loom` incluya la revision `4804a0259e`, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoria. Como referencia estructural, el paquete se puede comparar con el propio checkpoint GGUF original (`OBLITERATUS/Ornith-1.5-9B-OBLITERATED`) ejecutado en `llama.cpp`, que es precisamente la referencia contra la que `loom-benchmark` valida las puertas de correccion, pero no hay resultados publicados de esa comparacion en esta ficha.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` en el commit `40c6eb6cf9` y no pueden servirse con `hrx-loom` 0.3.0 ni con Lemonade tal como estan publicados; requieren compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de `loom-benchmark` figuran como "not yet re-measured", por lo que no hay garantia registrada de que la salida coincida con `llama.cpp` en tokens voraces, probabilidades top-5, tool calling ni consistencia concurrente.
- Concurrencia limitada a 1 peticion: no es adecuado para servir a multiples usuarios simultaneamente.
- Salida maxima de 4.096 tokens: las tareas que requieran respuestas mas largas quedan truncadas por el preset.
- Sin soporte de imagen en Loom: aunque el modelo upstream tiene capacidad de vision, el runtime Loom no la soporta.
- Tool calling y modo thinking sin determinar: no se debe asumir su funcionamiento en produccion sin validacion previa.
- Idiomas no disponibles: no se especifica que idiomas soporta el modelo.
- Sesgos y alucinacion: no hay informacion proporcionada sobre sesgos conocidos ni tasas de alucinacion del modelo base.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar por separado.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; es un artefacto experimental, no un paquete mantenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Ornith-1.5-9B-OBLITERATED
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
