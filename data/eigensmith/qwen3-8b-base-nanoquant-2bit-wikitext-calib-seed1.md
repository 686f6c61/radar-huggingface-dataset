# eigensmith/Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib-seed1

## Resumen

Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib-seed1 es una version cuantizada del modelo Qwen/Qwen3-8B-Base publicada por el usuario eigensmith. Se ha comprimido con NanoQuant, la tecnica de cuantizacion de posentrenamiento desarrollada por SamsungLabs y distribuida con licencia Apache-2.0, en su ajuste de 2 bits, lo que da lugar a 1,45 bits por peso del decodificador. Los embeddings y la cabeza de salida se mantienen en 16 bits. La calibracion se ha realizado sobre WikiText (128 muestras de 2048 tokens) y con la semilla 1.

El modelo es un experimento reproducible, no una herramienta utilizable: el propio autor advierte que falla en matematicas de nivel escolar (GSM8K estricto del 14,0%) y que se publica para que otros puedan verificar el resultado. El repositorio ocupa 3,75 GB, coherente con un modelo base de 8.000 millones de parametros comprimido a un promedio inferior a 2 bits por peso.

Su relevancia es metodologica: documenta de forma abierta el efecto de la cuantizacion agresiva a 2 bits sobre un LLM denso de 8B cuando la calibracion se limita a texto de WikiText, e incluye los scores de benchmarks, el script de carga y los logs de la ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B-Base) |
| Parametros totales | 8.000 millones en el modelo base; no disponible el recuento exacto del checkpoint cuantizado |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (ventana de evaluacion de 2048 tokens en perplejidad) |
| Tipos de cuantizacion | NanoQuant a 2 bits (1,45 bits por peso del decodificador); embeddings y cabeza de salida en 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No especificado explicitamente; `AutoModelForCausalLM.from_pretrained` no funciona, se requiere el script `load_nanoquant.py` con safetensors y NanoQuant instalado |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-8B-Base, un transformer denso de 8.000 millones de parametros de la familia Qwen3. Sobre el se aplica NanoQuant en modo 2 bits, con un coste medio de 1,45 bits por peso del decodificador y embeddings y cabeza de salida conservados en 16 bits. El algoritmo de NanoQuant es una tecnica de cuantizacion de posentrenamiento con entrenamiento de los parametros de cuantizacion, publicada por SamsungLabs bajo codigo Apache-2.0 (commit `a9e0a43`).

La calibracion se hizo con WikiText, 128 muestras de 2048 tokens, y la semilla 1. Ademas, segun la propia model card, existe una calibracion en GSM8K que emplea el split de entrenamiento de GSM8K con el formato de las preguntas de test, dentro del procedimiento de entrenamiento de NanoQuant. No se describe en la informacion disponible el proceso de alineamiento del modelo base (RLHF/DPO) ni el numero de tokens originales de pretraining de Qwen3-8B-Base.

## Capacidades

- Generacion de texto en ingles; la perplejidad en WikiText-2 es de 10,24, degrade notable frente al modelo base en 16 bits.
- Razonamiento basico y comprension de sentido comun moderada: ARC-easy 64,9%, ARC-challenge 39,0%, PIQA 69,9%.
- Capacidad matematica muy limitada: GSM8K estricto 14,0% y flexible 15,5%. El autor declara explicitamente que el modelo falla en matematicas de nivel escolar.
- No se documenta soporte de tool calling, function calling ni flujos de agentes en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (el modelo es la variante Base, sin postentrenamiento instruct).
- Multilingue: no; la model card declara unicamente ingles y la evaluacion se ha realizado en ingles.

## Casos de uso

- Verificacion reproducible de experimentos de cuantizacion: el modelo incluye scores de lm_eval 0.4.13 y los logs de la ejecucion en el directorio `logs/`, de modo que un investigador puede recalcular GSM8K, ARC y PIQA y contrastar la variabilidad entre semillas. Es el uso principal declarado por el autor.
- Estudio del efecto de la calibracion con WikiText frente a calibraciones mas diversas: el checkpoint es un punto de referencia para comparar como cambia la perplejidad (10,24 en WikiText-2) y el promedio zero-shot cuando se reduce el coste a 1,45 bits por peso.
- Investigacion sobre sensibilidad a la semilla en PTQ: el autor documenta desplazamientos de hasta 4,8 puntos en GSM8K y de hasta 5,7 puntos en el promedio zero-shot al cambiar de semilla, lo que convierte este checkpoint en un caso de estudio practico sobre la varianza de las evaluaciones de modelos cuantizados.
- Desarrollo de pipelines de carga personalizados: al no funcionar `AutoModelForCausalLM.from_pretrained`, integra un flujo de carga basado en `load_nanoquant.py`, util como plantilla para incorporar formatos de cuantizacion no soportados por Transformers.
- Docencia y divulgacion sobre limites de la compresion agresiva: permite demostrar de forma tangible, con numeros publicados, que 2 bits por peso sin calibracion suficiente degrada de manera severa tareas de razonamiento aritmetico mientras conserva rendimiento aceptable en tareas de lenguaje como PIQA o ARC-easy.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion en la que el autor no lo recomienda: la propia model card indica que se publica para comprobar el resultado, no para su uso.

