# loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom

## Resumen

`loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado en Q4_K_M del modelo Nanbeige 4.3 de 33B de parametros, en su version publicada por bartowski. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce pesos GGUF existentes a un runtime especifico (Loom, sobre ROCm/hrx-system) orientado a hardware AMD, en concreto APUs Strix Halo (gfx1151).

El paquete lo publica el usuario `loom-draft` mediante la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso de generacion. Su relevancia es acotada pero practica: permite ejecutar un modelo de 33B cuantizado en un entorno que no usa llama.cpp, con una API compatible con OpenAI (`/v1/chat/completions`), y sirve como banco de pruebas del ecosistema Loom en GPUs integradas AMD.

La informacion disponible sobre el modelo subyacente (arquitectura, datos de entrenamiento, idiomas, benchmarks) no esta en la model card: esta solo describe el paquete Loom, el procedimiento de arranque y las puertas de correccion. Todo lo que no aparece explicitamente se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Nanbeige 4.3; la tarjeta no describe la arquitectura) |
| Parametros totales | 33B (segun el nombre del checkpoint; no confirmado en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas `.loom` y `weights.loom` |
| Modelo base | `bartowski/Nanbeige_Nanbeige4.3-33B-GGUF` @ `9beb684` |
| Tamano del repo | 0,0 GB reportado por Hugging Face |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Generador | `loom-port` commit `85a695125d`, sobre ROCm/hrx-system `cffb8e5e85` |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

La tarjeta no documenta la arquitectura del modelo Nanbeige 4.3-33B ni su proceso de entrenamiento: no hay datos de numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Lo unico verificable es que el artefacto publicado es un port de un GGUF Q4_K_M ya existente (`Nanbeige_Nanbeige4.3-33B-Q4_K_M.gguf`) y que el port se realizo con `loom-port` en modo generador puro, sin LLM en el bucle.

El componente tecnico diferencial de este repositorio es el runtime, no el modelo. Loom compila los pesos a programas `.loom` ejecutables sobre ROCm/hrx-system y expone un servidor HTTP con API estilo OpenAI. La tarjeta indica que estos programas son un "draft runtime": la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos, y hay que compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel (`--features=-thin_lto`). El arranque usa dos opciones relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional a traves de `/v1/chat/completions` con formato de mensajes OpenAI.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida acotada a 4.096 tokens por respuesta (valor del preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado"; la tarjeta marca "no aplicable" para el esfuerzo de razonamiento.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion de Loom como alternativa a llama.cpp en APUs AMD: el paquete existe precisamente para medir y validar el runtime Loom sobre Strix Halo (gfx1151) con un modelo de 33B en Q4_K_M, comparando tokens codiciosos y log-probs top-5 contra la referencia de llama.cpp.
- Servicio local de chat con API OpenAI: desplegando `loom-serve` en el puerto 8080 se obtiene un endpoint `/v1/chat/completions` al que se puede apuntar cualquier cliente compatible con OpenAI, util para integrar un modelo de 33B en herramientas internas sin reescribir el cliente.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede recibir contratos, informes o expedientes completos en una sola llamada, aunque el limite de 4.096 tokens de salida obliga a trocear respuestas muy extensas.
- Desarrollo de kernels y validacion de portabilidad: el repositorio incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `agent`, `logits`, `decision`) que permiten a ingenieros de compiladores y runtime comprobar que los kernels generados reproducen el comportamiento numerico de llama.cpp.
- Banco de pruebas de cuantizacion Q4_K_M en hardware de memoria unificada: Strix Halo comparte memoria entre CPU y GPU, y este paquete permite medir latencia y throughput reales de un 33B Q4_K_M en ese escenario con `--pool_backing=fixed`.
- Integracion en Lemonade: el paquete esta pensado para `lemonade pull loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom`, de modo que sirve como caso de prueba para la gestion de modelos locales en ese gestor, aunque hoy requiere el `loom-serve` compilado a mano.
- Reproduccion de referencia en investigacion: al conservar `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`, el paquete documenta comandos, versiones y valores de cada ejecucion, lo que facilita auditar resultados de inferencia en entornos ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay evidencia registrada de ninguna de ellas.

| Puerta de correccion | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | sin medir |
| `golden` | Referencia de llama.cpp sobre el mismo GGUF: tokens codiciosos y top-5 log-probs | sin medir |
| `compare` | Salida codiciosa frente a llama.cpp, token a token | sin medir |
| `kl` | Distancia de las probabilidades de siguiente palabra frente a la matematica exacta del modelo (ejecucion f32) | sin medir |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | sin medir |
| `consistency` | Peticiones concurrentes frente a ejecuciones aisladas | sin medir |
| `spec` | Decodificacion especulativa activada frente a desactivada | sin medir |
| `agent` | Bucle multi-turno de tool calling: renderizado de prompt, reutilizacion de historial, validez de llamadas | sin medir |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | sin medir |
| `sampling` | Comportamiento de temperature, top_k y seed; distribucion del primer token frente a llama.cpp | sin medir |
| `logits` | Lectura de logits en host: argmax a T=0, top-k frente a llama.cpp | sin medir |
| `decision` | Respuestas de decision (choice, score, probabilidades) frente a llama.cpp | sin medir |

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia de orden de magnitud, un checkpoint de 33B en Q4_K_M ocupa del orden de 19-20 GB de pesos; el requisito exacto de memoria del runtime Loom no se indica.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. Es el unico hardware mencionado en la documentacion.
- GPU consumer: no hay datos para tarjetas NVIDIA ni para GPUs AMD discretas; el paquete esta generado contra ROCm/hrx-system y no se declara soporte para otros backends.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull`), aunque la tarjeta advierte que hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Ajustes de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (reserva de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp estan pendientes de repetir.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en escenarios de servidor.

## Comparativa con modelos similares

No hay datos de benchmarks ni de arquitectura del modelo subyacente en la informacion disponible, por lo que no se puede comparar rendimiento con alternativas. La comparativa se limita a aspectos de empaquetado y despliegue.

| Aspecto | Este paquete (Loom) | GGUF original de bartowski | Runtime llama.cpp |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF Q4_K_M | GGUF Q4_K_M |
| Runtime | Loom / hrx-loom sobre ROCm | Cualquiera compatible con GGUF | llama.cpp |
| Estado de madurez | Draft runtime; requiere compilar `loom-serve` | Estable | Estable |
| API | OpenAI `/v1/chat/completions` | Segun el servidor | `llama-server` con API OpenAI |
| Contexto declarado | 40.960 tokens | no disponible en la tarjeta | no disponible en la tarjeta |
| Concurrencia | 1 peticion | no disponible | configurable |
| Licencia | MIT | MIT (heredada) | MIT |
| Hardware objetivo | AMD Strix Halo (gfx1151) | Multiplataforma | Multiplataforma |

## Limitaciones y advertencias

- Es un "draft runtime": la tarjeta advierte que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ninguna puerta de correccion tiene evidencia registrada en Strix Halo: no hay mediciones de `golden`, `compare`, `kl`, `consistency`, `sampling`, `agent` ni del resto. No hay garantia publicada de equivalencia numerica con llama.cpp.
- Tool calling, razonamiento/thinking y muestreo aparecen como "no determinado": no se debe asumir que funcionen en produccion sin validarlos.
- Concurrencia de 1 peticion: no es adecuado como servidor multiusuario sin capa de encolado externa.
- Limite de 4.096 tokens de salida por respuesta, muy por debajo de los 40.960 tokens de contexto de entrada.
- El paquete esta atado a hardware AMD con ROCm (gfx1151); no se declara soporte para NVIDIA ni para otras GPU AMD.
- El tamano del repositorio aparece como 0,0 GB en Hugging Face, lo que sugiere que los pesos no estan alojados o no se reportan en la ficha; conviene verificar la descarga antes de desplegar.
- La licencia MIT se hereda del checkpoint base; no hay restricciones comerciales declaradas, pero tampoco hay documentacion sobre sesgos, idiomas ni riesgos de alucinacion del modelo subyacente.
- El modelo base no incluye informacion sobre datos de entrenamiento, composicion del dataset ni procesos de alineacion, lo que impide evaluar sesgos conocidos.
- Las etiquetas de la tarjeta (`loom`, `gguf`, `strix-halo`) y el pipeline aparecen como "no disponible", lo que limita la integracion automatica con herramientas de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
