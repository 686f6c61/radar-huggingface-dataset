# moconnor/qwen3.8-27b-QB2

## Resumen

moconnor/qwen3.8-27b-QB2 es un paquete de despliegue (bundle) autocontenido para servir el modelo Qwen/Qwen3.8-27B sobre hardware Tenstorrent, concretamente en una QuietBox 2 con dos placas p300c y cuatro chips Blackhole en malla 1x4. No se trata de un modelo nuevo entrenado por el autor, sino de una distribucion optimizada del modelo base de Qwen con decodificacion especulativa DFlash2 y una pila de optimizaciones propietarias del autor empaquetada como bundle fino v6 de `tt-model-manager`.

El interes practico esta en el rendimiento: segun la model card, el bundle alcanza 156,2 tok/s por usuario en contexto de 8K con batch 1, lo que supone una mejora de 2,01x frente al baseline original de QuietBox 2. En contextos largos mantiene interactividad util (41,9 tok/s por usuario a 128K con batch 1) gracias a la decodificacion especulativa, que acelera la fase de decodificacion mientras el TTFT crece de forma aproximadamente lineal con la longitud de secuencia.

El modelo base Qwen3.8-27B es un transformer denso de 27 mil millones de parametros con capacidad multimodal (hasta 64 imagenes por peticion), soporte de tool calling y modo de razonamiento. La licencia del bundle es Apache 2.0. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y un tamano de 0,0 GB, lo que confirma que se distribuye como codigo y scripts de instalacion, no como pesos: los pesos del modelo objetivo y del drafter se descargan en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B) con decodificacion especulativa DFlash2 (target + drafter) |
| Parametros totales | 27 mil millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por usuario |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos descargados en primer uso desde Qwen/Qwen3.8-27B e incoai/Qwen3.8-27B-DFlash2; bundle de codigo y kernels, no pesos preempaquetados |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parametros. El bundle anade decodificacion especulativa DFlash2: un modelo drafter (incoai/Qwen3.8-27B-DFlash2) propone tokens que el modelo objetivo verifica en paralelo, con buckets de verificacion `1x8`, `2x8`, `4x8` y `8x4`. La pila de optimizacion `DEFAULT` incluye proyecciones VProj en streaming, fronteras de decodificacion fusionadas, SDPA empaquetada para verificacion y prefill, kernels GDN fusionados (`nmx` con filas vivas `UROWS` sobre SFPU) y glue entero con `AR_GLUEB2` y `AR_VPROJ_LMHEAD=5`. Tambien incorpora trazas de prefill para prompts cortos y colas de prompts largos, y omision de taps muertos del drafter en prefills largos.

