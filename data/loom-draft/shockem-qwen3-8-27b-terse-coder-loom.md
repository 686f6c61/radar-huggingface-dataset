# loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom

## Resumen

Shockem-Qwen3.8-27b-Terse-Coder-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Shockem/Qwen3.8-27b-Terse-Coder-GGUF`, en su cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y no es un modelo nuevo: es un port del checkpoint base a un runtime especifico, el ecosistema Loom de ROCm/hrx-system, orientado a GPUs AMD.

El paquete se ha generado con la herramienta `loom-port` (commit `c78994a957`) sin ningun LLM en el bucle, y esta pensado para ejecutarse sobre hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Su relevancia es acotada: sirve para probar el runtime Loom sobre un modelo de 27 mil millones de parametros cuantizado a Q4_K_M, pero es una version en borrador (draft runtime) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir.

El modelo subyacente se presenta como un modelo de codigo de la familia Qwen3.8 con 27b de parametros, con contexto de 40.960 tokens por peticion segun la configuracion del paquete. No hay informacion proporcionada sobre su entrenamiento, benchmarks ni capacidades verificadas mas alla de las que declara la tarjeta del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8, 27b) |
| Parametros totales | 27b (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Version de tarjeta | `loom-card/3`, generador `7742274` |
| Checkpoint fuente | `Shockem/Qwen3.8-27b-Terse-Coder-GGUF` @ `7602ead`, archivo `Qwen3.8-27b-Terse-Coder.Q4_K_M.gguf` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre su proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. Todo lo que aporta esta ficha sobre el modelo subyacente proviene del nombre y de la configuracion del paquete.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: los programas `.loom` se generan automaticamente con `loom-port` a partir del GGUF y de un `llm_config.json`, e incluyen kernels generados que se validan con una bateria de compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`). En el momento de publicar la tarjeta, ninguna de esas compuertas tiene medicion registrada en Strix Halo: todas figuran como "not yet re-measured".

## Capacidades

- Generacion de texto y codigo (el modelo base se denomina Terse-Coder), con salida limitada a 4.096 tokens por defecto.
- API compatible con OpenAI: endpoint `/v1/chat/completions` servido por `loom-serve`.
- Contexto de 40.960 tokens por peticion.
- Tool calling: estado "not determined" en la tarjeta del paquete.
- Razonamiento / thinking: estado "not determined"; no se confirma si el modelo base usa etiquetas think ni si soporta control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Evaluacion del runtime Loom en hardware AMD: el paquete sirve para medir si los kernels generados por `loom-port` reproducen las salidas de llama.cpp sobre el mismo GGUF, usando las compuertas `golden` y `compare` con prompts cortos y documentos de 1k a 32k tokens.
- Pruebas de desarrollo de hrx-loom: al requerir una compilacion concreta de `loom-serve` (commit `c78994a957`), es util como caso de prueba para validar nuevas revisiones del runtime antes de publicar releases.
- Asistencia de codigo en local sobre Strix Halo: un modelo de 27b en Q4_K_M con 40.960 tokens de contexto permite autocompletado y explicacion de codigo en un equipo con Ryzen AI Max+ 395, siempre que se acepte el limite de 4.096 tokens de salida y una sola peticion concurrente.
- Integracion via API OpenAI en herramientas existentes: al exponer `/v1/chat/completions`, se puede apuntar un cliente compatible con OpenAI a `http://127.0.0.1:8080` para prototipos de chat o generacion de codigo sin adaptar el cliente.
- Comparacion de rendimiento frente a llama.cpp: la tarjeta incluye la seccion "Performance vs llama.cpp" para Strix Halo, pensada para contrastar throughput y latencia del runtime Loom con la referencia GGUF.
- Validacion de cuantizacion Q4_K_M: util para comprobar la perdida de calidad de esta cuantizacion concreta frente a una ejecucion en f32 del mismo GGUF mediante la compuerta `kl`, que compara las probabilidades de siguiente palabra.
- Prototipado de agentes multi-turno: la compuerta `agent` esta disenada para probar bucles de tool calling con reutilizacion de historial, aunque el estado de tool calling en este paquete figura como no determinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y las tablas de rendimiento y correccion aparecen sin valores.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un modelo de 27b en Q4_K_M ocupa del orden de 16-17 GB de pesos, pero la tarjeta no publica la cifra exacta ni el consumo del pool de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con `--device=amdgpu://`.
- Otras GPU: no disponible. El runtime es de ROCm/hrx-system, orientado a AMD; no se menciona soporte para NVIDIA ni para GPUs consumer AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, y Lemonade como cliente (`lemonade pull loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom`). Advertencia: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes recomendados: `--pool_backing=fixed` para reservar el pool de memoria por adelantado, y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en la GPU).
- Latencia y throughput: no disponibles; la tarjeta indica que no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Shockem-Qwen3.8-27b-Terse-Coder-loom | 27b | 40.960 tokens | Loom (`.loom`) | MIT | Port en borrador; solo runtime Loom en Strix Halo; tool calling y thinking sin determinar |
| Shockem/Qwen3.8-27b-Terse-Coder-GGUF | 27b | no disponible | GGUF (Q4_K_M) | MIT (segun el paquete) | Checkpoint fuente, ejecutable con llama.cpp y runtimes GGUF habituales |
| Qwen3.8-27b-Terse-Coder (upstream, si existe) | 27b | no disponible | no disponible | no disponible | No hay informacion proporcionada sobre el modelo original |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ninguna compuerta de correccion tiene medicion registrada en Strix Halo; no hay evidencia publicada de que las salidas coincidan con llama.cpp.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined": no se puede asumir que funcionen en produccion.
- La entrada de imagen no esta soportada en Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens por defecto.
- La cuantizacion Q4_K_M introduce perdida de precision frente a f32; no hay medicion publicada de esa perdida para este modelo.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La licencia MIT del paquete no garantiza que el checkpoint base tenga la misma licencia; no se proporciona la licencia del modelo upstream.
- El repo tiene 0.0 GB de tamano declarado y 69 descargas, lo que sugiere que los pesos no estan incluidos en el repositorio y se obtienen via `loom-fetch` desde el checkpoint fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Shockem-Qwen3.8-27b-Terse-Coder-loom
- Checkpoint base: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-GGUF
- Loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla de Atlassian) y a la marca de ropa Loom, sin relacion con el runtime de inferencia descrito en esta ficha.
