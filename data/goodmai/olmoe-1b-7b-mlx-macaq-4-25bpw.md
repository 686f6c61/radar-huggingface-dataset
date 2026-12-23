# goodmai/OLMoE-1B-7B-MLX-MACaQ-4.25bpw

## Resumen

OLMoE-1B-7B-MLX-MACaQ-4.25bpw es una cuantizacion de precision mixta de 4,25 bits por peso (bpw) del modelo OLMoE-1B-7B-0125 de AllenAI, desarrollada originalmente por el usuario hermitdave y replicada sin modificaciones por goodmai en el repositorio aqui descrito. Emplea el metodo MACaQ (arXiv:2611.10649, repositorio huawei-csl/MACaQ) para refinar los codigos E2M1 de la cuantizacion MXFP4 nativa de MLX, reoptimizandolos contra el modelo profesor en BF16 mediante Flip-Refinement y seleccion de exponentes ponderada por la Hessiana de activaciones.

El modelo base es un transformer de mezcla de expertos (MoE) con 64 expertos y enrutamiento top-8, 16 capas, dimension oculta 2048, tamano intermedio 1024 y vocabulario de 50.304 tokens. Con 7.000 millones de parametros totales y aproximadamente 1.000 millones activos por token, el checkpoint cuantizado ocupa 3,43 GiB frente a los 12,5 GiB del BF16 (compresion de 3,6x) y se carga directamente con `mlx-lm` sin kernels personalizados ni `trust_remote_code`.

Su relevancia radica en que mejora la fidelidad de la cuantizacion MXFP4 estandar: reduce la perplejidad en WikiText-2 de 9,5579 a 8,9950 (un 5,8% menos), cerrando el 51% de la brecha entre BF16 y la cuantizacion por redondeo al mas cercano, sin coste adicional en inferencia porque el formato y el runtime no cambian.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`olmoe`, `OlmoeForCausalLM`) |
| Parametros totales | 7B (7.000 millones) |
| Parametros activos | 1B (1.000 millones), 64 expertos con enrutamiento top-8 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (codigos E2M1 + escalas E8M0), group_size=32, W4A16 (pesos cuantizados, activaciones en BF16), 4,25 bpw de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX empaquetado (`mxfp4`, safetensors) |

Datos adicionales del modelo base: 16 capas, dimension oculta 2048, tamano intermedio 1024, vocabulario 50.304. Tamano del repositorio: 3,7 GB (artefacto empaquetado: 3,43 GiB).

## Arquitectura y entrenamiento

El modelo base OLMoE-1B-7B-0125 es un transformer de mezcla de expertos con 64 expertos por capa y enrutamiento top-8, lo que activa aproximadamente 1.000 millones de parametros por token sobre un total de 7.000 millones. La cuantizacion MACaQ actua solo sobre los pesos, manteniendo las activaciones en BF16 (W4A16), y no modifica capas vecinas, normalizaciones, enrutamiento ni ramas residuales, por lo que el layout del fichero, la configuracion y el runtime son identicos a los de una cuantizacion MLX estandar.

