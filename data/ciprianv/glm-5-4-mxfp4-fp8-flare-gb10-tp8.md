# ciprianv/glm-5.4-mxfp4-fp8-flare-gb10-tp8

## Resumen
GLM-5.4-MXFP4-FP8 en formato Flare es un paquete de ejecucion publicado por ciprianv (github.com/ciprianveg/gb10-hyperflare) que prepara el modelo base Inferact/GLM-5.4-MXFP4-FP8 para servir con paralelismo de tensor 8 (TP8) sobre un clúster de 8 nodos NVIDIA DGX Spark GB10 (arquitectura SM121) conectados mediante RoCE. No es un entrenamiento nuevo: es un core de runtime con el drafter especulativo DFlash2 (Inferact/GLM-5.4-DFlash2) y soporte nativo de visión y vídeo, empaquetado junto con un binario `flare-linux-aarch64` que incorpora las modificaciones de transporte dual-rail RoCE que este core necesita.

La relevancia práctica es que permite ejecutar un modelo de la familia GLM-5.4 en cuantización MXFP4/FP8 sobre hardware de escritorio/edge de NVIDIA (DGX Spark) en lugar de centros de datos, con una ventana de contexto efectiva de alrededor de 1,2 millones de tokens en su pool de KV cache y hasta 4 streams concurrentes. El repositorio contiene unicamente el core de runtime (0,1 GB), no los pesos completos: el modelo base se descarga por separado mediante el propio cliente de Flare.

