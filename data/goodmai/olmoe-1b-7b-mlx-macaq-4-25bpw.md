# goodmai/OLMoE-1B-7B-MLX-MACaQ-4.25bpw

## Resumen

OLMoE-1B-7B-MLX-MACaQ-4.25bpw es una cuantizacion weight-only de 4 bits del modelo OLMoE-1B-7B-0125 de AllenAI, empaquetada para MLX y publicada por el usuario goodmai como espejo no modificado del checkpoint original de hermitdave. El modelo base es un transformer de mezcla de expertos (MoE) con 6.919 millones de parametros totales y aproximadamente 1.000 millones activos por token, 16 capas, 64 expertos con enrutamiento top-8 y un vocabulario de 50.304 tokens.

La innovacion del checkpoint reside en el metodo de cuantizacion MACaQ (arXiv:2611.10649), que reoptimiza los codigos E2M1 del formato MXFP4 nativo de MLX mediante Flip-Refinement y cribado de exponentes ponderado por la matriz Hessiana de activaciones. El resultado es una perplejidad de 8,9950 en WikiText-2 frente a 9,5579 del mxfp4 round-to-nearest estandar, cerrando el 51 % de la brecha respecto a BF16 (8,4512) sin modificar el formato, el runtime ni el layout del fichero.

Es relevante para desarrolladores que ejecutan modelos en Apple Silicon: el checkpoint ocupa 3,43 GiB frente a los 12,5 GiB del BF16, ofrece decodificacion 2,5 veces mas rapida y reduce el pico de memoria 3,2 veces, cargandose con mlx-lm estandar sin kernels personalizados ni trust_remote_code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | olmoe (OlmoeForCausalLM), transformer MoE |
| Parametros totales | 6.919.161.856 (aproximadamente 7B) |
| Parametros activos | aproximadamente 1B por token (top-8 de 64 expertos) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 weight-only (E2M1 + escalas E8M0, group_size=32), W4A16, 4,25 bpw medios |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX packed (mxfp4), safetensors |
| Capas | 16 |
| Hidden size | 2048 |
| Intermediate size | 1024 |
| Expertos | 64, top-8 routing |
| Vocabulario | 50.304 |
| Tamano del repo | 3,43 GiB (3,7 GB) |
| Compresion frente a BF16 | 3,6x |

## Arquitectura y entrenamiento

El modelo base OLMoE-1B-7B-0125 es un transformer de mezcla de expertos con 16 capas, hidden size 2048, intermediate size 1024 y 64 expertos con enrutamiento top-8. Cada proyeccion MoE se colapsa en MLX-LM en un unico QuantizedSwitchLinear que contiene un tensor apilado de forma (num_experts, out, in), lo que permite procesar los expertos como dimension de batch durante la cuantizacion. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion MACaQ parte del checkpoint MLX mxfp4 nativo y aplica, capa por capa, el siguiente procedimiento: desempaquetado de los nibbles E2M1 y las escalas de bloque E8M0; captura de la matriz Hessiana de activaciones H = suma(x^T x) desde el profesor BF16 sobre 200.000 tokens de entrenamiento de WikiText-2 mediante forward hooks; re-cribado de los exponentes de bloque sobre los offsets {-1, 0, +1} bajo la metrica Hessiana diagonal; Flip-Refinement mediante descenso de coordenadas voraz sobre los codigos E2M1 con la ganancia en forma cerrada 2*dg - d^2*H_jj, manteniendo fijos los exponentes durante 256 barridos con parada temprana; y reempaquetado en el layout mxfp4 nativo de MLX. En el caso MoE, un componente SwitchCatcher dispersa cada token hacia el experto al que fue enrutado, de modo que H[e] refleja unicamente los tokens que el experto e vio realmente, y el cribado y el refinamiento se ejecutan con el eje de expertos como dimension de batch, 8 expertos por grafo.

No se modifica ninguna capa adyacente, normalizacion, enrutamiento ni rama residual, por lo que el layout del fichero, la configuracion y el runtime permanecen inalterados. La reduccion total del objetivo de reconstruccion Hessiano de activaciones es del 37,1 % en las 129 capas cuantizadas (81 proyecciones densas y 48 proyecciones switch MoE). El checkpoint se carga con mlx-lm estandar, sin runtime personalizado, sin kernels personalizados y sin trust_remote_code.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, segun las capacidades del modelo base OLMoE-1B-7B-0125 (los idiomas concretos no estan documentados en la informacion disponible).
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Generacion de codigo y matematicas, en la medida en que lo soporte el modelo base.
- Inferencia eficiente en Apple Silicon mediante MLX, con decodificacion 2,5 veces mas rapida que BF16.
- Carga directa con mlx-lm (load, generate) y con la CLI mlx_lm.generate.
- Soporte de despliegue con Basalt (basalt run, basalt serve) en Apple Silicon.
- No se documenta en la informacion proporcionada soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el checkpoint de 3,43 GiB y 4,46 GB de pico de memoria a contexto de 1K permite ejecutar un MoE de 7B en equipos con 16 GB de memoria unificada, algo inviable con el BF16 de 12,5 GiB.
- Prototipado rapido de aplicaciones de texto en macOS: la carga con mlx-lm estandar y la CLI mlx_lm.generate permiten iterar sobre prompts sin configurar infraestructura GPU dedicada.
- Servicio de generacion de texto en local mediante Basalt: basalt serve expone el modelo como endpoint para pruebas de integracion en estaciones de trabajo Apple.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de validacion MoE del metodo MACaQ, util para investigadores que comparan mxfp4 RTN frente a refinamiento Hessiano con perplejidad medible en WikiText-2.
- Generacion de texto por lotes en contextos de hasta 8K tokens: a esa longitud el modelo mantiene 152 TPS de decodificacion y 5,29 GB de pico de memoria, adecuado para procesar documentos de longitud media en local.
- Educacion e investigacion sobre modelos MoE: con 64 expertos y top-8, el checkpoint permite estudiar el comportamiento de enrutamiento y la especializacion de expertos en un modelo abierto con licencia Apache 2.0.
- Fine-tuning o experimentacion posterior: al ser un modelo MLX cuantizado de 4 bits, sirve como referencia de fidelidad frente al profesor BF16 en flujos de destilacion o evaluacion.

