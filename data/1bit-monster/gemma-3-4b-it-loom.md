# 1bit-MONSTER/gemma-3-4b-it-loom

## Resumen

`1bit-MONSTER/gemma-3-4b-it-loom` es un empaquetado en formato Loom (`.loom` y `model.json`) del checkpoint GGUF `gemma-3-4b-it-Q8_0.gguf` de Google Gemma 3 4B Instruction-Tuned, publicado por el usuario 1bit-MONSTER. No es un modelo nuevo ni un reentrenamiento: el archivo de pesos es el GGUF Q8_0 sin modificar de `ggml-org/gemma-3-4b-it-GGUF` (commit `d0976223`, sha256 `97b06383…`), y lo que aporta el paquete es un artefacto listo para ejecutarse con `loom-serve` sobre GPU AMD.

El objetivo es doble. Por un lado, ofrecer una alternativa de inferencia nativa para hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el stack Loom (`hrx-loom` 0.3.0), con servidor compatible con la API OpenAI `/v1/chat/completions`. Por otro, documentar la elección de cuantización con una escalera de mediciones: Q8_0 es el cuantizado más pequeño que supera el umbral interno del 95 % de coincidencia en el top-1 frente al F16 de referencia (98,38 % frente a 86,96 % de Q4_K_M).

El modelo base ronda los 3.880 millones de parámetros (3,88 B), con ventana de contexto declarada de 131.072 tokens por petición, hasta 4 peticiones concurrentes y 4.096 tokens máximos de salida según el preset `chat`. Es relevante ahora porque demuestra un camino de despliegue de Gemma 3 en GPUs integradas AMD sin depender de llama.cpp, con cifras de rendimiento medidas y trazabilidad criptográfica del fichero de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (el paquete hereda el modelo base Gemma 3 4B IT; el formato de ejecucion es Loom sobre GGUF) |
| Parametros totales | 3.880.099.328 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens por peticion (segun la tabla de caracteristicas del autor) |
| Tipos de cuantizacion | Q8_0 (paquete principal, 4,13 GB); en la escalera de referencia tambien se miden F16 (7,77 GB), Q4_K_M (2,49 GB) y Q3_K_M (2,09 GB) |
| Idiomas soportados | no disponible (la model card del paquete no los detalla) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF Q8_0 empaquetado como programa Loom (`.loom` + `model.json`); repo de 4,1 GB |
| Modelo base | ggml-org/gemma-3-4b-it-GGUF @ d0976223 |
| Servidor | loom-serve, API compatible OpenAI (`/v1/chat/completions`) |
| Concurrencia | 4 peticiones simultaneas |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Muestreo | temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty, repeat_penalty |
| Descargas del Hub | 477 |
| Fecha de creacion / actualizacion | 2026-12-02 / 2026-12-28 |

## Arquitectura y entrenamiento

El paquete no modifica ni reentrena el modelo: el fichero `parameter/gemma-3-4b-it-Q8_0.gguf` es, byte a byte, el GGUF Q8_0 publicado por `ggml-org/gemma-3-4b-it-GGUF` en el commit `d0976223747697cb51e056d85c532013931fe52e` (sha256 `97b06383df48336e7d2f9b56b6ce545e0fa476407a62c0bd081b53447a58e644`). No se ejecuto cuantizador ni conversor alguno sobre el fichero. Los detalles de arquitectura interna, composicion de datos de entrenamiento, numero de tokens, uso de RLHF/DPO o tecnicas de alineacion no vienen descritos en la informacion proporcionada y se heredarian del modelo base de Google.

La innovacion tecnica del paquete esta en la capa de ejecucion y en la metodologia de seleccion de cuantizacion. Loom compila programas `.loom` y un preset `chat` que se ejecutan sobre GPU AMD mediante `hrx-loom`. El autor justifica la eleccion de Q8_0 con una medicion de divergencia KL frente al F16 de referencia usando `llama-perplexity --kl-divergence` de un fork de llama.cpp en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de `wikitext-2-raw`. Los resultados son: F16 de referencia con PPL 19,2522 ± 1,18110; Q8_0 con KLD media 0,0031 y 98,38 ± 0,20 % de coincidencia top-1; Q4_K_M con KLD 0,1277 y 86,96 ± 0,53 %; y Q3_K_M (sin imatrix) con KLD 0,2988 y 80,15 ± 0,62 %. La regla declarada es escoger el cuantizado medido mas pequeno que supere el 95 % de coincidencia top-1, umbral que Q8_0 cumple y Q4_K_M no.

