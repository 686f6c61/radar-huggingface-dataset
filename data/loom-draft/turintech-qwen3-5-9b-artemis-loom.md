# loom-draft/turintech-Qwen3.5-9B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-9B-Artemis-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-9B-Artemis-Q4_K_M.gguf` del repositorio `turintech/Qwen3.5-9B-Artemis-GGUF`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino un artefacto de portabilidad: traduce los pesos GGUF a programas Loom ejecutables sobre ROCm/hrx-system para acelerar la inferencia en GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es Qwen3.5-9B en su variante Artemis, con cuantizacion Q4_K_M. El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o de Lemonade, con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una concurrencia de una sola peticion.

Su relevancia es acotada pero especifica: es un ejemplo temprano de ejecucion nativa de pesos Qwen3.5 en el stack Loom para hardware AMD Strix Halo, una plataforma con memoria unificada de gran capacidad donde los modelos de ~9B en Q4 caben con holgura. El propio autor lo etiqueta como "draft runtime": las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas sin compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; no se detalla en la informacion disponible) |
| Parametros totales | 9B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.5-9B-Artemis-Q4_K_M.gguf`); empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0,0 GB (no se han subido los pesos al repo de Loom; se descargan via `loom-fetch`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: es una traduccion generada por `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (commit `4804a0259e`) que convierte el GGUF `Qwen3.5-9B-Artemis-Q4_K_M.gguf` en programas `.loom` y un fichero `weights.loom`. La generacion se hizo "sin LLM en el bucle", es decir, de forma puramente determinista a partir del checkpoint. El resultado se sirve con `loom-serve`, que expone un endpoint compatible con OpenAI.

La arquitectura concreta del modelo base Qwen3.5-9B-Artemis (atencion, capas, datos de entrenamiento, uso de RLHF/DPO, innovaciones como decodificacion especulativa o atencion lineal) no se documenta en la informacion disponible. La model card del paquete si indica que la decodificacion especulativa no es aplicable en esta configuracion, que el razonamiento/thinking no esta determinado, y que la entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tenga.

## Capacidades

- Generacion de texto conversacional via API OpenAI-style (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado "no determinado" en la model card (la puerta `agent` de multi-turno con tool calling no se ha vuelto a medir).
- Razonamiento / thinking: estado "no determinado"; el paquete no expone control de esfuerzo de razonamiento ("reasoning effort" no aplicable).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Asistente conversacional local en Strix Halo: el paquete esta pensado para ejecutarse en una APU Ryzen AI Max+ 395 con memoria unificada, sirviendo un endpoint OpenAI en `127.0.0.1:8080` que cualquier cliente compatible puede consumir sin GPU dedicada.
- Procesado de documentos largos: con 40.960 tokens de contexto por peticion, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de decenas de miles de tokens en una sola pasada.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) disenadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Integracion en Lemonade: se puede instalar con `lemonade pull loom-draft/turintech-Qwen3.5-9B-Artemis-loom` una vez que la version publicada de hrx-loom incluya el commit necesario, lo que facilita su uso en flujos de escritorio con interfaz grafica.
- Prototipado de agentes con tool calling: aunque el estado de tool calling figura como "no determinado", el paquete incluye puertas especificas (`agent`, `agent_think_off`) para validar bucles multi-turno con llamadas a herramientas; es un caso de uso a validar antes de produccion.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base permite uso comercial sin restricciones de atribucion mas alla de la propia MIT, adecuado para productos internos o distribuidos.
- Banco de pruebas de cuantizacion Q4_K_M en hardware AMD: util para medir latencia y throughput de un 9B en Q4 sobre gfx1151 y comparar con llama.cpp una vez se publiquen las mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia/throughput.

## Requisitos de hardware

- VRAM estimada: un modelo de 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos; el paquete esta orientado a memoria unificada de Strix Halo, no a VRAM dedicada. Cifra exacta no disponible.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No se documentan otras GPU.
- GPU consumer: no se indica compatibilidad con RTX 4090 ni otras GPU NVIDIA; el stack es ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port mientras no se publique una version de hrx-loom que lo incluya), Lemonade (pendiente de soporte para este paquete) y `loom-fetch` para descargar el paquete desde Hugging Face. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Ajustes recomendados por el autor: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: no disponibles (las mediciones en Strix Halo no se han vuelto a realizar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/turintech-Qwen3.5-9B-Artemis-loom` | 9B | 40.960 tokens | Loom (`.loom`) | MIT | Paquete de despliegue para ROCm/Strix Halo; runtime en estado draft |
| `turintech/Qwen3.5-9B-Artemis-GGUF` | 9B | no disponible | GGUF (Q4_K_M) | MIT (heredada) | Checkpoint de origen; ejecutable con llama.cpp y otros runners GGUF |
| Qwen3.5-9B (base) | 9B | no disponible | safetensors / GGUF | no disponible | Modelo upstream del que deriva Artemis; datos no confirmados en la informacion disponible |

La comparativa se limita al linaje directo del modelo, ya que no se han proporcionado datos de benchmarks ni de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra un commit concreto de ROCm/hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correccion: todas las puertas de correccion figuran como "not yet re-measured"; no hay garantia publicada de que la salida coincida con llama.cpp en tokens, log-probs, tool calling o muestreo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con multiples usuarios concurrentes.
- Salida maxima de 4.096 tokens por respuesta, que puede ser insuficiente para tareas de generacion larga.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado": no deben asumirse en produccion sin validacion previa.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la tenga.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue del modelo base.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada; al tratarse de un modelo de 9B en Q4_K_M, cabe esperar el comportamiento tipico de un modelo de ese tamano y cuantizacion, pero no hay datos especificos.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo upstream Qwen3.5 y del checkpoint Artemis, no detallada en la informacion disponible.
- El repositorio de Loom no contiene los pesos (0,0 GB); estos se descargan via `loom-fetch` desde el repositorio GGUF de origen, lo que anade una dependencia externa.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-9B-Artemis-loom
- Checkpoint GGUF de origen: https://huggingface.co/turintech/Qwen3.5-9B-Artemis-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
