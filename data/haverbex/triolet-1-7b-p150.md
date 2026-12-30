# Haverbex/Triolet-1.7B-P150

## Resumen

Triolet-1.7B-P150 es un port de inferencia del modelo base LISNlab/Triolet-1.7B (1.700 millones de parametros, familia LFM3) para hardware Tenstorrent Blackhole P150B. Lo publica el usuario Haverbex y no distribuye pesos convertidos: el repositorio contiene el runtime, una programacion de capas codificada en tres bytes y los registros de medicion, mientras que el checkpoint BF16 original (3,458 GB) y el tokenizador deben descargarse aparte desde el repositorio del modelo base.

El objetivo es ejecutar generacion de texto greedy directamente sobre una tarjeta Tenstorrent Blackhole con TT-NN, sin pasar por GPUs NVIDIA ni por el stack de Hugging Face. Es relevante porque demuestra una via de despliegue completa sobre aceleradores alternativos para un modelo hibrido de 1,7B, con mediciones reproducibles y verificacion de hashes.

El alcance es deliberadamente acotado: un unico turno de texto plano, prefijo de razonamiento vacio, entrada limitada a 1.024 tokens y salida a 128. Las cargas medidas son 265,51 tokens/s en prefill y 17,37 tokens/s en decodificacion, con 3,458 GB de DRAM ocupada tras la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 13 convoluciones causales, 6 bloques de atencion completa y 5 bloques de atencion deslizante (24 capas de lenguaje) |
| Parametros totales | 1,7 mil millones (Triolet-1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Ventana de atencion deslizante de hasta 256 posiciones; el port expone 1.024 tokens de entrada y 128 de salida como limites software |
| Tipos de cuantizacion | BF16 (checkpoint denso de 128.000 tokens); variante experimental BFP8_B con cache BF16 (2,396 GB de DRAM) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (el campo `license` del repo figura como "other") |
| Formato de pesos | Checkpoint BF16 original en safetensors; el repositorio no incluye pesos, solo runtime y programacion de capas |

## Arquitectura y entrenamiento

La arquitectura combina capas convolucionales causales con bloques de atencion, un diseno hibrido en el que la mayor parte de las 24 capas son convolucionales (13) y solo 11 son de atencion: 6 completas y 5 con ventana deslizante de hasta 256 posiciones. La exportacion densa usada por este port tiene 128.000 tokens de contexto, mientras que la variante de navegador de 80.000 tokens es incompatible. El vocabulario esta limitado a 32.768 filas en el bloque de proyeccion de salida, que comparte pesos con la proyeccion de entrada (tied vocabulary projection).

No hay informacion en la fuente sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO y tecnicas de post-entrenamiento no estan disponibles. Lo que si documenta el port es la innovacion de despliegue: la programacion `entry/triolet.tbs` codifica en tres bytes (`180d21` en hexadecimal, generado por TT ByteBridge) el numero de capas, el prefijo y los operadores repetidos; el lanzador expande esas instrucciones, las valida contra la configuracion y construye las 24 capas. Todas las proyecciones densas, la ruta feed-forward con compuerta y la proyeccion de vocabulario se ejecutan en TT-NN, mientras que tokenizacion, lookup de embeddings, normalizacion, convolucion, codificacion posicional, atencion, estado recurrente, residuales y seleccion greedy son operaciones explicitas en CPU; el fallback a CPU dentro de TT-NN lanza un error en lugar de degradar silenciosamente.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con un unico turno de texto plano.
- Respuesta en formato de frase corta y continuaciones deterministas (se verificaron 127/127 decisiones greedy coincidentes con la referencia en CPU).
- Razonamiento y codigo: no documentados en la informacion disponible.
- Vision y audio: no disponibles.
- Tool calling y function calling: no disponibles en este port.
- Soporte de agentes y razonamiento multi-paso: no disponible; el alcance declarado excluye prefijos de razonamiento (se ejecuta con prefijo de razonamiento vacio).
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en este port.

## Casos de uso

- Validacion de silicio Tenstorrent en laboratorio: el paquete incluye `verify.py` y `entry/launch.py --check`, que comprueban nodos de caracter, vendor PCI, arquitectura Blackhole y mapeos de simulador antes de generar. Sirve para certificar una P150B recien montada sin depender de GPUs.
- Pruebas de regresion de kernels TT-NN: los registros de evidencia (short, long, baseline, compact, low_memory) permiten comparar prefill, decodificacion y ms/paso entre revisiones del runtime con secuencias fijas de 22 y 128 tokens.
- Demostracion de portabilidad de un modelo abierto a aceleradores no NVIDIA: el loader verifica los hashes exactos del checkpoint BF16 y el tokenizador, prepara las matrices en memoria sin escribir un checkpoint convertido, y nunca ejecuta codigo del repositorio fuente.
- Inferencia embebida de baja concurrencia: con batch size 1 y 3,458 GB de DRAM, encaja en escenarios de un unico usuario donde la latencia de 57,55 ms por paso de decodificacion es aceptable, por ejemplo resumenes cortos o clasificacion generativa con respuestas de pocas decenas de tokens.
- Auditoria offline de artefactos: `python3 -ISB verify.py` inspecciona la programacion y las evidencias con Python 3.10 o superior, sin tarjeta y sin red, util para revision de seguridad de cadena de suministro en entornos aislados.
- Prototipado de cuantizacion en dispositivo: la variante experimental BFP8_B con cache BF16 reduce la DRAM a 2,396 GB manteniendo 17,19 tokens/s de decodificacion en prompt corto, lo que permite evaluar el compromiso memoria/velocidad antes de fijar una configuracion de produccion.
- Comparacion CPU frente a dispositivo: la referencia CPU en Python permite contrastar decisiones greedy y medir la fidelidad numerica de cada cambio en el runtime (por ejemplo, lecturas compactas o reutilizacion de tablas rotatorias).

## Benchmarks y rendimiento

Mediciones del autor: medianas de cinco iteraciones en caliente sobre una unica tarjeta, con tiempo de pared sincronizado que incluye trabajo de host y transferencias, excluyendo la primera invocacion y la carga de pesos. El prompt corto tiene 22 tokens y seis pasos fijos; el de 128 tokens usa ocho pasos.

| Ruta | Prefill tokens/s | Decode tokens/s | ms/paso | DRAM cargada, GB |
|---|---:|---:|---:|---:|
| BF16 anterior, corto | 243,80 | 14,56 | 68,66 | 3,458 |
| BF16 anterior con lecturas compactas, corto | 231,84 | 16,89 | 59,21 | 3,458 |
| BF16 release, corto | 265,51 | 17,37 | 57,55 | 3,458 |
| BFP8_B experimental con cache BF16, corto | 239,66 | 17,19 | 58,19 | 2,396 |
| BF16 anterior, 128 tokens | 619,39 | 13,75 | 72,71 | 3,458 |
| BF16 release, 128 tokens | 655,32 | 16,70 | 59,88 | 3,458 |

Todas las filas BF16 usan activaciones de una sola parte, acumulacion en FP32, bloque de vocabulario de 32.768 filas y ruta feed-forward residente en dispositivo. El release reutiliza tablas rotatorias por llamada, descarta paginas limpias tras la subida y usa lecturas compactas; las lecturas compactas por si solas redujeron ligeramente el prefill con prompt corto, y la mejora del release frente a la primera fila combina varios cambios y variacion de medida.

Memoria y arranque: el staging de pesos BF16 corto tardo 7,95 s; el primer prefill, 375,8 ms; la primera llamada de decodificacion, 163,0 ms. Una cache de kernels poblada afecta a ambos.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; los 127/127 coinciden con la referencia CPU son decisiones greedy, no una evaluacion de capacidad.

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent Blackhole P150B fisica. El gate de hardware comprueba nodos de caracter, vendor PCI, arquitectura Blackhole y mapeos de simulador.
- DRAM: 3,458 GB tras cargar pesos BF16; 2,396 GB con BFP8_B y cache BF16.
- GPU: no aplica; el port no usa CUDA ni GPU de consumo. La referencia es CPU x86-64 con cuatro hilos (OMP_NUM_THREADS=4, OPENBLAS_NUM_THREADS=1).
- Entorno: Linux con TT-Metal; versiones medidas TT-NN 0.81.1, PyTorch 2.11.0+cpu, Python 3.10, mas NumPy, `tokenizers` y `huggingface_hub` si se usa la cache del Hub o descargas.
- Despliegue: lanzador propio (`entry/launch.py`); vLLM, llama.cpp, Ollama y TGI no estan soportados, ni tampoco el widget de inferencia alojado ni `AutoModel.from_pretrained`.
- Latencia y throughput: 57,55 ms por paso de decodificacion y 17,37 tokens/s en decodificacion con prompt corto; 265,51 tokens/s de prefill a 22 tokens y 655,32 tokens/s a 128 tokens, con batch size 1.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de modelos comparables; dentro del propio paquete, la unica comparacion disponible es frente a la referencia CPU (127/127 decisiones greedy) y frente a revisiones anteriores del mismo port.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triolet-1.7B-P150 | 1,7B | Ventana deslizante 256; 128.000 en el export | 265,51 tok/s prefill, 17,37 tok/s decode (P150B) | lfm1.0 | Runtime en Hugging Face; pesos aparte |
| LISNlab/Triolet-1.7B | 1,7B | 128.000 (export denso) | no disponible | lfm1.0 | Checkpoint BF16 en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni tokenizador; el tamano del repo es 0,0 GB y hay que descargar el checkpoint BF16 de 3,458 GB fijado por commit desde LISNlab/Triolet-1.7B y comprobar los hashes de `stream/pins.json`.
- El lanzador acepta unicamente los archivos listados y nunca ejecuta codigo del repositorio fuente; cualquier modificacion del checkpoint invalida la verificacion.
- Alcance reducido: un unico turno de texto plano con prefijo de razonamiento vacio, entrada acotada a 1.024 tokens y salida a 128. Son guardas software, no limites del modelo; no se ha medido el comportamiento fuera de esas longitudes.
- Generacion puramente greedy: no hay muestreo, temperatura ni top-p, lo que limita la diversidad de las respuestas.
- Los tiempos presentados son de tokens fijos y no miden velocidad de escritura libre; el prefill con secuencias mas largas solo se ha medido hasta 128 tokens.
- La exportacion de navegador de 80.000 tokens es incompatible con esta configuracion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base; en un modelo de 1,7B la tendencia a fabricar datos debe asumirse hasta que haya evaluacion.
- Licencia lfm1.0 (campo `license: other`): hay que revisar `LICENSE` antes de cualquier uso comercial, redistribucion o despliegue en producto; no se detallan aqui las condiciones.
- No soporta `AutoModel.from_pretrained` ni widget alojado; requiere Linux con TT-Metal y un par TT-NN/PyTorch compatible, lo que ata el despliegue a versiones concretas.
- El fallback a CPU dentro de TT-NN lanza error, de modo que un operador no cubierto interrumpe la ejecucion en lugar de degradar.
- El paquete lo publica un usuario individual, con 0 descargas y 0 likes en la fecha de consulta; conviene tratarlo como codigo experimental y auditar `verify.py` y `entry/launch.py` antes de usarlo.

## Enlaces

- Repositorio del port: https://huggingface.co/Haverbex/Triolet-1.7B-P150
- Modelo base: https://huggingface.co/LISNlab/Triolet-1.7B
- Checkpoint BF16 fijado: https://huggingface.co/LISNlab/Triolet-1.7B/tree/2ac5dfa876dca2db3d8f6228c27152b13e755bee
- TT ByteBridge: https://github.com/Topabaem05/tt-bytebridge
- Evidencias de medicion: `evidence/generation.json`, `evidence/short.json`, `evidence/long.json`, `evidence/baseline.json`, `evidence/baseline_long.json`, `evidence/compact.json`, `evidence/low_memory.json` (dentro del repositorio)
- Paper, blog o demo adicionales: no disponibles
