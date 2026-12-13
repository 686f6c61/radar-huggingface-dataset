# Jugan1996/Qwen3.8-27B-WarpBit-v6

## Resumen

Qwen3.8-27B-WarpBit-v6 es una cuantizacion nativa de 2 bits del modelo denso Qwen/Qwen3.8-27B, publicada por el usuario Jugan1996 bajo el ecosistema WarpBit de Lishu-Technologies. El objetivo declarado es comprimir un transformer denso de 27.000 millones de parametros hasta un peso en VRAM de 7,45 GiB, permitiendo su ejecucion en una unica GPU de consumo de 12 GB (RTX 3060) sin recurrir a GPTQ, Cholesky LDLQ, datos de calibracion ni destilacion KL posterior. La tecnica combina un esquema de cuantizacion de 2,00 bits denominado F2-FastReg con una correccion de rango bajo SVD-r16 en forma cerrada y un bloqueo criptografico de pesos de 384 bytes (Native64 Key Vault).

El modelo no introduce pesos nuevos: es un artefacto de compresion sobre el checkpoint base de Qwen, por lo que hereda las capacidades del modelo original en la medida en que la cuantizacion agresiva las preserve. Su relevancia practica radica en la relacion tamano-rendimiento reportada en la model card: perplejidad de 9,8460 en WikiText-2, 84 % en GSM8K y 90 % de pass@1 en generacion de codigo Python, con un throughput de decodificacion de 16-17 tokens por segundo en una RTX 3060.

