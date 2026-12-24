# loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue para el runtime Loom: un conjunto de programas `.loom` y una tarjeta `model.json` que permiten ejecutar, sin modificar, el checkpoint GGUF `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF` (fichero `gemma4-coding-Q4_K_M.gguf`). El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `85a695125d`), sin LLM en el bucle de generacion, compilada contra `ROCm/hrx-system` (commit `cffb8e5e85`).

El modelo subyacente es un derivado afinado de Gemma de 12.000 millones de parametros orientado a generacion de codigo, preparado en cuantizacion Q4_K_M (aproximadamente 4 bits por peso). El interes de la publicacion es el motor: Loom es un runtime para GPU AMD que sirve una API compatible con OpenAI (`/v1/chat/completions`) y que, segun las mediciones del propio autor, alcanza un prefill entre un 5 % y un 50 % superior a llama.cpp ROCm en un AMD Strix Halo a 85 W, aunque pierde un 19 % en decodificacion con contexto de 32k.

Es relevante ahora porque buena parte de la instrumentacion para modelos de codigo de 12B se orienta a CUDA; esta entrada documenta una alternativa empírica sobre hardware AMD integrado, con cifras de rendimiento y advertencias claras sobre su estado de madurez (runtime en borrador, sin pruebas de correccion registradas y limitado a una peticion concurrente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint GGUF derivado de Gemma; la model card del paquete no detalla la arquitectura) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion en Loom |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado como programas `.loom` y `model.json` |
| Tamano del repositorio | 0,1 GB |
| Contexto configurado en llama.cpp de referencia | 65.536 (`-c 65536`) |
| Concurrencia | 1 peticion simultanea |
| Tokens maximos de salida | 4.096 (ajuste `max_tokens` del preset) |
| Descargas | 159 |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-20 |

## Arquitectura y entrenamiento

La model card de este paquete no documenta el entrenamiento del modelo subyacente: no indica numero de tokens, composicion del dataset, uso de RLHF/DPO ni detalles de la arquitectura interna. Toda la informacion tecnica disponible corresponde a la cadena de despliegue.

`loom-port` traduce el GGUF original a kernels y programas Loom especificos para la GPU destino. El paquete se sirve con `loom-serve` y, en el modo medido, con dos ajustes reseñables: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en curso), y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de usar memoria elastica. Segun la documentacion, no hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda fuera de juego en las mediciones (n/a).

## Capacidades

