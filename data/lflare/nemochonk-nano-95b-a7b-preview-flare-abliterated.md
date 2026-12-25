# lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated

## Resumen
NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated es un paquete de ejecucion Flare derivado del checkpoint NemoChonk Nano 95B A7B Preview de Mistral (revision del modelo base fijada en `9cd610c3f4de49ebdaed5ca745acee74757713d6`) sobre el que se ha aplicado una ablacion de rechazo ("abliterated") mediante el metodo `hard_subspace` y reexportado para el runtime Flare. No es un checkpoint convencional de Transformers: se distribuye como directorio de 58,8 GB con un `model.safetensors` primario firmado y 45 ficheros acompanantes en `weights/` y `deployments/`.

La nomenclatura A7B indica una arquitectura de mezcla de expertos con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, orientada a tareas de imagen-texto a texto (`image-text-to-text`). La variante "Abliterated" modifica deliberadamente el comportamiento de rechazo del modelo base, lo que la hace interesante para investigadores que estudian refusal, seguridad y alineacion, pero tambien la invalida como asistente general sin salvaguardas propias.

El paquete incorpora optimizaciones clutch del ecosistema Flare: almacenamiento de escalas de expertos en formato CSF, expertos enrutados en MXFP4, cabezal de borrador y proyecciones GDP en MXFP8, decodificacion especulativa MTP de 3 tokens y 32 slots de servicio capturados. El exporador lo declara como entorno de desarrollo local (`local-development`), no como checkpoint oficial publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A7B del modelo base; detalles de capas no disponibles |
| Parametros totales | 95B (segun denominacion NemoChonk Nano 95B) |
| Parametros activos | 7B (segun denominacion A7B) |
| Longitud de contexto | No disponible en documentacion; el cache medido soporta 5.878.336 tokens KV con 36,2 GiB asignados |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, MXFP8 en cabezal de borrador y proyecciones GDP, CSF para escalas de expertos |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (declarada como `other` con `license_name` especifico) |
| Formato de pesos | Paquete Flare: `model.safetensors` primario (17.970.983 bytes) mas 45 ficheros en `weights/` y `deployments/` |

## Arquitectura y entrenamiento
La base es el checkpoint NemoChonk Nano 95B A7B Preview de Mistral, un modelo de mezcla de expertos con 95B de parametros totales y unos 7B activos por token, capacitado para entrada imagen-texto y salida de texto. Sobre ese checkpoint se ha aplicado una ablacion de rechazo con el metodo `hard_subspace`, rango 3, aplicada en los bloques 11 a 31 con 53 matrices parcheadas, y una desviacion relativa media de pesos (`mean_rel_dw`) de 0,021059 y maxima de 0,036889; MXFP8 esta incluido en el parcheo.

