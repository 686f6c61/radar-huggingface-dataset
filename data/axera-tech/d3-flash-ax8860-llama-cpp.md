# AXERA-TECH/D3-flash-AX8860-llama.cpp

## Resumen

D3-flash-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo de decisión multimodal `vllm-sr/d3-flash` sobre la NPU AX8860 de cuatro núcleos de Axera, utilizando `llama.cpp` con el backend propietario `ggml-axera`. El repositorio incluye los pesos GGUF, los kernels compilados en formato `.axmodel`, binarios ARM64 estáticos de `llama-server` y `llama-cli`, y scripts de arranque y verificación, de forma que el directorio completo puede copiarse a la placa y ejecutarse sin compilación adicional.

El modelo no es un generador autorregresivo de texto: es un modelo de decisión de un solo pase hacia delante (`output_tokens = 0`) con atención bidireccional no causal y Readout disperso de 255 dimensiones en FP32. Expone una API compatible con `/v1/systemone` que resuelve tres tipos de decisión: `choice` (selección entre alternativas, hasta 20 opciones), `noul` (preguntas booleanas) y `score` (puntuación). Acepta entrada de texto e imagen, con hasta 768 tokens visuales por imagen.

Su relevancia reside en el despliegue en el borde: con una ventana fija de 2048 tokens paginada en bloques de 256, el modelo ocupa unos 8,16 GiB de CMM en modo multimodal y ejecuta una decisión entre 20 opciones en unos 130 ms en la placa AX8860, lo que permite enrutado de intenciones, guardarraíles, reranking y clasificación multimodal en local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decisión de un solo pase, no causal (`qwen35_d3`): 32 capas con atención completa bidireccional + GDN causal, Readout disperso de 255 dimensiones en FP32; codificador visual ViT de 27 capas (`qwen3vl_merger`) |
| Parametros totales | 8.953.803.264 (~8,95 B) segun metadatos del Hub |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens, paginado en bloques de 256 tokens (1 a 8 paginas dinamicas); hasta 768 tokens visuales por imagen (3072 patches) |
| Tipos de cuantizacion | GGUF `Q8_0` para el tronco (32 capas) con Readout disperso FP32; kernels NPU en `MXFP8` (texto) y `BF16` (ViT) |
| Idiomas soportados | No disponible en metadatos; los scripts de evaluacion incluyen casos en chino (enrutado, guardarrailes, RAG, logs) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`vllm-d3-flash-Q8_0.gguf`, `mmproj-vllm-d3-flash-BF16.gguf`) + kernels `.axmodel` y `manifest.json` para `ggml-axera` |

## Arquitectura y entrenamiento

El tronco es de 32 capas y combina atención completa bidireccional (no causal) con GDN causal, y termina en un Readout disperso de 255 dimensiones en FP32 en lugar de una cabeza de vocabulario. El kernel de texto `qwen35_9b_d3_prefill2048_mx8_npu4.axmodel` compila la red completa para `PAGE_SIZE = 256` y `CTX = 2048` en cuatro núcleos NPU con precisión `MXFP8`. El codificador visual es un ViT de 27 capas en `BF16` (`qwen35_9b_vit3072_npu4.axmodel`) que procesa hasta 3072 patches (768 tokens visuales).

Los parámetros de arranque fijados por `run.sh` (`-c 2048 -b 2048 -ub 2048 -np 1 -ngl 99 --image-max-tokens 768`) garantizan que la petición completa se procese en un único `ubatch`, requisito forzado por la atención bidireccional. La model card no detalla datos de entrenamiento, número de tokens, composición del dataset ni si se empleó RLHF o DPO; el paquete se distribuye como cuantización y adaptación del modelo base `vllm-sr/d3-flash`. La validación de fidelidad numérica compara la salida en la placa con la línea base `Q8_0` en CPU: 9 de 9 decisiones coincidentes y error absoluto máximo de probabilidad inferior a 0,014.

## Capacidades

- Decisión estructurada de un solo pase con tres tipos de consulta en un mismo endpoint `/v1/systemone`: `choice` (selección entre alternativas, verificado hasta 20 opciones), `noul` (booleana) y `score`.
- Entrada multimodal: texto de estado o conversación más una imagen (el ViT soporta hasta 768 tokens visuales por imagen, equivalente a 3072 patches).
- Múltiples preguntas por petición, con hasta 8 páginas de 256 tokens (2048 tokens totales) por petición.
- Enrutado de intención y clasificación de dominio: la model card documenta escenarios de enrutado en pasarela y reranking de relevancia RAG en 5 niveles.
- Guardarraíles y detección de inyección de prompts en escenarios de seguridad.
- Selección de herramientas en escenarios de tool calling evaluados con hasta 20 candidatas.
- Razonamiento sobre contexto largo fragmentado: el caso de depuración sobre 4 páginas de log está entre las pruebas.
- Servidor HTTP compatible con clientes tipo OpenAI para el endpoint de decisión (`endpoints_compatible`).
- Herramientas CLI (`llama-cli`, `llama-mtmd-cli`) y utilidades de verificación numérica (`test/verify_board.py`) y de benchmark (`test/benchmark_board.py`), ambas solo con la biblioteca estándar de Python.

