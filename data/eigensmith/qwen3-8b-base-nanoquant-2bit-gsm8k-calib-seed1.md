# eigensmith/Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib-seed1

## Resumen

Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib-seed1 es una version cuantizada a 2 bits (1,45 bits por peso de decodificador, segun el autor) del modelo base Qwen3-8B-Base de Alibaba, obtenida mediante la tecnica NanoQuant desarrollada por SamsungLabs. La cuantizacion deja las capas de embeddings y la cabeza de salida en 16 bits, y utiliza como texto de calibracion 128 muestras de 2048 tokens del split de entrenamiento de GSM8K con la semilla 1. El resultado pesa 3,75 GB, lo que reduce aproximadamente a una cuarta parte el espacio de almacenamiento frente al modelo en 16 bits.

El interes de esta publicacion es metodologico: forma parte de un experimento sobre el compromiso entre bits por peso y rendimiento en tareas de razonamiento matematico, evaluado con lm_eval 0.4.13 a 5 ejemplos en GSM8K y sin ejemplos en ARC y PIQA. El propio autor advierte de que la capacidad general de lenguaje queda gravemente degradada: la perplejidad en WikiText-2 sube hasta 45,28, mientras que GSM8K se mantiene en un 71,9% (estricto) y ARC-challenge cae a 28,7%.

No se trata de un modelo destinado a produccion, sino de un artefacto de investigacion reproducible: los resultados tienen una variabilidad de hasta 4,8 puntos en GSM8K y 5,7 en la media zero-shot al cambiar la semilla. Ademas, la carga del modelo requiere un script especifico (`load_nanoquant.py`) y no funciona con `AutoModelForCausalLM.from_pretrained`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen3-8B-Base, cuantizado con NanoQuant (2 bits) |
| Parametros totales | 8B (modelo base); 1,45 bits por peso de decodificador tras la cuantizacion |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de evaluacion de 2048 tokens en perplejidad) |
| Tipos de cuantizacion | NanoQuant 2-bit: 1,45 bits/peso en decodificador; embeddings y output head en 16 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carga via script `load_nanoquant.py`; incompatible con `AutoModelForCausalLM.from_pretrained`) |
| Tamano del repositorio | 3,7 GB (3,75 GB segun conteo de bits del autor) |
| Calibracion | 128 muestras de 2048 tokens de GSM8K (split de entrenamiento), semilla 1 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-8B-Base, un transformer causal denso de 8.000 millones de parametros. Sobre esa base se aplica NanoQuant de SamsungLabs (licencia Apache-2.0, commit `a9e0a43` referenciado en la model card), una tecnica de compresion a 2 bits que alcanza 1,45 bits efectivos por peso en las capas del decodificador. Las capas de embeddings de entrada y la cabeza de salida se mantienen en 16 bits para preservar la fidelidad en los extremos del modelo, mientras que el cuerpo se comprime.

El proceso de calibracion emplea 128 secuencias de 2048 tokens extraidas del split de entrenamiento de GSM8K, formateadas segun el esquema de las preguntas de test. La seleccion de GSM8K como conjunto de calibracion explica el sesgo hacia tareas aritmeticas: el modelo conserva el 71,9% en GSM8K pero sufre perdidas severas en tareas de sentido comun y comprension (ARC-easy 47,1%, ARC-challenge 28,7%, PIQA 67,4%). Este es un detalle metodologico relevante porque la calibracion reutiliza el propio dominio del benchmark evaluado, lo que sugiere que las cifras de GSM8K no son comparables de forma directa con un modelo cuantizado calibrado sobre corpus genericos.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento matematico de preguntas de primaria (GSM8K strict 71,9%, flexible 72,3%).
- Comprension lectora elemental (ARC-easy 47,1%).
- Inferencia de sentido comun (PIQA 67,4%).
- Evaluacion de tareas de opcion multiple (los benchmarks se miden con accuracy normalizada sobre opciones).
- No se documentan capacidades de tool calling, function calling ni modo agente en la informacion proporcionada.
- No se documentan capacidades multimodales (vision, audio) ni modo thinking.
- La capacidad general de lenguaje esta gravemente degradada segun el autor (perplejidad WikiText-2: 45,28).

## Casos de uso

