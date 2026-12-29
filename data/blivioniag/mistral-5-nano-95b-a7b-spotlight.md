# BlivionIaG/Mistral-5-Nano-95B-A7B-Spotlight

## Resumen

BlivionIaG/Mistral-5-Nano-95B-A7B-Spotlight es un sidecar head calibrado de 66,0 KiB que se acopla a mistralai/Mistral-5-Nano-95B-A7B para realizar poda de contexto en tiempo de decodificacion. El componente mapea las puntuaciones de atencion de `[n_global_layers=8, n_q_heads=16]` (128 cabezas) a probabilidades calibradas en el rango `[0, 1]` de relevancia por linea, sin consumir tokens de decodificacion. Lo publica BlivionIaG dentro del ecosistema `hix2` y se sirve mediante el endpoint `POST /v1/spotlight`.

No es un modelo generativo autonomo, sino un adaptador de relevancia que permite reducir el contexto efectivo antes de la generacion, manteniendo la recuperacion de informacion critica. Segun la model card, con el adaptador se ahorra un 51,42% de tokens con un 95% de recall, frente al 30,78% del modelo base. La relevancia practica reside en que reduce coste de inferencia y latencia en contextos largos (hasta 53.000 tokens en las pruebas NIAH) sobre un modelo MoE de 95B parametros totales y 7B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar head (MLP) sobre atencion de modelo transformer MoE |
| Parametros totales | 66,0 KiB (pesos F32; `[8, 16]`, MLP `in=512`, `hidden=32`) |
| Parametros activos | No aplica (sidecar; el modelo base es MoE A7B) |
| Longitud de contexto | Probado hasta 53.000 tokens (NIAH); contexto maximo del base no disponible |
| Tipos de cuantizacion | No aplica al sidecar (F32); quants compatibles HI2 v6.2 2.625 bpw y 3.9 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Other |
| Formato de pesos | safetensors (`spotlight_head.safetensors`) |

## Arquitectura y entrenamiento

El sidecar es un MLP que opera sobre las puntuaciones de atencion de 8 capas globales con 16 cabezas de query cada una (128 cabezas en total). Produce una probabilidad calibrada por linea en `[0, 1]` que indica relevancia, permitiendo podar contexto sin generar tokens adicionales. La integracion se realiza en `hix2` con `--spotlight-head` o mediante autodeteccion del fichero `spotlight_head.safetensors` hermano; actualmente el Spotlight de `mistral5` requiere `TP=1`.

El entrenamiento uso 166 ejemplos y una particion de calibracion Platt de 36, con calibracion por cabeza (`per_head_calibrated=True`). La evaluacion se hizo sobre 100 commits futuros estrictamente reservados en `hix2`, `hi2`, `opengfx1030_vllm-rdna` y `xgrammar-0.2.8`, sin solapamiento con train ni calibracion. El bundle incluye `adapter_config.json` con forma, version de esquema, procedencia y SHA-256, y `eval_report.json` con el informe completo.

## Capacidades

- Poda de contexto mediante puntuacion de relevancia por linea en `[0, 1]`.
- Mapeo de atencion de 128 cabezas (8 capas globales x 16 cabezas de query).
- Funcionamiento con cero tokens de decodificacion adicionales.
- Integracion mediante endpoint `POST /v1/spotlight` en `hix2`.
- Autodeteccion del fichero `spotlight_head.safetensors` junto al modelo servido.
- Compatibilidad con quants HI2 v6.2 de 2.625 bpw y 3.9 bpw del modelo base.
- Conformidad de protocolo verificada: `GET 204`, CORS `OPTIONS`, `identity` 1q/32q, `zstd` y chat concurrente.
- Recuperacion de aguja en contexto largo: 100% de Needle Rank #1 en 4.096, 16.384 y 53.000 tokens.

## Casos de uso

- Servicio de chat con contexto largo: el sidecar poda lineas irrelevantes antes de la decodificacion, reduciendo tokens de entrada y coste sin perder recall (51,42% de tokens ahorrados con 95% de recall).
- RAG sobre documentacion extensa: con 53.000 tokens de contexto probados y 100% de Needle Rank #1, sirve para localizar fragmentos relevantes en corpus largos antes de responder.
- Analisis de historiales de commits y repositorios: la evaluacion sobre 100 commits futuros reservados demuestra mejora en Hit@1 (0,40 a 0,61) y nDCG@10 (0,4268 a 0,6173), util para seleccionar diff y contexto en tareas de codigo.
- Despliegue en una sola GPU: el requisito `TP=1` permite servir el modelo base cuantizado junto al sidecar en un unico dispositivo, con latencia p50 de 4.441,5 ms en la evaluacion.
- Pipeline de agentes con ventana limitada: al recortar contexto de forma calibrada (ECE de 0,1903 a 0,0399), reduce el riesgo de superar la ventana efectiva en conversaciones multi-paso.
- Monitorizacion y depuracion de recuperacion: `eval_report.json` y las probabilidades calibradas permiten auditar que lineas se descartan y ajustar umbrales de recall en produccion.
- Serve local con `hix2`: comando `hix2 serve ... --spotlight-head ... --no-vision --speculator none` para pruebas en `127.0.0.1:8000`.

