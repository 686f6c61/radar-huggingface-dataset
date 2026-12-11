# chaples55/Agnes-3.0-Qwen-Avalon-IQ4_XS-GGUF

## Resumen

Agnes-3.0-Qwen-Avalon-IQ4_XS-GGUF es una cuantizacion GGUF en formato Avalon del modelo Agnes-AI/Agnes-3.0-Qwen, un fine-tune de Qwen3.8-Flash-Next. La publica chaples55, un desarrollador independiente que mantiene un fork propio del motor Avalon (basado en llama.cpp) orientado a hardware AMD ROCm. El paquete empaqueta los expertos enrutados de la arquitectura MoE en un unico fichero de 109 GB (101,8 GiB) con un esquema de cuantizacion mixto: IQ4_XS para las proyecciones up/gate de los expertos, IQ4_NL para las down y Q8_0 para los tensores densos modificados por el fine-tune de Agnes.

El modelo base cuenta con 121.585.378.176 parametros totales (unos 121,6 mil millones), lo que lo situa en la categoria de MoE de gran tamano. El interes practico de esta publicacion es que permite ejecutar un modelo de ese calibre en dos GPU de consumo (Radeon RX 7900 XT de 20 GB cada una) mediante paralelismo tensorial, con decodificacion especulativa MTP y una ventana de contexto util de 262.144 tokens.

