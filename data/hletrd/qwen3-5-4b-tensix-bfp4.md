# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion comunitaria de Qwen/Qwen3.5-4B publicada por hletrd, empaquetada en el formato nativo de tiles de Tensix (block floating point `bfloat4_b` y `bfloat8_b`) para ejecutarse sobre aceleradores Tenstorrent Blackhole mediante la pila tt-metal/ttnn. El objetivo es doble: reducir el peso en disco y en memoria de un modelo multimodal de 4B de parametros, y adaptarlo al layout de datos que esperan los nucleos Tensix, algo que no ofrecen los formatos habituales (safetensors en BF16 o GGUF).

El repositorio contiene dos variantes: `bfp4-packed/` (5,474 GB empaquetados, solo atencion, DeltaNet y MLP en BFP4, con el resto en BF16/FP32) y `bfp8-packed/` (7,258 GB). La cuantizacion es de tipo post-entrenamiento con GPTQ, y la perdida de calidad se documenta como divergencia KL sobre 16.312 posiciones en ingles y coreano: 0,04447 para BFP4 y 0,00084 para BFP8.

Es relevante ahora porque demuestra que un modelo multimodal que combina atencion estandar y DeltaNet puede servirse en hardware no CUDA con perdidas de calidad medidas y un consumo energetico documentado (0,752 J/token en la variante BFP4 a un chip). La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion estandar + DeltaNet + MLP (segun carpetas de pesos); el modelo base Qwen3.5-4B combina atencion y DeltaNet |
| Parametros totales | No disponible en la informacion proporcionada (el ID indica 4B; alcance sin verificar) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (se evalua con d0 y d4096 en benchmarks de decodificacion) |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` y `bfloat8_b`; resto de pesos en BF16/FP32 |
| Idiomas soportados | No disponible como lista oficial; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (no safetensors estandar ni GGUF); unpack a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un modelo multimodal image-text-to-text. La model card de esta cuantizacion detalla que los pesos cuantizados se aplican a los bloques de atencion, DeltaNet y MLP, mientras que el resto se mantiene en BF16/FP32 para limitar el error acumulado. DeltaNet es un mecanismo lineal/recurrente de estado que el modelo combina con atencion estandar, lo que reduce el coste de la decodificacion larga y explica que la decodificacion a 4096 tokens (d4096) caiga poco respecto a d0 (por ejemplo, 87,10 frente a 83,13 tok/s en BFP4 a un chip).

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni el uso de RLHF/DPO; esos datos corresponden a la model card de Qwen. La innovacion tecnica relevante de esta ficha es la cuantizacion BFP con GPTQ (herramienta tensix-bfp-gptq) directa al layout de tiles Tensix, evitando el paso de conversion en tiempo de carga. Las cifras de KL sobre 16.312 posiciones (ingles y coreano, plantilla simple y de chat) sirven de control de calidad: en BFP8 el error es practicamente despreciable (0,00084), mientras que en BFP4 sube a 0,04447, lo que anticipa un impacto moderado en la fidelidad de la generacion.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline declarado: image-text-to-text, con pesos del modelo base multimodal).
- Entrada de imagen soportada por el modelo base; no hay validacion especifica en esta cuantizacion sobre la calidad tras la cuantizacion.
- Razonamiento y respuesta en coreano e ingles verificados en la evaluacion KL; otros idiomas no verificados.
- Decodificacion autoregresiva en produccion con kernels trazados (`traced decode`) y modo MTP desactivado en los benchmarks.
- Soporte de ejecucion especifica en hardware Tenstorrent Blackhole (TT-QuietBox 2, 1, 2 y 4 chips) via tensix-runner.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible para esta version cuantizada.
- Modo de pensamiento (etiquetas think) y vision/audio: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: un equipo con un TT-QuietBox 2 (Blackhole p300c) puede servir Qwen3.5-4B a 87 tok/s con la variante BFP4 y 62 tok/s con BFP8 a un chip, con 69 W de consumo efectivo medido. Adecuado cuando no se quiere depender de CUDA.
- Servicio multiusuario con escalado por chips: con 4 chips la variante BFP4 alcanza 178 tok/s en estado estable (Steady), lo que permite atender varios clientes concurrentes con un prefill razonable (pp512 de 5.189 tok/s a 4 chips).
- Evaluacion de sesgos y calidad tras cuantizacion: el uso de KL documentado sobre 16.312 posiciones permite comparar el efecto de BFP4 frente a BFP8 antes de fijar una variante en produccion.
- Procesamiento de imagenes y texto conjunto (image-text-to-text): el modelo base acepta imagen y texto; la cuantizacion se puede desplegar en pipelines de descripcion de imagenes o VQA siempre que se valide la calidad con el benchmark propio.
- Prototipado en entornos con limite de memoria: la variante BFP4 ocupa 5,474 GB empaquetados frente a los 7,258 GB de BFP8, lo que facilita cargar el modelo en sistemas con memoria limitada en las placas Tenstorrent.
- Despliegue de bajo consumo energetico: el dato de 0,752 J/token a un chip BFP4 permite planificar costes de energia en entornos edge o de investigacion con presupuesto de vatios restringido.
- Investigacion de formatos block floating point: el repositorio y las herramientas tensix-bfp-gptq permiten reproducir cuantizaciones similares a otras variantes de Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de calidad (KL) y de rendimiento en hardware Tenstorrent Blackhole p300c, con 180 W de TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0 y tensix-runner entre el 15 y el 17 de diciembre de 2026.

| Folder | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Metricas de calidad KL (16.312 posiciones en ingles y coreano, plantilla simple y de chat):

| Folder | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, DeltaNet y MLP en `bfloat4_b`; resto BF16/FP32 | 5,474 | 0,04447 |
| `bfp8-packed/` | Atencion, DeltaNet y MLP en `bfloat8_b`; resto BF16/FP32 | 7,258 | 0,00084 |

## Requisitos de hardware

- GPU NVIDIA/AMD: no documentado en la informacion disponible; los pesos estan en tiles Tensix, no en safetensors estandar, por lo que no se cargan directamente en vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Aceleradores Tenstorrent Blackhole (p300c, 180 W TDP): soportados con tensix-runner v0.2.0 o superior. Rendimiento y consumo en la tabla de benchmarks.
- Configuracion de un chip: cabe la variante BFP4 (5,474 GB empaquetados) y la BFP8 (7,258 GB) en una unica Blackhole p300c.
- Configuracion de 2 y 4 chips: escalado documentado con TT-QuietBox 2.
- VRAM en GPU consumer: no disponible. No se puede asumir que estas cuantizaciones BFP Tensix sean compatibles con CUDA.
- Opciones de despliegue: `tensix-runner` (incluye subcomando `run` y kernels); descarga con `hf download`; desempaquetado a BF16 con `tensix_bfp.packed unpack` de tensix-bfp-gptq.
- Latencia y throughput: ver tabla de benchmarks; ejemplo de referencia a un chip BFP4: prefill 3.759,64 tok/s, decodificacion 87,10 tok/s y 0,752 J/token.

## Comparativa con modelos similares

No se han proporcionado comparativas contra otros modelos cuantizados del mismo tamano; los modelos comparables mas directos serian el propio Qwen/Qwen3.5-4B en BF16 y otras cuantizaciones de la comunidad, pero no hay datos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | 4B (ID del base; sin verificar) | No disponible | 87,10 tok/s a 1 chip BFP4; KL 0,04447 | Apache 2.0 | Hugging Face, hardware Tenstorrent |
| Qwen/Qwen3.5-4B (base en BF16) | 4B | No disponible | No disponible | Apache 2.0 | Hugging Face, pila estandar |
| Qwen3.5-4B-Tensix-BFP8 (`bfp8-packed/`, misma repo) | 4B | No disponible | 62,07 tok/s a 1 chip BFP8; KL 0,00084 | Apache 2.0 | Incluido en el mismo repositorio |
| Otras cuantizaciones GPTQ/AWQ/GGUF de Qwen3.5-4B | 4B | No disponible | No disponible | Segun autor, Apache 2.0 del base | No disponible |

## Limitaciones y advertencias

- Formato no portable: los pesos son tiles Tensix (`bfloat4_b`/`bfloat8_b`); requiere `tensix-runner` v0.2.0 o superior y hardware Tenstorrent. No se puede usar en CUDA, ROCm ni con llama.cpp/vLLM sin conversion previa.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04447, considerablemente mayor que la BFP8 (0,00084); conviene revisar la calidad de la generacion probablemente en tareas sensibles antes de elegir BFP4.
- El modelo base es multimodal, pero la evaluacion de calidad solo cubre texto en ingles y coreano; la calidad de la salida para entradas de imagen tras la cuantizacion no esta verificada.
- Idiomas soportados no declarados oficialmente; solo hay evaluacion en ingles y coreano.
- Riesgo de alucinacion no medido en la informacion disponible; el modelo base y el propio proceso de cuantizacion pueden aumentar la probabilidad de errores.
- Licencia Apache 2.0 heredada del base; el autor declara cambios en `NOTICE` y no se detallan restricciones adicionales. Se recomienda revisar el `NOTICE` por atribuciones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks se hicieron con condiciones concretas (ttnn 0.83.0, kernels de diciembre de 2026, MTP desactivado, batch 1); los resultados pueden variar con versiones distintas.
- El repositorio (9,3 GB en total) incluye ambas variantes; descargar solo la carpeta necesaria con `--include`.
- El ambito del recuento de parametros no ha sido verificado; no conviene inferir tamano de pesos o VRAM a partir del identificador "4B".

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Model Zoo y guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados del repositorio: BENCHMARKS.md (en el propio repo de Hugging Face)
