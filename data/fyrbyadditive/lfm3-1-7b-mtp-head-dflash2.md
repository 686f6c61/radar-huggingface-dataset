# FyrbyAdditive/LFM3-1.7B-MTP-head-dflash2

## Resumen

LFM3-1.7B-MTP-head-dflash2 es un modelo borrador (draft model) para decodificacion especulativa, derivado del DFlash2 drafter que Liquid AI publica para su modelo LFM3-1.7B. Lo distribuye el usuario FyrbyAdditive como un ajuste adicional de los pesos originales de LiquidAI/LFM3-1.7B-DFlash2, pensado para extraer mas rendimiento en llama.cpp, especialmente fuera del ingles. No se trata de un modelo generativo independiente: no produce respuestas por si mismo, sino que propone varios tokens que el modelo base LFM3-1.7B verifica en una sola pasada.

El modelo ocupa 338,8 millones de parametros (0,34 B) y se distribuye en GGUF y safetensors, con un tamano total de repositorio de 2,0 GB. Su relevancia ahora es practica: las mediciones del autor con llama.cpp en modo greedy muestran un incremento de tokens aceptados por pasada del 21% (de 2,64 a 3,20 a longitud de borrador 7) frente al drafter original de Liquid, y una ganancia sobre la inferencia sin drafter del 41,0% en Apple M5 Max (Metal) y del 103,7% en NVIDIA GB10 (CUDA). El modelo se publico el 26 de diciembre de 2026 y el propio autor lo etiqueta como experimental.

