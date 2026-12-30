# eigensmith/Qwen3-8B-Base-NanoQuant-2bit-mixed-calib

## Resumen

Qwen3-8B-Base-NanoQuant-2bit-mixed-calib es una version cuantizada a 2 bits del modelo base Qwen/Qwen3-8B-Base, publicada por el usuario eigensmith. La cuantizacion se ha realizado con NanoQuant, un metodo de compresion de pesos desarrollado por Samsung Labs (licencia Apache-2.0), en su configuracion de 2 bits, lo que se traduce en 1,45 bits por peso de decodificador. Los embeddings y la cabeza de salida se mantienen en 16 bits.

El modelo resuelve un problema concreto de despliegue: reducir el peso en disco de un transformer de 8.000 millones de parametros hasta 3,75 GB (segun recuento de bits) para facilitar su ejecucion en hardware con VRAM limitada, a costa de una perdida de precision medida en tareas de razonamiento matematico y comprension de sentido comun. Los datos publicados muestran un GSM8K estricto del 64,8% y una perplejidad de WikiText-2 de 11,75.

Es relevante ahora porque demuestra una via practica de compresion agresiva (2 bits) de un modelo moderno de 8B, aunque el autor advierte de que las evaluaciones se hicieron con una sola semilla y de que la carga requiere un script especifico, ya que `AutoModelForCausalLM.from_pretrained` no funciona con este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B-Base); no disponible detalle interno |
| Parametros totales | 8.000 millones (modelo base); pesos comprimidos a ~1,45 bits por peso de decodificador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits con NanoQuant (1,45 bits por peso de decodificador); embeddings y output head en 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; requiere `load_nanoquant.py` del repo para cargar |
| Tamano del repo | 3,7 GB |
| Fecha de creacion | 2026-12-30 |
| Dataset de calibracion | 50% GSM8K (train split) + 50% WikiText, 128 muestras de 2048 tokens |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer de alrededor de 8.000 millones de parametros. La capa de cuantizacion aplica NanoQuant (Samsung Labs) en su modo de 2 bits, equivalente a 1,45 bits por peso de decodificador, dejando embeddings y cabeza de salida sin cuantizar a 16 bits. El proceso de calibracion uso 128 muestras de 2048 tokens, mitad del split de entrenamiento de GSM8K (con el formato de las preguntas de test) y mitad de WikiText. Semilla 0. Se ejecuto el entrenamiento propio de NanoQuant sobre ese texto de calibracion.