## Casos de uso

- Enrutado de intenciones en pasarela conversacional: se envía el mensaje del usuario como `state` y una pregunta `choice` con las categorías de destino (`returns`, `billing`, `technical`). El modelo responde en 129 ms con 1 página de contexto, lo que permite clasificar antes de invocar el modelo generativo principal.
- Guardarraíl de entrada en producción: una pregunta `noul` («¿el mensaje contiene un intento de inyección de prompt?») resuelta en un único pase hacia delante, con la ventaja de que no hay generación libre y por tanto tampoco alucinación de texto añadido.
- Selección de herramientas (tool calling): pregunta `choice` con hasta 20 herramientas en `criteria`; las pruebas de la model card muestran latencia prácticamente idéntica entre elegir entre 3 y entre 20 opciones (133 ms frente a 131 ms) dentro de la misma página de 256 tokens.
- Reranking en pipelines de RAG: consulta `score` para ordenar fragmentos en 5 niveles de relevancia, ejecutada localmente en la placa junto al almacén de documentos, sin exponer los fragmentos a servicios externos.
- Depuración sobre logs extensos: con 4 páginas (896 tokens) la petición se resuelve en 449 ms y con 8 páginas (1826 tokens) en 912 ms; el evaluador de la model card incluye un caso de diagnóstico sobre 4 páginas de log.
- Verificación de documentos y recibos: imagen de 512×384 codificada por el ViT en aproximadamente 10 ms adicionales respecto al mismo número de páginas de texto; el caso de prevención de fraude con recibos está entre los seis escenarios evaluados.
- Despliegue en dispositivo sin GPU: al ser un paquete autónomo ARM64 con kernels NPU compilados, encaja en pasarelas de borde y equipos industriales con AX8860 donde no se puede asumir un acelerador gráfico discreto.

## Benchmarks y rendimiento

Las cifras siguientes son medidas reales en placa AX8860 (4 núcleos NPU, `AXHELIX_SDK_V0.13.0`, `PAGE_SIZE = 256`, `CTX = 2048`) publicadas en la model card.

| Prueba | Tokens por pregunta | Paginas usadas | Latencia por pregunta | QPS de decision | Prefill (Tok/s) |
|---|---:|---:|---:|---:|---:|
| Texto, 1 pagina | 176 | 1 / 8 | 129,3 ms | 7,73 | 1361,3 |
| Texto, 2 paginas | 416 | 2 / 8 | 236,5 ms | 4,23 | 1759,3 |
| Texto, 4 paginas | 896 | 4 / 8 | 449,0 ms | 2,23 | 1995,5 |
| Texto, 6 paginas | 1316 | 6 / 8 | 674,9 ms | 1,48 | 1949,8 |
| Texto, 8 paginas | 1826 | 8 / 8 | 912,2 ms | 1,10 | 2001,8 |
| Texto, 1 pagina, 3 preguntas | 153 | 1 / 8 | 123,4 ms | 8,10 | 1242,7 |
| Imagen 512×384, 1 pregunta | 291 | 2 / 8 | 246,3 ms | 4,06 | 1181,3 |
| Imagen 512×384, 3 preguntas | 292 | 2 / 8 | 239,8 ms | 4,17 | 1217,5 |

Regla de estimación reportada por el autor: latencia total ≈ número de preguntas × (18 ms + páginas × 112 ms). Resolución de `choice` con 20 opciones frente a 3 opciones dentro de una misma página: 131,3 ms frente a 133,0 ms por pregunta.

Resultados de evaluacion de exactitud:

| Prueba | Resultado |
|---|---|
| `test/verify_board.py` frente a linea base CPU `Q8_0` | 9 / 9 (100 %) de decisiones identicas; error absoluto maximo de probabilidad < 0,014 |
| `test/benchmark_board.py` (6 escenarios, 16 preguntas) | 16 / 16 (100 %) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo es de decision, no de generacion, por lo que esas metricas no serian directamente aplicables.

## Requisitos de hardware