Ademas de la puerta de fidelidad numerica, la model card documenta una puerta `golden` superada en modo `LEVEL=full` el 2026-12-22 (pkg_hash `8667a4138885`, 24 prompts con documentos de 1k a 32k tokens), comparando tokens greedy y top-5 log-probs contra la referencia de llama.cpp sobre el mismo GGUF, y una puerta `compare` tambien superada, en la que las divergencias token a token son empates cercanos. La puerta `kernel_tests` figura como "sin evidencia".

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno mediante plantilla de chat del modelo base.
- Servidor compatible con la API OpenAI `/v1/chat/completions`, lo que permite usarlo con clientes y SDK existentes apuntando a `127.0.0.1:8080`.
- Ventana de contexto de 131.072 tokens por peticion, con hasta 4 peticiones concurrentes.
- Control de muestreo completo: temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Limite de salida configurable por preset con valor por defecto de 4.096 tokens.
- Tool calling / function calling: no aplicable en este paquete; la plantilla de chat no define formato de herramientas y la puerta de agente se omite.
- Modo de razonamiento o thinking: no aplicable (`thinking: never`).
- Decodificacion especulativa: no aplicable; no hay bloque `draft` en `llm_config.json`.
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la admite.
- Entrada o salida de audio: no determinado.
- Capacidades multilingues: no detalladas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD Ryzen AI Max+ 395: el modelo se sirve con `loom-serve` sobre la GPU integrada gfx1151 y expone un endpoint compatible con OpenAI, de modo que cualquier cliente existente puede consumirlo sin reescribir integraciones.
- Atencion al cliente y QA con documentos largos: los 131.072 tokens de contexto permiten cargar manuales, politicas o expedientes completos en un prompt unico; la puerta `golden` de 1k a 32k tokens respalda la fidelidad en ese rango.
- Procesamiento por lotes de resumenes en hardware sin NVIDIA: con un prefill de 2.147 tok/s en prompts de ~1,2k tokens y 1.011 tok/s a ~35k, es viable preprocesar corpus medianos en una maquina compacta.
- Servicio multiusuario ligero: cuatro peticiones concurrentes con un rendimiento agregado de 190,2 tok/s en decodificacion permiten atender pequenos equipos internos o prototipos de aplicacion.
- Despliegue en entornos con requisitos de trazabilidad: la cadena de procedencia (commit del repo `ggml-org`, sha256 del GGUF fuente y coincidencia con el fichero publicado) facilita auditorias de suministro de software y verificacion de integridad de artefactos.
- Experimentacion comparativa de cuantizaciones: la escalera Q8_0 / Q4_K_M / Q3_K_M frente a F16 documenta el compromiso entre 4,13 GB y 2,09 GB de disco y la perdida de fidelidad medida (KLD de 0,0031 a 0,2988), util para decidir cuantizaciones en otros modelos.
- Investigacion sobre decodificacion en GPU integrada: las cifras de `perf.py` (50,59 tok/s de decode, 2.111,9 tok/s de prefill a ~2,3k, 43,2 tok/s tras ~32k de contexto) sirven de linea base publicada para hardware Strix Halo.

## Benchmarks y rendimiento

