# loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom

## Resumen

`loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom` es un paquete de ejecucion para el runtime Loom de AMD (ROCm/hrx-system) que empaqueta el checkpoint GGUF `Swift-1.5-Qwen3.8-27B-GSQ-RCO-IQ3_S.gguf` del autor `ukisai`, un modelo de 27.000 millones de parametros derivado de la familia Qwen3.8 y ajustado por el autor del checkpoint base. No es un modelo nuevo ni un reentrenamiento: es una conversion de un GGUF existente a programas `.loom` y una tarjeta `model.json` generados automaticamente con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

El interes practico del paquete es que permite servir el modelo sobre GPUs AMD con el stack Loom (y a traves de Lemonade) con una API compatible con OpenAI en `/v1/chat/completions`, con un contexto declarado de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida. La cuantizacion subyacente es IQ3_S, lo que reduce el peso en memoria lo suficiente para caber en equipos con memoria unificada como el AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), el objetivo declarado del paquete.

Es relevante ahora porque el ecosistema de inferencia sobre GPUs AMD consumer y APUs con memoria unificada esta creciendo y Loom es una alternativa incipiente a llama.cpp en ese nicho. Conviene senalar, no obstante, que se trata de un borrador de runtime: los programas se generaron contra una revision concreta de `hrx-system` con backports de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base de la familia Qwen3.8; arquitectura concreta no documentada en la informacion proporcionada) |
| Parametros totales | 27.000 millones (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ3_S (GGUF); el paquete Loom no aplica cuantizacion propia |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) convertido a programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API expuesta | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`, contra `ROCm/hrx-system` commit `4804a0259e` |
| Checkpoint fuente | `ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF` @ `d74895b` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face; no refleja el contenido real) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion en la documentacion proporcionada sobre la arquitectura interna del modelo base mas alla de la nomenclatura del checkpoint (familia Qwen3.8, 27B parametros). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones en el modelo `Swift-1.5`. Todo lo que se sabe del entrenamiento pertenece al checkpoint original de `ukisai`, cuyo contenido no se ha incluido en la informacion disponible.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF sin modificarlo, y el servidor `loom-serve` los ejecuta sobre AMDGPU mediante `--device=amdgpu://`. La tarjeta documenta dos ajustes de ejecucion relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo y es el ajuste usado en las mediciones de rendimiento), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Maximo de 4.096 tokens de salida por peticion (valor del preset `max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta; existen gates de correccion (`agent`, `agent_think_off`) previstos pero sin medicion registrada.
- Razonamiento / modo thinking: estado "no determinado"; la tarjeta menciona gates con thinking activado y desactivado, pero no hay evidencia registrada.
- Entrada de imagen: no soportada en Loom, aunque el modelo original si la admite (la tarjeta lo indica explicitamente).
- Entrada y salida de audio: no aplica.
- Muestreo (`temperature`, `top_k`, `seed`, `min_p`, penalizaciones): estado "no determinado".
- Multilingue: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Servicio local de chat sobre GPU AMD: desplegar `loom-serve` en una maquina con GPU AMD y exponer `/v1/chat/completions` para que clientes compatibles con OpenAI consuman el modelo sin salir de la red local. Es el caso de uso directo para el que se publica el paquete.
- Prototipado en APU Strix Halo: el paquete esta orientado al AMD Ryzen AI Max+ 395 (gfx1151) con memoria unificada, donde una cuantizacion IQ3_S de 27B encaja en el presupuesto de memoria del sistema; util para desarrollo de agentes y pruebas de prompts sin GPU dedicada.
- Analisis de documentos largos: con 40.960 tokens de contexto por peticion se pueden resumir o consultar informes, contratos o bases de codigo de decenas de miles de tokens en una sola pasada, siempre que la respuesta quepa en los 4.096 tokens de salida.
- Evaluacion comparativa de runtimes: el paquete incluye gates de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`, `consistency`) disenados para comparar token a token contra llama.cpp sobre el mismo GGUF; sirve para validar la fidelidad numerica de Loom frente a la referencia.
- Integracion con Lemonade: mediante `lemonade pull loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom` se puede incorporar el modelo a un entorno gestionado por Lemonade, una vez que la version de `hrx-loom` incluya la revision necesaria.
- Generacion de codigo y tareas de razonamiento en local: al tratarse de un modelo de la familia Qwen3.8 ajustado, es razonable usarlo para asistencia de codigo y razonamiento en entornos con requisitos de privacidad, aunque las capacidades de tool calling y thinking no estan verificadas en esta tarjeta.
- Banco de pruebas de cuantizacion IQ3_S: util para medir el impacto de la cuantizacion de 3 bits en la calidad de salida frente a cuantizaciones mayores del mismo checkpoint, usando los gates `kl` y `compare` como criterio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta incluye una seccion de rendimiento frente a llama.cpp para Strix Halo (gfx1151), pero indica explicitamente que los resultados de este paquete "no se han vuelto a medir". Del mismo modo, todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la documentacion. Con 27.000 millones de parametros en IQ3_S (aproximadamente 3 bits por peso mas escalas), el peso ronda los 12-14 GB, pero este calculo es una estimacion general de la cuantizacion y no un dato publicado en la tarjeta; a ello hay que sumar la cache KV para 40.960 tokens, cuyo tamano depende de la configuracion de atencion no documentada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), APU con memoria unificada. El paquete esta etiquetado con `strix-halo`.
- Otras GPU: no se documentan; el runtime usa `--device=amdgpu://`, por lo que en principio requiere GPUs AMD con ROCm, pero no hay lista de compatibilidad publicada.
- GPU consumer NVIDIA: no soportado por este paquete (es especifico de Loom/AMDGPU). Para NVIDIA habria que usar el GGUF original con llama.cpp u otro runtime.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), o compilando `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.
- Nota de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde la revision indicada hasta que una release de `hrx-loom` incluya ese commit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom` | 27B | 40.960 tokens | `.loom` / Loom (AMDGPU) | MIT | Borrador de runtime, sin gates medidos |
| `ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF` | 27B | no disponible | GGUF / llama.cpp y derivados | MIT (segun el paquete derivado) | Checkpoint fuente |
| Otros modelos Qwen3.8 de ~27B | no disponible | no disponible | GGUF, safetensors | no disponible | no disponible |

