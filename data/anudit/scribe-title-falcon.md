# anudit/scribe-title-falcon

## Resumen

scribe-title-falcon es un ajuste fino (fine-tuning) experimental del modelo base Falcon-H1-Tiny-Multilingual-100M-Base de TII, publicado por el usuario anudit en Hugging Face. Resuelve una tarea muy concreta: generar un titulo corto en ingles para una transcripcion de habla, por ejemplo procedente de videos de YouTube. Con 107,9 millones de parametros de pesos almacenados y un contexto muy reducido (768 tokens en la receta de uso), es un modelo de laboratorio pensado para prototipar y evaluar enfoques de destilacion de modelos profesores sobre una base pequena.

Su relevancia es limitada pero practica: muestra como un modelo de ~100M parametros puede resolver una tarea de summarizacion titulada si se le da una instruccion fija (`\nTitle:`) y se controla la generacion con un procesador de logits que impide repetir tokens. El autor lo describe explicitamente como un experimento, no como un modelo terminado, y reporta metricas modestas (F1 de solapamiento de palabras de 0,320 frente a los titulos de los profesores).

No hay resultados de benchmarks estandar publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | falcon_h1 (clase propia de Transformers para la familia Falcon-H1) |
| Parametros totales | 107.908.288 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la receta de uso trunca el prompt a 768 tokens y genera como maximo 31 tokens nuevos |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en float32; el autor no lista variantes GGUF ni int8/int4) |
| Idiomas soportados | ingles (en) |
| Licencia | falcon-llm-license (TII Falcon License, con Acceptable Use Policy) |
| Formato de pesos | safetensors (libreria transformers, float32) |

## Arquitectura y entrenamiento

El modelo parte de tiiuae/Falcon-H1-Tiny-Multilingual-100M-Base y se ha ajustado como finetune supervisado, no por RLHF ni DPO. La model card no detalla la arquitectura interna de la familia Falcon-H1 mas alla de la clase `falcon_h1` de Transformers, por lo que no se puede confirmar si se trata de un transformer estandar, hibrido o de otra variante sin informacion adicional.

El conjunto de entrenamiento consta de 20.375 filas: pasajes de videos en ingles del dataset PleIAs/YouTube-Commons (licencia CC-BY 4.0) con la puntuacion eliminada, y titulos generados por dos modelos profesores, Qwen3 4B e INTELLECT. Se entrenaron 2 epocas sobre una unica GPU T4, con tasa de aprendizaje de 3e-5, tamano de lote 8 y precision float32. No se mencionan innovaciones tecnicas propias del ajuste mas alla del procedimiento de inferencia (normalizacion del texto de entrada, sufijo `\nTitle:` y decodificacion greedy con bloqueo de tokens repetidos mediante un `LogitsProcessor`).

## Capacidades

- Generacion de titulos cortos en ingles a partir de transcripciones de habla (hasta 31 tokens nuevos).
- Normalizacion de texto: el autor elimina la puntuacion adyacente a las palabras antes de introducir el prompt.
- Generacion determinista con decodificacion greedy (`do_sample=False`, `num_beams=1`).
- Control de repeticiones mediante un procesador de logits que prohibe reutilizar tokens ya generados en el titulo.
- No hay evidencia de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni otros idiomas distintos del ingles.
- No se describe ningun modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Indexacion automatica de transcripciones de video: el modelo recibe hasta 1900 caracteres de transcripcion limpia y devuelve un titulo corto, adecuado para catalogar material ya transcrito en ingles.
- Prototipado de sumarizacion titulada de bajo coste: sirve para validar tuberias de generacion de titulos en entornos con recursos minimos, ya que cabe en una GPU de consumo con cuantizacion o incluso en float32 con poca memoria.
- Generacion de titulos para articulos o notas de reunion en ingles: el mismo prompt (`texto + "\nTitle:"`) permite obtener un encabezado breve para notas ya redactadas.
- Evaluacion de estrategias de destilacion desde modelos profesores: al haberse entrenado con titulos de Qwen3 4B e INTELLECT, sirve para estudiar la calidad que se alcanza con 20.375 ejemplos y 2 epocas en una T4.
- Preetiquetado en un bucle de anotacion humana: los titulos generados pueden servir como propuesta inicial que un revisor corrige, con el F1 de 0,320 como referencia de calidad esperada.
- Pruebas de integracion con la pila de Transformers: al cargarse con `AutoModelForCausalLM` y `AutoTokenizer`, es util para comprobar tuberias de inferencia con `LogitsProcessor` personalizados antes de escalar a modelos mayores.
- Filtrado preliminar de contenido: usar el titulo generado para clasificar groseramente videos por tema y descartar candidatos en un pipeline de curacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si reporta dos medidas propias:

