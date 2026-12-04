# 1bit-MONSTER/qwen3.5-35b-a3b-loom

## Resumen

qwen3.5-35b-a3b-loom es un paquete de despliegue para el motor Loom (ecosistema ROCm de AMD) que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`, publicado por unsloth bajo el identificador `unsloth/Qwen3.5-35B-A3B-GGUF`. Lo desarrolla el usuario 1bit-MONSTER y su aportacion no es un modelo nuevo, sino un artefacto de ejecucion: programas `.loom` y una tarjeta `model.json` generados con el flujo `loom-skills` sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo" (GPU Radeon 8060S, gfx1151).

El modelo subyacente es Qwen3.5-35B-A3B, un transformer con mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones activos por token, del que esta ficha solo puede confirmar los datos que aparecen en la informacion disponible: la cuantizacion UD-Q4_K_XL, el soporte de tool calling y de razonamiento con etiquetas think, y la existencia de una variante DFlash para decodificacion especulativa.

Su relevancia actual es practica: demuestra que un MoE de 35B cuantizado a 4 bits puede servirse en un APU consumer con memoria unificada y superar a llama.cpp ROCm en decodificacion de contexto corto (+46 %) y en prefill (+67 % a +115 % segun longitud del documento), a costa de perder rendimiento en decodificacion con contextos de 32k (-3 %). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base Qwen3.5-35B-A3B |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (denominacion del modelo base, A3B) |
| Longitud de contexto | 32k verificado en las pruebas de rendimiento (decode a ~32k y prefill de documentos de 32k); maximo nativo no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete); otras cuantizaciones del GGUF base no disponibles en esta ficha |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no modifica los pesos: sirve el GGUF original de unsloth, por lo que la arquitectura corresponde integramente al modelo base Qwen3.5-35B-A3B, un transformer MoE con 35B parametros totales y 3B activos por token. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en la model card del modelo base.

La innovacion tecnica del paquete esta en el runtime. Loom ejecuta el GGUF sobre IREE con un proactor POSIX (o io_uring si hay memlock suficiente), usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activamente las completaciones de GPU (`completion_spin_ns=4294967295`), lo que explica parte de la ventaja en decodificacion corta. Ademas integra decodificacion especulativa DFlash con profundidad 3 activada por defecto, usando como drafter `Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`; la tasa de tokens aceptados no se midio en este paquete. Expone una API compatible con OpenAI en `/v1/chat/completions`.

## Capacidades

- Generacion de texto y razonamiento: el modo thinking esta activado por defecto y se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling estilo OpenAI: acepta el campo `tools` y devuelve `tool_calls`.
- Decodificacion especulativa DFlash con profundidad 3, activa por defecto, con drafter separado.
- Servicio concurrente: probado con 4 peticiones en paralelo (167,2 tok/s agregados).
- Procesamiento de prompts largos: prefill medido hasta documentos de 32k tokens.
- Entrada de imagenes: no soportada por Loom, aunque el modelo upstream la tenga.
- Ajuste de esfuerzo de razonamiento (reasoning effort): no aplicable en este runtime.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU Strix Halo: el paquete arranca con `loom-serve` y ofrece un endpoint compatible con OpenAI, de modo que cualquier cliente que hable con la API de OpenAI funciona sin cambios; encaja en entornos sin GPU dedicada donde se quiere mantener los datos en local.
- Procesamiento de documentos largos por lotes: con prefill de 2.082 a 2.632 tok/s en documentos de 8k a 32k, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que caben en la ventana de 32k.
- Agentes con llamadas a herramientas: el soporte de `tools`/`tool_calls` permite construir agentes que consulten APIs internas, bases de datos o sistemas de ticketing, con el bucle de razonamiento activado por defecto.
- Generacion de codigo asistida en IDE: un MoE de 3B activos mantiene latencia de decodificacion de 85,5 tok/s en contexto corto, suficiente para autocompletado y explicacion de fragmentos en un servidor de desarrollo compartido.
- Servicio multiusuario ligero: con 4 streams agregados a 167,2 tok/s, puede atender a un equipo pequeno (3-5 personas) en tareas de chat y redaccion sin GPU de datacenter.
- Evaluacion y prototipado de runtimes: util para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y la misma maquina, ya que el paquete incluye la metodologia y las cifras de referencia.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT y no requerir servicios en la nube, encaja en productos comerciales internos con restricciones de soberania del dato.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 con Radeon 8060S, GGUF UD-Q4_K_XL, comparando Loom frente a llama.cpp ROCm (misma maquina y sesion; una sola sesion, mediana de 1):

| Metrica | llama.cpp | Loom | Margen | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 58,6 | 85,5 | +46 % | 83,3 | 103 % |
| Decode tok/s, contexto 2k | 48,7 | 74,0 | +52 % | 82,1 | 90 % |
| Decode tok/s, contexto 32k | 44,0 | 42,8 | -3 % | 67,2 | 64 % |
| Prefill tok/s, documento 1k | 1.359,2 | 2.269,4 | +67 % | 8.835,7 | 26 % |
| Prefill tok/s, documento 2k | 1.324,7 | 2.465,2 | +86 % | 8.692,1 | 28 % |
| Prefill tok/s, documento 8k | 1.322,8 | 2.632,4 | +99 % | 7.919,6 | 33 % |
| Prefill tok/s, documento 16k | 1.154,0 | 2.430,7 | +111 % | 7.080,6 | 34 % |
| Prefill tok/s, documento 32k | 968,4 | 2.082,1 | +115 % | 5.842,6 | 36 % |
| 4 streams, decode agregado tok/s | 135,4 | 167,2 | +23 % | 330,9 | 51 % |
| Decodificacion especulativa, tokens aceptados | no medido | no medido | no aplicable | no aplicable | no aplicable |

Notas metodologicas relevantes: el roofline asume 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W; la fila de prompt corto supera el techo modelado (103 %), lo que el autor atribuye a la estimacion del roofline. Las filas de un solo stream usan DFlash profundidad 3 en Loom y ninguna tecnica de drafting en llama.cpp, por lo que la comparacion no es simetrica. La maquina tenia carga media de 4,61 al inicio y 9,4 al final sobre 32 nucleos, de modo que las cifras son un suelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el GGUF UD-Q4_K_XL de un MoE de 35B ocupa del orden de 20 GB; en Strix Halo se sirve desde memoria unificada, no desde VRAM dedicada. Cifra exacta del fichero no disponible.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 32 nucleos, 228 GB/s de ancho de banda efectivo, 85 W sostenidos.
- GPU dedicadas: no hay datos de ejecucion en A100, H100 ni RTX 4090 en la informacion disponible; el paquete esta orientado a AMD ROCm y a memoria unificada.
- GPU consumer: cabe en APUs con memoria unificada amplia (Strix Halo y familia); en GPUs consumer con 24 GB o menos la viabilidad no esta documentada.
- Despliegue: `hrx-loom[hf]==0.3.0` instalado con pipx, `loom-fetch` para materializar el paquete y `loom-serve` como servidor. En hosts con memlock de 8 MiB hay que lanzar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Ajustes de rendimiento: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU) y `--pool_backing=fixed` (pool comprometido por adelantado).
- Latencia y throughput: 85,5 tok/s en decodificacion corta, 42,8 tok/s a 32k de contexto, 2.082 tok/s de prefill a 32k y 167,2 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|---|
| qwen3.5-35b-a3b-loom | 35B | 3B | 32k verificado | MIT | Loom (ROCm/IREE) | Paquete con DFlash y API OpenAI; 85,5 tok/s decode corto en Strix Halo |
| unsloth/Qwen3.5-35B-A3B-GGUF | 35B | 3B | no disponible | MIT (heredada) | llama.cpp, otros | Mismo checkpoint sin empaquetar; 58,6 tok/s decode corto en la misma maquina |
| Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF | 35B | 3B | no disponible | no disponible | Loom (como drafter) | Modelo borrador para decodificacion especulativa, no un asistente autonomo |
| Alternativas de otro fabricante | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

La comparacion relevante es de runtime, no de modelo: Loom y llama.cpp ROCm ejecutan los mismos pesos y difieren en hasta un +115 % en prefill y un -3 % en decode a 32k.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier evaluacion de calidad debe hacerse sobre Qwen3.5-35B-A3B, no sobre este paquete.
- Sin soporte de entrada de imagenes en Loom, pese a que el modelo upstream la tenga.
- El modo thinking esta activado por defecto; en produccion conviene desactivarlo explicitamente si no se necesita para evitar latencia y tokens extra.
- La comparativa de rendimiento no es simetrica: Loom usa DFlash y llama.cpp no, y los argumentos del servidor llama.cpp no se registraron.
- Mediciones con una sola sesion, mediana de 1 y maquina cargada (carga media hasta 9,4 en 32 nucleos): los numeros son un suelo y no deben tratarse como cifras estables.
- El roofline es una estimacion; una fila lo supera, lo que indica incertidumbre en el modelo de techo.
- Tasa de aceptacion del drafter no medida: el beneficio real de la decodificacion especulativa en este paquete es desconocido.
- Requiere un host con memlock suficiente o lanzar el servidor bajo `systemd-run`; sin ello el arranque falla o cae a un camino mas lento.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera del ingles y el chino sin evaluacion propia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Qwen y del drafter DFlash antes de redistribuir.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