La licencia es LFM Open License v1.0 y los pesos son un derivado no oficial, no respaldado por Liquid AI. Soporta 15 idiomas (en, es, de, fr, sv, pl, ru, zh, ja, ko, ar, hi, tr, y los dos adicionales de la lista de la model card), y la longitud de contexto del drafter no esta especificada de forma independiente: depende del modelo base al que acompana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa (DFlash2); layout y diseno de LiquidAI/LFM3-1.7B-DFlash2, 81 tensores MTP-head |
| Parametros totales | 338.797.824 (0,34 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma independiente (depende del modelo base LFM3-1.7B) |
| Tipos de cuantizacion | Q4_0 (tablas selectoras en Q8_0), Q8_0, BF16, safetensors BF16 |
| Idiomas soportados | en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr |
| Licencia | LFM Open License v1.0 (license: other, lfm1.0) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash2, es decir, una cabeza de prediccion multi-token (MTP) que lee cinco flujos de estado producidos por el modelo base LFM3-1.7B y propone un arbol o cadena de tokens candidatos que el modelo verifica en una pasada. El diseno, el numero de tensores (81) y el tamano son los de Liquid AI sin cambios: solo se han reentrenado los valores de los 81 tensores, sin anadir, eliminar ni reformar ninguno. El propio autor indica que los pesos se entrenaron para el esquema de verificacion de cadena de llama.cpp, no para el de arbol que usan los runtimes propios de Liquid.

El reentrenamiento adicional empleo 179.461 conversaciones y 86,4 millones de posiciones en trece idiomas mas codigo y matematicas. Cada respuesta del dataset son respuestas greedy del propio LFM3-1.7B a prompts de conjuntos publicos. Los cinco flujos que lee el drafter se grabaron en cada posicion directamente desde el archivo GGUF cuantizado a 4 bits (LFM3-1.7B-QAD-Q4_0.gguf) usando llama.cpp, de modo que las condiciones de entrenamiento coinciden con la aritmetica de ejecucion. El entrenamiento paso por el redondeo a 4 bits del propio llama.cpp, por lo que el archivo Q4_0 es el que corresponde a los pesos ajustados y, segun el autor, no pierde calidad frente a BF16 (3,202 frente a 3,203 tokens por pasada).

No se indica en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion, ni el numero total de tokens de preentrenamiento del modelo base. El rendimiento del drafter no altera el texto final: la salida es la del modelo LFM3-1.7B en greedy y solo cambia el numero de pasadas necesarias para generarla.

## Capacidades

- Prediccion especulativa de tokens para acelerar la inferencia de LFM3-1.7B en llama.cpp.
- Verificacion en cadena mediante el tipo de especulacion `draft-dflash2` de llama.cpp.
- Mejora medida en todos los tipos de prompt probados (ingles, otros idiomas, codigo y matematicas) a longitudes de borrador de 3, 5, 7 y 15.
- Mayores ganancias fuera del ingles: el autor reporta mejora en los 15 idiomas y tipos probados en Apple M5 Max GPU, mientras el drafter original de Liquid pierde tiempo en arabe, sueco, japones y coreano.
- No es un modelo generativo autonomo: no se usa solo y no realiza tool calling, agentes ni razonamiento multi-paso por si mismo; esas capacidades dependen del modelo base.
- Compatibilidad con GGUF y llama.cpp (commit `3ea58b1` medido) y con la libreria de llama.cpp, no con los runtimes propios de Liquid.

## Casos de uso

- Aceleracion de servidores locales de LFM3-1.7B: despliegue de `llama-server` con `-md` apuntando a este archivo y `--spec-type draft-dflash2 --spec-draft-n-max 7` para reducir el numero de pasadas de verificacion y, con ello, la latencia de generacion.
- Aplicaciones multilingues en produccion: el drafter gana en los 15 idiomas y tipos probados en GPU, con incrementos de hasta +147% en matematicas y +12% en sueco sobre M5 Max, lo que lo hace adecuado para asistentes que atienden en espanol, frances, aleman, arabe, chino, etc.
- Generacion de codigo asistida en local: el autor reporta 4,42 tokens aceptados por pasada en codigo frente a 3,55 del drafter original (longitud 7), por lo que acelera asistentes de autocompletado o chat de codigo que ejecuten LFM3-1.7B en llama.cpp.
- Tareas de matematicas y razonamiento corto: con 5,61 tokens por pasada en matematicas (frente a 4,83 del original) a longitud 7, es el tipo de prompt con mayor tasa de aceptacion, util en generadores de soluciones paso a paso.
- Despliegue en equipos de sobremesa con GPU CUDA: en NVIDIA GB10 la ganancia sobre no usar drafter sube del +67,3% (original) al +103,7% (este archivo), por lo que es una opcion para acelerar inferencia en estaciones de trabajo.
- Integracion en pipelines de evaluacion y benchmarking: los scripts y reportes en `eval/` permiten reproducir la comparativa entre drafter original y este ajuste sobre los 94 prompts de evaluacion (13 idiomas, codigo y matematicas).
- Experimentacion en decodificacion especulativa: sirve como base para investigar longitudes de borrador optimas (7 fue la mejor de 3, 5, 7 y 15 en ambas GPU probadas) y el efecto del redondeo a 4 bits en el entrenamiento de drafters.

## Benchmarks y rendimiento

Mediciones del autor en llama.cpp (commit `3ea58b1`, sin modificar), modo greedy, modelo `LFM3-1.7B-QAD-Q4_0.gguf` y ambos drafters en archivos de 4 bits, sobre 94 prompts no usados en entrenamiento (trece idiomas, codigo y matematicas). Longitud de borrador 7 salvo indicacion.

| Metrica | Drafter de Liquid | Este archivo |
|---|---|---|
| Tokens del modelo aceptados por pasada | 2,64 | 3,20 (+21%) |
| Apple M5 Max, GPU (Metal): ganancia sobre sin drafter | +17,1% | +41,0% |
| NVIDIA GB10, GPU (CUDA): ganancia sobre sin drafter | +67,3% | +103,7% |
| Apple M5 Max, 4 hilos de CPU, borrador 3: ganancia sobre sin drafter | -15,8% | -0,8% |
| Tipos (de 15) mas lentos que sin drafter en M5 Max GPU | 4 | 0 |
| Ingles (tokens por pasada) | 3,37 | 4,29 |
| Codigo (tokens por pasada) | 3,55 | 4,42 |
| Matematicas (tokens por pasada) | 4,83 | 5,61 |

Datos adicionales de la model card:

| Archivo | Tipo | Tamano | Tokens por pasada (borrador 7) | Drafter de Liquid equivalente |
|---|---|---|---|---|
| LFM3-1.7B-MTP-head-dflash2-Q4_0.gguf | Q4_0 (selectores en Q8_0) | 232 MB | 3,20 | 2,64 |
| LFM3-1.7B-MTP-head-dflash2-Q8_0.gguf | Q8_0 | 369 MB | 3,21 | 2,73 |
| LFM3-1.7B-MTP-head-dflash2-BF16.gguf | BF16 | 686 MB | 3,20 | 2,73 |

El autor reporta ademas que gana en las 60 comparaciones de 60 (15 idiomas y tipos x 4 longitudes de borrador, incrementos del 5% al 30%), y que en GPU el borrador de 3 tampoco baja del rendimiento sin drafter. En CPU con hilos, el coste de una pasada del drafter equivale aproximadamente al de un token del modelo, por lo que a longitudes 5 o 7 pierde claramente y a 3 queda casi en tablas. No se publican benchmarks clasicos (MMLU, HumanEval, GSM8K) del drafter porque no es un modelo generativo autonomo.

## Requisitos de hardware

- VRAM estimada para el drafter: 232 MB en Q4_0, 369 MB en Q8_0 y 686 MB en BF16, a los que hay que sumar la memoria del modelo base LFM3-1.7B y la cache KV.
- GPU recomendadas: segun las mediciones del autor, Apple M5 Max (Metal) y NVIDIA GB10 (CUDA); no se han publicado cifras para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, el archivo Q4_0 de 232 MB es muy pequeno y cabe en cualquier GPU con memoria suficiente para el modelo base; no obstante, no hay mediciones publicadas en RTX 4090 ni en otras tarjetas de consumo.
- Opciones de despliegue: llama.cpp, con `llama-server`, la libreria de llama.cpp o el ejemplo `speculative-simple`, usando `-md` y `--spec-type draft-dflash2`; requiere una version de llama.cpp que reconozca `draft-dflash2` (medido en el commit `3ea58b1`). No se probaron vLLM, Ollama ni TGI.
- Latencia y throughput: en M5 Max GPU la ganancia sobre no usar drafter es de +41,0% y en GB10 CUDA de +103,7% (longitud de borrador 7). En CPU con hilos la ganancia es de -0,8% a longitud 3, y negativa a 5 o 7. El autor recomienda longitud 7 en GPU y 3 o ningun drafter en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tokens/pasada, borrador 7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FyrbyAdditive/LFM3-1.7B-MTP-head-dflash2 (este) | 338,8 M | Depende de LFM3-1.7B | 3,20 | LFM Open License v1.0 | Hugging Face, GGUF + safetensors |
| LiquidAI/LFM3-1.7B-DFlash2 | no disponible en la informacion (mismo diseno y 81 tensores) | Depende de LFM3-1.7B | 2,64 | LFM Open License v1.0 | Hugging Face, formato de Liquid |
| Otros drafters MTP para llama.cpp | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa comparable documentada en la informacion disponible es el drafter original de Liquid AI, que este modelo supera en tokens aceptados por pasada (+21%) y en ganancia sobre inferencia sin drafter en las dos plataformas GPU medidas.

## Limitaciones y advertencias

- Modelo experimental segun su propio autor (estado a 26 de diciembre de 2026); no debe considerarse estable para produccion critica.
- No es un archivo de Liquid AI ni cuenta con su respaldo; es un derivado bajo la LFM Open License v1.0, con aviso de cambios en `NOTICE`.
- Solo medido en llama.cpp; los runtimes propios de Liquid verifican un arbol de conjeturas y estos pesos se entrenaron para la verificacion en cadena de llama.cpp, por lo que su rendimiento en esos runtimes no se ha medido.
- En CPU con hilos el drafter no aporta: a longitud 5 o 7 pierde de forma clara frente a no usar drafter; el autor recomienda 3 o desactivarlo.
- Las mediciones se hicieron unicamente con el modelo base `LFM3-1.7B-QAD-Q4_0.gguf`; no hay datos con otras cuantizaciones del modelo base ni con otros modelos LFM3.
- La salida final es la del modelo base en greedy; no introduce mejoras de calidad, solo de velocidad, y no se ha evaluado con muestreo.
- `llama-server` no fue ejecutado por el autor en las mediciones principales; estas se hicieron a traves de la libreria de llama.cpp y una vez con el ejemplo `speculative-simple`.
- Riesgo de alucinacion y sesgos: dependen del modelo base LFM3-1.7B, no de la cabeza drafter, cuyas propuestas rechazadas no llegan a la salida.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; es necesario revisar `LICENSE` y `NOTICE` antes de desplegar.
- La longitud de contexto, el numero de parametros activos y los benchmarks clasicos del modelo no estan disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head-dflash2
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
