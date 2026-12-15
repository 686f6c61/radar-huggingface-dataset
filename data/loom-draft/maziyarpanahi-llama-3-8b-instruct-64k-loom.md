# loom-draft/MaziyarPanahi-Llama-3-8B-Instruct-64k-loom

## Resumen

`loom-draft/MaziyarPanahi-Llama-3-8B-Instruct-64k-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado en Q4_K_M `MaziyarPanahi/Llama-3-8B-Instruct-64k-GGUF`, que a su vez deriva de Llama 3 8B Instruct con extension de contexto a 64k. Lo publica el espacio `loom-draft` dentro del ecosistema Loom, orientado a ejecutar modelos GGUF sobre GPUs AMD mediante ROCm/hrx-system, con especial foco en el APU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El paquete no es un modelo nuevo ni un fine-tune adicional: es una traduccion del checkpoint original a un runtime alternativo (`loom-serve`) que expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de infraestructura: permite servir Llama 3 8B Instruct con ventana de 40.960 tokens por peticion en hardware AMD sin depender de llama.cpp, y sirve como banco de pruebas para validar la paridad numerica de los kernels generados frente a la referencia de llama.cpp.

Es un artefacto en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de loom-port, las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion sobre Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct), empaquetado como programas `.loom` generados por loom-port |
| Parametros totales | 8.000 millones (8B), segun el modelo base Llama 3 8B Instruct |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion en el runtime Loom; el checkpoint base declara extension a 64k |
| Tipos de cuantizacion | Q4_K_M (GGUF), segun el checkpoint de origen |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Llama-3-8B-Instruct-64k.Q4_K_M.gguf`); empaquetado como `weights.loom` y `program/*.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Generador | loom-port `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Checkpoint fuente | `MaziyarPanahi/Llama-3-8B-Instruct-64k-GGUF` @ `3785b79` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3 8B Instruct, un transformer decoder-only denso de 8.000 millones de parametros con atencion causal estandar, entrenado originalmente por Meta y posteriormente adaptado por MaziyarPanahi para ampliar la longitud de contexto hasta 64k. El checkpoint utilizado esta cuantizado en Q4_K_M, un esquema de cuantizacion de 4 bits con mezcla de precisiones que reduce el peso en memoria a aproximadamente 4,9 GB manteniendo calidad cercana a la version en 16 bits.

El entrenamiento adicional (fine-tune de extension de contexto) y los datos exactos empleados no se detallan en la informacion disponible. Tampoco se documenta el uso de RLHF o DPO en esta ficha; el modelo base Llama 3 8B Instruct si fue alineado por Meta con tecnicas de instruccion y preferencia, pero esos detalles no aparecen en la model card proporcionada.

La innovacion tecnica del paquete no reside en el modelo sino en el runtime: loom-port genera programas `.loom` (kernels y orquestacion) a partir del GGUF sin intervencion de un LLM en el bucle, y `loom-serve` los ejecuta sobre ROCm con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El ecosistema incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para verificar paridad con llama.cpp, aunque en esta tarjeta todas figuran como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de 40.960 tokens por peticion.
- Instrucciones y chat en formato Llama 3 Instruct (roles system/user/assistant).
- Razonamiento y codigo heredados de Llama 3 8B Instruct, sujetos a la perdida de precision de la cuantizacion Q4_K_M.
- API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integracion con clientes existentes.
- Tool calling: no aplicable segun la tabla de caracteristicas del paquete.
- Modo de razonamiento o thinking: no aplicable.
- Esfuerzo de razonamiento configurable: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado" en la tarjeta.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).

## Casos de uso

