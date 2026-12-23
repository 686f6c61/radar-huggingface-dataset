# loom-draft/unsloth-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen4-35B-A3B-loom` es un paquete de inferencia en formato Loom (programas `.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, concretamente de la cuantizacion `UD-Q4_K_XL`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (compilacion `85a695125d`), sin ninguna LLM en el bucle. No es un modelo nuevo: es una adaptacion de servido del modelo Qwen4-35B-A3B para la pila Loom de AMD sobre hardware Strix Halo (ROCm/hrx-system).

El interes principal es que permite ejecutar este modelo MoE sobre una APU AMD Strix Halo mediante el servidor `loom-serve` o Lemonade, con un rendimiento en decodificacion ligeramente superior a llama.cpp ROCm/Vulkan en el mismo dispositivo (entre un 10 % y un 15 % mas en tokens por segundo de decodificacion) y un rendimiento de prefill mucho menor (entre un 75 % y un 78 % por debajo). La ficha debe leerse con cautela: el autor etiqueta el runtime como borrador, las barreras de correccion no tienen evidencia publicada y la tarjeta no documenta parametros, arquitectura ni benchmarks del modelo en si.

Por tanto, esta ficha cubre dos cosas: lo que el paquete declara de forma verificable (formato, contexto servido, rendimiento medido) y las incognitas, que son muchas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (se deduce MoE por el sufijo A3B y por la etiqueta `base_model`, pero la tarjeta no detalla la arquitectura) |
| Parametros totales | 35B segun el nombre del modelo; no confirmado en la tarjeta |
| Parametros activos | 3B segun el sufijo A3B; no confirmado en la tarjeta |
| Longitud de contexto | 40.960 tokens por peticion (contexto servido declarado) |
| Tipos de cuantizacion | solo el peso empaquetado: `UD-Q4_K_XL` del GGUF de Unsloth; no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | paquete Loom (`.loom` + `model.json`) a partir de GGUF `UD-Q4_K_XL` shard `00001-of-00002` |

Datos adicionales del paquete: concurrencia declarada de 1 peticion simultanea, `max_tokens` de preset 4.096 y checkpoint base `unsloth/Qwen4-35B-A3B-GGUF`. No hay `pipeline` asociado en Hugging Face y el modelo tiene 414 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La tarjeta no describe arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni post-entrenamiento (RLHF, DPO ni SFT): todo ello es "no disponible". Lo unico que se puede afirmar con la informacion proporcionada es que el paquete envuelve un checkpoint GGUF preexistente de Unsloth denominado Qwen4-35B-A3B, cuanzado a `UD-Q4_K_XL`, sin modificacion de pesos ("unmodified GGUF checkpoint").