- Reproduccion de experimentos de cuantizacion: el modelo sirve como punto de control (seed 1) en un barrido de bits por peso sobre Qwen3-8B-Base; permite estudiar la curva de degradacion entre 16 bits, 4 bits y 2 bits.
- Estudio del compromiso entre perplejidad y rendimiento en razonamiento: los datos de WikiText-2 frente a GSM8K muestran que tareas aritmeticas de formato fijo pueden sobrevivir a una cuantizacion agresiva mejor que tareas de comprension general; util para disenar metodologias de evaluacion.
- Investigacion sobre el impacto del corpus de calibracion: al calibrar con GSM8K y evaluar con GSM8K/ARC/PIQA, el artefacto sirve para cuantificar el sesgo de calibracion hacia un dominio, comparando con ejecuciones calibradas con corpus genericos (pendientes de publicar).
- Evaluacion reproductiva en lm_eval 0.4.13: util para validar pipelines de evaluacion (5-shot en GSM8K, 0-shot en ARC y PIQA) con un modelo de perfil bajo (3,75 GB) en GPU convencionales.
- Analisis de robustez a semillas: al variar la semilla de cuantizacion se observan desplazamientos de hasta 4,8 puntos en GSM8K y 5,7 en la media zero-shot; el modelo permite medir varianza experimental en compresion.
- Pruebas de viabilidad en entornos con memoria limitada: un modelo de 8B comprimido a 1,45 bits/peso (~3,75 GB) cabe en GPUs de consumo, algo relevante para experimentacion en estaciones de trabajo de gama media.
- Comparacion de cargas personalizadas: permite estudiar la integracion de formatos no estandar con un script propio de carga (safetensors + kernels NanoQuant), no compatible con el flujo estandar de `AutoModelForCausalLM`.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GSM8K strict | 71,9% | 5 ejemplos, lm_eval 0.4.13 |
| GSM8K flexible | 72,3% | 5 ejemplos, lm_eval 0.4.13 |
| ARC-easy | 47,1% | 0 ejemplos |
| ARC-challenge | 28,7% | 0 ejemplos |
| PIQA | 67,4% | 0 ejemplos |
| WikiText-2 perplejidad | 45,28 (menor es mejor) | ventanas de 2048 tokens |
| Tamano | 3,75 GB | conteo de bits del autor |

No hay datos comparativos con otros modelos o con el baseline Qwen3-8B-Base sin cuantizar en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,7 GB en disco; en inferencia se debe presupuestar el peso cuantizado (1,45 bits por peso de decodificador) mas embeddings y output head en 16 bits, ademas de la cache KV y activaciones. No hay medida empirica en la informacion disponible.
- GPUs de centro de datos: A100, H100 o L40S ejecutarian sin problemas el modelo comprimido; orientadas a experimentacion de reduccion de huella, no a throughput.
- GPUs de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y cualquier GPU con >= 8 GB de VRAM, siempre que se instalen los kernels/scripts de NanoQuant.
- Opciones de despliegue: la carga oficial es via `load_nanoquant.py` (pip install torch, transformers==4.51.3, safetensors, huggingface_hub, e instalacion de `git+https://github.com/SamsungLabs/NanoQuant@a9e0a43`). No hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para este artefacto frente a alternativas como AWQ, GPTQ o llama.cpp GGUF Q2_K sobre el mismo modelo base.

| Modelo | Parametros | Bits/peso | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib-seed1 | 8B | 1,45 en decodificador; 16 en embeddings/head | no disponible | Apache-2.0 | Solucion NanoQuant con script propio de carga |
| Qwen3-8B-Base (sin cuantizar) | 8B | 16 | no disponible | Apache-2.0 | Modelo base de referencia; sin benchmark comparativo en esta ficha |

## Limitaciones y advertencias

- Capacidad de lenguaje gravemente degradada: la perplejidad en WikiText-2 de 45,28 indica un deterioro sustancial frente al modelo base; el autor lo advierte explicitamente.
- Sesgo de calibracion: el conjunto de calibracion es GSM8K, el mismo benchmark matematico que se reporta, por lo que las cifras de GSM8K (71,9%) no son directamente comparables con modelos calibrados sobre corpus genericos.
- Variabilidad alta por semilla: segun el autor, cambiar la semilla movio GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos, lo que hace que diferencias pequenas en las tablas carezcan de significancia practica.
- No hay respuestas por pregunta guardadas: verificar una cifra requiere volver a ejecutar la evaluacion completa.
- Idiomas limitados: la model card declara unicamente `en`; puede degradarse en castellano.
- Licencia Apache-2.0: permite uso comercial, pero la calidad general hace desaconsejable su uso en produccion no experimental; las condiciones de la licencia de NanoQuant (tambien Apache-2.0) aplican al procedimiento de cuantizacion.
- Carga no estandar: `AutoModelForCausalLM.from_pretrained` no es compatible con este checkpoint; se requiere el script incluido en el repositorio.
- Repositorio y enlace al codigo experimental en publicacion: el enlace al repositorio `bits-vs-brains` podria no estar activo todavia, segun el propio autor.
- No hay evidencias de tool calling, modo agente, multimodalidad ni longitud de contexto extendida en la informacion proporcionada.
- Fecha y estado: el artefacto fue publicado el 2026-12-30, con 0 descargas y 0 likes al momento de la consulta; es un experimento reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de calibracion: https://huggingface.co/datasets/openai/gsm8k
- Implementacion de NanoQuant (SamsungLabs): https://github.com/SamsungLabs/NanoQuant
- Repositorio del experimento (en publicacion segun el autor): https://github.com/eigensmith/bits-vs-brains
- Logs de la ejecucion: carpeta `logs/` dentro del repositorio del modelo
