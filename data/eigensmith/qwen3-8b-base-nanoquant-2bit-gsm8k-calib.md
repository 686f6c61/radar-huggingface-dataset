# eigensmith/Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib

## Resumen

Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib es una version cuantizada a 2 bits del modelo base Qwen/Qwen3-8B-Base, generada por eigensmith mediante NanoQuant, un metodo de compresion post-entrenamiento de SamsungLabs (licencia Apache-2.0). La cuantizacion reduce los pesos del decodificador a 1,45 bits por peso de media, mientras que los embeddings y la cabeza de salida se mantienen en 16 bits, lo que deja el repositorio en 3,75 GB. El calibrado se hizo con 128 muestras de 2048 tokens del split de entrenamiento de GSM8K y semilla 0.

El modelo es un experimento de investigacion sobre cuantizacion extrema: el propio autor advierte de que la capacidad linguistica general queda gravemente degradada. Los datos publicados lo confirman: la perplejidad en WikiText-2 sube a 41,15, ARC-challenge cae al 29,0% y PIQA al 68,3%, aunque GSM8K se mantiene en un 70,5% estricto, probablemente porque ese conjunto se uso para calibrar.

Su relevancia actual es metodologica mas que practica: sirve para estudiar el compromiso entre compresion agresiva y retencion de capacidades, y para evaluar si la calibracion dirigida a una tarea concreta preserva el rendimiento en esa tarea a costa de degradar el resto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B-Base), cuantizada con NanoQuant |
| Parametros totales | ~8 000 millones en el modelo base; 3,75 GB de pesos cuantizados en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion de perplejidad usa ventanas de 2048 tokens) |
| Tipos de cuantizacion | 2 bits por peso en el decodificador (1,45 bits/peso de media efectiva); embeddings y cabeza de salida en 16 bits |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, con carga mediante script propio `load_nanoquant.py` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer decoder-only denso de unos 8 000 millones de parametros. Sobre ese modelo se aplica NanoQuant, una tecnica de cuantizacion post-entrenamiento desarrollada por SamsungLabs que comprime los pesos del decodificador a un ajuste nominal de 2 bits, con un promedio efectivo de 1,45 bits por peso. Los embeddings de entrada y la cabeza de salida no se cuantizan y permanecen en 16 bits, lo que explica que el repositorio ocupe 3,75 GB en lugar de los ~2 GB que implicaria una compresion uniforme a 2 bits.

La calibracion de NanoQuant se realizo con texto de GSM8K: 128 muestras de 2048 tokens extraidas del split de entrenamiento de ese conjunto y dispuestas con el formato de las preguntas de test. La ejecucion uso la semilla 0. No se ha publicado informacion sobre el numero total de tokens de entrenamiento original de Qwen3-8B-Base ni sobre si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a la documentacion de Qwen y no se recogen en esta ficha.

## Capacidades

- Generacion de texto en ingles, con calidad general severamente reducida por la cuantizacion a 2 bits.
- Razonamiento aritmetico y resolucion de problemas verbales de matematicas: 70,5% en GSM8K (evaluacion estricta), el mejor resultado del modelo y el objetivo de la calibracion.
- Comprension de sentido comun limitada: 68,3% en PIQA y 48,4% en ARC-easy.
- Razonamiento cientifico escolar debil: 29,0% en ARC-challenge.
- No se ha documentado soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se ha documentado modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio en la informacion disponible.
- Capacidad multilingue muy limitada: la model card solo declara ingles, aunque el modelo base Qwen3 es multilingue.

## Casos de uso

- Investigacion sobre cuantizacion extrema: el modelo sirve como punto de referencia para medir cuanto rendimiento se pierde al comprimir un transformer de 8B a 1,45 bits por peso, comparando directamente contra el modelo base sin cuantizar.
- Estudio de calibracion dirigida a una tarea: permite evaluar si calibrar con 128 muestras de GSM8K preserva el rendimiento aritmetico (70,5%) mientras degrada el resto de capacidades, un patron util para diseñar metodos de cuantizacion dependientes de dominio.
- Reproduccion de experimentos: el repositorio incluye el script `load_nanoquant.py` y remite a los logs del experimento, lo que facilita reproducir las metricas publicadas y comprobar la variabilidad entre semillas (hasta 4,8 puntos en GSM8K).
- Evaluacion de frameworks de cuantizacion: al no funcionar con `AutoModelForCausalLM.from_pretrained`, obliga a integrar la libreria NanoQuant (commit a9e0a43) en el pipeline, por lo que sirve para probar la compatibilidad de herramientas de inferencia con formatos de cuantizacion no estandar.
- Analisis de robustez y alucinacion: con una perplejidad de 41,15 en WikiText-2, el modelo es un caso de estudio de como la cuantizacion agresiva aumenta la generacion incoherente y las alucinaciones.
- Benchmarking comparativo interno: util para equipos que comparan variantes de cuantizacion (2, 3, 4, 8 bits) del mismo modelo base bajo un protocolo identico de lm_eval 0.4.13.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con lm_eval 0.4.13 (GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos, con exactitud normalizada sobre las opciones; perplejidad en WikiText-2 sobre el split de test con ventanas de 2048 tokens):

