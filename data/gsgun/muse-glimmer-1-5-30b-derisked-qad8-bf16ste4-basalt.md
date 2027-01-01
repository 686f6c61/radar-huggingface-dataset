# gsgun/Muse-Glimmer-1.5-30B-DERISKED-QAD8-BF16STE4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-QAD8-BF16STE4-Basalt es un pack cuantizado del modelo de 30.000 millones de parametros Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED, recodificado por el usuario gsgun en el layout "Basalt pack" con cuantizacion NVFP4 sobre maestros BF16 retenidos y redondeo STE (straight-through estimator). El pack integra caches de pesos NVFP4 obtenidos mediante destilacion con reconocimiento de cuantizacion (QAD8) y un entrenamiento LoRA-QAT STE de 300 pasos con LR coseno, pensado para servirse en una unica GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB (sm_120).

El modelo base es un transformer denso de 30.000 millones de parametros, 52 capas, dimension de modelo 6656 y FFN de 19968, con 32 cabezas de atencion Q y 2 KV (head dim 128), capacidad de vision y decodificacion especulativa DFlash (5x16 cabezas, ventana `--spec 16`). Es relevante porque demuestra un flujo completo de cuantizacion agresiva a FP4 con gate de calidad medido (KLD 0,01740 frente a referencia STE) y ofrece un contexto servido de 393.216 tokens con KV en FP8.

La publicacion tiene 0 descargas y 0 likes, se creo y actualizo el 1 de enero de 2027 y depende de un fork especifico del motor Basalt; no es un modelo apto para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con vision y decodificacion especulativa DFlash |
| Parametros totales | 30.000 millones (denominacion del modelo; el pack ocupa 48.032.423.769 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens en el pack; 393.216 tokens servidos por defecto |
| Tipos de cuantizacion | NVFP4 (pesos), FP8 KV, maestros BF16 retenidos, QAD8 con STE4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack propio del motor Basalt); no compatible con safetensors ni GGUF |

Datos adicionales del pack: 52 capas, embedding 6656, 32 cabezas Q y 2 KV con head dim 128, FFN 19968; pool KV FP8 elastico de 2.621.440 tokens por defecto.

## Arquitectura y entrenamiento

El modelo es un transformer denso de 30.000 millones de parametros con atencion agrupada (GQA) de 32 cabezas de consulta y 2 de clave/valor, head dim 128, 52 capas y una FFN de 19968. El pack anade vision y un modulo de borrador especulativo DFlash de 5x16 cabezas que opera con ventana `--spec 16` y ajuste de batch dentro del motor. El KV se almacena en FP8 con un pool elastico configurable en tiempo de servicio (de 0,91 GiB para 131.072 tokens a 18,21 GiB para 2.621.440 tokens).

El proceso de cuantizacion es un entrenamiento LoRA-QAT con STE de 300 pasos y LR coseno sobre Glimmer-1.5-30B-DERISKED, que produce una rejilla FP4 en caliente y un pack maestro MXFP8. El gate de calidad S4 (n=4136, frente a la referencia STE fp16) reporta KLD 0,01740 y top-1 match de 0,9258, frente a 0,01916 y 0,9265 del pack STE3 anterior y 0,01755 de la referencia STE. El entrenamiento STE4 final (EVAL nvfp4) obtiene KLD 0,01151 y top-1 0,9234. No se documentan datos de preentrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con hasta 393.216 tokens de contexto servido.
- Soporte de vision en modo dinamico (`--vision dynamic`).
- Decodificacion especulativa DFlash con ventana `--spec 16` y ajuste de batch en el motor.
- Servicio de inferencia con KV en FP8 y pool elastico configurable en tiempo de arranque.
- Atributos de la model card que sugieren capacidades de razonamiento y programacion: no detallados en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.

## Casos de uso

- Servicio de generacion de texto de alto rendimiento en una unica GPU: con 210,8 tok/s en flujo unico y 63,9 tok/s medianos con 12 peticiones concurrentes en una RTX PRO 6000, el modelo es adecuado para endpoints de inferencia con alta concurrencia y contexto largo.
- Analisis de documentos extensos: el contexto servido de 393.216 tokens permite procesar libros, informes o codigo completo en una sola pasada, con prefill medido de 16.032 tok/s sobre un prompt de 3929 tokens.
- Despliegue en GPU de 24 GB: ajustando `KV_POOL=1048576` (7,29 GiB de KV), el pack puede encajar junto con los pesos en una GPU consumer de 24 GiB, segun indica el autor, lo que habilita experimentacion local.
- Tests de humo y desarrollo: con `KV_POOL=131072` (0,91 GiB de KV) el modelo puede servir en entornos de baja memoria y flujo unico para validar pipelines antes de escalar.
- Evaluacion de pipelines de cuantizacion: el pack incluye metricas KLD y top-1 reproducibles (gate S4, n=4136) que sirven como referencia para comparar futuras reencodificaciones del mismo modelo base.
- Pruebas de decodificacion especulativa: con tau 0,525 y aceptacion 0,138, es un banco de pruebas util para medir el impacto de DFlash en latencia de generacion.
- Aplicaciones con vision: el modulo de vision en modo dinamico permite procesar imagenes junto a texto, aunque no hay mas detalle publicado en la informacion disponible.