## Benchmarks y rendimiento

Evaluacion sobre 100 commits futuros reservados (SWE), base frente a adaptador:

| Metrica | Base | Adapter | Delta |
|---|---:|---:|---:|
| Hit@1 | 0,4000 | 0,6100 | +0,2100 |
| Hit@3 | 0,6500 | 0,8000 | +0,1500 |
| Hit@5 | 0,7400 | 0,8500 | +0,1100 |
| MRR@10 | 0,5391 | 0,7057 | +0,1666 |
| nDCG@10 | 0,4268 | 0,6173 | +0,1906 |
| Macro AUROC | 0,6790 | 0,8403 | +0,1613 |
| BCE | 0,9178 | 0,4028 | -0,5150 |
| ECE | 0,1903 | 0,0399 | -0,1505 |
| Tokens ahorrados @ 95% recall | 30,78% | 51,42% | +20,64 pp |
| Latencia p50 (ms) | 4379,7 | 4441,5 | +61,8 |

NIAH multi-profundidad (adaptador):

| Longitud de contexto | Needle Rank #1 | Contraste needle/p95 | Margen de puntuacion | Throughput (tok/s) |
|---:|---:|---:|---:|---:|
| 4096 | 100,00% | 4,06 | 0,7534 | 570,3 |
| 16384 | 100,00% | 3,96 | 0,7469 | 781,5 |
| 53000 | 100,00% | 4,73 | 0,7885 | 838,7 |

## Requisitos de hardware

- Sidecar: 66,0 KiB en F32, despreciable en VRAM.
- Modelo base Mistral-5-Nano-95B-A7B (95B totales, 7B activos): no se dan cifras de VRAM en la informacion disponible.
- Quants compatibles: HI2 v6.2 2.625 bpw (primaria, evaluada con TP=1 y offload de MoE) y 3.9 bpw.
- Restriccion de servicio: `mistral5` Spotlight requiere `TP=1`; no se soporta tensor parallelism mayor.
- Opciones de despliegue: `hix2 serve` (endpoint `POST /v1/spotlight`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para el sidecar.
- Latencia: p50 de 4441,5 ms con adaptador frente a 4379,7 ms sin el (+61,8 ms).
- Throughput NIAH: 570,3 tok/s a 4.096 tokens, 781,5 tok/s a 16.384 y 838,7 tok/s a 53.000.
- Cabe en GPU de consumo: no disponible (no se especifica hardware de referencia; aparece `opengfx1030_vllm-rdna` en la evaluacion, sin detalle de VRAM).

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Spotlight | Sidecar de poda de contexto | 66,0 KiB (F32) | 53.000 tokens probados | Hit@1 0,61; tokens ahorrados 51,42% @ 95% recall | other | Hugging Face (0 descargas) |
| Mistral-5-Nano-95B-A7B-HI2-v6.2-2.625bpw | Quant primaria del base | 95B totales / 7B activos | No disponible | Base de referencia de la evaluacion | other | Hugging Face |
| Mistral-5-Nano-95B-A7B-HI2-v6.2-3.9bpw | Quant compatible | 95B totales / 7B activos | No disponible | No disponible | other | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview | Modelo base BF16 | 95B totales / 7B activos | No disponible | Base | other | Hugging Face |

No se dispone de otros sidecars de poda de contexto comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se detallan condiciones de uso comercial; hay que revisar los terminos del autor antes de produccion.
- Requiere `TP=1` en `mistral5` Spotlight: no hay soporte de tensor parallelism distribuido.
- Depende del ecosistema `hix2` y del endpoint `POST /v1/spotlight`; no se describe compatibilidad con otros servidores.
- El sidecar solo funciona con la familia de quants HI2 v6.2 evaluadas (2.625 bpw y 3.9 bpw con las mismas 8x16 capas DSA).
- No es un modelo completo: sin el modelo base servido no tiene utilidad.
- Repositorio vacio (0,0 GB) con 0 descargas y 0 likes en Hugging Face: disponibilidad y mantenimiento no verificados.
- No se declaran idiomas soportados ni sesgos conocidos.
- La calibracion se entreno con 166 ejemplos y se valido con 36 en Platt; el dominio de evaluacion es codigo (commits) y NIAH, por lo que la generalizacion a otros dominios no esta demostrada.
- Latencia p50 aumenta unos 61,8 ms con el adaptador; en contextos cortos el ahorro de tokens puede no compensar.
- Riesgo de descartar lineas relevantes si el umbral de recall se fija por debajo del 95%.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BlivionIaG/Mistral-5-Nano-95B-A7B-Spotlight
- Quant primaria: https://huggingface.co/BlivionIaG/Mistral-5-Nano-95B-A7B-HI2-v6.2-2.625bpw
- Quant compatible: https://huggingface.co/BlivionIaG/Mistral-5-Nano-95B-A7B-HI2-v6.2-3.9bpw
- Modelo base BF16: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