La exportacion final se realizo con el recipe Mistral5 rebasado (commit `0d363096`, sobre upstream `00a856af`, con la correccion de CSF scale-staging en `d83c441a`), tensor paralelismo TP1, limite de concurrencia capturado C=32, `--prefill-chunk-size 4096` y `--mtp-draft-tokens 3`. Se preparo con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` y autotuning desactivado (`--autotune-effort off`). El motor exportador es `4cca8cc4`, formato de core version 2, orientado a GB202/SM120. No se han publicado datos de composicion del dataset de entrenamiento, numero de tokens, ni detalles de RLHF o DPO para este derivado.

## Capacidades
- Generacion de texto con soporte de entrada multimodal imagen-texto (`image-text-to-text`).
- Decodificacion especulativa multi-token mediante MTP con 3 tokens de borrador.
- Servicio con concurrencia capturada de hasta 32 peticiones simultaneas.
- Comportamiento de rechazo reducido por ablacion (no es una capacidad funcional adicional, sino un cambio de politica).
- Rendimiento medido en dos puertas internas: `lavd` con 30/30 EXACT y `estonia` con 30/30 PASS, ambas con 30 peticiones, concurrencia de benchmark 4, semilla 42 y tope de 40.000 tokens, sin aciertos de tope maximo.
- No se documentan capacidades de tool calling, agentes, thinking mode ni audio en la informacion disponible.

## Casos de uso
- Investigacion sobre refusal y alineacion: el modelo permite medir cambios en la tasa de rechazo respecto al modelo base bajo el mismo protocolo, scorer y semilla, dado que la ablacion esta cuantificada (rango 3, bloques 11-31, 53 matrices, `mean_rel_dw` 0,021059).
- Evaluacion de runtimes especulativos: con MTP de 3 tokens y concurrencia C=32 encapsulada en el paquete, sirve para estudiar el rendimiento de decodificacion especulativa en hardware GB202/SM120.
- Red teaming controlado: el modelo esta pensado para comparar respuestas con y sin el comportamiento de rechazo, lo que lo hace util en laboratorios de seguridad que necesiten un modelo permisivo como base de pruebas con monitorizacion.
- Pruebas de carga y planificacion de KV cache: con 5.878.336 tokens KV medidos y 36,2 GiB de cache asignada frente a 58,21 GiB de modelo cargado, permite validar planes de cache y presupuestos de memoria en hosts de alquiler equivalentes.
- Validacion de firmas y cadena de suministro: el paquete incluye `publisher.json` y clave publica con huella `0a574ece...5479e`, por lo que sirve para probar procesos de verificacion de pesos (`--verify-weights`) en pipelines de despliegue.
- Investigacion academica sobre modelos abliterados: como derivado identificable de un modelo base de 95B/A7B con documentacion de exportacion (commits, formato de core y configuracion de cuantizacion), es util para reproducir analisis de degradacion y comportamiento post-ablacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las puertas internas del runtime Flare:

| Puerta | Resultado | Configuracion |
|---|---|---|
| lavd | 30/30 EXACT | 30 peticiones, concurrencia 4, semilla 42, tope 40.000 tokens, runner `llm_decode_bench.py` 0.9.2, scorer v2 |
| estonia | 30/30 PASS | Igual que la anterior |

El propio autor advierte que la referencia Qwen previa utilizo el runner 0.7.5, por lo que la comparacion entre versiones no es un benchmark controlado.

Metricas de memoria medidas en el host de exportacion con la misma GPU:

| Medicion | Valor |
|---|---|
| Memoria del modelo cargado | 58,21 GiB |
| Presupuesto de cache | 36,24 GiB |
| Cache asignada | 36,2 GiB |
| Tokens KV | 5.878.336 |
| Paginas (64 tokens cada una) | 91.849 |
| Slots de snapshot compartido | 936 |
| Grafos | 59 |
| Kernels | 861 |

## Requisitos de hardware
- GPU objetivo declarada: GB202 / SM120 con TP1 (un solo dispositivo), validado en un host de alquiler SM120.
- Memoria necesaria: aproximadamente 58,21 GiB para pesos cargados mas 36,2 GiB de cache KV en la configuracion medida (unos 94,4 GiB en total). No cabe en GPUs de consumo con 24 GB ni en soluciones de 32 GB; requiere GPUs de datacenter o workstation de gama alta con al menos ese presupuesto de memoria.
- Concurrencia maxima: 32 peticiones simultaneas, limite capturado en el paquete; Flare no admite peticiones por encima de ese valor.
- Despliegue: exclusivamente mediante el runtime Flare (`flare run`). El propio autor indica que estos ficheros no pueden cargarse con Transformers, vLLM, SGLang ni llama.cpp.
- Autotuning desactivado en la preparacion; no se hace ninguna afirmacion de rendimiento optimizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated | 95B totales / 7B activos | No disponible | Paquete Flare (safetensors + companions) | mistral-5-ecosystem-open-weight-license | HF, requiere Flare |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos | No disponible | Checkpoint Mistral | mistral-5-ecosystem-open-weight-license | HF |
| Referencia Qwen citada por el autor | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con la referencia Qwen no puede detallarse porque la informacion disponible solo menciona que se uso como referencia en las mediciones del runtime (runner 0.7.5) sin especificar el modelo concreto.

## Limitaciones y advertencias
- Requiere el runtime Flare: los ficheros no son compatibles con Transformers, vLLM, SGLang ni llama.cpp, y Flare no puede cargar checkpoints convencionales.
- Paquete firmado con clave de desarrollo (`local-development`, huella `0a574ece56e54541d7362e10ba129988b3411d05a5e4805b4d9114c92405479e`): aprobar la clave es una decision de confianza y no implica un respaldo del publisher; el autor lo identifica como paquete de desarrollo local, no oficial.
- La ablacion modifica deliberadamente el comportamiento de rechazo; el autor advierte explicitamente de que no debe desplegarse como asistente general sin salvaguardas propias.
- Ninguna comparacion de refusal debe hacerse contra el modelo base sin igualar protocolo y scorer, y cada resultado debe tratarse como dependiente del protocolo.
- Autotuning desactivado: no hay afirmacion de rendimiento optimizado.
- Resultados de puerta medidos con runner 0.9.2 y scorer v2, mientras que la referencia Qwen uso runner 0.7.5; no es un benchmark controlado entre versiones.
- El paquete esta orientado a GB202/SM120 con TP1 y concurrencia capturada de 32; el rendimiento y el presupuesto de memoria pueden variar segun driver y memoria libre.
- Idiomas soportados no disponibles; no hay documentacion de sesgos conocidos ni de tasas de alucinacion especificas para este derivado.
- Licencia `mistral-5-ecosystem-open-weight-license`: las condiciones de uso comercial deben consultarse en `LICENSE.md`; no estan resumidas en la informacion disponible.
- La integridad del paquete depende de la estructura de directorio (46 ficheros, 58.801.548.750 bytes); las rutas relativas son relevantes porque el fichero primario referencia cada acompanante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md del repositorio): https://huggingface.co/lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated/blob/main/LICENSE.md
- Configuracion: https://huggingface.co/lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated/blob/main/config.json
- Publisher (clave publica): https://huggingface.co/lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated/blob/main/publisher.json