## Benchmarks y rendimiento

Metricas del gate S4 (n=4136, frente a referencia STE fp16):

| Arm | KLD | Top-1 match |
|---|---|---|
| STE reference (ste_ref) | 0,01755 | no disponible |
| STE3 pack (prior) | 0,01916 | 0,9265 |
| STE4 pack (this) | 0,01740 | 0,9258 |

Metricas de entrenamiento STE4 final (EVAL nvfp4): KLD 0,01151 y top-1 0,9234.

Rendimiento medido en 1x RTX PRO 6000 Blackwell Workstation 96 GiB (sm_120), greedy, codigo `legbench.py`:

| Metrica | Valor |
|---|---|
| C1 (flujo unico) | 210,8 tok/s |
| C12 mediana | 63,9 tok/s |
| Prefill 4k (prompt de 3929 tokens) | 16.032 tok/s |
| DFlash tau | 0,525 |
| Aceptacion DFlash | 0,138 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aparecen).

## Requisitos de hardware

- VRAM estimada: el pack pesa 48.032.423.769 bytes (unos 44,7 GiB), a los que se suma el KV pool FP8 elegido (18,21 GiB para el pool de produccion de 2.621.440 tokens) y unos 1536 MiB de reserva en la configuracion de produccion.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Workstation de 96 GiB (sm_120), arquitectura para la que se midio el rendimiento.
- GPU consumer: con `KV_POOL=1048576` (7,29 GiB de KV), el autor indica que cabe en una GPU de 24 GiB; no se detallan modelos concretos ni latencias en ese escenario.
- Opciones de despliegue: motor Basalt fork `basalt-src-qad8-v012` HEAD `48948540` (binario `bin/basalt`, md5 `6c8f386a6bb823bf76134bdd743a4b55`); las builds stock v0.11.0 y v0.12.0 no pueden cargar este pack. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 210,8 tok/s en flujo unico, 63,9 tok/s medianos con 12 peticiones concurrentes, prefill 4k de 16.032 tok/s; no se da latencia en milisegundos.
- Unidad de produccion reportada: systemd user unit `basalt-muse-glimmer` en el host `orion` (`:8888`), con `--kv int8 --max-context 393216 --max-running 12 --kv-pool 2621440 --vram-reserve-mib 1536 --spec 16 --vision dynamic`.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de benchmarks cruzados. La unica referencia comparativa disponible es el pack previo STE3 del mismo autor (KLD 0,01916 y top-1 0,9265) y la referencia STE fp16 (KLD 0,01755).

| Modelo | Parametros | Contexto | KLD (S4) | Licencia |
|---|---|---|---|---|
| STE4 pack (este) | 30B | 1.048.576 en pack / 393.216 servidos | 0,01740 | Apache-2.0 |
| STE3 pack (prior) | 30B | no disponible | 0,01916 | no disponible |
| STE reference (fp16) | 30B | no disponible | 0,01755 | no disponible |

## Limitaciones y advertencias

- Dependencia de un motor no estandar: el pack solo se carga con el fork Basalt `basalt-src-qad8-v012` HEAD `48948540`; las builds stock v0.11.0 y v0.12.0 fallan.
- Licencia: el pack declara Apache-2.0 y el modelo base tambien es Apache-2.0; no se detallan restricciones adicionales.
- Idioma: solo ingles declarado; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks de calidad generativa; los unicos datos son metricas de distancia al modelo de referencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cuantizacion agresiva a FP4 con STE: el gate S4 muestra una degradacion medida de top-1 de 0,9258 frente a 0,9265 del pack STE3 y la referencia fp16 (KLD 0,01755); la perdida es pequena pero existe.
- Aceptacion de decodificacion especulativa baja: 0,138 con tau 0,525, lo que limita la ganancia real del borrador DFlash en cargas concurrentes.
- Estado de la publicacion: 0 descargas y 0 likes; no hay validacion comunitaria independiente.
- Servicio: requiere argumentos de arranque concretos (`--kv int8`, `--python` siempre como ultimo argumento) y una reserva de VRAM de 1536 MiB en la configuracion reportada.
- No hay informacion sobre tool calling, razonamiento multi-paso ni capacidades de agentes, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gsgun/Muse-Glimmer-1.5-30B-DERISKED-QAD8-BF16STE4-Basalt
- Modelo base: Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED (referenciado en la model card; no se proporciona URL completa)
- Repositorio de receta y protocolo de despliegue: https://github.com/gsgun/muse-glimmer-1.5-qad8-bf16ste3-rtx-pro-6000
