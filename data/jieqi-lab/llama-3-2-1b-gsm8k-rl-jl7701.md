# Jieqi-lab/Llama-3.2-1B-gsm8k-rl-jl7701

## Resumen

Llama-3.2-1B-gsm8k-rl-jl7701 es un ajuste fino del modelo Llama 3.2 de 1B parametros, desarrollado por Jieqi Li (usuario Jieqi-lab) como entrega del trabajo practico 4 de la asignatura COMS 4705. El objetivo es especializar un modelo pequeno en la resolucion de problemas aritmeticos de tipo GSM8K mediante un pipeline de dos etapas: ajuste supervisado (SFT) con perdida de entropia cruzada solo sobre la respuesta y, a continuacion, aprendizaje por refuerzo con el algoritmo REINFORCE y una recompensa basada en la exactitud de la respuesta numerica.

El modelo parte de una variante ya ajustada del Llama-3.2-1B (`coms4705-hewitt/Llama-3.2-1B`) y aplica LoRA de rango 8 sobre las proyecciones de atencion query, key, value y output, con alpha 32 y dropout 0.05. Tras el SFT, el adaptador se fusiona en los pesos base antes de la fase de RL, de modo que el repositorio contiene el modelo y el tokenizador ya combinados.

Su relevancia es fundamentalmente academica y metodologica: demuestra el flujo completo SFT + REINFORCE sobre un modelo de 1.235.814.400 parametros en hardware modesto (una Tesla T4) y publica resultados honestos sobre un subconjunto del test de GSM8K (200 preguntas), donde obtiene 38/200 aciertos exactos (19,0 %). No es un modelo de proposito general ni compite con modelos de mayor escala; su interes esta en documentar el entrenamiento y sus limites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste con LoRA rango 8 sobre proyecciones q, k, v, o |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso carga en float16) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Llama 3.2 con 1.235.814.400 parametros. El entrenamiento se realizo en dos fases. En la primera, SFT sobre GSM8K durante dos epocas con perdida de entropia cruzada aplicada solo a la respuesta, usando LoRA de rango 8 (alpha 32, dropout 0.05) sobre las proyecciones de atencion query, key, value y output. El adaptador resultante se fusiono en el modelo base antes de continuar.

La segunda fase aplico REINFORCE con una recompensa basada en la exactitud de la respuesta numerica y una linea base de media por minibatch. Se uso tasa de aprendizaje 1e-6, tamano de batch efectivo 64, coeficiente KL de 0.1 contra el modelo SFT congelado, muestreo con top-p 0.9 y un limite de 300 tokens. La ejecucion en una Tesla T4 completo 12 pasos de entrenador (aproximadamente 0.10 epocas) en 33,7 minutos. El escalado de perdida en FP16 omitio una actualizacion por desbordamiento en el paso 2; las normas de gradiente fueron finitas despues y se verifico que los pesos del adaptador guardados eran finitos. El prompt de entrenamiento e inferencia pide resolver paso a paso y terminar con una linea de la forma `#### <ANSWER>`.

## Capacidades

- Generacion de texto en ingles con especializacion en problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos con formato de respuesta final numerico tras `####`.
- Generacion determinista disponible (decodificacion greedy) con limite de 300 tokens nuevos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la cadena de solucion matematica.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Evaluacion academica de pipelines RL: sirve como referencia reproducible para comparar SFT frente a SFT + REINFORCE en un modelo de 1B, ya que el autor publica el resultado del subconjunto de 200 preguntas y el detalle del entrenamiento.
- Prototipado de resolucion de problemas aritmeticos: se puede usar para generar soluciones paso a paso a problemas de primaria y secundaria, con salida parseable mediante el marcador `####`.
- Docencia y experimentacion con LoRA: el repositorio documenta rangos, alpha y dropout concretos, lo que facilita replicar el ajuste en cursos de aprendizaje automatico.
- Generacion de datos sinteticos de razonamiento matematico: util para producir cadenas de solucion que luego se filtran por exactitud antes de usarlas en otros entrenamientos.
- Pruebas de robustez y evaluacion de alucinacion: al ser un modelo pequeno y especializado, permite medir la tasa de respuestas no parseables (9/200 en el subconjunto evaluado) y estudiar modos de fallo.
- Despliegue en entornos con recursos limitados: con 1.235.814.400 parametros y pesos en safetensors de 2,5 GB, es viable en GPU de consumo para inferencia en float16 o cuantizada, aunque la cuantizacion no esta documentada por el autor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K (primeras 200 preguntas del test) | Exact match, decodificacion greedy, 300 tokens | 38/200 (19,0 %) |
| GSM8K (mismo subconjunto) | Respuestas parseables | 191/200 |
| GSM8K (mismo subconjunto) | Comparacion con SFT | Mismo 38/200; 9 generaciones distintas y 4 respuestas parseadas cambiadas, todas incorrectas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. El autor advierte que se trata de un resultado sobre un subconjunto, no sobre el test completo.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar al menos 4-6 GB.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), A100, H100 para despliegues de mayor throughput; RTX 4090 y GPUs de consumo con 8 GB o mas para inferencia.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, siempre en float16 o cuantizado.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `dtype=torch.float16`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados por el autor.
- Latencia y throughput: no disponibles; el unico dato de tiempo es el entrenamiento (12 pasos en 33,7 minutos en Tesla T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-gsm8k-rl-jl7701 | 1.235.814.400 | no disponible | GSM8K (SFT + REINFORCE) | llama3.2 | Hugging Face |
| coms4705-hewitt/Llama-3.2-1B (base) | ~1,24 B | no disponible | proposito general | llama3.2 | Hugging Face |
| Jieqi-lab/Llama-3.2-1B-gsm8k-sft-jl7701 (SFT previo) | ~1,24 B | no disponible | GSM8K (solo SFT) | llama3.2 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo la equivalencia declarada entre el SFT y la version RL en el subconjunto de 200 preguntas (38/200 en ambos).

## Limitaciones y advertencias

- Resultado de evaluacion limitado a 200 preguntas del test de GSM8K; no representa el rendimiento en el split completo.
- El RL no mejoro la exactitud respecto al SFT: mismo 38/200, con cambios en generaciones que no alteraron el conjunto de aciertos.
- 9 de 200 respuestas no fueron parseables, lo que indica riesgo de formatos de salida incorrectos en produccion.
- Modelo solo en ingles; no se documenta soporte multilingue.
- Especializado en aritmetica de tipo GSM8K; su rendimiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion en razonamientos y respuestas finales no verificado mas alla de la exactitud numerica.
- Entrenamiento muy corto (12 pasos, ~0.10 epocas de RL) y con una unica actualizacion omitida por desbordamiento en FP16.
- Licencia Llama 3.2 Community License: requiere cumplir sus terminos para uso comercial y conservar la atribucion original en `NOTICE`.
- No se documentan sesgos especificos; al derivar de Llama 3.2, hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jieqi-lab/Llama-3.2-1B-gsm8k-rl-jl7701
- Adaptador SFT previo: https://huggingface.co/Jieqi-lab/Llama-3.2-1B-gsm8k-sft-jl7701
- Modelo base: https://huggingface.co/coms4705-hewitt/Llama-3.2-1B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
