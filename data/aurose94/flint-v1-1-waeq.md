# auRose94/flint-v1.1-waeq

## Resumen

Flint-1.1-waeq es una version cuantizada del modelo Flint-1.1 de RecursiveSI, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 39.800 millones de parametros totales. La particularidad de esta publicacion es el metodo de compresion empleado: en lugar de almacenar matrices de pesos como numeros, cada pagina de 512 pesos se codifica como una curva monotona PCHIP de 8 nudos mas coordenadas empaquetadas en bits, junto con una trayectoria continua de profundidad por grupo de capas. El resultado son dos archivos `.waeq` de 19,71 GiB (4,25 bits por parametro) y 28,98 GiB (6,25 bits por parametro), frente a los 74,11 GiB del checkpoint BF16 original.

El modelo base tiene 47 capas MoE con 256 expertos enrutados cada una y 6 expertos activos por token; los 36.096 tensores de expertos representan el 95% del modelo y se sintetizan bajo demanda durante la carga. La publicacion es relevante porque demuestra una via alternativa de cuantizacion sub-8 bits que, en el caso de 6 bits, mide practicamente la misma calidad que el modelo original (+0,0014 nats de diferencia en NLL, perplejidad x1,001, coseno de logits 0,9990) con una reduccion de tamano de 2,56x.

