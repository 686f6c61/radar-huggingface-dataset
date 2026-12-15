# loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom

## Resumen

`loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `mistralai/Ministral-3-8B-Instruct-2512-GGUF`, concretamente la cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino un artefacto de portabilidad que traduce el grafo de inferencia del GGUF a programas ejecutables por el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD (el caso objetivo declarado es Strix Halo, gfx1151).

El valor del paquete es de infraestructura, no de modelado: permite servir Ministral-3-8B-Instruct-2512 en hardware AMD mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp. El modelo subyacente es un transformer denso de 8B parametros de Mistral AI, con contexto configurado en 40.960 tokens por peticion y 4.096 tokens maximos de salida en el preset.

Es relevante ahora porque el paquete se publica como borrador (`loom-draft`) con el runtime aun sin liberar: la propia tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, las mediciones de rendimiento y las puertas de correccion en Strix Halo figuran como "not yet re-measured", por lo que no hay evidencia publicada de calidad ni de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral AI Ministral-3-8B-Instruct-2512); el paquete es un port a programas Loom |
| Parametros totales | 8B (segun el nombre del modelo base; no se detalla en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete distribuye `weights.loom` generado desde ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y `.loom` / `weights.loom` (formato del runtime Loom) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Ryzen AI Max+ 395 "Strix Halo") |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente, Ministral-3-8B-Instruct-2512, es un transformer denso de 8.000 millones de parametros de Mistral AI en su version instruct (ajustada por instrucciones). La informacion disponible no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se ha proporcionado.

El artefacto publicado no entrena nada: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y un fichero `weights.loom` a partir del GGUF `Ministral-3-8B-Instruct-2512-Q4_K_M.gguf`, compilados contra ROCm/hrx-system `4804a0259e` con backports del runtime. La generacion se hizo "solo con el generador, sin LLM en el bucle", es decir, sin un modelo que reescriba o sintetice el codigo generado. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente fijados, `info.json` con mediciones y evidencias de puertas, y `REPORT.md` con la metodologia.

Las innovaciones tecnicas declaradas en la tarjeta se refieren al runtime, no al modelo: espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elastica. La decodificacion especulativa figura como "not applicable" en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Razonamiento y modo thinking: la tarjeta marca "reasoning / thinking" y "reasoning effort" como "not applicable" en este paquete; no se mencionan etiquetas think.
- Tool calling / function calling: estado "not determined" (no determinado). Existe una puerta de correccion `agent` para bucles multi-turno de tool calling, pero sin medicion registrada.
- Agentes y razonamiento multi-paso: no verificado; la puerta `agent` y `agent_think_off` figuran como no re-medidas.
- Capacidades multilingues: no disponible.
- Vision: el modelo base tiene entrada de imagen, pero Loom no la soporta ("not supported by Loom (the upstream model has it)"). Existe puerta `vision` sin medicion registrada.
- Audio: no aplicable.
- Sampling: estado "not determined"; hay puerta `sampling` que cubre temperature, top_k, seed, min_p y penalizaciones de presencia/frecuencia/repeticion, sin medicion registrada.
- Lectura de logits en host (`llm.logits`): puerta `logits` definida, sin medicion registrada.
- Concurrencia: 1 peticion simultanea; existe puerta `consistency` para verificar que peticiones concurrentes den la misma salida que en solitario, sin medicion registrada.

## Casos de uso

- Inferencia local en equipos con AMD Strix Halo: el paquete esta pensado para servir Ministral-3-8B-Instruct-2512 en un Ryzen AI Max+ 395 con gfx1151 usando `loom-serve` o Lemonade, evitando la ruta CUDA y aprovechando la memoria unificada del APU. Es adecuado porque el artefacto ya incluye los programas `.loom` generados y el tokenizador, y la tarjeta documenta los comandos exactos de arranque.
- Prototipado de asistentes conversacionales con API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, LangChain, etc.) a `http://127.0.0.1:8080` sin cambiar codigo de aplicacion, con 40.960 tokens de contexto por peticion para conversaciones largas o documentos extensos.
- Evaluacion de portabilidad de modelos GGUF a Loom: el paquete sirve como caso de prueba para comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, mediante las puertas `golden`, `compare` y `kl` descritas en la tarjeta (greedy tokens, top-5 log-probs, divergencias en empates cercanos y distancia KL frente a una ejecucion f32).
- Procesamiento de documentos largos de hasta ~40k tokens: el limite de contexto por peticion permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos que no cabrian en ventanas de 8k o 16k, aunque con un maximo de 4.096 tokens de salida por respuesta.
- Integracion en pipelines de desarrollo con Lemonade: el comando `lemonade pull loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom` permite incorporar el modelo a un entorno de desarrollo local gestionado por Lemonade, util para pruebas de integracion de aplicaciones de chat sin salir a la nube.
- Banco de pruebas de correccion de kernels generados: las puertas `kernel_tests`, `spec`, `decision` y `sampling` estan disenadas para validar los kernels generados contra implementaciones de referencia y contra llama.cpp; el paquete es util como sujeto de esas pruebas en hardware AMD antes de que el runtime se estabilice.
- Despliegue de un solo usuario en estacion de trabajo: con concurrencia de 1 peticion y 4.096 tokens de salida maxima, encaja en escenarios de asistente personal o herramienta interna de un unico operador, no en servicios multi-tenant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para este paquete en Strix Halo "are not yet re-measured" y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran todas como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 8B, lo que en la practica ronda los 5-6 GB de pesos, pero la informacion proporcionada no da una cifra de memoria del runtime Loom ni del pool reservado con `--pool_backing=fixed`.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el unico hardware objetivo declarado. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado. El objetivo es un APU AMD con memoria unificada, no una GPU discreta de consumo; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y arrancado con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`) y Lemonade (`lemonade pull ...`). La tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia y que hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones.
- Nota de consumo de CPU: la opcion `completion_spin_ns=4294967295` habilita espera activa de finalizaciones de GPU y consume CPU mientras hay trabajo en vuelo; las mediciones de la tarjeta (cuando existan) usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom (este paquete) | 8B | 40.960 tokens por peticion | `.loom` / `weights.loom`, runtime Loom (AMD gfx1151) | MIT | Borrador; runtime sin liberar; sin mediciones |
| mistralai/Ministral-3-8B-Instruct-2512-GGUF (modelo base) | 8B | no disponible en la informacion proporcionada | GGUF Q4_K_M, ejecutable con llama.cpp | MIT (segun la tarjeta de este paquete) | Publicado; es la referencia frente a la que se valida Loom |
| llama.cpp sobre el mismo GGUF | 8B | no disponible | GGUF, runtime llama.cpp | MIT (del modelo) | Referencia de correccion usada por las puertas `golden`, `compare` y `kl` |

No se dispone de datos de otros modelos comparables (por ejemplo, otros 8B de la misma familia o de otros autores) en la informacion proporcionada, ni de resultados de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Estado de borrador: el paquete se publica bajo el espacio `loom-draft` y la tarjeta avisa de que hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo; hay que compilar `loom-serve` desde un commit concreto de `loom-port`. No es un artefacto listo para produccion.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay prueba publicada de que la salida coincida con llama.cpp ni con la matematica exacta del modelo.
- Sin mediciones de rendimiento: no hay datos de latencia ni de throughput en Strix Halo.
- Tool calling no determinado: el estado de tool calling es "not determined" y no hay evidencia de la puerta `agent`; no se debe asumir soporte de function calling en produccion.
- Sin vision: aunque el modelo base acepta imagenes, Loom no soporta entrada de imagen en este paquete.
- Concurrencia limitada a 1 peticion: no apto para servicios multi-usuario sin escalado externo.
- Salida maxima de 4.096 tokens por respuesta, lo que limita tareas de generacion larga aunque el contexto sea de 40.960 tokens.
- Hardware restringido: el paquete esta orientado a AMD gfx1151 (Strix Halo); no hay soporte declarado para NVIDIA ni para otras arquitecturas AMD.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la documentacion proporcionada sobre sesgos del modelo base ni sobre tasas de alucinacion; aplican las limitaciones generales de un modelo de 8B cuantizado a Q4_K_M.
- Idiomas: no disponible; no se especifica la cobertura linguistica del modelo base en esta ficha.
- Licencia MIT declarada en la tarjeta del paquete; conviene verificar la licencia del modelo base en su propia model card antes de uso comercial.
- Consumo de CPU con espera activa: `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU.
- Repositorio vacio en cuanto a tamano declarado (0.0 GB) y sin descargas ni likes en el momento de la consulta; el contenido real del paquete no se ha podido inspeccionar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mistralai-Ministral-3-8B-Instruct-2512-loom
- Modelo base GGUF: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF
- Runtime ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