No se dispone de datos de rendimiento del paquete ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a formato, runtime y licencia. La diferencia practica frente al GGUF original es el runtime: Loom sobre AMDGPU frente a llama.cpp, que es la referencia contra la que la propia tarjeta define sus gates de correccion.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra una revision concreta de `hrx-system` con backports de `loom-port`; las releases publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Sin evidencia de correccion: todos los gates (`golden`, `compare`, `kl`, `logits`, `sampling`, `consistency`, `agent`, etc.) figuran como no medidos para Strix Halo; no hay garantia publicada de que la salida coincida con la de llama.cpp.
- Sin datos de rendimiento: no hay mediciones de latencia ni throughput para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo aparecen como "not determined".
- Vision no soportada: el modelo original admite entrada de imagen, pero Loom no la soporta en este paquete.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en servicios con carga concurrente o respuestas muy largas.
- Cuantizacion agresiva: IQ3_S es una cuantizacion de aproximadamente 3 bits; es esperable cierta perdida de calidad frente a cuantizaciones de 4-8 bits, aunque no hay mediciones publicadas que la cuantifiquen.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como cualquier modelo de lenguaje, requiere validacion en produccion.
- Sesgos: no documentados.
- Idiomas: no se declaran idiomas soportados; no hay evaluacion multilingue.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint fuente y de los pesos originales de Qwen3.8, ya que la tarjeta solo declara MIT para el paquete.
- Repositorio con 0 descargas y 0 likes y tamano reportado de 0,0 GB: los metadatos de Hugging Face no reflejan el contenido real; hay que comprobar los ficheros antes de confiar en el paquete.
- El termino "Loom" coincide con la marca de grabacion de pantalla de Atlassian; los resultados de busqueda web sobre "Loom" no son relevantes para este runtime.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom
- Checkpoint GGUF fuente: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