La libreria es `waeq` (weights-as-equations), un proyecto del autor auRose94, distribuido con licencia Apache 2.0. El repositorio tiene un tamano total de 52,3 GB y, en el momento de la consulta, registra 0 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 47 capas MoE, 256 expertos enrutados por capa, 6 activos por token |
| Parametros totales | 39,8B (segun model card) |
| Parametros activos | no disponible (no se indica el numero exacto de parametros activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,25 bits/parametro (archivo de 19,71 GiB) y 6,25 bits/parametro (archivo de 28,98 GiB); codec `spline_quantile` con curva PCHIP monotona de 8 nudos por pagina de 512 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.waeq` (weights-as-equations), no safetensors ni GGUF; los expertos se decodifican a pesos completos en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo subyacente, Flint-1.1 de RecursiveSI, es un transformer de tipo mixture-of-experts con 47 capas MoE, 256 expertos enrutados por capa y 6 expertos activos por token. El checkpoint BF16 ocupa 74,11 GiB. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es el codec `waeq`: en lugar de almacenar cada matriz de pesos como numeros, cada pagina de 512 pesos se representa mediante una curva PCHIP monotona de 8 nudos (spline de Hermite cubico monotono por tramos) mas coordenadas empaquetadas en bits, y cada grupo de capas incorpora ademas una trayectoria continua de profundidad. Los archivos contienen 779 grupos de trayectoria y 248 tensores independientes. Los 36.096 tensores de expertos (el 95% del modelo) se almacenan con el mismo esquema y el loader los sintetiza y apila en los dos parametros con los que el modelo opera. El codec no tiene conocimiento especifico de que esas matrices son expertos.

La cuantizacion se evalua en modo teacher-forced sobre 8 pasajes fijos (978 tokens con este tokenizador), comparando token a token contra la fuente BF16 en CPU con bfloat16 y redondeo al mas cercano. Los resultados son: 6 bits con +0,0014 +/- 0,0306 nats de diferencia, perplejidad x1,001, coseno de logits 0,9990 y 85,1% de acuerdo top-1; 4 bits con +0,0713 +/- 0,0607 nats, perplejidad x1,074, coseno de logits 0,9968 y 70,7% de acuerdo top-1. La comparacion emparejada entre 6 y 4 bits da -0,070 +/- 0,062 nats. El autor advierte que las perplejidades no son comparables entre modelos con tokenizadores distintos y que las diferencias por debajo de dos errores estandar deben leerse como "sin diferencia medida".

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Razonamiento y generacion de codigo (el ejemplo de la model card muestra continuacion greedy sobre una pregunta tecnica de splines cubicos).
- Capacidad multilingue: no disponible (no se documentan idiomas soportados).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible.
- Vision y audio: no disponibles.
- Carga y sintesis bajo demanda de pesos de expertos con cache opcional (`set_weight_caching(True)`) y streaming desde disco (`residency="disk_stream"`).
- Verificacion de integridad criptografica de los archivos mediante `waeq inspect FILE --verify`, que recalcula el SHA-256 del payload contra el manifiesto.

## Casos de uso

- Inferencia en entornos con memoria limitada: el archivo de 6 bits ocupa 28,98 GiB frente a 74,11 GiB del BF16, una reduccion de 2,56x, lo que permite cargar el modelo en maquinas con menos memoria residente manteniendo calidad practicamente identica al original (+0,0014 nats medidos). Adecuado cuando la precision es critica pero no hay presupuesto para el checkpoint completo.
- Servicio de generacion de texto en CPU: el autor reporta 5,8 tokens/s con el archivo de 6 bits y 5,4 a 5,8 tokens/s con el de 4 bits en una CPU de 16 nucleos y 32 hilos con Linux, con carga de 6,2 s y 4,9 s respectivamente. Util para prototipado, evaluacion o despliegue en entornos sin GPU.
- Investigacion sobre cuantizacion sub-8 bits: el codec `spline_quantile` con curvas PCHIP y trayectorias de profundidad es un objeto de estudio en si mismo; el repositorio incluye `metrics.json` con todas las cifras y los SHA-256 de payload y archivo, lo que facilita reproducir y comparar frente a esquemas como GPTQ, AWQ o cuantizacion de bloques.
- Archivado y distribucion de modelos grandes: la reduccion de 74,11 GiB a 19,71 GiB (4 bits) o 28,98 GiB (6 bits) abarata el almacenamiento y la transferencia, y la verificacion SHA-256 integrada permite validar la integridad tras la descarga en pipelines automatizados.
- Evaluacion de calidad de cuantizacion en modelos MoE: el modelo sirve como caso de prueba para medir como se comporta un codec generico sobre tensores de expertos (95% del modelo) sin conocimiento especifico de la estructura MoE.
- Generacion de texto con contexto de razonamiento tecnico: el ejemplo de la model card muestra continuacion greedy sobre una pregunta de analisis numerico (splines cubicos frente a polinomios de alto grado), aunque la salida del archivo de 4 bits degenera en repeticiones, lo que ilustra la perdida de calidad a 4 bits frente a 6 bits.

## Benchmarks y rendimiento

Resultados de calidad medidos por el autor (teacher-forced sobre 8 pasajes fijos, 978 tokens, CPU en bfloat16, redondeo al mas cercano):

| Archive | Tamano | bits/param | vs BF16 | PPL | PPL ratio | dNLL vs fuente | Coseno de logits | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (`RecursiveSI/flint-v1.1`) | 74,11 GiB | 16 | 1x | 9,7694 | 1,000x | - | - | - |
| `flint-v1.1-waeq-pchip-4bit.waeq` | 19,71 GiB | 4,25 | 3,76x | 10,4914 | 1,074x | +0,0713 +/- 0,0607 | 0,9968 | 70,7% |
| `flint-v1.1-waeq-pchip-6bit.waeq` | 28,98 GiB | 6,25 | 2,56x | 9,7832 | 1,001x | +0,0014 +/- 0,0306 | 0,9990 | 85,1% |

Comparacion emparejada 6 bits contra 4 bits: -0,070 +/- 0,062 nats. El autor compara el coste de 4 bits (+0,0713 +/- 0,0607) con el de Qwen3.5-9B denso (+0,080 +/- 0,020) y Qwen2.5-32B (+0,066 +/- 0,015), indicando que la medicion es tres o cuatro veces menos precisa en este caso.

Rendimiento de carga e inferencia (CPU de 16 nucleos y 32 hilos, Linux, maquina ociosa, con el modulo Python de WoEQ y 16 hilos de carga):

| Archive | Carga | Primer token (incluye carga) | Generacion |
|---|---:|---:|---:|
| 4-bit | 4,9 s | 6,7 s | 5,4 a 5,8 tokens/s (7,19 en la ejecucion del benchmark) |
| 6-bit | 6,2 s | 8,3 s | 5,8 tokens/s (6,93 en la ejecucion del benchmark) |

Sin el modulo de WoEQ, el archivo de 4 bits carga en 39 s con `workers=16` y en 3 min 24 s en un solo proceso, con los mismos pesos.

## Requisitos de hardware

- Memoria residente: en bfloat16 con cache de pesos activada, la carga alcanza un pico de 75 GiB de memoria residente, con el payload en streaming desde disco. El ancho almacenado no cambia lo que el modelo necesita mientras se ejecuta, porque los expertos se decodifican a pesos completos.
- Almacenamiento: 19,71 GiB para el archivo de 4 bits y 28,98 GiB para el de 6 bits; el repositorio completo ocupa 52,3 GB.
- GPU recomendadas: no disponible (el autor solo documenta ejecucion en CPU).
- Cabe en GPU consumer: no disponible en la informacion proporcionada; con 75 GiB de pico en bfloat16 no cabe en GPUs consumer de 24 GB sin cuantizacion adicional del runtime.
- Opciones de despliegue: libreria `waeq` (instalable con `pip install "waeq @ git+https://github.com/auRose94/waeq.git@v0.8.0"`), clase `EquationCausalLM` con `residency="disk_stream"` y `workers`; modulo Python opcional de WoEQ (`tools/build_python.sh`) para acelerar la carga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requisito de version: el modelo `flint` necesita transformers 5.25.1 o posterior (5.15 no lo incluye).
- Latencia y throughput: primer token de 6,7 s (4 bits) y 8,3 s (6 bits) incluyendo carga; generacion de 5,4 a 5,8 tokens/s en CPU de 16 nucleos y 32 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Flint-1.1-waeq 6-bit (este) | 39,8B MoE (6 activos de 256) | no disponible | 28,98 GiB | Apache 2.0 | +0,0014 nats vs BF16, coseno 0,9990 |
| Flint-1.1-waeq 4-bit (este) | 39,8B MoE (6 activos de 256) | no disponible | 19,71 GiB | Apache 2.0 | +0,0713 nats vs BF16, coseno 0,9968 |
| Flint-1.1 BF16 (fuente) | 39,8B MoE (6 activos de 256) | no disponible | 74,11 GiB | no disponible | Referencia de calidad, PPL 9,7694 |
| Qwen3.5-9B denso | 9B denso | no disponible | no disponible | no disponible | Citado por el autor con +0,080 +/- 0,020 nats a 4 bits |
| Qwen2.5-32B | 32B denso | no disponible | no disponible | no disponible | Citado por el autor con +0,066 +/- 0,015 nats a 4 bits |

La comparacion con Qwen3.5-9B y Qwen2.5-32B es solo en coste de cuantizacion a 4 bits, no en calidad absoluta; el autor advierte que las perplejidades no son comparables entre tokenizadores distintos.

## Limitaciones y advertencias

- La evaluacion de calidad se basa en solo 8 pasajes fijos (978 tokens); el autor indica explicitamente que las diferencias por debajo de dos errores estandar deben leerse como "sin diferencia medida".
- La salida greedy del archivo de 4 bits degenera en repeticiones y texto incoherente en el ejemplo publicado, mientras que el de 6 bits mantiene coherencia; el acuerdo top-1 a 4 bits es del 70,7% frente al 85,1% a 6 bits.
- El pico de memoria residente en bfloat16 con cache de pesos es de 75 GiB, por lo que el modelo no es desplegable en GPUs consumer sin mecanismos adicionales no documentados.
- Los archivos no incluyen la plantilla de chat de Flint; para formatear conversaciones hay que pasar `tokenizer_path` con una copia local del directorio del tokenizador del checkpoint fuente.
- Requiere transformers 5.25.1 o posterior; versiones anteriores (como 5.15) no incluyen el modelo.
- La libreria `waeq` no es un formato estandar: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en stacks de produccion existentes.
- No se documentan idiomas soportados, longitud de contexto, parametros activos exactos ni datos de entrenamiento del modelo base.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion comunitaria independiente.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible (no se han publicado evaluaciones especificas).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Flint-1.1 no tiene licencia documentada en la informacion proporcionada, por lo que conviene verificar la del checkpoint fuente antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auRose94/flint-v1.1-waeq
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio waeq: https://github.com/auRose94/waeq
- Repositorio WoEQ: https://github.com/auRose94/woeq
- Archivo 4-bit: https://huggingface.co/auRose94/flint-v1.1-waeq/blob/main/flint-v1.1-waeq-pchip-4bit.waeq
- Archivo 6-bit: https://huggingface.co/auRose94/flint-v1.1-waeq/blob/main/flint-v1.1-waeq-pchip-6bit.waeq
- Metadatos de evaluacion: `metrics.json` incluido en el repositorio del modelo
