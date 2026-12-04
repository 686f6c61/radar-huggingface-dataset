# IndigoAtlas25/lotus-1-nano-270m

## Resumen

Lotus-1 Nano (270M) es un modelo de lenguaje de pequeno tamano publicado por IndigoAtlas25 bajo la marca CodeTheCure Labs. Se trata de una cuantizacion de 4 bits del modelo base google/gemma-3-270m-it, empaquetada en formato MLX para su ejecucion en Apple Silicon. No incorpora adaptadores ni ajuste fino propio: es el modelo base de Gemma 3 cuantizado y reempaquetado como el nivel inferior de la familia Lotus, orientado a tareas de triaje y borrador en el dominio medico.

El modelo resuelve el problema de latencia en inferencia local sobre hardware Apple: alcanza 316,3 tokens por segundo en un chip M4, lo que supone 10,87 veces la velocidad de decodificacion del modelo Lotus-1 Preview base de 4,55B. Esa velocidad no proviene solo de la reduccion de parametros (que aportaria unas 5,5 veces), sino tambien del motor de decodificacion del repositorio fuente, que elimina el muestreador y el tokenizador por token mediante un unico prefill seguido de argmax, model y async_eval contra una cache KV residente.

Es relevante ahora porque demuestra un patron de despliegue de modelos sub-1B en dispositivos de consumo con latencias interactivas, a costa de una perdida notable de precision en tareas de conocimiento medico. Con 268.098.176 parametros reales y un repositorio de 0,2 GB, es un ejemplo de empaquetado ligero para prototipado y demostracion, no de un modelo entrenado especificamente para el dominio que declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (layout MLX), 4 bits |

## Arquitectura y entrenamiento

La arquitectura corresponde a gemma3_text, un transformer decoder-only de la familia Gemma 3 de Google, en su variante de 270M parametros. El repositorio no contiene codigo de entrenamiento ni datos de entrenamiento: aloja unicamente pesos cuantizados a 4 bits, configuracion y tokenizador. No se ha realizado ajuste fino sobre el modelo base google/gemma-3-270m-it; los adaptadores LoRA de la familia Lotus se entrenaron sobre el modelo de 4B y son incompatibles con esta variante de 270M, segun indica la propia model card.

La innovacion tecnica destacable no esta en el modelo sino en el motor de decodificacion del repositorio fuente (NanoEngine). El bucle de decodificacion realiza un unico prefill y despues encadena argmax, model y async_eval contra una cache KV residente, eliminando la sobrecarga de muestreador y tokenizador que domina en modelos de este tamano. El modelo no admite decodificacion especulativa, ya que un modelo borrador debe ser menor que el objetivo y compartir tokenizador, y Gemma 3 no tiene variantes por debajo de 270M. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida (chat_template.jinja).
- Respuesta a preguntas de opcion multiple mediante puntuacion por logprob, segun el protocolo de evaluacion publicado.
- Triaje y borrador rapido en el dominio medico, tal como declara el autor.
- Inferencia de baja latencia en Apple Silicon mediante MLX (316,3 tok/s en M4 con NanoEngine).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Multilingue limitado al ingles.

## Casos de uso

- Triaje rapido en aplicaciones de salud: el modelo puede clasificar sintomas o responder preguntas frecuentes con baja latencia (316 tok/s en M4), adecuado para prototipos de asistencia que requieren respuesta casi inmediata en local.
- Borrador de respuestas medicas en ingles: genera texto preliminar que un profesional revisa despues, aprovechando su velocidad para iterar rapidamente sobre varias opciones.
- Clasificacion de preguntas de opcion multiple: el protocolo de puntuacion por logprob sobre las letras de las opciones permite usarlo como clasificador ligero en cuestionarios medicos.
- Demostraciones y pruebas de concepto en portatiles Apple: al ocupar 0,2 GB y cargarse con mlx_lm, permite validar flujos de inferencia local sin GPU dedicada.
- Evaluacion comparativa de tecnicas de decodificacion: sirve como banco de pruebas para medir el impacto del motor NanoEngine frente al bucle estandar de mlx_lm (316 frente a aproximadamente 164 tok/s).
- Filtrado previo en pipelines de texto: por su tamano y velocidad, puede descartar o etiquetar entradas antes de enviarlas a un modelo mayor, reduciendo coste computacional.
- Educacion y divulgacion: ejemplo practico de cuantizacion a 4 bits y empaquetado MLX para quienes aprenden a desplegar modelos en Apple Silicon.