Los datos públicos del repositorio son escasos (0 descargas, 0 likes, creado el 30 de diciembre de 2026) y no incluyen la model card original del modelo base, por lo que varias especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); runtime Flare con decodificacion especulativa DFlash2 (MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Pool de KV cache de ~1,2 millones de tokens; pruebas verificadas hasta 400.070 tokens (NIAH) |
| Tipos de cuantizacion | MXFP4 y FP8 (segun nombre y base model: Inferact/GLM-5.4-MXFP4-FP8) |
| Idiomas soportados | no disponible |
| Licencia | Otra; `license_name: glm-5.4` (enlace a LICENSE en Inferact/GLM-5.4-MXFP4-FP8) |
| Formato de pesos | Paquete de core Flare (descargable con `flare download`), distribucion TP8 multi-nodo; no es un GGUF ni un safetensors suelto |

Otras especificaciones del paquete:

| Parametro | Valor |
|---|---|
| Modelo base | Inferact/GLM-5.4-MXFP4-FP8 |
| Draft model | Inferact/GLM-5.4-DFlash2 |
| Libreria | flare |
| Pipeline | text-generation |
| Hardware objetivo | 8x NVIDIA DGX Spark GB10 (SM121), TP8 sobre RoCE |
| Concurrencia maxima | 4 streams |
| Tamano del repo | 0,1 GB |
| Binario incluido | `flare-linux-aarch64` (alias `flare-linux-x86_64`) |
| Hash binario | sha256 `91249f8755a68754d8084564c018dde6ee6a71b6572fb3dda4fa78262d490963`, md5 `b304047b7f23d10839575e121cc6b548` |

## Arquitectura y entrenamiento
El paquete no documenta la arquitectura interna del modelo base GLM-5.4 ni sus datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, RLHF, DPO u otras fases de alineamiento. Lo que si documenta el repositorio es la arquitectura de servicio: un core Flare que reparte el modelo con tensor parallelism de grado 8 entre 8 nodos GB10, con transporte dual-rail RoCE y verificacion de firma del publicador (`publisher.json`, firmante `ciprianv`).

Como innovaciones tecnicas destacables aparecen la decodificacion especulativa mediante el draft model DFlash2, configurable con `--mtp-draft-tokens 6 --no-history-drafts` (o desactivable con `--mtp-draft-tokens 0`), el soporte nativo de vision y video, un pool de KV cache de ~1,2 millones de tokens gestionado de forma automatica (`--kv-cache-limit auto`) y un parametro `reasoning_effort` con valores `low`, `high` y `max`; el modelo no permite desactivar el razonamiento, y `none` se sirve como `max`. El scheduler admite politica `throughput`.

## Capacidades
- Generacion de texto en ingles con razonamiento configurable (`low`, `high`, `max`); no se puede apagar el modo de pensamiento.
- Soporte multimodal nativo de vision y video, segun la model card del paquete.
- Generacion de codigo: la propia model card lo valida con un prompt de juego Snake completo en un unico HTML con JavaScript y canvas (1.702 tokens de salida, 29,3 s).
- Contexto muy largo: prueba needle-in-a-haystack superada a 400.070 tokens con la aguja `BLUE-HERON-7429` (cached=0, PASS).
- Decodificacion especulativa MTP activada por defecto (6 tokens de draft).
- Servicio API compatible con OpenAI en el puerto 8000 del nodo rank 0.
- Concurrencia de hasta 4 streams con planificacion orientada a throughput.
- Tool calling, function calling, uso agentico y multi-step reasoning: no disponible (no documentado en la informacion proporcionada).
- Idiomas: no disponible.

## Casos de uso
- Codigo generado bajo demanda en un equipo de desarrollo con hardware local: el modelo produce una aplicacion jugable completa en una sola respuesta (medido: 58,08 tok/s en modo greedy con `reasoning_effort=low`), lo que permite usarlo como asistente de codigo interactivo sin salida a la nube.
- Analisis de repositorios y documentos extensos: el pool de KV cache de ~1,2 millones de tokens y la prueba NIAH superada a 400k permiten cargar bases de codigo o expedientes completos y consultarlos en una sola ventana.
- Revision de material audiovisual o capturas: el soporte nativo de vision y video habilita tareas de descripcion, extraccion de contenido o comprobacion de interfaces generadas.
- Procesos batch internos en entornos con requisitos de soberania de datos: al ejecutarse en 8 nodos DGX Spark dentro de la red local, permite resumir, clasificar o reescribir documentacion sensible sin exponerla a APIs externas.
- Servicio interno concurrente de baja demanda: con 4 streams y 122,3 tok/s agregados en C=4, es adecuado para un equipo pequeno que necesite un endpoint OpenAI-compatible en `:8000` para prototipos y automatizaciones.
- Evaluacion e investigacion de decodificacion especulativa: el repositorio expone la configuracion de DFlash2 y permite desactivar la especulacion, lo que lo convierte en una plataforma para medir el impacto de MTP en latencia y throughput sobre GB10.
- Razonamiento de alta exigencia con `reasoning_effort=max`: tareas de matematicas, planificacion o depuracion compleja que se benefician de cadenas de razonamiento largas, a costa de un mayor numero de tokens generados.

## Benchmarks y rendimiento
La model card no incluye MMLU, HumanEval, GSM8K ni benchmarks academicos. Los unicos datos publicados son mediciones de rendimiento del runtime con llama-benchy 0.4.0 (modo latencia, C=1, generaciones de 1.024 tokens, decodificacion greedy):

| Prompt tokens | TTFT | Prefill (pp t/s) | Generacion (tg t/s) | Pico tg t/s |
|---:|---:|---:|---:|---:|
| 4.096 | 3,29 s | 1.245,7 | 40,62 | 41,0 |
| 64.000 | 58,77 s | 1.089,2 | 39,96 | 40,0 |
| 100.000 | 90,14 s | 1.109,4 | 42,45 | 43,0 |
| 200.000 | 185,29 s | 1.079,5 | 36,52 | 37,0 |
| 300.000 | 288,91 s | 1.038,4 | 36,41 | 37,0 |
| 400.070 (NIAH) | 367,06 s | 1.089,8 | no disponible (66 tokens de salida) | no disponible |

Concurrencia y otras mediciones:

| Medida | Valor |
|---|---|
| C=4, suma de tasas por stream | 122,3 tok/s |
| C=4, media de toda la ejecucion | 104,2 tok/s |
| C=4, pico instantaneo | 154 tok/s |
| Prueba de codigo (Snake), C=1 | 58,08 tok/s (1.702 tokens de salida, 29,3 s, `temperature=0`, `reasoning_effort=low`, `max_tokens=2000`) |
| Repeticion con `max_tokens=4000` | 58,62 tok/s (1.653 tokens, 28,20 s) |
| NIAH a 400k | PASS (`BLUE-HERON-7429`, cached=0) |

Todas las mediciones se hicieron con decodificacion greedy; el autor advierte que las peticiones que usan los valores por defecto con muestreo (`temperature=1.0`, `top_p=0.95`, `reasoning_effort=high`) pueden ser mas lentas y no han sido medidas.

## Requisitos de hardware
- 8 nodos NVIDIA DGX Spark con SoC GB10 (arquitectura SM121), uno por rank (0 a 7), interconectados por RoCE con transporte dual-rail.
- Memoria por nodo limitada con `--memory-limit=-2G` en la configuracion de referencia; capacidad de VRAM total necesaria para los pesos MXFP4/FP8 no disponible.
- El binario debe instalarse en los 8 nodos (`/usr/local/bin/flare`); los binarios upstream de Flare fallan la verificacion de confianza o la conexion de transporte con este core.
- Opciones de despliegue: runtime Flare (cliente `flare`, descarga con `flare download`, servidor API compatible con OpenAI en `:8000`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia medidos: 36-42 tok/s por stream en C=1, 122,3 tok/s agregados en C=4, TTFT de 3,29 s para 4k tokens y de 367,06 s para 400k tokens.
- No es ejecutable en una GPU de consumo individual: requiere el clúster de 8 nodos GB10 descrito.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los unicos elementos de referencia son:

| Aspecto | GLM-5.4-MXFP4-FP8 (Flare GB10 TP8) | Inferact/GLM-5.4-MXFP4-FP8 | Inferact/GLM-5.4-DFlash2 |
|---|---|---|---|
| Rol | Core de runtime empaquetado con binario | Modelo base | Draft model para especulacion |
| Hardware objetivo | 8x DGX Spark GB10 | no disponible | no disponible |
| Licencia | glm-5.4 | glm-5.4 | no disponible |
| Contexto efectivo | ~1,2M tokens en KV pool | no disponible | no disponible |
| Uso como sustituto directo | Solo sustituible por otra build Flare | Descarga via Flare como dependencia | No aplica |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no hay informacion sobre composicion de dataset ni evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado; el modelo no permite desactivar el modo de razonamiento (`none` se sirve como `max`), lo que puede incrementar tokens y coste sin garantizar veracidad.
- Idiomas soportados no documentados; frecuentemente estos modelos estan dominados por ingles, por lo que no hay confirmacion de calidad en castellano.
- Restricciones de licencia: `other` con `license_name: glm-5.4`; hay que revisar el enlace LICENSE del modelo base antes de uso comercial. No hay resumen de condiciones en el repositorio.
- Dependencia fuerte de un binario concreto: los binarios upstream de Flare no funcionan; el binario lleva hashes sha256/md5 concretos y debe instalarse en los 8 nodos.
- Aceptacion manual de la firma del publicador (`ciprianv`) en cada nodo en la primera carga; la firma se verifica mediante `publisher.json`.
- Repositorio de tamano minimo (0,1 GB) y sin traccion publica (0 descargas, 0 likes): no hay evidencia de uso en produccion.
- La configuracion por defecto con muestreo puede reducir el rendimiento; las cifras publicadas corresponden a decodificacion greedy.
- Concurrencia limitada a 4 streams hacia el pool de KV cache; el rendimiento en C=4 se midio con el mismo prompt repetido, no con cargas heterogeneas.
- Rango de contexto real limitado por el pool compartido de ~1,2M tokens: una peticion de 400k consume una porcion importante del mismo, lo que reduce el numero de streams concurrentes posibles.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ciprianv/glm-5.4-mxfp4-fp8-flare-gb10-tp8
- Modelo base: https://huggingface.co/Inferact/GLM-5.4-MXFP4-FP8
- Draft model: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Licencia (modelo base, commit 2c3a081): https://huggingface.co/Inferact/GLM-5.4-MXFP4-FP8/blob/2c3a081fb2d8281bbb5549aa27c7a7d2fca0de70/LICENSE
- Codigo fuente del binario: https://github.com/ciprianveg/gb10-hyperflare (rama `glm54-gb10-tp8`, tag `glm54-tp8-v2`)
- Perfil del firmante: `publisher.json` en la raiz del repositorio