La innovacion tecnica del paquete no esta en el modelo sino en el compilador de ejecucion: `loom-port` traduce el GGUF a programas `.loom` que ejecuta `hrx-system` (ROCm) sobre GPU AMD. Las opciones de servido documentadas son `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU a costa de consumo de CPU, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elastica. No hay informacion sobre decodificacion especulativa aplicable: la tarjeta indica que no existe cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, y marca la decodificacion especulativa como no aplicable.

## Capacidades

- Generacion de texto conversacional via endpoint compatible con OpenAI `/v1/chat/completions`.
- Ventana de contexto de 40.960 tokens por peticion, con el limite practico declarado en la tarjeta.
- Salida maxima de 4.096 tokens por defecto (valor del preset `max_tokens`).
- Concurrencia de 1 peticion simultanea; las pruebas de 4 flujos paralelos aparecen en la tabla de rendimiento pero sin valor medido.
- Entrada de imagen: no soportada por Loom, aunque el modelo aguas arriba si la tiene (segun la propia tarjeta).
- Entrada y salida de audio: no aplicable.
- Tool calling / function calling: no determinado.
- Razonamiento o modo de pensamiento: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Muestreo: no determinado.
- Multi-step reasoning y uso como agente: no determinado.

Las tres filas con signo de interrogacion (`tool calling`, `reasoning` y `sampling`) aparecen asi en la tabla de caracteristicas del autor y no tienen evidencia de verificacion.

## Casos de uso

- Servido local conversacional en una APU AMD Strix Halo: el caso mas directo y el unico respaldado por la documentacion. Se ejecuta `loom-serve` con el preset del paquete y se consume mediante la API `/v1/chat/completions` con peticiones de hasta 40.960 tokens de contexto.
- Inferencia local en entornos sin GPU NVIDIA: el paquete esta dirigido a `amdgpu://` y a Strix Halo, por lo que encaja en estaciones de trabajo o nodos con APU AMD donde no hay CUDA. Su utilidad depende de aceptar el prefill mas lento que llama.cpp.
- Despliegue integrado con Lemonade: `lemonade pull loom-draft/unsloth-Qwen4-35B-A3B-loom` permite incorporar el modelo a una instalacion existente de Lemonade, siempre que la version de `hrx-loom` incluya la revision de runtime necesaria.
- Procesado de documentos largos de hasta 32k-40k tokens en local: la ventana de contexto y las medidas de prefill a 32k (255,9 tok/s) permiten procesar documentos medianos, aunque el coste de prefill es entre un 76 % y un 78 % peor que llama.cpp, lo que desaconseja este paquete para cargas dominadas por prefill.
- Chat de alta interactividad con respuestas en decodificacion a ~48 tok/s: la velocidad sostenida de decodificacion (48,6 tok/s con prompt corto, 47,2 tok/s tras 32k de contexto) es suficiente para lectura humana en tiempo real. La caida de velocidad con el contexto es pequena (1,4 tok/s entre prompt corto y 32k).
- Evaluacion experimental de la pila Loom: el paquete sirve como banco de pruebas reproducible para quien quiera medir generacion de kernels de `loom-port` frente a llama.cpp ROCm sobre el mismo GGUF y el mismo runner.

No se recomienda incluirlo en produccion con datos sensibles ni en flujos criticos mientras las barreras de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuren sin evidencia.

## Benchmarks y rendimiento

Los unicos datos disponibles son de rendimiento de inferencia sobre AMD Strix Halo a 85 W (AMD DevLab Dispatch, runner X2-LA03-S04-D06), medidos el 2026-12-20, comparando Loom contra llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion proporcionada.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion, prompt corto (tok/s) | 48,6 | +10 % | no medida |
| Decodificacion a 2k de contexto (tok/s) | 47,8 | +10 % | no medida |
| Decodificacion a 32k de contexto (tok/s) | 47,2 | +15 % | no medida |
| Prefill de documento de 1k (tok/s) | 251,3 | -75 % | no medida |
| Prefill de documento de 2k (tok/s) | 252,9 | -76 % | no medida |
| Prefill de documento de 8k (tok/s) | 250,6 | -78 % | no medida |
| Prefill de documento de 16k (tok/s) | 255,9 | -77 % | no medida |
| Prefill de documento de 32k (tok/s) | 255,9 | -76 % | no medida |
| 4 flujos, decodificacion agregada | no medido | — | no medida |
| Decodificacion especulativa (tokens aceptados) | no aplicable | — | no medida |

Metodologia relevante: Loom se sirve con espera activa y el preset publicado; llama.cpp con sus valores por defecto mas `-ngl 99 -cram 0 -c 65536 -np 1`. Valores como mediana de 3 sesiones, y cada sesion como mediana de sus muestras (4 muestras para `decode_2k`, 1 muestra para el resto). Sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de ±3 % se considera empate. El roofline no se ha calculado. El margen se calcula frente al mejor resultado medido de llama.cpp (ROCm o Vulkan).

La tabla de caracteristicas original incluye una fila con signo de interrogacion para `launch` y el texto de correccion queda cortado en el documento, por lo que no hay resultados de `kl` ni de `compare` publicados.

## Requisitos de hardware