El proceso de refinamiento, descrito en el Apendice 0.C del paper de MACaQ, se aplica capa a capa sobre 129 capas cuantizadas (81 densas y 48 proyecciones switch de MoE): se desempaquetan los nibbles E2M1 y las escalas de bloque E8M0 de MLX, se captura la Hessiana de activaciones `H = Σ xᵀx` del profesor BF16 sobre 200.000 tokens de entrenamiento de WikiText-2 mediante hooks de forward, se re-evaluan los exponentes de bloque en los desplazamientos {-1, 0, +1} bajo la metrica diagonal de la Hessiana y se ejecuta Flip-Refinement (descenso de coordenadas voraz sobre los codigos E2M1 con la ganancia cerrada `2Δg − Δ²H_jj`, 256 barridos con parada temprana), para finalmente reempaquetar en el layout nativo `mxfp4`. En las capas MoE, un `SwitchCatcher` reparte cada token al slot del experto al que fue enrutado, de modo que la Hessiana `H[e]` de cada experto refleja solo los tokens que realmente lo activaron; el cribado y el refinamiento se ejecutan con el eje de expertos como dimension de lote, 8 expertos por grafo. El resultado reduce un 37,1% el objetivo total de reconstruccion con Hessiana de activaciones a traves de las 129 capas cuantizadas.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, segun el modelo base (los idiomas concretos no estan disponibles en la informacion proporcionada).
- Razonamiento y respuesta a preguntas de proposito general, heredados de OLMoE-1B-7B-0125.
- Generacion de codigo y matematicas basicas, con la fidelidad del modelo base reducida por la cuantizacion a 4,25 bpw.
- Enrutamiento MoE top-8 con 64 expertos, que permite activar solo 1B de parametros por token.
- Inferencia local en Apple Silicon mediante `mlx-lm` y el runtime Basalt (`basalt run` y `basalt serve`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia local en portatiles y equipos de sobremesa con Apple Silicon: el checkpoint ocupa 3,43 GiB y alcanza 272,6 tokens/s de decodificacion en un M3 Max con 64 GB de memoria unificada, lo que permite ejecutar el modelo en un MacBook con memoria unificada de 16 GB o superior sin GPU dedicada.
- Prototipado rapido de aplicaciones de generacion de texto en macOS: la carga con `mlx_lm.load` y la generacion con `mlx_lm.generate` no requieren codigo personalizado ni `trust_remote_code`, lo que simplifica la integracion en scripts y notebooks.
- Servicio de inferencia local con Basalt: `basalt serve --model goodmai/OLMoE-1B-7B-MLX-MACaQ-4.25bpw` expone el modelo como servidor, adecuado para entornos de desarrollo sin acceso a la nube.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de validacion MoE del metodo MACaQ, con perplejidad medida (8,9950 frente a 8,4512 en BF16) y reproducibilidad documentada, util para investigadores que comparan esquemas de cuantizacion.
- Procesamiento por lotes de textos en memoria limitada: el pico de memoria de 4,46 GB a 1K de contexto y 5,29 GB a 8K permite procesar volumenes de texto en equipos con 16 GB de memoria unificada, con un coste de perplejidad de +0,544 respecto a BF16.
- Despliegue en entornos con restricciones de memoria y requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base permite uso comercial y modificacion, y el formato MLX empaquetado reduce el espacio en disco a 3,43 GiB frente a 12,5 GiB en BF16.
- Experimentacion con arquitecturas MoE de bajo coste: con 1B de parametros activos por token y 64 expertos, es adecuado para estudiar el comportamiento de modelos MoE cuantizados en tareas de generacion de texto.

## Benchmarks y rendimiento

Fidelidad medida en WikiText-2 test (130.816 tokens, longitud de secuencia 512, mismos datos de evaluacion para todas las filas):

| Modelo | Perplejidad (↓) | Diferencia vs BF16 |
|---|---|---|
| BF16 | 8,4512 ± 0,0610 | — |
| mxfp4 RTN (MLX por defecto) | 9,5579 ± 0,0699 | +1,107 |
| Este modelo (MACaQ) | 8,9950 ± 0,0651 | +0,544 |

- Perplejidad un 5,8% menor que la cuantizacion mxfp4 estandar del mismo checkpoint.
- Cierra el 51% de la brecha entre BF16 y mxfp4.
- Reduccion del 37,1% en el objetivo total de reconstruccion con Hessiana de activaciones en las 129 capas cuantizadas (81 densas y 48 proyecciones switch de MoE).

Rendimiento medido en un M3 Max (64 GB de memoria unificada) con prompts de prosa natural de WikiText-2 y 256 tokens generados:

| Contexto | Modelo | Prompt TPS | Decode TPS | Memoria pico |
|---|---|---|---|---|
| ~1K | BF16 | 3244 | 109,6 | 14,47 GB |
| ~1K | mxfp4 RTN | 2479 | 276,9 | 4,46 GB |
| ~1K | Este modelo | 3416 | 272,6 | 4,46 GB |
| ~8K | BF16 | 3814 | 89,3 | 15,37 GB |
| ~8K | mxfp4 RTN | 3607 | 153,2 | 5,29 GB |
| ~8K | Este modelo | 3602 | 152,0 | 5,29 GB |

La decodificacion es 2,5x mas rapida que en BF16 y la memoria pico 3,2x menor, porque los pesos se leen a 4 bits en lugar de 16. El checkpoint refinado queda dentro del ruido de ejecucion de la cuantizacion mxfp4 estandar (272,6 frente a 276,9 a ~1K), ya que el refinamiento solo cambia los valores de los codigos, no el formato ni el runtime. El throughput de prompt esta saturado por ancho de banda a estas longitudes y sigue al BF16 en lugar de mejorar con la compresion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,46 GB de pico a ~1K de contexto y 5,29 GB a ~8K, medidos en M3 Max con 64 GB de memoria unificada; el artefacto empaquetado ocupa 3,43 GiB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada (mediciones en M3 Max); no se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada, segun los picos medidos (4,46-5,29 GB) mas el overhead del sistema y del contexto.
- Opciones de despliegue: `mlx-lm` (libreria nativa, `mlx_lm.generate`), runtime Basalt (`basalt run` y `basalt serve`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: 272,6 tokens/s de decodificacion a ~1K de contexto y 152,0 tokens/s a ~8K en M3 Max; 3416 y 3602 tokens/s de prompt respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (↓) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-1B-7B-0125 BF16 | 7B totales, 1B activos | no disponible | 8,4512 | Apache 2.0 | Hugging Face (allenai) |
| OLMoE-1B-7B MLX mxfp4 RTN | 7B totales, 1B activos | no disponible | 9,5579 | Apache 2.0 | Hugging Face (MLX) |
| Este modelo (MACaQ 4,25 bpw) | 7B totales, 1B activos | no disponible | 8,9950 | Apache 2.0 | Hugging Face (goodmai, espejo de hermitdave) |

La comparativa se limita a las tres variantes del mismo modelo base documentadas en la informacion proporcionada; no se dispone de datos de benchmarks de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4,25 bpw introduce una perdida de fidelidad medible: la perplejidad en WikiText-2 aumenta +0,544 respecto al BF16 (8,9950 frente a 8,4512), por lo que tareas sensibles a la precision pueden degradarse.
- Los sesgos conocidos del modelo base OLMoE-1B-7B-0125 no se documentan en la informacion proporcionada; al ser un modelo de lenguaje entrenado con datos web, cabe esperar sesgos sociales y estereotipos, y riesgo de alucinacion en generacion abierta.
- La longitud de contexto soportada no esta disponible en la informacion proporcionada; las mediciones de rendimiento solo cubren ~1K y ~8K de contexto.
- Los idiomas soportados no estan disponibles; el modelo base esta orientado principalmente al ingles y no se garantiza un rendimiento multilingue uniforme.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero se recomienda revisar las condiciones del modelo base y del metodo MACaQ citado.
- El checkpoint esta empaquetado en formato MLX (`mxfp4`), por lo que requiere Apple Silicon y `mlx-lm` o Basalt; no es directamente ejecutable en entornos CUDA sin conversion.
- El repositorio es un espejo sin modificaciones de `hermitdave/OLMoE-1B-7B-MLX-MACaQ-4.25bpw`; la trazabilidad y el soporte dependen del repositorio original.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El refinamiento MACaQ se valido con 200.000 tokens de WikiText-2; su generalizacion a otros dominios no esta documentada.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no deben asumirse en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/OLMoE-1B-7B-MLX-MACaQ-4.25bpw
- Repositorio original (espejo): https://huggingface.co/hermitdave/OLMoE-1B-7B-MLX-MACaQ-4.25bpw
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