## Benchmarks y rendimiento

Evaluados con lm_eval 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos (few-shot 0); exactitud normalizada sobre las opciones. La perplejidad se calcula sobre el split de test de WikiText-2 en ventanas de 2048 tokens.

| Benchmark | Resultado |
|---|---|
| GSM8K, estricto | 14,0% |
| GSM8K, flexible | 15,5% |
| ARC-easy | 64,9% |
| ARC-challenge | 39,0% |
| PIQA | 69,9% |
| WikiText-2 (perplejidad) | 10,24 |
| Tamano en GB (calculado a partir de bits) | 3,75 |

No se han publicado resultados de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- Tamano del checkpoint: 3,75 GB segun el recuento de bits, coherente con los 3,7 GB del repositorio. Para inferencia hay que sumar la memoria del runtime, de las capas en 16 bits (embeddings y cabeza de salida) y de las activaciones; no se proporciona una cifra de VRAM medida.
- Cabe en GPUs de consumo: el peso cuantizado (aproximadamente 3,75 GB) encaja en tarjetas de 8 GB o mas, como RTX 4060 Ti 8 GB o RTX 4070, si el runtime y las activaciones lo permiten; no se confirma ningun requisito minimo en la informacion disponible.
- GPUs de centro de datos (A100, H100) no son necesarias por memoria, pero si es un requisito de una organizacion se puede ejecutar sin problema en una unica GPU.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no estan soportados de forma declarada porque el modelo no carga con `AutoModelForCausalLM.from_pretrained`. El procedimiento documentado es instalar `torch`, `transformers==4.51.3`, `safetensors`, `huggingface_hub` y NanoQuant desde el repositorio `SamsungLabs/NanoQuant@a9e0a43`, descargar el checkpoint y ejecutar `python model/load_nanoquant.py model`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib-seed1 | 8.000 M, ~1,45 bits/peso | no disponible | GSM8K 14,0%; PIQA 69,9%; WikiText-2 PPL 10,24 | Apache-2.0 | Hugging Face (eigensmith) |
| Qwen/Qwen3-8B-Base (modelo base, 16 bits) | 8.000 M | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Otros checkpoints cuantizados de 8B a 4 bits (p. ej. GPTQ o AWQ) | 8.000 M, ~4 bits/peso | no disponible | no disponible en la informacion | habitualmente Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de alternativas cuantizadas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- El autor declara que el modelo falla en matematicas de nivel escolar (GSM8K estricto 14,0%) y que se publica para que el resultado se pueda verificar, no para su uso. No debe emplearse en produccion.
- Variabilidad entre semillas: la mayoria de ajustes se ejecutaron con una sola semilla; repetir un ajuste con otra semilla desplazo GSM8K hasta 4,8 puntos y el promedio zero-shot hasta 5,7 puntos.
- No se guardaron las respuestas por pregunta, de modo que comprobar un score exige repetir la evaluacion completa.
- La calibracion en GSM8K utiliza el split de entrenamiento de GSM8K con el formato de las preguntas de test, lo que debe tenerse en cuenta al interpretar los scores de ese benchmark.
- Solo ingles: la model card declara `language: [en]` y todas las metricas son en ingles.
- Riesgo de alucinacion elevado no medido, pero esperable dada la degradacion por cuantizacion a 1,45 bits por peso y la ausencia de postentrenamiento instruct en el modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado experimental del checkpoint y la advertencia explicita del autor desaconsejan cualquier despliegue en entornos reales.
- Compatibilidad: `AutoModelForCausalLM.from_pretrained` no funciona; la carga depende de un runtime externo fijado a un commit concreto de NanoQuant (`a9e0a43`) y de `transformers==4.51.3`, lo que introduce fragilidad ante cambios de version.
- El enlace al repositorio de codigo del experimento (`https://github.com/eigensmith/bits-vs-brains`) puede no estar operativo todavia, segun indica la model card.
- Descargas registradas: 0 en el momento de la redaccion; no hay validacion de la comunidad.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-2bit-wikitext-calib-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de NanoQuant (SamsungLabs): https://github.com/SamsungLabs/NanoQuant (commit `a9e0a43`)
- Codigo del experimento: https://github.com/eigensmith/bits-vs-brains (puede no estar disponible todavia)
- Logs de la ejecucion: directorio `logs/` dentro del repositorio del checkpoint