- Generacion de texto y de codigo: el checkpoint base esta etiquetado como `coder`; el paquete sirve conversaciones mediante API estilo OpenAI.
- Contexto largo de hasta 40.960 tokens por peticion, con prefill medido hasta documentos de 32k.
- Prefill de documentos largos: 1.012,6 tok/s con 1k, 1.039,1 tok/s con 2k, 927,8 tok/s con 8k, 770,0 tok/s con 16k y 574,5 tok/s con 32k.
- Decodificacion: 27,9 tok/s con prompt corto, 26,4 tok/s con contexto de 2k y 18,0 tok/s con contexto de 32k.
- API HTTP compatible con `/v1/chat/completions`.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP ni drafter publicado).
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene, segun la tarjeta).
- Entrada y salida de audio: no soportadas por Loom (el modelo original si las tiene).
- Muestreo: no determinado.
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Autocompletado y asistencia de codigo en local: con 40.960 tokens de contexto por peticion, el modelo puede recibir un fichero o varios ficheros relevantes completos y generar parches o funciones, sin depender de un servicio en la nube.
- Revision de repositorios medianos: el prefill de 927,8 tok/s a 8k y de 574,5 tok/s a 32k permite indexar un diff o un conjunto de modulos y pedir revisiones sobre el cambio antes de fusionar.
- Autonomia sobre hardware AMD integrado: el paquete esta pensado para Strix Halo a 85 W, de modo que puede desplegarse en un equipo de desarrollo o un mini-PC con GPU AMD sin tarjeta dedicada de cliente.
- Documentacion técnica a partir de codigo: el modelo acepta prompts de hasta 40k tokens, lo que permite pasar un modulo completo y solicitar explicaciones, diagramas de dependencias o listas de funciones exportadas.
- Prototipado de copilotos internos: la API compatible con OpenAI reduce el trabajo de integracion; basta apuntar un cliente existente a `http://127.0.0.1:8080/v1/chat/completions` para evaluar calidad en tareas de codigo bajo licencia MIT.
- Banco de pruebas de motores de inferencia: con las cifras publicadas (prefill de 1.012,6 a 574,5 tok/s segun tamaño; decode de 27,9 a 18,0 tok/s) el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y las mismas peticiones.
- Traduccion entre lenguajes en lotes de ficheros grandes: el limite de 4.096 tokens de salida obliga a trocear respuestas, pero el prefill alto hace viable enviar los ficheros de origen completos dentro del contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Lo que si se publican son mediciones de rendimiento del motor Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` sobre AMD Strix Halo (`DevLab Dispatch`, runner `X2-LA05-S01-D01`), limite de potencia 85 W, mismo GGUF y mismas peticiones, servidor llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, mediana de 3 sesiones (mediana de muestras por sesion: 4 muestras para `decode_2k`, 1 para el resto). Medicion del 2026-12-20.

| Metrica | Loom | Margen frente al mejor llama.cpp | Porcentaje de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 27,9 | +4 % | No calculado |
| Decode tok/s, contexto 2k | 26,4 | +9 % | No calculado |
| Decode tok/s, contexto 32k | 18,0 | -19 % | No calculado |
| Prefill tok/s, documento 1k | 1.012,6 | +50 % | No calculado |
| Prefill tok/s, documento 2k | 1.039,1 | +43 % | No calculado |
| Prefill tok/s, documento 8k | 927,8 | +29 % | No calculado |
| Prefill tok/s, documento 16k | 770,0 | +17 % | No calculado |
| Prefill tok/s, documento 32k | 574,5 | +5 % | No calculado |
| 4 streams, decode agregado | No medido | No medido | No calculado |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica | No calculado |

El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. El roofline no se ha calculado, y las cerraduras de roofline y las fuentes de medicion deberian estar en `info.json`.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion del repositorio. Como referencia de orden de magnitud, un checkpoint de 12B en Q4_K_M ronda los 6-8 GB de pesos, pero la tarjeta no ofrece cifras de consumo de memoria de Loom.
- GPU objetiva: AMD Strix Halo (GPU integrada con memoria unificada), a 85 W en las mediciones publicadas.
- GPU recomendadas: no disponible. El paquete esta generado para AMD y usa el backend `amdgpu://`; no hay datos de NVIDIA ni de GPU de cliente como RTX 4090.
- Encaje en GPU de consumo: no disponible; no se documenta compatibilidad con tarjetas de consumo.
- Despliegue: `loom-serve` de `hrx-loom` 0.3.0 (o build desde el commit `85a695125d` de `loom-port`), o Lemonade mediante `lemonade pull loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom`. No se documenta uso con vLLM, TGI, Ollama ni llama.cpp como servidores del paquete.
- Latencia y throughput: ver tabla de benchmarks (decode 27,9 / 26,4 / 18,0 tok/s; prefill 1.012,6 / 1.039,1 / 927,8 / 770,0 / 574,5 tok/s segun tamaño de documento).
- Ventana de contexto atendida por peticion: 40.960 tokens; salida maxima 4.096 tokens; concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom` | 12B (Q4_K_M) | 40.960 tokens en Loom | Decode 27,9 tok/s corto / 18,0 tok/s a 32k; prefill 1.012,6 tok/s a 1k | MIT | Hugging Face: 159 descargas, 0 likes |
| `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF` (checkpoint base) | 12B (GGUF) | No disponible | No publicado en la informacion disponible | No disponible (MIT en este derivado) | Hugging Face, referenciado como modelo base |
| llama.cpp ROCm `llamacpp-rocm/b1413` sobre el mismo GGUF | 12B (Q4_K_M) | 65.536 (`-c 65536`) | Referencia en las mediciones: decode +4 % a +9 % por encima de Loom a corto y 2k, hasta 19 % por debajo a 32k; prefill entre 50 % y 5 % por debajo de Loom | Herramienta de codigo abierto | Disponible publicamente |

No hay datos de MMLU, HumanEval, GSM8K ni de otros modelos de 12B comparables en la informacion proporcionada; la comparativa se limita al motor de ejecucion sobre el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en borrador: los programas generados proceden de un build de `loom-port` (commit `85a695125d`) con backports del runtime. Segun la tarjeta, `hrx-loom` 0.3.0 publicado y Lemonade todavia no pueden servirlos; hasta que exista una release con esa revision hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Sin pruebas de correccion registradas: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuren como "no evidence" en la tarjeta. No hay verificacion publicada de que la decodificacion coincida token a token con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo no estan verificados. El esfuerzo de razonamiento y la decodificacion especulativa se marcan como no aplicables.
- Modalidad restringida por el runtime: la entrada de imagen y la entrada/salida de audio existen en el modelo original, pero Loom no las soporta en este paquete.
- Concurrencia limitada a una peticion simultanea, con un maximo de 4.096 tokens de salida por peticion; las mediciones de 4 streams aparecen como no registradas.
- Objective de rendimiento: las cifras son de un Strix Halo a 85 W en runners de DevLab; los runners cambian entre sesiones y la decodificacion a 32k es un 19 % mas lenta que el mejor llama.cpp, por lo que cargas con mucho contexto persistente rinden peor.
- Sesgos conocidos: no disponibles (la tarjeta no documenta evaluacion de sesgos).
- Riesgo de alucinacion: no evaluado; al ser un modelo de codigo, cualquier salida debe validarse en compilacion y tests antes de incorporarla a produccion.
- Idiomas: no disponibles. La model card no lista las lenguas soportadas.
- Licencia: MIT en este paquete; quedan por confirmar las condiciones del checkpoint base `yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF` y del modelo Gemma original antes de uso comercial.
- El identificador de modelo en la peticion de ejemplo (`google/gemma-4-12B-it`) no tiene relacion documentada con el checkpoint base en la informacion disponible; conviene verificar que coincide con el preset esperado.
- Sin ficha de pipeline: el campo `pipeline` aparece como no disponible, por lo que no hay metadatos de la tarea declarada en el Hub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/yuxinlu1-gemma-4-12B-coder-fable5-composer2.5-v1-loom
- Checkpoint base en Hugging Face: https://huggingface.co/yuxinlu1/gemma-4-12B-coder-fable5-composer2.5-v1-GGUF
- Repositorio del runtime: https://github.com/ROCm/hrx-system
- Generador: https://github.com/loom-fun/loom-port
- Commit de build de `loom-port`: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion e instalacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks en GitHub Actions: https://github.com/loom-fun/loom-port/actions/runs/50684771839
- Nota: los resultados de busqueda web devueltos corresponden a Loom (grabador de pantalla) y Loom (moda francesa), marcas sin relacion con el runtime aqui descrito; no se ha encontrado informacion adicional sobre este paquete.