La relevancia actual es doble: por un lado, demuestra que el ecosistema llama.cpp/Avalon ya soporta layouts de expertos empaquetados fuera del esquema estandar; por otro, ofrece un punto de comparacion medido (tareas de codigo y matematicas, velocidad de prefill y decode, aceptacion de MTP) frente a otros packs del mismo modelo. No obstante, es un artefacto experimental: cero descargas, probado solo en un fork concreto y con la plantilla de chat del modelo base, no la de Agnes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next, fine-tune Agnes-3.0-Qwen), layout de expertos empaquetados de Avalon |
| Parametros totales | 121.585.378.176 (unos 121,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens recomendados (los metadatos declaran 1.048.576 con YaRN x4, pero falla por encima de 262.144 en las pruebas) |
| Tipos de cuantizacion | IQ4_XS (expertos up/gate), IQ4_NL (expertos down), Q8_0 (tensores densos modificados), Q5_1, F32, F16, BF16 en tensores auxiliares |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF (un unico fichero, 109 GB / 101,8 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Agnes-3.0-Qwen, un fine-tune de Qwen3.8-Flash-Next con arquitectura de mezcla de expertos (MoE). Esta publicacion no entrena nada: es una recuantizacion del GGUF de bartowski (Agnes-AI_Agnes-3.0-Qwen-GGUF) reorganizada en el layout de expertos empaquetados de Avalon. Los expertos enrutados up/gate se toman en IQ4_XS del pack de bartowski, salvo la capa 47, que se recuantiza a IQ4_XS desde el BF16 original de Agnes usando la misma imatrix. Los expertos down van en IQ4_NL del mismo origen. Los 372 tensores densos que el fine-tune de Agnes modifico respecto al base se guardan en Q8_0, mezclando bytes de bartowski y recuantizaciones propias. El resto de tensores procede de un pack Avalon de Qwen3.8-Flash-Next (parte densa de AtomicChat AD-4.27bpw).

La innovacion tecnica esta en el formato de despliegue, no en el modelo: el layout de expertos empaquetados de Avalon no lo lee llama.cpp estandar. Ademas, el pack incorpora decodificacion especulativa MTP (multi-token prediction) con un draft compartido y un fichero de ranking de expertos (`moe-cache-ranking.bin`) que no se incluyen en el repositorio y deben tomarse de freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF. La plantilla de chat es la del Qwen3.8-Flash-Next base, no la que distribuye Agnes. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de razonamiento explicito (etiquetas think) segun los datos de benchmarks del pack.
- Codigo y matematicas: el autor evalua 24 tareas de programacion y matematicas, con 17/18 tareas de codigo superadas.
- Decodificacion especulativa MTP con aceptacion medida entre 0,64 y 0,75, lo que acelera la generacion.
- Contexto largo: recuperacion correcta en 3 de 3 pruebas con prompts de 32K, 132K y 253K tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere uso via API compatible con OpenAI en servidores llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local: con 17/18 tareas de codigo superadas y decodificacion de 140-153 tok/s en dos RX 7900 XT, es viable como copiloto de programacion autoalojado en un puesto de trabajo con dos GPU AMD.
- Razonamiento sobre repositorios grandes: la ventana de 262.144 tokens permite cargar ficheros completos o varios modulos en un solo prompt, con recuperacion verificada hasta 253K tokens.
- Analisis de documentos extensos: informes, expedientes o transcripciones de mas de 100K tokens pueden procesarse en una sola peticion gracias al prefill de 1.300-1.400 tok/s medido.
- Generacion de codigo por lotes en CI/CD: el servidor llama-server con plantilla Jinja y MTP puede integrarse como endpoint compatible en pipelines de revision automatica, aunque con throughput moderado (77 minutos para 634.799 tokens generados en la suite de prueba).
- Laboratorio de evaluacion de cuantizaciones: sirve como referencia para comparar IQ4_XS empaquetado frente a IQ3_KS estandar en terminos de tareas superadas, tokens de razonamiento consumidos y velocidad.
- Experimentacion con hardware AMD ROCm: es uno de los pocos packs documentados con ROCm 7.2, paralelismo tensorial y MTP en GPU de consumo, util para validar stacks de inferencia alternativos a CUDA.

## Benchmarks y rendimiento

Datos publicados por el autor. Las ejecuciones se hicieron en su fork de Avalon con dos Radeon RX 7900 XT (20 GB cada una) en modo tensor-parallel (`LLAMA_TP=1`) y ROCm 7.2.

24 tareas de codigo y matematicas, sin limite de razonamiento:

| Metrica | Agnes (este pack) | Floor Fix | Stock IQ3_KS |
|---|---|---|---|
| Tareas superadas | 23/24 | 23/24 | 22/24 |
| Tareas de codigo superadas | 17/18 | 17/18 | 16/18 |
| Tokens de completion | 634.799 | 793.556 | 832.360 |
| De ellos, razonamiento | 618.651 | 777.183 | 818.247 |
| Tiempo total de peticion | 77,4 min (no comparable) | 124,4 min | 117,5 min |
| Solo tareas de codigo | 65,5 min (no comparable) | 90,3 min | 82,9 min |
| Decodificacion mediana | 140,6 tok/s (no comparable) | 106,3 tok/s | 118,1 tok/s |
| Ejecuciones cortadas a 100K tokens | 1 | 1 | 2 |

El propio autor advierte que los tiempos y velocidades de Agnes no son comparables con las otras dos columnas porque se ejecutaron despues, en una build con ajustes distintos de tail-skip de expertos. Las comparaciones validas son las sondas consecutivas:

| Sonda 1 | Floor Fix | Stock IQ3_KS |
|---|---|---|
| Decode (tok/s) | 158 / 148 | 168 / 152 |
| Prefill (tok/s) | 1.433 / 1.436 | 1.778 / 1.789 |
| Aceptacion MTP | 0,75 / 0,67 | 0,75 / 0,65 |

| Sonda 2 | Agnes | Floor Fix |
|---|---|---|
| Decode (tok/s) | 153 / 141 | 162 / 166 |
| Prefill (tok/s) | 1.324 / 1.337 | 1.455 / 1.455 |
| Aceptacion MTP | 0,70 / 0,64 | 0,73 / 0,71 |

Contexto largo (solo Agnes): recuperacion correcta en 3 de 3 pruebas con prompts de 32K, 132K y 253K tokens, con prefill de aproximadamente 4.000-4.300 tok/s.

## Requisitos de hardware

- VRAM/residencia: 102-106 GiB con cache de prompt desactivada; el fichero ocupa 101,8 GiB. No cabe en una sola GPU de consumo.
- Configuracion probada: dos Radeon RX 7900 XT (20 GB cada una) en tensor-parallel con ROCm 7.2. El autor no documenta otras configuraciones.
- GPU profesionales: por volumen de memoria, requiere al menos dos A100 80 GB, dos H100 80 GB o una H200 141 GB; no hay pruebas publicadas en estas tarjetas.
- Consumer GPU: no cabe en ninguna GPU de consumo individual; si en configuraciones multi-GPU AMD de gama alta.
- Motor de despliegue: exclusivamente Avalon (fork de chaples55 probado; el upstream freriadoc/Avalon deberia funcionar pero no se ha probado). llama.cpp estandar no lee el layout de expertos empaquetados. vLLM, TGI y Ollama no estan soportados.
- Ficheros auxiliares obligatorios: `MTP/mtp-Qwen3.8-Flash-Next-shared-IQ3K-IQ4NL-FR65k.gguf` y `moe-cache-ranking.bin`, tomados de freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF.
- Comando de referencia: `llama-server -m avalon-agnes-iq4xs-packed.gguf -c 262144 --jinja -fa on -ctk q8_0 -ctv q4_0 -md mtp-Qwen3.8-Flash-Next-shared-IQ3K-IQ4NL-FR65k.gguf --spec-type draft-mtp --spec-draft-n-max 4`.
- Latencia y throughput: decodificacion de 141-153 tok/s y prefill de 1.324-1.337 tok/s en la configuracion probada; prefill de 4.000-4.300 tok/s en pruebas de contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agnes-3.0-Qwen Avalon IQ4_XS (este) | 121,6 mil millones | 262.144 utiles | Qwen Community 1.0 | GGUF Avalon empaquetado | 23/24 tareas, 101,8 GiB |
| Qwen3.8-Flash-Next Avalon Floor Fix | no disponible | no disponible | Qwen Community 1.0 (presumible) | GGUF Avalon | 23/24 tareas, 97 GiB, mas lento en decode (106-166 tok/s) |
| Qwen3.8-Flash-Next Avalon Stock IQ3_KS | no disponible | no disponible | Qwen Community 1.0 (presumible) | GGUF Avalon | 22/24 tareas, 89 GiB, decode 118-168 tok/s |
| Agnes-AI/Agnes-3.0-Qwen (BF16 original) | 121,6 mil millones | no disponible | Qwen Community 1.0 | safetensors | Modelo fuente sin cuantizar; requiere mucho mas hardware |

La comparacion se limita a packs del mismo modelo o de su base, que es lo unico documentado. No hay datos publicados frente a otros MoE de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Artefacto experimental: cero descargas y cero likes en el momento de la ficha; probado unicamente en el fork de Avalon del autor con ROCm 7.2.
- Compatibilidad no verificada con el Avalon upstream, aunque el autor sostiene que deberia cargar por usar solo tipos de cuantizacion estandar.
- Incompatible con llama.cpp estandar, vLLM, TGI y Ollama por el layout de expertos empaquetados.
- El contexto maximo real es 262.144 tokens; con `-c 524288` el servidor aborto en una peticion de 500K tokens y con `-c 1048576` murio en el warmup, pese a que los metadatos anuncian 1.048.576 con YaRN x4.
- La plantilla de chat es la de Qwen3.8-Flash-Next base, no la que distribuye Agnes, lo que puede alterar el comportamiento conversacional respecto al modelo original.
- Requiere descargar por separado el draft MTP y el fichero de ranking de expertos; sin ellos no se aprovecha la decodificacion especulativa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un fine-tune conversacional sin model card propia de sesgos, deben evaluarse antes de produccion.
- Licencia Qwen Community License 1.0: conviene revisar sus condiciones de uso comercial y de redistribucion antes de desplegar, ya que no es una licencia permisiva tipo Apache 2.0.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue sin evaluacion previa.
- El rendimiento medido corresponde a dos RX 7900 XT; extrapolar a otras GPU o a una sola tarjeta no es valido con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaples55/Agnes-3.0-Qwen-Avalon-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Qwen
- GGUF de referencia de bartowski: https://huggingface.co/bartowski/Agnes-AI_Agnes-3.0-Qwen-GGUF
- Pack alternativo Floor Fix: https://huggingface.co/chaples55/Qwen3.8-Flash-Next-Avalon-FloorFix-GGUF
- Pack Stock IQ3_KS: https://huggingface.co/freriadoc/Qwen3.8-Flash-Next-Avalon-GGUF
- Fork de Avalon del autor: https://github.com/chaples55/Avalon
- Avalon upstream: https://github.com/freriadoc/Avalon
- Licencia: https://huggingface.co/chaples55/Agnes-3.0-Qwen-Avalon-IQ4_XS-GGUF/blob/main/LICENSE