| Metrica | Resultado | Condiciones |
|---|---|---|
| F1 de solapamiento de palabras frente al titulo del profesor | 0,320 | 600 pasajes reservados |
| Evaluacion cualitativa de titulos | 11 buenos, 15 aceptables, 5 incorrectos | 31 pasajes cortos, un evaluador, con repeticiones bloqueadas |

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 0,4 GB de pesos (el repositorio ocupa 0,4 GB); con activaciones y cache de clave-valor para 768 tokens, el consumo real sera ligeramente superior, pero sigue siendo inferior a 1 GB.
- Cabe holgadamente en cualquier GPU de consumo actual (RTX 3060, RTX 4090, T4, etc.), e incluso en CPU para inferencia por lotes pequenos.
- El autor lo entreno en una unica T4, lo que confirma que el requisito de entrenamiento o ajuste fino es minimo.
- Opciones de despliegue: transformers (receta oficial con `AutoModelForCausalLM`). No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama no son opciones directas sin conversion previa.
- Latencia y throughput: no disponibles. La generacion esta limitada a 31 tokens nuevos con decodificacion greedy, lo que en una T4 o en una GPU de consumo implica tiempos del orden de decenas de milisegundos por muestra, aunque no se proporciona medicion alguna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| anudit/scribe-title-falcon | 107,9 M | 768 tokens en la receta (no especificado) | en | falcon-llm-license | experimental, 0 descargas |
| tiiuae/Falcon-H1-Tiny-Multilingual-100M-Base | ~100 M | no disponible | multilingue | falcon-llm-license | base oficial de TII |
| Modelos de sumarizacion tipo T5-small / BART-base | ~60-140 M | 512-1024 tokens | en (segun version) | Apache 2.0 / MIT segun variante | disponibles y establecidos |

La comparativa con alternativas de la misma categoria queda limitada porque la model card no ofrece datos de rendimiento frente a otros modelos. Frente al modelo base, la diferencia es que aqui el ajuste esta especializado en titulado de transcripciones y pierde la orientacion multilingue del base. Frente a T5-small o BART-base, no hay datos comparativos publicados en la informacion disponible; la ventaja practica de scribe-title-falcon es su receta de inferencia cerrada y su licencia heredada de TII, y su desventaja es el caracter experimental y la ausencia de benchmarks.

## Limitaciones y advertencias

- Modelo declarado como experimento por el autor: no debe tratarse como un modelo terminado para produccion.
- Riesgo alto de titulos incorrectos: 5 de 31 pasajes evaluados manualmente produjeron titulos erroneos y 15 fueron solo aceptables.
- Los titulos suelen ser cadenas de palabras clave, no frases naturales; el autor identifica la calidad de los titulos de los profesores como el principal cuello de botella.
- Tendencia a repetir palabras: el propio autor indica que sin el procesador de logits la generacion repite tokens, por lo que el control de repeticion es parte imprescindible de la receta.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas, pese a que el modelo base sea multilingue.
- Ventana de contexto muy corta: el prompt se trunca a 1900 caracteres y 768 tokens, de modo que transcripciones largas quedan recortadas y el titulo puede no reflejar el contenido completo.
- Entrenado con solo 20.375 filas y 2 epocas sobre una T4, con posibles sesgos heredados de YouTube-Commons y de los modelos profesores; no se documenta ningun analisis de sesgos.
- Licencia TII Falcon: el uso y la redistribucion estan sujetos a la Acceptable Use Policy, que prohibe usos ilicitos, explotacion de menores, difusion de informacion verificablemente falsa con animo de dano y difamacion o acoso. Cualquier tercero que reciba el modelo debe recibir tambien estas condiciones. No es una licencia permisiva tipo Apache o MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de comunidad ni mantenimiento.
- No hay informacion sobre cuantizaciones, despliegue en servidores de inferencia de alto rendimiento ni mediciones de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anudit/scribe-title-falcon
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-Multilingual-100M-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/PleIAs/YouTube-Commons
- Terminos y condiciones de la licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Acceptable Use Policy de Falcon: https://falconllm.tii.ae/falcon-acceptable-use-policy.html