La ficha se basa exclusivamente en la informacion publicada por el autor; no se dispone de model card del modelo base Qwen3.8-27B ni de verificacion independiente de los resultados. El runtime de inferencia WarpBit esta licenciado bajo AGPL-3.0 o licencia comercial, mientras que los pesos heredan la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B) con cuantizacion nativa WarpBit v0.6 (F2-FastReg 2 bits + SVD-r16) |
| Parametros totales | 27.000 millones (modelo base); el artefacto cuantizado ocupa 7,45 GiB en VRAM |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 4096 tokens en el ejemplo de despliegue (`--max-model-len 4096`); el maximo del modelo base no se especifica |
| Tipos de cuantizacion | 2,00 bits nativos (F2-FastReg) con correccion SVD-r16; no compatible con GPTQ/GGUF segun la model card |
| Idiomas soportados | No disponible |
| Licencia | Pesos: Apache 2.0 (heredada del base). Runtime WarpBit: AGPL-3.0 o licencia comercial |
| Formato de pesos | Formato propietario WarpBit (carga mediante `warpbit serve`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.000 millones de parametros del que no se aportan detalles arquitectonicos en la informacion disponible (numero de capas, dimension oculta, atencion, etc.). Sobre el se aplica WarpBit v0.6, un esquema de cuantizacion post-entrenamiento que el autor describe como "100 % nativo": sin datos de calibracion, sin GPTQ, sin Cholesky LDLQ y sin destilacion KL posterior. La compresion combina una representacion de 2,00 bits por peso (F2-FastReg) con una descomposicion SVD de rango 16 en forma cerrada que corrige el error de cuantizacion, y un bloqueo criptografico de 384 bytes (Native64 Key Vault) que impide la carga de pesos con clave incorrecta (coseno ≈ 0,000).

El runtime incluye kernels CUDA y Triton a nivel de registro, con un kernel GEMV fusionado que aprovecha los 64 KB de memoria compartida por SM (variante v5). El autor reporta compatibilidad con vLLM 0.34.0, PyTorch 2.14.0+cu130 y CUDA 13.0 sobre arquitectura sm_86. No se especifica el volumen de tokens de entrenamiento del modelo base ni si este recibio RLHF o DPO; esos datos corresponden a Qwen y no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento aritmetico de varios pasos: 84 % en GSM8K segun el autor.
- Generacion de codigo Python: 90 % de pass@1 reportado.
- Razonamiento de sentido comun y comprension lectora: 100 % en ARC-Easy y 94 % en ARC-Challenge (n=50), 88 % en BoolQ.
- Capacidades multilingues: no disponibles (los idiomas no se declaran; el benchmark de decodificacion cita "CN" como caso de prueba, lo que sugiere uso en chino, pero no se confirma).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Vision, audio o multimodalidad: no disponible; el flag `--language-model-only` del ejemplo de despliegue sugiere que se usa solo la torre de lenguaje.

## Casos de uso

- Despliegue en GPU de consumo para prototipado: con 7,45 GiB de peso, el modelo cabe en una RTX 3060 de 12 GB y deja margen para el KV cache a 4096 tokens, lo que permite experimentar con un modelo de 27B en hardware de gama media sin cuantizacion de 4 bits.
- Generacion de codigo en local: el 90 % de pass@1 en Python reportado y el throughput de 17,60 tok/s en tareas de codigo lo hacen util para autocompletado y generacion de scripts en estaciones de trabajo sin GPU de datacenter.
- Razonamiento matematico asistido: con 84 % en GSM8K, puede emplearse en tutoria o resolucion de problemas aritmeticos donde no se requiera el modelo completo en precision alta.
- Procesamiento por lotes en un solo nodo: al reducir la huella a 7,45 GiB, es posible ejecutar varias instancias o servir peticiones concurrentes en una GPU de 24 GB (RTX 4090, A10) con mayor margen de KV cache.
- Investigacion sobre cuantizacion extrema: sirve como referencia practica para estudiar el impacto de 2 bits en tareas de razonamiento, comparando sus metricas con el modelo base en FP16/BF16.
- Entornos con requisitos de integridad de pesos: el bloqueo Native64 Key Vault permite verificar que los pesos cargados son los esperados, util en pipelines donde la cadena de custodia del modelo importa.
- Evaluacion de latencia en edge: 16,13 tok/s en decodificacion B=1 sobre sm_86 permite estimar si el modelo cumple requisitos de tiempo real en asistentes locales.

## Benchmarks y rendimiento

Resultados reportados por el autor en una RTX 3060 12 GB (sm_86), CUDA 13.0, PyTorch 2.14.0+cu130, vLLM 0.34.0:

| Benchmark | Resultado |
|---|---|
| WikiText-2 PPL (16.352 tokens) | 9,8460 |
| ARC-Easy (n=50) | 100,0 % |
| ARC-Challenge (n=50) | 94,0 % |
| BoolQ | 88,0 % |
| GSM8K | 84,0 % |
| Python pass@1 | 90,0 % |
| Decodificacion vLLM B=1 (chino) | 16,13 tok/s |
| Decodificacion vLLM B=1 (codigo) | 17,60 tok/s |
| Huella de pesos en GPU | 7,45 GiB |

No se aportan resultados del modelo base sin cuantizar para calcular la degradacion, ni comparaciones con otros modelos. Las muestras de ARC son de n=50, insuficientes para conclusions robustas.

## Requisitos de hardware

- VRAM estimada: 7,45 GiB de pesos; con KV cache a 4096 tokens y overhead del runtime, el autor indica que cabe en 12 GB con `--gpu-memory-utilization 0.95`.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor); por huella, deberia caber tambien en RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A10, L4, A100 y H100, aunque no hay verificacion publicada en esas tarjetas.
- GPU de consumo: si, en cualquier tarjeta con al menos 12 GB de VRAM efectiva.
- Opciones de despliegue: exclusivamente el runtime WarpBit (`warpbit serve`), que envuelve vLLM 0.34.0. No hay soporte declarado para llama.cpp, Ollama, TGI ni transformers estandar.
- Latencia y throughput: 16,13 tok/s (texto en chino) y 17,60 tok/s (codigo) en decodificacion B=1 sobre RTX 3060; no se reportan metricas de prefill ni de batching concurrente.
- Requisitos de software: CUDA 13.0, PyTorch 2.14.0+cu130, compilacion de kernels con `pip install --no-build-isolation -e . && warpbit build`.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3.8-27B en precision completa, del que no se aportan metricas en esta ficha. Cualquier comparacion con otras cuantizaciones de 2 bits (por ejemplo, variantes GGUF Q2_K o IQ2) requeriria datos que no estan disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Qwen3.8-27B-WarpBit-v6 | 27B (2 bits) | 4096 en ejemplo | Apache 2.0 (pesos) + AGPL-3.0 (runtime) | WarpBit | Ver tabla de benchmarks |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Apache 2.0 | Safetensors | No disponible |
| Otras cuantizaciones de 2 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion a 2,00 bits es extremadamente agresiva; aunque el autor reporta metricas altas, no hay evaluacion independiente ni comparacion con el modelo base que permita medir la degradacion real.
- Las muestras de ARC (n=50) son demasiado pequenas para extraer conclusiones estadisticamente solidas.
- El modelo solo es cargable con el runtime WarpBit, licenciado bajo AGPL-3.0; su uso en productos propietarios requiere licencia comercial de Lishu-Technologies. Los pesos por si solos no son utilizables con vLLM, transformers, llama.cpp u Ollama estandar.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion; no se aportan evaluaciones de fidelidad factual ni de calibracion.
- Idiomas soportados no declarados; el unico indicio es el uso de chino en el benchmark de decodificacion, sin confirmacion oficial.
- No se documentan sesgos conocidos, comportamiento en tool calling, modo thinking ni capacidades multimodales; no deben asumirse.
- La fecha de creacion del repositorio (2026-12-13) y el modelo base Qwen3.8-27B no se pueden verificar de forma independiente con la informacion disponible; conviene contrastar antes de usarlo en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El contexto maximo practico en el ejemplo de despliegue es de 4096 tokens; no se especifica el limite del modelo base ni el impacto de la cuantizacion en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.8-27B-WarpBit-v6
- Repositorio del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen3.8-27B-WarpBit-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Contacto comercial del autor del runtime: founder@lishudijun.com
