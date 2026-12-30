# AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp

## Resumen

Qwen3-Omni-30B-A3B-AX8860-llama.cpp es una distribucion cuantizada y adaptada del modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Qwen (Alibaba) para su ejecucion en el acelerador NPU AX8860P de AXERA, empaquetada en formato GGUF y sobre una bifurcacion de llama.cpp mantenida por ZHEQIUSHUI. El paquete permite en una sola placa procesar entradas de texto, audio e imagen, y producir salida de texto o texto sincronizado con voz a 24 kHz.

El modelo base tiene 30.532.665.537 parametros totales con una arquitectura Mixture-of-Experts en la que se activan aproximadamente 3.000 millones (de ahi el sufijo A3B). En esta version para AX8860 los pesos principales se almacenan en NVFP4, mientras que las proyecciones multimodales y la cache KV se mantienen en BF16. La ventana de contexto por defecto es de 4.096 posiciones, ampliable hasta 32.768 compartidas entre peticiones concurrentes.

Su relevancia radica en que demuestra un despliegue completo de un modelo omni de 30B en hardware embebido con 20,01 GiB de pico de memoria CMM, admitiendo hasta 16 vias concurrentes con una interfaz compatible con OpenAI y con latencias de primer token de 486 ms en texto puro a 1.375 ms en entrada trimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (thinker) con proyecciones multimodales y modulo de sintesis de voz; runtime llama.cpp |
| Parametros totales | 30.532.665.537 |
| Parametros activos | ~3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | 4.096 por defecto; hasta 32.768 posiciones, compartidas entre vias concurrentes |
| Tipos de cuantizacion | NVFP4 para pesos principales; BF16 para proyecciones multimodales y cache KV |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (etiqueta `other` con `license_name: apache-2.0` en el repo) |
| Formato de pesos | GGUF (libreria llama.cpp) |
| Tamano del repositorio | 27,5 GB |
| Hardware objetivo | AX8860P, NPU de 4 nucleos, Linux AArch64, driver 2.0.0-rearch |
| Modos de salida | Texto; texto + voz a 24 kHz con `--speech` |
| Prefill Width Thinker | 256, 512, 1024, 1280, 1536, 2048, 4096 filas |
| Concurrencia maxima | 16 vias de texto |

## Arquitectura y entrenamiento

El modelo base Qwen3-Omni-30B-A3B-Instruct es un transformer Mixture-of-Experts con un submodelo "thinker" que razona sobre las entradas y un modulo de salida de voz que sintetiza audio. Sobre la arquitectura original, AXERA distribuye pesos en NVFP4 para reducir la huella de memoria, manteniendo en BF16 las partes sensibles a precision (proyecciones multimodales y cache KV). El runtime es una bifurcacion de llama.cpp en la rama `axera-dev` de ZHEQIUSHUI/llama.cpp, acompanada de kernels DSL compilados en `ax-dsl-kernels`, que implementan los grafos de computo del thinker, los codificadores multimodales y el calculo de voz para el NPU de AX8860.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa. Lo que si documenta el autor es la ingenieria de despliegue: grafos de prefill con anchuras de 256 a 4096 filas seleccionadas dinamicamente segun el numero de filas de entrada, planificacion en bloque para 4, 8 y 16 vias, y un modo `--accelerated` en la sintesis de voz que reduce la latencia de primer paquete y el RTF.

## Capacidades

- Generacion de texto conversacional en chino, con soporte de plantilla de chat en el servidor.
- Entrada de audio (WAV mono 16 kHz, por ejemplo 30 segundos) con transcripcion y comprension.
- Entrada de imagen (JPEG, por ejemplo 1920x1080) con descripcion y respuesta a preguntas visuales.
- Entrada combinada de tres modalidades en una misma peticion: audio + imagen + texto.
- Salida de voz a 24 kHz sincronizada con la generacion de texto mediante `--speech`.
- Servicio con API compatible OpenAI (`127.0.0.1:8080`), solo texto, sin autenticacion.
- Concurrencia de hasta 16 vias, con contexto compartido configurable (`CTX=16384` o `32768`).
- Razonamiento en varios pasos no documentado explicitamente; la model card no menciona tool calling ni function calling.

## Casos de uso