- Hardware objetivo declarado: AMD Strix Halo (APU), ejecutado via `amdgpu://` con la pila `hrx-system` de ROCm.
- VRAM estimada: no disponible en la documentacion. La cuantizacion es `UD-Q4_K_XL` sobre 35B de parametros totales, pero la tarjeta no publica huella de memoria ni pool reservado.
- GPU recomendadas: no hay lista de GPU soportadas; las mediciones unicamente cubren Strix Halo en runners de AMD DevLab Dispatch a 85 W.
- GPU de consumo: no aplicable al planteamiento actual (drivers ROCm y `hrx-system` sobre APU); no hay evidencia de soporte en GPUs de consumo discretas.
- Despliegue: Lemonade (`lemonade pull loom-draft/unsloth-Qwen4-35B-A3B-loom`) o `loom-serve` a mano. La tarjeta advierte de que `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y que hay que compilar `loom-serve` desde el commit de `loom-port` `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decodificacion de 47-49 tok/s y prefill de ~250-256 tok/s segun la tabla anterior.
- Ajuste recomendado: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (memoria preasignada).

## Comparativa con modelos similares

| Criterio | Loom (este paquete) | llama.cpp ROCm b1413 sobre el mismo GGUF | Checkpoint base `unsloth/Qwen4-35B-A3B-GGUF` |
|---|---|---|---|
| Formato | `.loom` + `model.json` | GGUF original | GGUF `UD-Q4_K_XL` |
| Hardware objetivo | AMD Strix Halo (`amdgpu://`) | ROCm/Vulkan | generico |
| Decodificacion, prompt corto | 48,6 tok/s | hasta -10 % | no aplicable |
| Decodificacion a 32k | 47,2 tok/s | hasta -15 % | no aplicable |
| Prefill de documento | ~251-256 tok/s | entre +75 % y +78 % | no aplicable |
| Contexto servido | 40.960 tokens, 1 peticion | nativo, sin techo declarado | indicado por la fuente original de Unsloth |
| Tool calling / razonamiento | no determinado | depende del modelo subyacente | no disponible |
| Licencia | MIT | no aplica (es un motor) | MIT segun esta tarjeta |
| Estado | borrador de runtime, sin gates de correccion con evidencia | estable | upstream |

No se dispone de comparativa frente a otros motores (vLLM, TGI, Ollama) ni frente a paquetes Loom de otros modelos, porque no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: la tarjeta indica explicitamente que los programas provienen de `loom-port` `85a695125d` con backports de runtime y que las versiones publicadas de `hrx-loom`, 0.3.0, y Lemonade no pueden servirlos todavia. Hasta que una version incluya esa revision hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: las cuatro barreras (`kernel_tests`, `golden`, `compare` y `kl`) figuran sin evidencia. No hay garantia publicada de que las salidas coincidan token a token con la referencia de llama.cpp ni de que las probabilidades del siguiente token se aproximen a la aritmetica exacta del modelo.
- Rendimiento de prefill muy pobre en relacion con llama.cpp: entre un 75 % y un 78 % por debajo con solo llamar por defecto a llama.cpp. Cargas con muchos documentos largos o prompts extensos resultaran claramente mas lentas.
- Una sola peticion simultanea: con concurrencia declarada de 1, el servido en produccion con varios usuarios no se ha caracterizado; la fila de 4 flujos no tiene valor medido.
- Sin decodificacion especulativa: el GGUF no tiene cabecera MTP ni hay drafter publicado para este modelo, por lo que no se aprovecha esa tecnica.
- Entrada de imagen no soportada por Loom, aunque el modelo aguas arriba si la tiene: se pierde una capacidad del modelo base.
- Capacidades clave sin determinar: tool calling, modo de razonamiento y esfuerzo de razonamiento estan marcados como "no determinados" en la tarjeta; no conviene asumirlas.
- Idiomas no disponibles, sesgos no documentados y riesgo de alucinacion no evaluado por el autor en la informacion proporcionada.
- Benchmark de una sola GPU y un solo limite de potencia (Strix Halo, 85 W) con runners que cambian entre sesiones; los autores reconocen un ruido de ±3 % en el mismo runner.
- Licencia MIT declarada en la tarjeta del paquete; no hay verificacion adicional de las restricciones de la licencia del modelo base en la informacion proporcionada.
- Contexto efectivo limitado a 40.960 tokens por peticion, por debajo del techo que la fuente original (Unsloth) probablemente indique para el modelo nativo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen4-35B-A3B-loom
- Checkpoint base GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta de generacion loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de mediciones (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50680483200
