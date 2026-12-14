# colonelwatch/Qwen4-35B-A3B-DFlash2-exl3-4.0bpw

## Resumen

Esta ficha describe `colonelwatch/Qwen4-35B-A3B-DFlash2-exl3-4.0bpw`, una cuantizacion EXL3 (ExLlamaV3) a 4.0 bits por peso del modelo `incoai/Qwen4-35B-A3B-DFlash2` desarrollado por Inco AI. No se trata de un modelo de lenguaje autonomo: es un *draft model* de decodificacion especulativa (DFlash 2) que se ejecuta junto a un modelo objetivo (`Qwen/Qwen4-35B-A3B`) dentro de un servidor de speculative decoding, generando tokens candidatos que el modelo objetivo verifica.

La innovacion central de DFlash 2 es su mecanismo de *block diffusion*: en lugar de predecir tokens secuencialmente, propone un bloque completo de tokens en una sola pasada, mantiene los mejores candidatos en cada posicion y un selector ligero traza una ruta coherente a traves de ellos. Las convoluciones dinamicas de dos tomas en el backbone evitan la degradacion de la propuesta hacia el final del bloque. La decodificacion es sin perdida: la salida greedy coincide exactamente con el modelo objetivo y el muestreo preserva su distribucion.

Este repositorio concreto es una cuantizacion de 0.4 GB y 4.0 bpw con metadatos de 194.843.392 parametros, pensada para reducir el coste de memoria del drafter en despliegues ExLlamaV3. Su relevancia practica radica en acelerar la inferencia de Qwen4-35B-A3B sin alterar la calidad de la salida, a cambio de gestionar correctamente el servidor de decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa basado en block diffusion (DFlash 2) con convoluciones dinamicas de dos tomas en el backbone |
| Parametros totales | 194.843.392 (metadatos del Hub); el modelo base se denomina 35B-A3B, pero no se detalla el desglose de parametros totales y activos del drafter |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenado sobre datos de contexto largo, sin cifra publicada) |
| Tipos de cuantizacion | EXL3 a 4.0 bpw (variante `-hq`); el modelo base se distribuye en otros formatos, no detallados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion EXL3), libreria transformers; inferencia via SGLang con `--speculative-algorithm DFLASH` |

## Arquitectura y entrenamiento

DFlash 2 es un drafter de difusion de bloques para decodificacion especulativa. En cada paso predice un bloque entero de tokens en una unica pasada manteniendo los mejores candidatos por posicion, y un selector ligero elige una trayectoria coherente entre esos candidatos. El backbone incorpora convoluciones dinamicas de dos tomas que contrarrestan la perdida de calidad de las propuestas al final del bloque. El modelo se obtuvo por fine-tuning de `RadixArk/Qwen4-35B-A3B-Dflash2` sobre datos de contexto largo, y esta pensado para operar junto a `Qwen/Qwen4-35B-A3B`.

La decodificacion es sin perdida por diseno: la verificacion del modelo objetivo garantiza que la salida greedy sea identica a la del modelo objetivo y que el muestreo respete su distribucion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta variante concreta anade una cuantizacion EXL3 a 4.0 bpw sobre el drafter original.

## Capacidades

- Generacion de tokens candidatos (drafting) para decodificacion especulativa sobre Qwen4-35B-A3B; no es un modelo de uso general por si solo.
- Prediccion paralela de bloques de tokens con seleccion de trayectoria coherente (block diffusion con selector de candidatos).
- Decodificacion sin perdida: salida greedy identica al modelo objetivo y muestreo que preserva su distribucion.
- Soporte de contexto largo, segun el fine-tuning sobre datos de contexto largo indicado en la model card.
- Integracion con SGLang mediante el algoritmo especulativo DFLASH y verificacion por bloques.
- Capacidades multilingues, de codigo, matematicas o vision: no disponibles como capacidades propias del drafter; dependen del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B en produccion: el drafter propone bloques de tokens y el modelo objetivo los verifica, reduciendo el numero de pasos de decodificacion sin cambiar la salida.
- Despliegue con SGLang en servidores con memoria limitada: la cuantizacion EXL3 a 4.0 bpw reduce el peso del drafter (repo de 0.4 GB) y libera VRAM para el modelo objetivo o para mayor batch.
- Servicios de chat multi-turno con contexto largo: al estar afinado sobre datos de contexto largo, resulta adecuado para conversaciones extensas donde la aceleracion importa mas.
- Generacion de codigo en pipelines de CI/CD: al preservar exactamente la distribucion del modelo objetivo, puede insertarse en flujos donde la reproducibilidad de la salida es requisito.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: sirve como componente de referencia para medir speedups de block diffusion frente a drafters autorregresivos.
- Experimentacion en investigacion: permite reproducir los resultados del paper DFlash y del blog de DFlash 2 con un drafter cuantizado de bajo coste de memoria.
- Reduccion de coste por token en APIs internas: al disminuir los pasos de decodificacion del modelo objetivo, baja el coste computacional por peticion manteniendo la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0.4 GB, por lo que el drafter cuantizado requiere muy poca memoria adicional frente al modelo objetivo.
- GPU recomendadas: no disponibles de forma especifica; el ejemplo de serving de la model card usa un modelo objetivo en NVFP4, lo que sugiere GPUs de centro de datos con soporte de FP4 (por ejemplo, generacion Hopper o posterior).
- GPU de consumo: no se confirma compatibilidad; la cuantizacion EXL3 y el servidor SGLang con DFLASH estan orientados a despliegues con GPU dedicada.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8` y `--speculative-use-block-verification`. Es imprescindible mantener `--speculative-draft-kv-cache-dtype bf16`, ya que con la cache KV FP4 por defecto del objetivo el drafter falla durante la captura de CUDA graphs.
- Latencia y throughput: no disponibles; dependen del modelo objetivo, del hardware y del tamano de bloque.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colonelwatch/Qwen4-35B-A3B-DFlash2-exl3-4.0bpw | Drafter DFlash 2 cuantizado EXL3 4.0 bpw | 194.843.392 (metadatos) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| incoai/Qwen4-35B-A3B-DFlash2 | Drafter DFlash 2 original | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter DFlash 2 previo (origen del fine-tuning) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo objetivo (MoE 35B-A3B) | 35B totales, 3B activos (segun denominacion) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un servidor de decodificacion especulativa y un modelo objetivo compatible no genera texto util.
- La cuantizacion EXL3 a 4.0 bpw puede introducir diferencias frente al drafter original; no se han publicado metricas de aceptacion o speedup para esta variante.
- Requiere una version concreta de SGLang (build de Qwen4) y una configuracion especifica de cache KV; una configuracion incorrecta provoca fallos en la captura de CUDA graphs.
- Idiomas soportados no documentados; la cobertura linguistica depende del modelo objetivo.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo, ya que la verificacion garantiza fidelidad a su distribucion, no la correccion factual.
- Longitud de contexto no publicada; el rendimiento en contextos muy largos no esta cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo objetivo y del drafter base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni soporte documentado mas alla de la model card.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/colonelwatch/Qwen4-35B-A3B-DFlash2-exl3-4.0bpw
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter previo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Notas de serving con SGLang: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2#serving-with-sglang
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub: https://github.com/z-lab/dflash
- Paper DFlash (ICML 2026): Chen, Liang y Liu, "DFlash: Block Diffusion for Flash Speculative Decoding"