| Benchmark | Resultado |
|---|---|
| GSM8K (estricto) | 70,5% |
| GSM8K (flexible) | 70,7% |
| ARC-easy | 48,4% |
| ARC-challenge | 29,0% |
| PIQA | 68,3% |
| WikiText-2, perplejidad (menor es mejor) | 41,15 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin cuantizar ni frente a otras cuantizaciones del mismo Qwen3-8B-Base.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB en los pesos cuantizados (3,75 GB de repositorio) mas el coste de las activaciones, la cache KV y los tensores intermedios en 16 bits. Con contexto de 2048 tokens, una estimacion razonable se situa entre 6 y 8 GB en fp16 para activaciones; para cuantizacion de cache KV o contextos largos el requisito crece proporcionalmente. No hay cifras oficiales publicadas.
- GPU recomendadas: al ser un modelo cuantizado a 2 bits que requiere la libreria NanoQuant, cabe en GPUs de consumo con 8-12 GB, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti de 16 GB o RTX 4070. GPUs de datacenter como A100, H100 o L40S son sobredimensionadas para este tamaño, aunque pueden emplearse para evaluaciones por lotes.
- Si cabe en GPU de consumo: si, previsiblemente en cualquier tarjeta con 8 GB o mas, aunque no se ha documentado el uso real de memoria por el script de carga.
- Opciones de despliegue: `AutoModelForCausalLM.from_pretrained` no funciona. El unico metodo documentado es ejecutar `python model/load_nanoquant.py model` tras instalar `torch`, `transformers==4.51.3`, `safetensors`, `huggingface_hub` y `git+https://github.com/SamsungLabs/NanoQuant@a9e0a43`. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento general | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B-Base | ~8B (dense) | No disponible en esta informacion | Referencia sin cuantizar; perplejidad y benchmarks no recogidos aqui | Apache-2.0 | Hugging Face |
| Qwen3-8B-Base cuantizado a 4 bits (GGUF/AWQ/GPTQ) | ~8B | No disponible | No disponible en esta informacion | Apache-2.0 | No disponible |
| Qwen3-8B-Base cuantizado a 8 bits | ~8B | No disponible | No disponible en esta informacion | Apache-2.0 | No disponible |
| eigensmith/Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib | ~8B (1,45 bits/peso efectivos) | No disponible | GSM8K 70,5%, ARC-c 29,0%, PIQA 68,3%, PPL 41,15 | Apache-2.0 | Hugging Face (0 descargas) |

No se dispone de datos publicados de otras cuantizaciones del mismo modelo bajo el mismo protocolo de evaluacion, por lo que la comparativa cuantitativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la capacidad linguistica general esta gravemente degradada. La perplejidad de 41,15 en WikiText-2 y los resultados de ARC-challenge (29,0%) y PIQA (68,3%) indican un uso practico muy limitado fuera de tareas aritmeticas.
- Riesgo alto de alucinacion e incoherencia en generacion libre: la compresion a 1,45 bits por peso elimina gran parte de la informacion de los pesos originales.
- Fragilidad frente a la semilla: reejecutar una configuracion con otra semilla movio GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos, segun el propio autor.
- No se guardaron las respuestas por pregunta, por lo que verificar cualquier puntuacion exige volver a ejecutar la evaluacion completa.
- Contaminacion potencial en la medicion de GSM8K: la calibracion uso el split de entrenamiento de GSM8K en el formato de las preguntas de test, lo que puede inflar el resultado publicado y hace que la comparacion con modelos evaluados sin ese acceso no sea del todo justa.
- Idioma: solo se declara ingles; no hay soporte garantizado de castellano ni de otros idiomas.
- Compatibilidad: `AutoModelForCausalLM.from_pretrained` no funciona; requiere el script `load_nanoquant.py` y la libreria NanoQuant en un commit concreto (a9e0a43). Esto complica el despliegue en servidores de inferencia estandar.
- Licencia: Apache-2.0 en el modelo cuantizado y en NanoQuant, permisiva y sin restricciones para uso comercial del codigo y los pesos; aun asi, la degradacion de calidad desaconseja cualquier uso en produccion.
- Advertencia sobre enlaces: el repositorio de codigo del experimento (https://github.com/eigensmith/bits-vs-brains) estaba pendiente de publicacion y podria no estar operativo.
- No se han publicado resultados de seguridad, sesgos ni evaluaciones de toxicidad; no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-2bit-gsm8k-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de calibracion: https://huggingface.co/datasets/openai/gsm8k
- Repositorio NanoQuant (SamsungLabs): https://github.com/SamsungLabs/NanoQuant
- Codigo del experimento (pendiente de publicacion): https://github.com/eigensmith/bits-vs-brains
