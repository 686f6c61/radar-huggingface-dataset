# loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom

## Resumen

Este repositorio no contiene un modelo entrenado por el autor, sino un paquete de despliegue en formato Loom (`.loom` + `model.json`) generado a partir del checkpoint GGUF `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF`, en concreto la cuantización `gemma4-coding-Q4_K_M.gguf`. El paquete lo publica la cuenta `loom-draft` y está orientado a ejecutar el modelo en hardware AMD, específicamente en la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el runtime `hrx-loom` y el servidor `loom-serve`.

El modelo subyacente es un Gemma 4 de 12.000 millones de parámetros afinado para generación de código (según la nomenclatura del checkpoint: coder, fable5, composer2.5). El valor diferencial de este repositorio es la portabilidad a la pila Loom: programas generados automáticamente con `loom-port` que exponen una API compatible con OpenAI (`/v1/chat/completions`) sobre GPU AMD.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos de 12B en equipos con memoria unificada de gran capacidad (Strix Halo) sin depender de CUDA, aunque el propio autor advierte de que se trata de un runtime en borrador y de que las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir tras la generación del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles no disponibles) |
| Parametros totales | 12B (según el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom usa `weights.loom` generado desde ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` (programas y pesos empaquetados para Loom) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Tamano del repo | 0,1 GB |
| Modelo base | yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo subyacente; solo indica que se parte de un checkpoint Gemma 4 de 12B afinado para código, del cual no se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La información disponible se centra en la capa de ejecución: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin intervención de un LLM en el bucle, y estos programas se ejecutan sobre `hrx-loom` (revisión `cffb8e5e85` de `ROCm/hrx-system`).

La innovación técnica destacable no está en el modelo sino en el runtime: el paquete incluye programas compilados para AMD gfx1151, soporte de `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se menciona decodificación especulativa ni atención lineal; de hecho, la tabla de características marca la decodificación especulativa como "no aplicable" y el razonamiento/thinking como "no determinado".

## Capacidades

- Generación de texto y código: el modelo base es un Gemma 4 12B afinado para programación, aunque el paquete no documenta capacidades específicas verificadas.
- API compatible con OpenAI: expone `/v1/chat/completions` en `http://127.0.0.1:8080`.
- Ventana de contexto de 40.960 tokens por petición.
- Tool calling: estado "no determinado" en la tabla de características del autor.
- Razonamiento / thinking: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo original sí las tiene.
- Sampling (temperature, top_k, seed): estado "no determinado".
- Concurrencia: limitada a 1 petición simultánea.

## Casos de uso

- Asistente de código en local sobre Strix Halo: el modelo puede servir completaciones y explicaciones de código en una APU AMD con memoria unificada, usando la API OpenAI-compatible de `loom-serve` desde un IDE o un script de terminal.
- Evaluación de la pila Loom en hardware AMD: este paquete es un caso de prueba para medir la fidelidad de los kernels generados frente a llama.cpp (puertas `kernel_tests`, `golden`, `compare`, `kl`), útil para quien desarrolla o audita el runtime.
- Procesamiento de documentos largos de hasta 40.960 tokens: con esa ventana se pueden analizar ficheros de código extensos o informes completos en una sola petición, aunque con un único slot de concurrencia.
- Prototipado de agentes de un solo hilo: la API permite integrar el modelo en bucles de conversación multi-turno, si bien el tool calling no está verificado y la concurrencia es de 1.
- Banco de pruebas de cuantización Q4_K_M: sirve para comparar calidad y velocidad de Q4_K_M en Loom frente a llama.cpp sobre el mismo GGUF, con prompts de 1k a 32k tokens según las puertas descritas.
- Despliegue experimental en Lemonade: el paquete se puede instalar con `lemonade pull`, lo que facilita probar el modelo desde una interfaz de servidor local sin configurar manualmente `loom-serve`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las mediciones de rendimiento para Strix Halo "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 12B en Q4_K_M ocupa aproximadamente 7-8 GB de pesos, pero el paquete no publica cifras de memoria del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete está generado para AMD (`--device=amdgpu://`).
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` o compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull`) y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones para esta versión del paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Este paquete (`loom-draft/...-loom`) | 12B | 40.960 tokens | MIT | `.loom` / `loom-serve`, Lemonade | Runtime en borrador, sin mediciones |
| `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF` | 12B | no disponible | no disponible | GGUF / llama.cpp | Checkpoint de origen, sin portabilidad AMD específica |
| Gemma 4 12B base (upstream) | 12B | no disponible | no disponible | safetensors / GGUF | Modelo original; incluye visión y audio que Loom no soporta |

No hay datos suficientes para comparar rendimiento entre estas opciones; la única diferencia documentada es el runtime y las capacidades recortadas en Loom (sin visión ni audio, sin decodificación especulativa).

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aún no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas de calidad figuran como "not yet re-measured"; no hay pruebas registradas de fidelidad frente a llama.cpp.
- Sin mediciones de rendimiento: no se han publicado cifras de latencia ni throughput para Strix Halo.
- Capacidades recortadas: sin entrada de imagen ni audio (aunque el modelo original las tiene), sin decodificación especulativa y con tool calling y thinking "no determinados".
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por preset.
- Sesgos y alucinaciones: no documentados en la información disponible; al ser un modelo de código, cabe esperar el riesgo habitual de código incorrecto o inventado, pero no hay evaluación publicada.
- Licencia MIT declarada en el paquete; no se especifica la licencia del checkpoint base, por lo que conviene verificarla antes de uso comercial.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe más allá de lo que herede el modelo base.
- El paquete está orientado exclusivamente a AMD (`amdgpu://`); no hay instrucciones para NVIDIA u otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom
- Modelo base (GGUF): https://huggingface.co/yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
