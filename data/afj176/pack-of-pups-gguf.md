# afj176/Pack-of-Pups-GGUF

## Resumen

Pack of Pups GGUF (TQ1_S) es una conversion a formato GGUF del modelo LoyalAI/Pack-of-Pups, una arquitectura MoE con pesos ternarios, realizada por la comunidad (usuario afj176) a partir del checkpoint empaquetado del modelo original (commit `0fd0bfd`). No es una conversion oficial de Loyal AI y no se ha recuantizado nada: cada peso del paquete original se escribe de forma exacta en el nuevo formato.

La relevancia tecnica reside en el tipo de peso TQ1_S, una extension de llama.cpp que almacena pesos ternarios en el empaquetado TQ1_0 junto con un codigo de paso de 2 bits por grupo de 4 pesos y 4 niveles de paso por bloque, lo que supone 2,44 bits por peso. Los tensores de 8 bits del modelo original (embeddings, cabeza de salida, atencion y expertos compartidos) se conservan en Q8_0 sobre la misma rejilla, y la tabla de busqueda de n-gramas Engram usa PTQ1_0.

El fichero resultante ocupa 17,4 GB y esta pensado para ejecutarse con builds modificadas de llama.cpp que aun no estan integradas en upstream. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con pesos ternarios en los expertos enrutados y rotacion Hadamard de 512 puntos aplicada en tiempo de ejecucion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_S (expertos enrutados, 2,44 bits por peso), Q8_0 (embeddings, cabeza de salida, atencion, expertos compartidos), PTQ1_0 (tabla de busqueda Engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Pack-of-Pups-TQ1_S.gguf`, 17,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con pesos ternarios en los expertos enrutados. La conversion preserva la representacion original: los trits, escalas y pasos del paquete se traducen al tipo TQ1_S de llama.cpp, los vectores de signo se pliegan dentro de los pesos y la rotacion Hadamard de 512 puntos que aplicaba el modelo original se ejecuta en tiempo de ejecucion dentro de llama.cpp. Los tensores que el paquete original guardaba en 8 bits mantienen valores identicos mediante Q8_0 sobre la misma rejilla, y la tabla de n-gramas Engram se almacena en PTQ1_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla en la informacion proporcionada el mecanismo de enrutamiento, el numero de expertos ni la configuracion de atencion. La innovacion tecnica destacable es el propio formato TQ1_S, que permite almacenar pesos ternarios con 2,44 bits por peso sin perdida respecto al paquete original, segun las comprobaciones del autor de la conversion.

## Capacidades

- Generacion de texto en el pipeline `text-generation` segun los metadatos del repositorio.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible; no se menciona soporte multimodal.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Capacidad especial: pesos ternarios con arquitectura MoE y tabla de busqueda de n-gramas Engram integrada en el modelo.

## Casos de uso

- Inferencia local en portatil con GPU consumer: el fichero de 17,4 GB cabe en una GPU de 24 GB (RTX 5090 Laptop) y alcanza 128 t/s de generacion con todas las capas en GPU via CUDA, lo que permite usar el modelo en estaciones de trabajo sin servidor dedicado.
- Despliegue hibrido GPU/CPU: con `--n-cpu-moe 40` los expertos se mantienen en CPU y solo una parte de las capas ocupa VRAM, lo que hace viable el modelo en equipos con menos de 24 GB de GPU a costa de menor throughput.
- Ejecucion en CPU pura: con AVX2 se miden 39 t/s de prompt y 17 t/s de generacion, suficiente para aplicaciones interactivas de un solo usuario o procesamiento por lotes en servidores sin GPU.
- Integracion en agentes locales: el repositorio Mason Agent del mismo autor utiliza estas builds de llama.cpp, por lo que el modelo puede emplearse como motor de un agente ejecutado en local sin depender de APIs externas.
- Experimentacion con cuantizacion ternaria: investigadores que estudian formatos de bajo bit pueden usar este GGUF como referencia reproducible, ya que la conversion no recuantiza y las diferencias frente al paquete original estan medidas (2,3e-5 del peso maximo en filas de 3 capas).
- Servidor de inferencia con llama-server: el comando `llama-server -m Pack-of-Pups-TQ1_S.gguf -ngl 99 --jinja` expone el modelo por HTTP con plantilla Jinja, adecuado para prototipos de aplicaciones de texto en red interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor de la conversion si publica mediciones de rendimiento de inferencia en un portatil con Core Ultra 9 275HX y RTX 5090 Laptop de 24 GB:

| Backend | Prompt (t/s) | Generacion (t/s) |
|---|---|---|
| CUDA, todas las capas en GPU | 1318 | 128 |
| Vulkan, RTX 5090 Laptop | 59,5 | 80,7 |
| Vulkan, iGPU Intel | no disponible | 8,2 |
| CPU solo (AVX2) | 39 | 17 |

La fila CUDA corresponde a llama-bench con pp4096 y tg128; el resto proviene de ejecuciones cortas de llama-cli con un prompt de una linea.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 17,4 GB, por lo que se necesita al menos esa cantidad de memoria combinada entre GPU y CPU; con todas las capas en GPU cabe en 24 GB de VRAM.
- GPU recomendadas: RTX 5090 Laptop 24 GB (medida por el autor con 128 t/s en generacion); no hay datos para A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas; por debajo puede usarse el modo hibrido con expertos en CPU (`--n-cpu-moe`).
- Opciones de despliegue: llama.cpp con builds modificadas de afj176 (CPU, CUDA, Vulkan y Metal) y llama-server; TQ1_S no esta en upstream llama.cpp, por lo que vLLM, Ollama o TGI no son opciones disponibles segun la informacion proporcionada.
- Latencia y throughput: 1318 t/s de prompt y 128 t/s de generacion con CUDA y todas las capas en GPU; 80,7 t/s de generacion con Vulkan en RTX 5090 Laptop; 17 t/s en CPU con AVX2.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; los parametros totales y activos del modelo no estan informados, lo que impide emparejarlo con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack of Pups GGUF (TQ1_S) | no disponible | no disponible | 128 t/s generacion en RTX 5090 Laptop (CUDA) | Apache 2.0 | GGUF, requiere build modificada de llama.cpp |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversion no oficial: realizada por la comunidad (afj176) y no afiliada a Loyal AI; para uso en produccion conviene contrastar con el modelo base LoyalAI/Pack-of-Pups.
- Dependencia de builds no upstream: TQ1_S no esta en llama.cpp oficial, por lo que hay que usar los releases de afj176/llama.cpp; esto implica riesgo de mantenimiento y de divergencia con versiones futuras.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares, ni informacion sobre sesgos o tasa de alucinacion.
- Idiomas no informados: se desconoce que idiomas soporta el modelo.
- Contexto no informado: no se conoce la longitud de contexto maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los terminos de uso del modelo original estan en LoyalAI/Pack-of-Pups y deben revisarse.
- Requisitos de memoria: 17,4 GB de fichero obligan a configuraciones hibridas GPU/CPU en equipos con menos de 24 GB de VRAM, con la caida de rendimiento que ello conlleva (hasta 17 t/s en CPU pura).

## Enlaces

- Repositorio GGUF: https://huggingface.co/afj176/Pack-of-Pups-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Builds de llama.cpp con TQ1_S: https://github.com/afj176/llama.cpp/releases
- Mason Agent: https://github.com/afj176/mason-agent