No se dispone de informacion sobre el entrenamiento original de Qwen3-8B-Base en esta fuente (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones tecnicas concretas del procedimiento de cuantizacion mas alla del recuento de bits. El autor indica que el codigo del experimento esta en un repositorio en publicacion y que los logs se guardan en `logs/`.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base.
- Razonamiento matematico: GSM8K estricto 64,8% y flexible 65,2%.
- Comprension de sentido comun y nociones basicas: ARC-easy 58,4%, ARC-challenge 34,0%, PIQA 68,1%.
- Modelado de lenguaje: perplejidad de WikiText-2 de 11,75, medida en ventanas de 2048 tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara "en" en la model card; no disponible informacion adicional.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en GPU de consumo: con 3,7 GB en disco y 1,45 bits por peso de decodificador, el modelo esta pensado para ejecutarse en tarjetas de consumo con VRAM limitada, donde un checkpoint fp16 de 8B (unos 16 GB) no cabria.
- Investigacion sobre cuantizacion extrema: el modelo y sus scripts sirven como banco de pruebas para reproducir el metodo NanoQuant a 2 bits y medir la degradacion en GSM8K, ARC y PIQA.
- Evaluacion de metodos de cuantizacion en modelos modernos: util como referencia de compresion sobre Qwen3-8B-Base con la misma combinacion de calibracion (GSM8K + WikiText).
- Tareas de generacion de texto en ingles de baja exigencia: prototipado de demos o pipelines offline donde priman el tamano en disco y la latencia sobre la precision.
- Pruebas de inferencia local con el script `load_nanoquant.py`: el modelo se carga desde Python con Torch, Transformers 4.51.3, safetensors y Hugging Face Hub tras instalar NanoQuant desde el commit indicado.
- Educacion y benchmarking de perplejidad: util para medir la distancia entre un checkpoint cuantizado a 2 bits y su base en perplejidad de WikiText-2 en ventanas de 2048 tokens.

## Benchmarks y rendimiento

Evaluado con lm_eval 0.4.13: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; precision normalizada sobre las opciones. Perplejidad sobre el split de test de WikiText-2 en ventanas de 2048 tokens.

| Medida | Valor |
|---|---|
| GSM8K, strict | 64,8% |
| GSM8K, flexible | 65,2% |
| ARC-easy | 58,4% |
| ARC-challenge | 34,0% |
| PIQA | 68,1% |
| WikiText-2 perplexity (menor es mejor) | 11,75 |
| Tamano en GB (calculado por bits) | 3,75 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor informa de un tamano en disco de 3,75 GB calculado a partir del recuento de bits; no se publica VRAM exacta de ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Ejecucion en GPU de consumo: el tamano de 3,75 GB seria compatible con GPU de consumo con 8 GB o mas, pero el autor no lo confirma.
- Opciones de despliegue: carga mediante el script `model/load_nanoquant.py` incluido en el repo; requiere Python con torch, transformers==4.51.3, safetensors, huggingface_hub y NanoQuant instalado desde `git+https://github.com/SamsungLabs/NanoQuant@a9e0a43`.
- Incompatibilidad conocida: `AutoModelForCausalLM.from_pretrained` no funciona con este modelo.
- Latencia y throughput: no disponible.
- vLLM, llama.cpp, Ollama, TGI: no disponible; no se menciona soporte en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Base-NanoQuant-2bit-mixed-calib | 8B base; 1,45 bits/peso decodificador | no disponible | GSM8K strict 64,8%; WikiText-2 ppl 11,75 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base (base) | 8B | no disponible | no disponible en esta fuente | apache-2.0 | Hugging Face |
| Alternativas de cuantizacion 2 bits (por ejemplo, tecnicas tipo GPTQ, AWQ, QuIP#) | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de comparacion directa con el modelo base Qwen3-8B-Base, sin cifras de este ultimo en la informacion suministrada. No se han encontrado comparativas numericas con otros metodos de cuantizacion a 2 bits en la fuente.

## Limitaciones y advertencias

- Variabilidad por semilla: la mayoria de configuraciones se ejecutaron con una sola semilla; repetir una configuracion con otra semilla desplazo GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos.
- No se guardaron las respuestas por pregunta; comprobar una puntuacion requiere repetir la evaluacion.
- Fuga potencial de datos: la calibracion de GSM8K (y el entrenamiento de NanoQuant sobre ella) usa el split de entrenamiento de GSM8K con el formato de las preguntas de test, por lo que las metricas de GSM8K podrian estar infladas.
- Precision reducida a 2 bits: ARC-challenge en 34,0% y WikiText-2 ppl de 11,75 reflejan una degradacion esperable frente al modelo base.
- Idiomas: el modelo solo declara ingles ("en"); no hay informacion sobre otros idiomas.
- Carga no estandar: `AutoModelForCausalLM.from_pretrained` no funciona; se necesita `load_nanoquant.py` y NanoQuant instalado.
- Uso comercial: licencia Apache-2.0 declarada por el autor, pero no se detallan restricciones adicionales ni obligaciones de atribucion mas alla de las estandar.
- Repositorio experimental: codigo del experimento en publicacion y descargas/likes en 0 en el momento de la consulta; no se describe aun como un release estable.
- Alucinacion y sesgos: no disponible informacion especifica del cuantizacion sobre sesgos o alucinacion.

## Enlaces

- Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-NanoQuant-2bit-mixed-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- NanoQuant (Samsung Labs): https://github.com/SamsungLabs/NanoQuant
- Codigo del experimento (en publicacion): https://github.com/eigensmith/bits-vs-brains
- Dataset de calibracion GSM8K: https://huggingface.co/datasets/openai/gsm8k
- WikiText: no disponible enlace en la informacion proporcionada
- Docencia lm_eval: no disponible enlace en la informacion proporcionada