## Benchmarks y rendimiento

Protocolo declarado por el autor: un prefill por item, puntuacion por logprob sobre las letras de las opciones, decodificacion greedy, 120 items con semilla 42 por dataset, un Apple M4, MLX 0.31.3.

| Modelo | Parametros | Decodificacion | MedQA (n=120) | MedMCQA (n=120) |
|---|---|---|---|---|
| Lotus-1 Nano | 0,27 B | 316,3 tok/s | 32,5% [24,8, 41,3] | 37,5% [29,4, 46,4] |
| Lotus-1 Preview base (4B) | 4,55 B | 29,1 tok/s | 38,3% [30,1, 47,3] | 46,7% [38,0, 55,6] |

Lotus-1 Nano es 10,87 veces mas rapido y 17 veces mas pequeno que el modelo de 4B, con 5,8 puntos menos en MedQA y 9,2 puntos menos en MedMCQA. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier Mac con Apple Silicon; no se dispone de cifra exacta de memoria en ejecucion.
- GPU recomendadas: Apple M4 (medicion publicada); cualquier chip de la serie M deberia poder ejecutarlo por su tamano.
- Cabe en GPU de consumo: si, dado el tamano del modelo; no obstante, el formato de pesos es MLX, orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: mlx_lm (bucle estandar, aproximadamente 164 tok/s) y NanoEngine del repositorio fuente (316,3 tok/s). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 316,3 tok/s de decodificacion en un M4 con NanoEngine; 29,1 tok/s para el modelo de 4B de referencia en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA / MedMCQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lotus-1 Nano | 0,27 B | no disponible | 32,5% / 37,5% | Gemma Terms of Use | Hugging Face (MLX) |
| Lotus-1 Preview base | 4,55 B | no disponible | 38,3% / 46,7% | no disponible | Referenciado en la model card |
| google/gemma-3-270m-it | 0,27 B | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

La comparacion directa con otros modelos sub-1B de la misma categoria no esta disponible en la informacion proporcionada. Frente a su modelo base, Lotus-1 Nano no anade capacidad: es el mismo modelo cuantizado y empaquetado, por lo que su ventaja es de despliegue (formato MLX y motor de decodificacion), no de calidad.

## Limitaciones y advertencias

- No incluye adaptadores ajustados: los LoRA de la familia Lotus se entrenaron sobre el modelo de 4B y son incompatibles con esta variante de 270M, por lo que el rendimiento en dominio medico es el del modelo base.
- Precision limitada en conocimiento medico: 32,5% en MedQA y 37,5% en MedMCQA, por debajo del modelo de 4B y lejos de un uso clinico real.
- Solo investigacion y demostracion: el autor advierte explicitamente que no sustituye el consejo, diagnostico o tratamiento medico profesional.
- Riesgo de alucinacion: al ser un modelo de 270M sin ajuste especifico, la probabilidad de generar afirmaciones incorrectas es alta, especialmente en dominios tecnicos.
- Idioma: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Contexto: no se ha publicado la longitud de ventana, lo que impide planificar conversaciones largas con garantias.
- Sin decodificacion especulativa: no existe un modelo borrador menor que comparta tokenizador en la familia Gemma 3.
- Licencia: sujeta a los Gemma Terms of Use, con las restricciones de uso comercial que estos imponen; conviene revisarlos antes de un despliegue en produccion.
- Formato propietario de facto: los pesos estan en layout MLX, lo que limita su uso fuera del ecosistema Apple Silicon sin conversion previa.
- Sin soporte documentado de tool calling ni de agentes, lo que restringe su integracion en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndigoAtlas25/lotus-1-nano-270m
- Repositorio fuente (motor de decodificacion, benchmarks y codigo): https://github.com/CodeTheCure/lotus-nano
- CodeTheCure Labs: https://CodeTheCure.app/Labs
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