## Benchmarks y rendimiento

Fidelidad medida en WikiText-2 test, 130.816 tokens, longitud de secuencia 512, mismos datos de evaluacion para todas las filas:

| Modelo | Perplejidad | Diferencia vs BF16 |
|---|---:|---:|
| BF16 | 8,4512 ± 0,0610 | — |
| mxfp4 RTN (MLX por defecto) | 9,5579 ± 0,0699 | +1,107 |
| Este modelo (MACaQ) | 8,9950 ± 0,0651 | +0,544 |

Rendimiento medido en un M3 Max con 64 GB de memoria unificada, prompts de prosa natural de WikiText-2 y 256 tokens generados:

| Contexto | Modelo | Prompt TPS | Decode TPS | Memoria pico |
|---|---|---:|---:|---:|
| ~1K | BF16 | 3244 | 109,6 | 14,47 GB |
| ~1K | mxfp4 RTN | 2479 | 276,9 | 4,46 GB |
| ~1K | Este modelo | 3416 | 272,6 | 4,46 GB |
| ~8K | BF16 | 3814 | 89,3 | 15,37 GB |
| ~8K | mxfp4 RTN | 3607 | 153,2 | 5,29 GB |
| ~8K | Este modelo | 3602 | 152,0 | 5,29 GB |

El checkpoint refinado queda dentro del ruido de ejecucion del mxfp4 estandar (272,6 frente a 276,9 TPS a ~1K), ya que el refinamiento solo cambia los valores de los codigos, no el formato ni el runtime. El throughput de prompt esta saturado por ancho de banda a esas longitudes y sigue al BF16 en lugar de mejorar con la compresion de pesos. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: 4,46 GB de pico a contexto de ~1K y 5,29 GB a ~8K, medidos en M3 Max.
- Hardware de referencia validado: Apple Silicon con MLX, concretamente un M3 Max de 64 GB de memoria unificada.
- Cabe en GPU de consumo Apple Silicon con 16 GB o mas de memoria unificada; no se documenta soporte para GPU NVIDIA ni CUDA en la informacion proporcionada.
- Opciones de despliegue: mlx-lm (libreria Python y CLI mlx_lm.generate), Basalt (basalt run y basalt serve) y cualquier runtime MLX compatible con el formato mxfp4.
- No requiere kernels personalizados ni trust_remote_code.
- Latencia y throughput medidos: 272,6 TPS de decodificacion a ~1K de contexto y 152,0 TPS a ~8K; 3416 y 3602 TPS de prompt respectivamente.
- No se dispone de estimaciones para vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint esta empaquetado exclusivamente para MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (OLMoE-1B-7B MLX MACaQ) | 7B totales, ~1B activos | no disponible | MLX mxfp4, 4,25 bpw | 8,9950 | apache-2.0 | Hugging Face, MLX |
| OLMoE-1B-7B-0125 BF16 (base) | 7B totales, ~1B activos | no disponible | BF16 | 8,4512 | apache-2.0 | Hugging Face, MLX |
| OLMoE-1B-7B MLX mxfp4 RTN | 7B totales, ~1B activos | no disponible | MLX mxfp4, 4 bits | 9,5579 | apache-2.0 | Hugging Face, MLX |
| hermitdave/OLMoE-1B-7B-MLX-MACaQ-4.25bpw (original) | 7B totales, ~1B activos | no disponible | MLX mxfp4, 4,25 bpw | 8,9950 | apache-2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks de tareas ni de contexto maximo para comparar con alternativas de otros fabricantes o formatos.

## Limitaciones y advertencias

- El checkpoint esta empaquetado exclusivamente para MLX: no es utilizable directamente en vLLM, llama.cpp, Ollama, TGI ni en GPUs NVIDIA sin conversion previa.
- La cuantizacion a 4,25 bpw introduce una perdida de fidelidad medible: la perplejidad sube de 8,4512 a 8,9950 frente al BF16, una degradacion de +0,544 puntos.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La longitud de contexto no esta indicada; los unicos datos de rendimiento disponibles cubren hasta ~8K tokens.
- El modelo es un espejo no modificado del checkpoint de hermitdave; la autoria tecnica del refinamiento corresponde a ese autor y el metodo MACaQ a huawei-csl.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del metodo MACaQ antes de desplegar en produccion.
- Al ser un modelo de 4 bits weight-only con activaciones en BF16 (W4A16), el ahorro de memoria aplica solo a pesos; el pico de memoria crece con la longitud de contexto.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/OLMoE-1B-7B-MLX-MACaQ-4.25bpw
- Checkpoint original de hermitdave: https://huggingface.co/hermitdave/OLMoE-1B-7B-MLX-MACaQ-4.25bpw
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio de MACaQ: https://github.com/huawei-csl/MACaQ
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