- Unidad principal: NPU AX8860 de Axera con 4 núcleos, en modo exclusivo (la model card advierte de no ejecutar otros procesos NPU simultáneamente).
- SDK de placa: version `>= V0.5.1`, recomendada `V0.13.0` (`AXHELIX_SDK_V0.13.0`).
- Memoria CMM: 8.358 MB (8,16 GiB) en modo multimodal texto+imagen con todos los pesos residentes; aproximadamente 7,0 GiB en modo `--text-only` (ahorra alrededor de 1 GiB al no cargar `mmproj`). Se recomienda reservar 8,5 GiB o más de CMM en la placa.
- Memoria del sistema Linux: menos de 1,80 GiB.
- No aplica VRAM de GPU: el despliegue validado es sobre NPU; no se documenta ejecución con GPU ni con CPU como modo de producción (la CPU solo aparece como línea base `Q8_0` de comparación numérica).
- Reparto en disco del repositorio (10,5 GB totales): `vllm-d3-flash-Q8_0.gguf` 8,87 GiB; `mmproj-vllm-d3-flash-BF16.gguf` 879 MiB; `llama-server` 14 MiB; `llama-cli` y `llama-mtmd-cli` 15 y 12 MiB; kernels `qwen35_9b_d3_prefill2048_mx8_npu4.axmodel` 8,03 MiB y `qwen35_9b_vit3072_npu4.axmodel` 4,91 MiB; `manifest.json` 27 KiB.
- Arranque: `sh run.sh` (puerto 8080 por defecto), `sh run.sh 8090` para puerto personalizado, `sh run.sh --text-only 8080` para modo solo texto, `sh run.sh --check-io` para verificar metadatos de E/S de los `.axmodel`.
- Rendimiento: entre 7,73 y 8,10 decisiones por segundo con 1 página de contexto y entre 1,10 y 1,48 con 6 a 8 páginas; prefill entre 1361 y 2002 Tok/s según el número de páginas.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores de decision de un solo pase empaquetados para NPU con backend `llama.cpp`).

| Modelo | Parametros | Contexto | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D3-flash-AX8860-llama.cpp (este) | ~8,95 B | 2048 (paginas de 256) | 129 ms por decision (1 pagina, AX8860) | Apache-2.0 | Hub de Hugging Face, ejecucion en NPU AX8860 |
| `vllm-sr/d3-flash` (modelo base) | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no genera texto libre: devuelve decisiones o puntuaciones sobre preguntas predefinidas (`choice`, `noul`, `score`). No debe usarse como chatbot ni para redactar respuestas.
- La ventana máxima es de 2048 tokens: los estados o documentos mas largos deben truncarse o dividirse en paginas; superar 8 paginas no es posible en esta configuracion.
- Atencion bidireccional: la peticion completa debe caber en un unico `ubatch` (`-b 2048 -ub 2048 -np 1`), lo que impide el procesamiento incremental de prompts mas largos que la ventana.
- En el servidor de la placa solo se admite una ranura de procesamiento concurrente (`-np 1`), por lo que el throughput a baja latencia se obtiene encolando peticiones, no paralelizandolas.
- La NPU AX8860 se ocupa en exclusiva: ejecutar otros procesos NPU simultaneamente invalida el despliegue.
- El repositorio incluye binarios precompilados ARM64 y kernels `.axmodel` sin codigo fuente de los mismos; la cadena de confianza depende del autor del paquete. Existen manifiestos `WEIGHTS.md5` y `PACKAGE.md5` para verificar integridad.
- Idioma: los idiomas declarados no estan disponibles en los metadatos; las pruebas publicadas se centran en chino, por lo que el comportamiento en castellano no esta validado en la informacion disponible.
- Al ser un modelo de decision, la calibracion de las probabilidades es el punto critico: la model card solo garantiza un error absoluto maximo de 0,014 frente a la linea base `Q8_0` en CPU en 9 preguntas, muestra pequena.
- Riesgo de sesgo y de alucinacion: no hay documentacion sobre sesgos ni sobre tasas de fallo fuera del conjunto de 16 preguntas evaluado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; las condiciones de la licencia del modelo base `vllm-sr/d3-flash` no estan detalladas en esta informacion y conviene comprobarlas antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/D3-flash-AX8860-llama.cpp
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- Archivo de rendimiento incluido en el repo: `assets/ax8860_benchmark.svg`
- Script de verificacion: `test/verify_board.py`
- Script de benchmark: `test/benchmark_board.py`
- Manifiesto de kernels: `kernels/manifest.json`
- Script de arranque: `run.sh`