- Servicio de chat local sobre APU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 usando `loom-serve` con `--device=amdgpu://`, adecuado para prototipos de asistente personal sin GPU discreta.
- Procesamiento de documentos largos: con 40.960 tokens por peticion se pueden resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, aprovechando la extension de contexto a 64k del checkpoint de origen.
- Validacion de paridad de kernels frente a llama.cpp: las puertas `golden`, `compare` y `kl` del ecosistema loom-benchmark permiten comprobar que los programas `.loom` reproducen token a token la referencia de llama.cpp sobre el mismo GGUF, util para equipos que desarrollan o auditan el runtime.
- Banco de pruebas de cuantizacion Q4_K_M en ROCm: sirve para medir el impacto de la cuantizacion de 4 bits en tareas de generacion y comprension en hardware gfx1151 antes de adoptar el runtime en produccion.
- Integracion en pipelines de desarrollo con cliente OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier SDK compatible (Python `openai`, LangChain, etc.) al endpoint local cambiando solo la URL base, sin reescribir codigo.
- Evaluacion de alternativas a llama.cpp en entornos ROCm: util para comparar latencia, uso de memoria y fidelidad numerica de Loom frente a llama.cpp en el mismo checkpoint y la misma GPU.
- Generacion asistida de codigo y explicaciones tecnicas en local: Llama 3 8B Instruct mantiene capacidades razonables de generacion de codigo y respuesta a preguntas tecnicas, aunque limitadas por la cuantizacion y por la ausencia de tool calling en este paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured".

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | No disponible | No medido en esta tarjeta |
| HumanEval | No disponible | No medido en esta tarjeta |
| GSM8K | No disponible | No medido en esta tarjeta |
| Rendimiento vs llama.cpp (Strix Halo) | No disponible | Pendiente de re-medicion |

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 8B ocupa aproximadamente 4,9 GB de pesos; el runtime Loom anade el pool de memoria fijado con `--pool_backing=fixed` y buffers de contexto para 40.960 tokens, por lo que conviene reservar al menos 8-10 GB de memoria unificada o dedicada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado; el runtime usa ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- GPU consumer: el modelo cabe en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB, RX 7600 XT 16 GB) si se ejecuta con llama.cpp u otro runtime GGUF; el paquete Loom concreto esta orientado a ROCm y no documenta soporte para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de loom-port), `lemonade pull loom-draft/MaziyarPanahi-Llama-3-8B-Instruct-64k-loom` (aunque la tarjeta advierte que Lemonade y hrx-loom 0.3.0 publicados todavia no pueden servirlo), `loom-fetch` para descargar el paquete. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo estan pendientes de re-medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Llama-3-8B-Instruct-64k-loom` | 8B | 40.960 tokens por peticion (base 64k) | Paquete Loom sobre GGUF Q4_K_M, runtime `loom-serve` (ROCm) | MIT | Publicado en HF; runtime en estado draft |
| `MaziyarPanahi/Llama-3-8B-Instruct-64k-GGUF` | 8B | 64k | GGUF, ejecutable con llama.cpp y derivados | MIT | Publicado en HF, checkpoint de origen |
| Llama 3 8B Instruct (original, Meta) | 8B | 8.192 tokens | Safetensors, GGUF, multiples runtimes | Llama 3 Community License | Publicado por Meta |
| Llama 3.1 8B Instruct (Meta) | 8B | 131.072 tokens | Safetensors, GGUF, multiples runtimes | Llama 3.1 Community License | Publicado por Meta |

La diferencia clave frente a los checkpoints GGUF convencionales es el runtime: este paquete solo se ejecuta con `loom-serve` compilado desde un commit concreto, mientras que el GGUF de origen funciona con llama.cpp, Ollama, LM Studio y la mayoria de herramientas GGUF. Frente al Llama 3 8B Instruct original, el checkpoint de MaziyarPanahi amplia el contexto de 8k a 64k, aunque el runtime Loom limita las peticiones a 40.960 tokens.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con Bazel.
- Sin evidencia de correccion: todas las puertas de la tabla de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia publicada de paridad con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en la informacion disponible.
- Concurrencia de 1 peticion: el paquete no soporta peticiones concurrentes, lo que lo descarta para cargas de produccion con varios usuarios simultaneos.
- Salida maxima de 4.096 tokens: insuficiente para tareas que requieran respuestas muy largas.
- Sin tool calling ni modo de razonamiento: no es adecuado para flujos de agentes o function calling.
- Cuantizacion Q4_K_M: introduce perdida de precision frente al modelo en 16 bits, perceptible en tareas de matematicas, codigo complejo y razonamiento encadenado.
- Riesgo de alucinacion: inherente a los modelos de 8B, especialmente en contextos largos (40k tokens) donde la atencion se diluye.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; el modelo base Llama 3 8B Instruct tiene sesgos conocidos de genero, idioma y dominio, pero no se detallan aqui.
- Idiomas: la informacion sobre idiomas soportados no esta disponible en la tarjeta; el modelo base Llama 3 esta orientado principalmente a ingles y a un conjunto limitado de idiomas europeos.
- Licencia MIT en el paquete: la tarjeta declara MIT, pero conviene verificar la licencia del modelo base Llama 3 (Llama 3 Community License) antes de uso comercial, ya que las condiciones de Meta pueden aplicar al modelo subyacente.
- Dependencia de ROCm y de hardware AMD: el paquete esta orientado a gfx1151 y no documenta soporte para GPUs NVIDIA ni para CPU.
- Fecha de creacion futura: la tarjeta indica 2026-12-15, lo que sugiere un artefacto de borrador o de prueba; su madurez debe evaluarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Llama-3-8B-Instruct-64k-loom
- Checkpoint base GGUF: https://huggingface.co/MaziyarPanahi/Llama-3-8B-Instruct-64k-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
