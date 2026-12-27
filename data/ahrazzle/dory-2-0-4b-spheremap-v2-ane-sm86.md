# ahrazzle/Dory-2.0-4B-SphereMap-v2-ANE-SM86

## Resumen

Dory 2.0 4B SphereMap v2 es un checkpoint cuantizado de generacion de texto derivado de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicado por el usuario ahrazzle. Empaqueta el modelo original en un formato mixto orientado a inferencia local: las proyecciones del mixer se cuantizan con un codebook SphereMap S63 a 4,25 bits por peso y las matrices de embedding y de salida se guardan en enteros con signo de 8 bits (8,25 bits por peso con escalas), mientras que un subconjunto de tensores permanece en BF16.

El resultado es un fichero de checkpoint de 2,83 GB (2,64 GiB de payload empaquetado) frente a los 8,23 GB del payload BF16 original, con 4.116.202.816 parametros logicos repartidos en 774 tensores. Este ahorro de memoria permite ejecutar el modelo en GPU consumer de 8 GB, como se demuestra en la comparativa publicada con una RTX 3080.

Su relevancia radica en el enfoque tecnico del empaquetado: una transformada de Hadamard de 64 puntos antes de la cuantizacion en 208 proyecciones del mixer, un decodificador personalizado que reconstruye las proyecciones bajo demanda y un certificado de cotas en punto fijo Q15.16 para Apple Neural Engine (ANE) junto a la disposicion Ampere (SM86). Es un artefacto experimental mas que un modelo con traccion, con 0 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recurrente compartido (ejecutado cuatro veces por defecto) y 23 proyecciones MLP down; no disponible el detalle del paper original |
| Parametros totales | 4.116.202.816 parametros logicos en 774 tensores (2.605.645.136 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixer en SphereMap S63 LUT4 (4,25 bits/peso incluyendo escalas); embedding y proyeccion de salida en enteros con signo de 8 bits (8,25 bits/peso); 541 tensores preservados en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors con codificacion empaquetada; requiere cargador personalizado (`dory_spheremap.py`) y libreria `custom-cuda` |

Datos adicionales del empaquetado: 3.144.548.352 pesos en 231 proyecciones del mixer con SphereMap S63 LUT4; 805.306.368 pesos de embedding y proyeccion de salida; 166.348.096 parametros preservados en BF16; payload empaquetado de 2.833.709.728 bytes (2,639 GiB); fichero de checkpoint de 2.833.826.480 bytes; SHA-256 del checkpoint `3e774a3fd1aaa45c329df690f08748588bcf9820853502697eec2cec049b5957`. Reversion NVIDIA de referencia: `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`.

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base en la informacion proporcionada. El checkpoint se limita a reempaquetar los pesos de NVIDIA Dory 2.0 4B; no se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica esta en el metodo de cuantizacion y en el runtime. Tier 1 usa un codebook SphereMap S63 con 16 valores por codigo y empaqueta dos indices por byte. Antes de cuantizar, una transformada de Hadamard de 64 puntos reparte los valores grandes dentro de cada grupo en 208 proyecciones del mixer, de modo que el error de cuantizacion se distribuye de forma mas uniforme; las 23 proyecciones down del MLP permanecen en sus coordenadas originales. El cargador mantiene los pesos empaquetados entre llamadas y decodifica una proyeccion cada vez a BF16: el embedding W8 decodifica solo las filas de token en uso y la cabeza de salida decodifica 8.192 filas de vocabulario por lote. El repositorio incluye un decodificador de referencia en PyTorch y un kernel de Triton. La precision de la cuantizacion se reporta como SQNR de 20,5660 dB de media y 19,5920 dB minimo; el propio autor advierte de que en un test de pesos uniformes el INT4 uniforme superaba a ambas disposiciones y que las ganancias dependen de la distribucion de pesos de Dory. Se incluye tambien un certificado de cotas en punto fijo Q15.16 para ANE: con amplitud de pico 160 la peor cota por fila era 71.724,36 y bajaba a 10.758,73 tras separar las dos coordenadas de activacion mayores en una suma FP32, con cero excedencias registradas.

## Capacidades

- Generacion de texto en ingles en formato conversacional.
- Ejecucion de instrucciones aritmeticas simples y generacion de codigo (la prueba greedy publicada cubre una operacion matematica, una funcion Python y una apertura en prosa, todas superadas).
- Decodificacion autoregresiva con bloque recurrente compartido aplicado cuatro veces, lo que reduce el numero de tensores efectivos en inferencia.
- Capacidades maximales (tool calling, agentes, ventana de contexto, multilingue) no disponibles: la model card no las documenta y el entrenamiento del modelo base no se detalla.

## Casos de uso

- Inferencia local en GPU consumer de 8 GB: el paquete ocupa 2,64 GiB de payload y en la prueba con RTX 3080 el pico de asignacion de PyTorch fue de 2.854,037 MiB y el pico de memoria de placa de 3.445,188 MiB, por lo que cabe holgadamente en tarjetas como la RTX 3080 o la RTX 4060 Ti de 8 GB.
- Prototipado rapido de pipelines de generacion de texto: el cargador decodifica una proyeccion cada vez y las filas de embedding bajo demanda, lo que permite arrancar sin cargar los 7,67 GiB del BF16 completo.
- Investigacion sobre cuantizacion: el repositorio expone SQNR por tensor (20,5660 dB de media) y la comparativa entre Tier 1, Tier 2 y CrystalSpec v2, util para estudiar el impacto de la transformada de Hadamard y de los codebooks LUT4 en la calidad del modelo.
- Evaluacion comparativa de layouts de cuantizacion: el autor publica un protocolo reproducible (`eval_protocol.json`) con 245 tokens puntuados, NLL medio de 3,496254 nats y perplejidad de 32,9916, util como semilla para experimentos propios.
- Demo educativa de generacion bajo demanda de codigo y matematicas: los continuadores greedy registrados cubren una funcion Python y una operacion aritmetica проверables automaticamente, adecuados como pantalla de humo en integracion continua.
- Estudio de certificacion en punto fijo para ANE: el certificado Q15.16 y la disposicion SM86 sirven para investigar empaquetados dirigidos a hardware especifico (neural engine de Apple y Ampere de NVIDIA).

## Benchmarks y rendimiento

Metricas de la comparativa publicada por el autor en RTX 3080 (8 GiB), con el presupuesto de cuatro bucles y los mismos tokens para todos los tiers:

| Metrica | Valor |
|---|---:|
| Tokens puntuados | 245 |
| Dory mean NLL (nats) | 3,496254 |
| Perplejidad Dory | 32,9916 |
| Perplejidad CrystalSpec v2 | 27,1378 |
| Delta de perplejidad frente a CrystalSpec v2 | +5,8539 |
| Acuerdo top-1 con CrystalSpec v2 | 63,67 % |
| KL frente a CrystalSpec v2 (nats/token) | 0,433736 |
| Acuerdo top-1 Tier 1 / Tier 2 | 59,18 % |
| Logit RMSE Tier 1 / Tier 2 | 1,670832 |
| Pantalla greedy (matematicas, codigo, prosa) | pass, pass, pass |
| Throughput con prefill (tok/s) | 5,203 |
| Asignacion residente PyTorch (MiB) | 2.702,451 |
| Pico de asignacion PyTorch (MiB) | 2.854,037 |
| Pico de memoria de placa (MiB) | 3.445,188 |
| Logits no finitos | 0 |

Perfil de energia (telemetria provisional y no controlada):

| Cantidad | Generacion greedy |
|---|---:|
| Tasa de muestreo NVML (Hz) | 98,68 |
| Potencia media de placa (W) | 78,362 |
| Energia por token generado (J/tok) | 15,05944 |
| Tokens generados por julio (tok/J) | 0,06640 |
| Energia del ensayo (Wh) | 0,200792 |
| Temperatura maxima de la GPU (C) | 70,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el payload empaquetado ocupa 2,64 GiB y la asignacion residente de PyTorch en la prueba publicada fue de 2.702 MiB, con pico de 3.445 MiB de placa; el BF16 de origen pesa 7,667 GiB antes de asignaciones de runtime.
- GPU recomendadas: el autor reporta ejecucion verificada en RTX 3080 (8 GiB, SM86). La disposicion esta etiquetada como ANE y Ampere (SM86), lo que apunta a Ampere como destino principal; no hay datos para A100, H100 ni otras generaciones.
- GPU consumer: si cabe en tarjetas de 8 GiB como la RTX 3080; no hay datos para tarjetas de 6 GiB o menos.
- Opciones de despliegue: cargador propio `dory_spheremap.py` con PyTorch, Transformers y safetensors; en la ruta CUDA tambien requiere Triton. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser pesos empaquetados con codebook y cargador personalizado no son compatibles de forma directa con estos motores.
- Latencia y throughput: 5,203 tok/s incluyendo prefill con generacion greedy en RTX 3080; 15,05944 J por token generado en la misma prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Dory 2.0 4B SphereMap v2 Tier 1 (este) | 4.116.202.816 logicos | safetensors empaquetado, 4,25 y 8,25 bits/peso | no disponible | openmdw-1.1 | Hub, 0 descargas |
| Dory 2.0 4B CrystalSpec v2 | no disponible | payload 3.266.815.232 bytes | no disponible | no disponible | Hub, referencia del autor |
| Dory 2.0 4B SphereMap v2 Tier 2 | no disponible | empaquetado Tier 2 | no disponible | no disponible | Hub, mismo autor |
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 | 4.116.202.816 logicos | BF16, 8.232.405.632 bytes | no disponible | no disponible | Hub, modelo base |

El modelo comparable mas directo es el propio BF16 de NVIDIA, del que este checkpoint deriva y con el que comparte los 4.116.202.816 parametros logicos. No se dispone de datos de otros modelos de la misma categoria para comparar.

## Limitaciones y advertencias

- Solo esta documentado el ingles; no hay soporte multilingue declarado.
- El modelo base no detalla su entrenamiento, sus datos ni sus sesgos; no se puede evaluar el riesgo de alucinacion con la informacion disponible.
- La cuantizacion introduce errores medibles: SQNR medio de 20,5660 dB y minimo de 19,5920 dB, con un acuerdo top-1 del 63,67 % frente a CrystalSpec v2 y una perplejidad de 32,9916 frente a 27,1378.
- El propio autor indica que en un test de pesos uniformes el INT4 uniforme superaba a ambas disposiciones SphereMap, por lo que la ventaja del codebook depende de la distribucion de pesos de Dory.
- El cargador es personalizado y depende de Triton en CUDA; no funciona con los motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) sin adaptacion.
- El checkpoint incluye codigo propio (`custom_code`, `library_name: custom-cuda`), lo que implica ejecutar codigo no auditado del autor del repositorio.
- La licencia openmdw-1.1 se etiqueta como "other" en el Hub; deben revisarse los terminos en el enlace de licencia antes de cualquier uso comercial.
- Las metricas de energia son telemetria provisional, no controlada, y el propio autor advierte de que las lecturas no son necesariamente consistentes por temperatura, fan curve y limites dinamicos de potencia.
- El repositorio tiene 0 descargas y 0 likes y solo 2,9 GB de tamano: es un artefacto experimental reciente (creado y actualizado el 2026-12-26).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v2-ANE-SM86
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- CrystalSpec v2 del mismo autor: https://huggingface.co/ahrazzle/Dory-2.0-4B-CrystalSpec-v2
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Ficheros incluidos en el repo (referencias relativas): `LICENSE`, `dory_spheremap.py`, `ane_q15_16_certificate.json`, `eval_protocol.json`, `eval_nvml_receipt.json`, `SHA256SUMS`