El paquete corre sobre TTNN 0.81.1 sin parches y requiere SFPI 7.89.0 (build 1050) y firmware de placa 19.15.0. La instalacion usa `uv 0.12.11`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen en la informacion proporcionada. El bundle habilita cache de prefijos por defecto, reanudando desde el ultimo bloque cacheado de 4.096 tokens, y gestiona 4.096 tokens de bloque KV con aproximadamente 2,1 millones de tokens KV totales para 8 usuarios concurrentes.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con `reasoning_effort` configurable (por defecto `medium`).
- Procesamiento de imagenes: hasta 64 imagenes por peticion.
- Tool calling y function calling, con parser de herramientas `qwen3_coder`.
- Razonamiento multi-paso mediante el parser de razonamiento `qwen3`.
- Soporte de agentes a traves de la API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Cache de prefijos activada por defecto para reutilizar contexto entre peticiones.
- Soporte de `presence_penalty` en el carril DFlash, aplicado en el dispositivo.
- Correccion del tipado de argumentos en tool calls con `$ref` y `$defs` anidados (referencia a vllm-project/vllm#46924).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto por usuario y 8 usuarios concurrentes, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion adjunta sin truncar.
- Procesamiento de documentos largos con imagenes: la ventana de contexto y el limite de 64 imagenes por peticion permiten analizar informes, facturas o contratos escaneados junto con su texto asociado en una sola llamada.
- Asistentes de codigo en produccion: el parser `qwen3_coder` y el soporte de tool calling permiten integrar el modelo en pipelines que invocan herramientas externas, ejecutan tests o consultan repositorios.
- Despliegue en hardware no GPU: organizaciones con infraestructura Tenstorrent pueden servir un modelo de 27B sin depender de NVIDIA, con un consumo de placa de 866 a 998 W segun el batch.
- Razonamiento agentico multi-paso: el modo thinking con `reasoning_effort` ajustable y la decodificacion especulativa permiten cadenas de razonamiento largas manteniendo interactividad (156 tok/s por usuario a 8K).
- Analisis de codigo base extenso: con contexto de 128K el modelo mantiene 41,9 tok/s por usuario en batch 1, suficiente para revisiones de repositorios grandes en modo interactivo.
- Servicio de inferencia compatible con OpenAI: al exponer endpoints estandar, se puede integrar como backend en aplicaciones existentes sin adaptar el cliente.

## Benchmarks y rendimiento

Resultados de SPEED-Bench `low_entropy` en modo thinking, medidos de extremo a extremo por la API OpenAI en una QuietBox 2 (2x p300c), cache de prefijos desactivada, frente al baseline `mando2222/qwen3.8-27b-QB2`.

Throughput e interactividad a 8K de contexto:

| Batch | E2E tok/s/usuario | Solo decodificacion tok/s/usuario | TTFT p50 (s) | Agregado tok/s | Mejora vs baseline | tok/s por 1K USD | Potencia de placa (W) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 156,2 | 185,5 | 0,95 | 153,6 | 2,01x | 15,36 | 866,2 |
| 2 | 126,4 | 150,7 | 1,02 | 226,3 | 2,05x | 22,63 | 879,3 |
| 4 | 98,9 | 116,5 | 1,04 | 359,2 | 1,85x | 35,92 | 956,4 |
| 8 | 64,4 | 78,7 | 1,19 | 476,2 | 1,67x | 47,63 | 997,8 |

Interactividad en batch 1 con contexto largo:

| Longitud | E2E tok/s/usuario | Solo decodificacion tok/s/usuario | TTFT p50 (s) | Mejora vs baseline |
|---:|---:|---:|---:|---:|
| 1K | 208,5 | 220,5 | 0,27 | 1,91x |
| 2K | 188,2 | 202,3 | 0,31 | 2,18x |
| 8K | 148,0 | 172,3 | 0,96 | 1,89x |
| 16K | 146,0 | 199,9 | 1,89 | 1,95x |
| 32K | 111,8 | 190,8 | 3,77 | 1,78x |
| 64K | 75,5 | 187,4 | 8,12 | 1,82x |
| 128K | 41,9 | 175,6 | 18,86 | 1,83x |

Las cifras de 64K y 128K se extienden desde `throughput_32k_low_entropy` con contenido intermedio no solapado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: QuietBox 2 con dos placas p300c y cuatro chips Blackhole en malla 1x4 con `FABRIC_1D`. No es un modelo para GPU convencional.
- VRAM estimada: no aplica; el modelo se ejecuta sobre memoria de los chips Blackhole, no sobre VRAM de GPU.
- GPU recomendadas: no disponible; el bundle esta atado a TTNN y al runtime de Tenstorrent.
- Compatibilidad con GPU de consumo: no.
- Software requerido: SFPI 7.89.0 (build 1050), firmware de placa 19.15.0, TTNN 0.81.1 y `uv 0.12.11`. `install.sh` aborta si la version de SFPI no coincide.
- Despliegue: `tt-model pull` y `tt-model serve`, o `install.sh` y `run.sh --port 20000` si se instala manualmente con una copia propia de SFPI.
- Arranque: la primera ejecucion convierte pesos y compila kernels en cache (unos 10 minutos en dos placas p300c tras descargar los pesos); los arranques en caliente tardan unos 2 minutos.
- Potencia: entre 866 y 998 W de placa segun el batch.
- Coste de referencia: 9.999 USD por una QuietBox 2.
- Throughput agregado: hasta 476,2 tok/s con batch 8 a 8K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| moconnor/qwen3.8-27b-QB2 | 27B denso | 262.144 | Apache 2.0 | QuietBox 2 (4 Blackhole) | Bundle optimizado con DFlash2; 156,2 tok/s/usuario a 8K batch 1 |
| mando2222/qwen3.8-27b-QB2 (baseline) | 27B denso | No disponible | No disponible | QuietBox 2 | Referencia de comparacion; el bundle nuevo lo supera entre 1,67x y 2,18x |
| Qwen/Qwen3.8-27B (modelo base) | 27B denso | No disponible | Apache 2.0 | GPU convencional | Pesos originales sin optimizacion para Tenstorrent |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de 27B en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle esta fuertemente acoplado a una version concreta de SFPI (7.89.0 build 1050) y de firmware (19.15.0); cualquier desviacion rompe la compilacion de kernels.
- No es portable a GPU: requiere hardware Tenstorrent Blackhole y el runtime TTNN.
- La instalacion manual con SFPI propio es un procedimiento delicado; `tt-model pull` elimina el bundle si la instalacion falla.
- Los bundles instalados manualmente deben servirse con `run.sh`, no con `tt-model serve`.
- El repositorio no incluye pesos: la disponibilidad depende de que Qwen/Qwen3.8-27B e incoai/Qwen3.8-27B-DFlash2 sigan accesibles.
- El modelo base puede presentar sesgos y alucinaciones; no se documentan evaluaciones de seguridad en la informacion disponible.
- No se especifican los idiomas soportados ni restricciones de uso comercial mas alla de la licencia Apache 2.0.
- El consumo energetico por placa es alto (hasta 997,8 W en batch 8), lo que condiciona el coste operativo.
- Las metricas de 64K y 128K son extrapolaciones con contenido sintetico no repetitivo, no medidas directas de SPEED-Bench.
- El rendimiento en calidad (razonamiento, codigo, matematicas) no esta cuantificado en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moconnor/qwen3.8-27b-QB2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio del bundle: https://github.com/tenstorrent/qwen3.8-27b-qb2
- Baseline de comparacion: https://huggingface.co/mando2222/qwen3.8-27b-QB2
- Release de SFPI 7.89.0: https://github.com/tenstorrent/sfpi/releases/download/7.89.0/sfpi_7.89.0_x86_64_debian.txz
- Issue de vLLM sobre tipado de argumentos en tool calls: https://github.com/vllm-project/vllm/issues/46924