- Atencion al cliente por voz en dispositivo: la placa acepta un WAV de 30 segundos y responde con texto y sintesis de voz a 24 kHz; con `--accelerated` el primer paquete de audio baja a 555 ms en instrucciones cortas.
- Analisis de imagen en el borde: una camara envia una JPEG 1080p y el modelo responde a preguntas en modo `omni-text`, con TTFT de 578 ms y 68,9 tok/s de decodificacion en single stream.
- Revision de documentos con contexto de 1.024 tokens: combinando `t1024.txt` con audio e imagen se cubre un flujo de soporte donde se transcribe la llamada, se revisa una captura y se resume el caso (1.375 ms de TTFT, 65,4 tok/s).
- Servidor de chat local multiusuario: con `NP=8 CTX=32768` se sirven 8 conversaciones concurrentes con 165,32 tok/s agregados, adecuado para un despacho pequeno o un laboratorio con red local.
- Asistente de accesibilidad en tiempo real: el modelo describe imagenes y resume audio para usuarios con discapacidad visual o auditiva, con latencias subsegundo en prefill y salida de voz opcional.
- Etiquetado multimodal por lotes en el borde: hasta 16 vias en paralelo procesan fotos y audios sin salir del dispositivo (150-186 tok/s agregados segun la mezcla, pico de 23,26 GiB de CMM).
- Transcripcion y resumen de reuniones grabadas de 30 segundos por fragmento, con salida WAV del resumen hablado (RTF 4,673 en modo por defecto, 0,909 en modo acelerado para voz + pregunta corta).

## Benchmarks y rendimiento

Rendimiento medido por el autor en AX8860P con 4 nucleos NPU exclusivos. TTFT se mide hasta el primer token de texto; un flujo por llamada a `llama-server`, 128 tokens generados.

| Entrada | Filas | Prefill Width | TTFT (ms) | Decodificacion (tok/s) |
|---|---:|---:|---:|---:|
| Texto | 1056 | 1280 | 486,3 | 65,87 |
| Voz | 415 | 512 | 550,6 | 68,73 |
| Imagen | 388 | 512 | 578,3 | 68,91 |
| Voz + imagen | 782 | 1024 | 904,9 | 69,75 |
| Voz + texto | 1444 | 1536 | 774,2 | 65,08 |
| Voz + imagen + texto | 1813 | 2048 | 1374,8 | 65,36 |

Concurrencia de texto (CTX de 16384 a 4 vias y 32768 a 8 y 16 vias):

| Entrada | 4 vias (tok/s) | 8 vias (tok/s) | 16 vias (tok/s) |
|---|---:|---:|---:|
| Texto | 137,11 | 165,32 | 183,79 |
| Voz | 148,33 | 198,66 | 151,74 |
| Imagen | 159,67 | 235,82 | 150,40 |
| Voz + imagen | 147,09 | 164,97 | 186,70 |
| Voz + texto | 128,60 | 130,92 | 142,73 |
| Voz + imagen + texto | 99,24 | 108,71 | no cabe (1.813 filas frente a 1.792 posiciones por via) |

Sintesis de voz (mediana de 3 ejecuciones en caliente):

| Entrada | Filas | Ancho Thinker | Primer paquete por defecto (ms) | Primer paquete acelerado (ms) | RTF por defecto | RTF acelerado |
|---|---:|---:|---:|---:|---:|---:|
| Instruccion corta | 21 | 256 | 1428,05 | 555,82 | 4,675 | 0,836 |
| Voz + pregunta corta | 413 | 512 | 6858,81 | 1801,60 | 5,311 | 0,909 |
| Texto | 1032 | 1280 | 14348,90 | no disponible | 9,365 | no disponible |
| Voz + imagen + texto | 1790 | 2048 | 25237,64 | 5550,88 | 14,288 | 2,852 |

Recursos en `omni-text` con 1.790 filas de entrada y 64 tokens de salida: Prefill mediano 951,36 ms, TTFT 1.378,63 ms, NPU 87,82% de media y 94,00% de pico, CPU 2,31% medio, CMM 20,01 GiB constante.