Fidelidad frente a la referencia F16 (instrumento: `llama-perplexity --kl-divergence` de un fork de llama.cpp en CPU, 16 ventanas de 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD media vs F16 | Coincidencia top-1 |
|---|---|---|---|
| `gemma-3-4b-it-f16.gguf` (referencia) | 7,77 GB | 0,0000 | 100,00 % |
| `gemma-3-4b-it-Q8_0.gguf` (este paquete) | 4,13 GB | 0,0031 | 98,38 ± 0,20 % |
| `gemma-3-4b-it-Q4_K_M.gguf` | 2,49 GB | 0,1277 | 86,96 ± 0,53 % |
| `gemma-3-4b-it-local-Q3_K_M.gguf` | 2,09 GB | 0,2988 | 80,15 ± 0,62 % |

La perplexidad del F16 de referencia es 19,2522 ± 1,18110. No hay benchmarks de tareas publicados (MMLU, HumanEval, GSM8K u otros).

Rendimiento medido sobre el paquete Q8_0 con `loom-benchmark perf.py` (2026-12-22, AMD Ryzen AI Max+ 395 gfx1151, `hrx-loom` 0.3.0, preset `chat`, `completion_spin_ns=4294967295`, `--pool_backing=fixed`):

| Metrica | Valor |
|---|---|
| Decodificacion greedy (300 tokens) | 50,59 tok/s |
| Decodificacion tras prompt de ~2k (256 tokens) | 48,88 tok/s |
| Decodificacion tras contexto de ~32k | 43,2 tok/s |
| Prefill a ~1,2k tokens | 2.147,6 tok/s |
| Prefill a ~2,3k tokens | 2.111,9 tok/s |
| Prefill a 8.522 tokens | 1.744,0 tok/s |
| Prefill a 17.350 tokens | 1.426,5 tok/s |
| Prefill a 34.967 tokens | 1.011,8 tok/s |
| 4 flujos concurrentes (`c4_steady.py`) | 190,2 tok/s agregados (mediana de 3 pasadas) |

El autor advierte de que las mediciones se hicieron en una maquina compartida con otra carga en GPU y CPU, por lo que las cifras son un suelo y no un valor de maquina en reposo. No hay fila comparativa con llama.cpp para este paquete Q8_0; la comparativa anterior correspondia al paquete Q4_K_M y no se traslada.

## Requisitos de hardware

- Inferencia de referencia en GPU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) bajo Loom; el paquete se genero en esa plataforma.
- El fichero de pesos Q8_0 ocupa 4,13 GB y el repositorio 4,1 GB, por lo que la memoria de GPU debe acomodar como minimo el modelo mas el pool fijado (`--pool_backing=fixed`) y las reservas del preset `chat`.
- VRAM estimada: no disponible; la model card no desglosa el consumo de memoria del preset.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (unica plataforma con mediciones publicadas). No se documentan resultados en A100, H100 u otras GPUs NVIDIA.
- Compatibilidad con GPUs de consumo: el hardware Strix Halo es una APU de consumo; no hay datos para tarjetas graficas de escritorio.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (preset `chat`, `--device=amdgpu://?completion_spin_ns=4294967295`, `--pool_backing=fixed`). El GGUF subyacente es tambien el archivo de `ggml-org/gemma-3-4b-it-GGUF`, por lo que en principio es ejecutable con llama.cpp, aunque no se ofrecen mediciones en este paquete.
- Latencia y throughput: 50,59 tok/s de decodificacion en 300 tokens, 43,2 tok/s tras ~32k de contexto y 190,2 tok/s agregados con 4 flujos; latencia de primer token no disponible.
- Ajustes que afectan al rendimiento: `completion_spin_ns=4294967295` activa espera activa en CPU mientras la GPU trabaja, ajuste usado en las mediciones.
- Restricciones de concurrencia: hasta 4 peticiones simultaneas y 4.096 tokens de salida por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-3-4b-it-loom (este) | 3,88 B | 131.072 tokens | Q8_0: 98,38 % top-1 vs F16; 50,59 tok/s decode (Strix Halo) | gemma | Paquete Loom en Hugging Face, 477 descargas |
| ggml-org/gemma-3-4b-it-GGUF | 3,88 B | heredado de Gemma 3 4B IT (no detallado aqui) | 100 % top-1 como referencia F16; PPL 19,2522 | gemma | Publico en Hugging Face, repositorio base upstream |
| google/gemma-3-4b-it | 3,88 B | no disponible en esta informacion | no disponible | gemma | Publico, incluye vision (no soportada por Loom) |
| Otros cuantizados del mismo modelo (Q4_K_M 2,49 GB, Q3_K_M 2,09 GB) | 3,88 B | heredado | 86,96 % y 80,15 % top-1 respectivamente | gemma | GGUF publico o generado con `llama-quantize` |

El paquete se diferencia de los GGUF upstream por el runtime (Loom sobre AMD, API OpenAI) y por la documentacion de fidelidad; no por pesos ni por capacidad. Alternativas de otros fabricantes del mismo tamano no se evaluan en la informacion disponible.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier caracteristica, sesgo o limitacion del modelo base Gemma 3 4B Instruction-Tuned aplica integramente.
- No hay soporte de tool calling ni de modo de razonamiento: la plantilla de chat no define formato de herramientas y el preset fija `thinking: never`.
- La entrada de imagen del modelo base no esta disponible bajo Loom.
- El soporte de audio esta sin determinar.
- La cuantizacion Q8_0 reduce el tamano a 4,13 GB pero introduce divergencia numerica medible: KLD media 0,0031 y 98,38 % de coincidencia top-1, es decir, alrededor del 1,6 % de tokens con top-1 distinto al F16 en el test de wikitext-2-raw.
- El umbral del 95 % de coincidencia top-1 es una regla interna del autor, no un estandar externo; la eleccion de Q8_0 descarta Q4_K_M pese a ocupar un 40 % menos de disco.
- La puerta `kernel_tests` no tiene evidencia registrada, por lo que la correccion de los kernels generados no esta verificada por tests unitarios.
- Las cifras de rendimiento se tomaron en una maquina compartida y se describen como suelo; no representan una maquina en reposo ni se acompanan de una linea base de llama.cpp en este mismo paquete.
- Concurrencia limitada a 4 peticiones simultaneas y salida limitada por defecto a 4.096 tokens.
- La plataforma objetivo documentada es exclusivamente AMD Strix Halo (gfx1151) con `hrx-loom` 0.3.0; no se publican resultados en otras GPUs.
- Licencia `gemma`: el uso comercial esta sujeto a los terminos de la Gemma Terms of Use, incluido el requisito de aceptacion y de distribucion de la licencia en redistribuciones; revisar antes de un despliegue en produccion.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de desplegarlo con usuarios finales.
- El paquete tiene 0 "likes" y 477 descargas, con actualizacion reciente (2026-12-28); el ecosistema es joven y conviene fijar versiones de `hrx-loom` y hashes en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Referencia de commit del base model: ggml-org/gemma-3-4b-it-GGUF @ d0976223747697cb51e056d85c532013931fe52e
