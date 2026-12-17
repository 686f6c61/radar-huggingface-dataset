# loom-draft/bartowski-LingSante-3.1-air-VL-loom

## Resumen

`loom-draft/bartowski-LingSante-3.1-air-VL-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `LingSante-3.1-air-VL-IQ2_S.gguf` de `bartowski/LingSante-3.1-air-VL-GGUF`. No es un modelo nuevo ni un fine-tune: es una portabilidad del checkpoint original a un runtime alternativo (Loom, del ecosistema `hrx-loom`/ROCm) pensado para ejecutarse en GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se publica como borrador ("draft runtime") generado con `loom-port` `c78994a957` contra `ROCm/hrx-system` `4804a0259e`. El propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y que es necesario compilar `loom-serve` desde ese commit concreto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos no estan realmente alojados o que el paquete solo contiene los programas generados y metadatos.

Su relevancia es acotada pero interesante para quien trabaje con hardware AMD: demuestra el estado temprano de un runtime alternativo a llama.cpp para modelos GGUF en Strix Halo, con una API compatible con OpenAI (`/v1/chat/completions`), aunque con capacidades todavia sin verificar y con la entrada de imagen explicitamente no soportada en Loom pese a que el modelo subyacente es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de un modelo base no documentado en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ2_S (unica variante incluida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente) empaquetado como programas `.loom` + `weights.loom` |

## Arquitectura y entrenamiento

No hay informacion en la ficha sobre la arquitectura del modelo subyacente (`LingSante-3.1-air-VL`), su numero de parametros, los datos de entrenamiento, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo en si. Todo lo que documenta la model card es la capa de portabilidad: el paquete se genera con `loom-port` a partir del GGUF `LingSante-3.1-air-VL-IQ2_S.gguf` (revision `9ea93f1` de `bartowski/LingSante-3.1-air-VL-GGUF`) y produce programas `.loom` que implementan kernels y el bucle de inferencia sobre ROCm/hrx-system.

El runtime expone una API estilo OpenAI, con un preset de `max_tokens` de 4.096, concurrencia de 1 peticion y 40.960 tokens de contexto por peticion. El autor indica que la decodificacion especulativa no aplica y que el "reasoning effort" tampoco. La model card menciona que el modelo upstream tiene entrada de imagen, pero Loom no la soporta todavia. Las mediciones de rendimiento frente a llama.cpp en Strix Halo estan pendientes de repetir ("not yet re-measured"), igual que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`).

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Concurrencia: 1 peticion simultanea.
- Limite de salida: 4.096 tokens (preset `max_tokens`).
- Tool calling: no determinado ("not determined").
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Decodificacion especulativa: no aplica.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD Strix Halo: el paquete sirve para comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas de correccion (`golden`, `compare`, `kl`) una vez se midan.
- Pruebas de integracion con clientes OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, LangChain, etc.) al endpoint local para validar compatibilidad de protocolo y formato de mensajes.
- Desarrollo de `loom-port`: el paquete es un caso de prueba real de la generacion automatica de programas `.loom` a partir de un GGUF cuantizado en IQ2_S, util para depurar el generador y los backports del runtime.
- Despliegue local de bajo consumo en APU: con cuantizacion IQ2_S y 40.960 tokens de contexto, es un candidato para prototipos de chat en una maquina con Ryzen AI Max+ 395, siempre que se compile `loom-serve` desde el commit indicado.
- Validacion de limites de concurrencia: con 1 peticion concurrente y 4.096 tokens de salida, sirve para caracterizar cuellos de botella en escenarios de un solo usuario antes de escalar a serving multiusuario.
- Referencia para auditoria de licencia y trazabilidad: el paquete fija los ficheros fuente con sha256 (`model.json.lock`) y declara licencia MIT, lo que facilita reproducir el build en entornos con requisitos de procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de correccion tiene evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible (no se indica el numero de parametros del modelo; la cuantizacion IQ2_S es de muy baja precision, pero sin el recuento de parametros no se puede calcular).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime es ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`) o Lemonade (`lemonade pull loom-draft/bartowski-LingSante-3.1-air-VL-loom`), aunque el autor advierte de que Lemonade y `hrx-loom` 0.3.0 todavia no pueden servir este paquete.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-LingSante-3.1-air-VL-loom` | no disponible | 40.960 | Loom (.loom) | MIT | Paquete draft para Strix Halo, sin mediciones |
| `bartowski/LingSante-3.1-air-VL-GGUF` | no disponible | no disponible | GGUF | MIT (segun el paquete) | Checkpoint fuente, ejecutable con llama.cpp |
| Otros modelos GGUF para Strix Halo | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ninguna puerta de correccion tiene evidencia registrada; no hay garantia documentada de que la salida coincida con llama.cpp.
- La entrada de imagen no esta soportada en Loom, pese a que el modelo upstream es multimodal (etiqueta VL).
- Tool calling, razonamiento y muestreo estan marcados como "not determined".
- Concurrencia limitada a 1 peticion simultanea.
- Salida limitada a 4.096 tokens por peticion.
- Repositorio con 0 descargas, 0 likes y 0.0 GB de tamano: posible paquete incompleto o sin pesos alojados.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo subyacente.
- Licencia MIT declarada, pero conviene verificar la licencia del modelo base original antes de uso comercial en produccion.
- No se han publicado benchmarks ni mediciones de rendimiento en la plataforma objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-LingSante-3.1-air-VL-loom
- Checkpoint fuente: https://huggingface.co/bartowski/LingSante-3.1-air-VL-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