No se han publicado resultados de benchmarks academicos (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- Hardware especifico: placa AX8860P con NPU de 4 nucleos, Linux AArch64 y driver `2.0.0-rearch`; no es un modelo pensado para GPU convencional.
- Memoria: pico de 20,39 GiB de CMM a una via, 21,44 GiB a 4 vias, 23,14 GiB a 8 vias y 23,26 GiB a 16 vias; requisito de entorno: CMM libre de al menos 32 GiB y memoria Linux disponible de al menos 4 GiB.
- Repositorio de 27,5 GB, con pesos NVFP4 y proyecciones multimodales en BF16.
- SDK requerido: `V0.13.1_20261218190822` para servicio y temporizacion de voz, `V0.14.0_20261225160219` para estadisticas trimodales, `V0.13.0_20261218020302` para seleccion de imagen; librerias AX en `/opt/lib`.
- Software base: Python 3.10 o superior, GNU coreutils, `fuser`, `ldd`.
- Despliegue: scripts `run.sh`, `check.sh` y `bench_warm.sh` del paquete; `run.sh -s 8080` levanta el servidor compatible con OpenAI en `127.0.0.1`; llama-server con `NP` y `CTX` configurables.
- Latencia: TTFT de 486,3 ms (texto) a 1.374,8 ms (trimodal); en modo 16 vias la TTFT maxima es de 23,45 s para voz y 25,65 s para imagen.
- No cabe en GPU de consumo: el modelo requiere el NPU AX8860P y los kernels AX especificos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-AX8860 (este) | 30,5B totales, ~3B activos | 4.096 por defecto, hasta 32.768 | texto, audio, imagen; salida de texto y voz 24 kHz | Apache 2.0 | GGUF para AX8860P |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30,5B totales, ~3B activos | no disponible | texto, audio, imagen; salida de texto y voz | Apache 2.0 | pesos originales en Hugging Face |
| Otros modelos omni de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base de Qwen: la version AX8860 es una cuantizacion NVFP4 y un port especifico para NPU, por lo que no es un modelo nuevo sino una distribucion optimizada para hardware AXERA.

## Limitaciones y advertencias

- El paquete esta atado al NPU AX8860P y al driver `2.0.0-rearch`; no funciona en GPU NVIDIA, AMD ni Apple.
- La cuantizacion NVFP4 puede degradar la precision respecto al modelo base en BF16; la model card no reporta evaluaciones de calidad comparativas.
- La ventana de contexto por defecto es de 4.096 posiciones; a 16 vias con `CTX=32768` solo quedan 1.792 posiciones por via, insuficiente para entradas trimodales de 1.813 filas.
- El servidor OpenAI local no tiene autenticacion; debe mantenerse en `127.0.0.1` y detenerse antes de cambiar de tarea en la placa.
- La sintesis de voz a una via en modo por defecto tiene RTF alto (4,590-14,288), es decir, mas lento que tiempo real; solo el modo `--accelerated` se acerca o supera tiempo real en tareas cortas.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion; la model card esta en chino y no detalla el dataset de entrenamiento.
- El calculo del modelo puede alucinar como cualquier LLM; no se documentan salvaguardas de contenido.
- El repositorio mezcla la etiqueta `license: other` con `license_name: apache-2.0`; conviene verificar la licencia del modelo base en Qwen/Qwen3-Omni-30B-A3B-Instruct antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio llama.cpp modificado: https://github.com/ZHEQIUSHUI/llama.cpp/tree/axera-dev
- PR de integracion de concurrencia y throughput: https://github.com/ZHEQIUSHUI/llama.cpp/pull/26
- Commit de entrega del runtime: https://github.com/ZHEQIUSHUI/llama.cpp/commit/279bdec8572178294a34e48f81ce6c4692b5caff
- Guia de build del runtime: https://github.com/ZHEQIUSHUI/llama.cpp/blob/279bdec8572178294a34e48f81ce6c4692b5caff/tools/omni/qwen3-omni/README.md
- Kernels de grafo (thinker, multimodal, voz): https://github.com/ZHEQIUSHUI/ax-dsl-kernels
- PR de kernels: https://github.com/ZHEQIUSHUI/ax-dsl-kernels/pull/23
- Commit de entrega de kernels: https://github.com/ZHEQIUSHUI/ax-dsl-kernels/commit/faec1c118115ad41000b553eb369a3a083c36f82
- Guia de compilacion y validacion de grafos: https://github.com/ZHEQIUSHUI/ax-dsl-kernels/blob/faec1c118115ad41000b553eb369a3a083c36f82/models/qwen3_omni_30b_a3b/README.md
