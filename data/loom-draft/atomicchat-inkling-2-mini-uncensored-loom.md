# loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom

## Resumen

AtomicChat-Inkling-2-Mini-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor loom-draft a partir del checkpoint GGUF sin modificar `AtomicChat/Inkling-2-Mini-Uncensored-GGUF`, en su cuantizacion Q8_0. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce un GGUF existente a un runtime especifico de AMD (Loom, integrado en el ecosistema ROCm/hrx-system) para su ejecucion en GPU con arquitectura gfx1151, principalmente Strix Halo (Ryzen AI Max+ 395).

El paquete se genero con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso, y expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es acotada pero tecnica: permite ejecutar un modelo de la familia Inkling-2-Mini en hardware AMD integrado mediante un runtime propio, con soporte declarado de 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida.

El estado del proyecto es de borrador: el runtime publicado (hrx-loom 0.3.0) y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y correctitud en Strix Halo no se han vuelto a medir. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base Inkling-2-Mini; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | estilo OpenAI `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `85a695125d`, sobre ROCm/hrx-system `cffb8e5e85` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones, atencion, etc.) ni sobre su proceso de entrenamiento, dataset, tokens vistos o tecnicas de alineacion como RLHF o DPO. La informacion proporcionada solo describe el empaquetado: el checkpoint `Inkling-2-Mini-Uncensored-Q8_0.gguf` (commit `2e6b4ff` del repositorio `AtomicChat/Inkling-2-Mini-Uncensored-GGUF`) se traduce mediante `loom-port` a programas `.loom` que implementan kernels y grafo de ejecucion para el runtime Loom.

La innovacion tecnica del paquete es el propio runtime: Loom genera kernels especificos para la GPU destino (gfx1151 en Strix Halo), con opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos en una sola peticion.
- Salida limitada a 4.096 tokens por respuesta (preset).
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento o modo thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Multilingue: no disponible; no se declaran idiomas.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en Strix Halo: ejecutar el modelo en un Ryzen AI Max+ 395 con GPU integrada gfx1151 usando `loom-serve`, util para prototipos de IA en hardware AMD sin GPU discreta.
- Evaluacion de runtime Loom: comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF mediante los gates de correctitud (`golden`, `compare`, `kl`, `sampling`), como banco de pruebas para el desarrollo del runtime.
- Procesamiento de documentos largos en una sola peticion: con 40.960 tokens de contexto, resumir o extraer informacion de contratos, informes o expedientes que quepan en esa ventana, siempre que se acepte la concurrencia de 1.
- Chat asistente integrado en Lemonade: desplegar el paquete con `lemonade pull` una vez que una version de hrx-loom incluya la revision necesaria, para asistentes conversacionales de un solo usuario.
- Pruebas de portabilidad de checkpoints GGUF: usar `loom-port` para generar paquetes Loom de otros GGUF y validar el flujo de empaquetado, tokenizador y configuracion (`llm_config.json`).
- Desarrollo de kernels y backends ROCm: los programas `.loom` generados sirven como caso de prueba para kernels de atencion y matmul en gfx1151, con los gates `kernel_tests` y `kl` como criterios de aceptacion.
- Entorno de investigacion con modelos sin censura: el checkpoint base es un modelo "uncensored", util para estudiar comportamiento del modelo sin filtros de rechazo en entornos controlados, sujeto a la licencia MIT y a las limitaciones del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de latencia ni throughput.

## Requisitos de hardware

- GPU objetivo: AMD gfx1151, en concreto Ryzen AI Max+ 395 "Strix Halo" (GPU integrada). El paquete esta construido contra ROCm/hrx-system y no declara soporte para otras GPU.
- VRAM estimada: no disponible. El checkpoint es Q8_0, pero no se indica el numero de parametros ni el tamano en memoria del pool.
- GPU consumer: no hay datos de compatibilidad con GPU NVIDIA o AMD discretas; el runtime Loom y las instrucciones apuntan a `amdgpu://` en gfx1151.
- Despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom`) cuando el runtime publicado lo soporte.
- Cliente: `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom:chat --output=Inkling-2-Mini`.
- Opciones de ejecucion recomendadas por la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Concurrencia: 1 peticion simultanea; no hay datos de escalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| AtomicChat-Inkling-2-Mini-Uncensored-loom (este) | no disponible | 40.960 tokens | Loom (AMD gfx1151) | MIT | Borrador, sin mediciones |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF (base) | no disponible | no disponible | llama.cpp y compatibles GGUF | MIT (segun este paquete) | Publicado, checkpoint de origen |
| Alternativas GGUF de tamano similar | no disponible | no disponible | llama.cpp, Ollama, vLLM | variable | no disponible |

No se dispone de datos suficientes para comparar rendimiento, parametros o contexto con alternativas concretas. La unica diferencia verificable frente al checkpoint base es el formato de despliegue (programas `.loom` para Loom en lugar de GGUF directo) y el runtime objetivo (AMD gfx1151 en lugar de llama.cpp generico).

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `85a695125d` y no pueden servirse con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: todos los gates de correctitud y las mediciones de rendimiento en Strix Halo estan sin volver a medir; no hay garantia registrada de que la salida coincida con llama.cpp.
- Tool calling no determinado: no se puede asumir soporte de function calling ni de agentes multi-turno.
- Sin soporte de imagen en Loom: aunque el modelo upstream tiene capacidad de vision, este paquete no la expone.
- Concurrencia limitada a 1 peticion; no apto para cargas con multiples usuarios simultaneos sin replicas.
- Salida maxima de 4.096 tokens por respuesta, lo que limita tareas de generacion muy larga aunque el contexto de entrada sea de 40.960 tokens.
- Modelo "uncensored": el checkpoint base elimina o reduce filtros de rechazo, lo que aumenta el riesgo de contenido inapropiado o danoso; requiere controles propios en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de sesgos para este checkpoint.
- Idiomas no declarados: no se garantiza calidad multilingue; se desconoce el idioma principal de entrenamiento.
- Dependencia de hardware: el paquete esta atado a AMD gfx1151 y a ROCm; no es portable a otras GPU sin regenerar con `loom-port`.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Repositorio vacio en la practica (0,0 GB, 0 descargas): no hay senales de mantenimiento ni de comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Inkling-2-Mini-Uncensored-loom
- Checkpoint base: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
