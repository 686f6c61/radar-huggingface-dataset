# alphaedge-ai/gemma-3-1b-it-nno-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-nno-32768` es una version podada (*trimmed*) del modelo `google/gemma-3-1b-it` de Google, especializada en noruego nynorsk (codigo de idioma `nn`) mediante la reduccion del vocabulario del tokenizador. El autor del derivado es `alphaedge-ai`, que aplica la metodologia de *trimming* descrita por Loick Bourdois y colaboradores en el blog de Hugging Face, reduciendo el vocabulario de 262.144 a 32.768 tokens (un 87,50% menos) y el total de parametros de 999.885.952 a 735.644.800 (un 26,43% menos).

El modelo conserva la arquitectura y los pesos del Gemma 3 1B instruct original, pero elimina los tokens del vocabulario poco frecuentes en noruego nynorsk, lo que reduce la huella de memoria (especialmente en la matriz de embeddings y en la capa de salida) sin necesidad de reentrenar el modelo completo. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita un idioma concreto y se quiere minimizar el consumo de VRAM y el tamano del repositorio (1,5 GB).

Al tratarse de un derivado de Gemma 3, hereda las capacidades conversacionales del modelo base, pero su rendimiento fuera del noruego nynorsk puede degradarse notablemente porque los tokens eliminados ya no estan disponibles en el vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, `gemma3_text`) |
| Parametros totales | 735.644.800 (frente a 999.885.952 del original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 3 1B soporta 32.768 tokens, pero no se confirma en la ficha del derivado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no listadas) |
| Idiomas soportados | Noruego nynorsk (`nn`) como idioma objetivo; el resto de idiomas puede degradarse |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 1,5 GB |
| Vocabulario | 32.768 tokens (frente a 262.144 del original) |
| Modelo base | google/gemma-3-1b-it |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Gemma 3 1B instruct: un transformer decoder-only con atencion de tipo *sliding window* intercalada con atencion global (segun el informe tecnico de Gemma 3, arXiv:2503.19786). No se ha reentrenado: la adaptacion consiste en un *trimming* del vocabulario, es decir, se eliminan los tokens poco frecuentes en noruego nynorsk y se recortan las filas correspondientes de la matriz de embeddings de entrada y de la capa de proyeccion de salida (lm_head). Esto explica la reduccion del 26,43% en parametros totales.

El proceso de minado para seleccionar los tokens a conservar se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, filtrando por el idioma objetivo (noruego nynorsk). El modelo base Gemma 3 1B fue entrenado por Google con datos multilingues y ajustado con instrucciones (RLHF/DPO segun el informe tecnico), pero el derivado no documenta un nuevo ajuste fino tras el recorte. No se han publicado detalles adicionales sobre hiperparametros, composicion exacta del dataset de minado ni sobre si se realizo alguna evaluacion de recuperacion de rendimiento tras el trimming.

## Capacidades

- Generacion de texto conversacional en noruego nynorsk, heredada del ajuste de instrucciones de Gemma 3 1B.
- Razonamiento basico y respuesta a preguntas de proposito general, limitado por el tamano de 1B parametros.
- Generacion de codigo y matematicas basicas (capacidades propias del modelo base, aunque no verificadas en el derivado).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidad multilingue muy reducida: el vocabulario recortado prioriza nynorsk, por lo que otros idiomas pueden tokenizarse de forma suboptima o fallar.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades de vision en la informacion proporcionada (aunque Gemma 3 1B es un modelo de texto puro, `gemma3_text`).
- No se documenta soporte de agentes ni razonamiento multi-paso en la ficha del derivado.

## Casos de uso

- Generacion de texto en noruego nynorsk para aplicaciones editoriales: el modelo puede redactar borradores, resumenes y respuestas conversacionales en nynorsk con un consumo de memoria reducido respecto al Gemma 3 1B original, lo que facilita su despliegue en servidores modestos.
- Chatbots de atencion al cliente en nynorsk: al conservar la plantilla de chat del modelo instruct, puede gestionar conversaciones multi-turno en un idioma concreto con una huella de 1,5 GB, adecuado para entornos con presupuesto de VRAM limitado.
- Prototipado rapido en local: el recorte del 26,43% en parametros permite ejecutar el modelo en GPUs de consumo (por ejemplo, RTX 3060 o superiores) con cuantizacion, aunque no se documentan cuantizaciones oficiales.
- Clasificacion y etiquetado de textos en nynorsk: el modelo puede usarse para tareas de generacion condicionada (resumen, reescritura, extraccion) en corpus noruegos, aprovechando que el vocabulario esta optimizado para ese idioma.
- Investigacion sobre trimming de vocabularios: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en modelos pequenos, dado que el autor documenta el proceso y el dataset de minado.
- Despliegue en entornos edge o con memoria restringida: al reducir el tamano de embeddings y lm_head, es adecuado para dispositivos con poca RAM/VRAM donde el Gemma 3 1B completo no cabe con comodidad.
- Fine-tuning ligero en nynorsk: el modelo puede servir como punto de partida para ajuste con LoRA en tareas especificas de nynorsk, con menor coste de memoria que el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 735 M de parametros en fp16 ocupa aproximadamente 1,5 GB de pesos; en int8 rondaria 0,8 GB y en int4 unos 0,4-0,5 GB, pero estas cifras son estimaciones y no estan confirmadas en la ficha.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores en fp16; tambien en A100/H100 para despliegues de mayor throughput.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM en fp16, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` (documentado en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible` en los metadatos). No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-nno-32768 | 735.644.800 | No disponible (base: 32.768) | Noruego nynorsk | Gemma Terms of Use | Hugging Face (45 descargas) |
| google/gemma-3-1b-it | 999.885.952 | 32.768 (segun informe tecnico) | Multilingue | Gemma Terms of Use | Hugging Face |
| Gemma 3 1B (variantes podadas por idioma) | ~735 M | No disponible | Un idioma objetivo | Gemma Terms of Use | Hugging Face (metodologia trimming) |

La comparativa se limita al modelo base y a la metodologia de trimming, ya que no se dispone de datos de rendimiento del derivado ni de otros derivados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en nynorsk; el modelo puede degradarse notablemente en otros idiomas, incluidos el noruego bokmal y el ingles.
- No se han publicado benchmarks que verifiquen que el rendimiento en nynorsk se mantiene respecto al modelo original; el autor afirma que "deberia comportarse de forma similar", pero no hay evidencia cuantitativa en la ficha.
- Riesgo de alucinacion propio de un modelo de 1B parametros, agravado por el recorte de vocabulario si el texto de entrada contiene tokens eliminados.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribucion; es necesario revisar los terminos antes de usarlo en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica el autor.
- No se documentan cuantizaciones oficiales ni soporte para llama.cpp/Ollama, lo que limita las opciones de despliegue en entornos sin GPU.
- La longitud de contexto del derivado no se confirma en la ficha; no debe asumirse que herede exactamente los 32.768 tokens del modelo base sin verificacion.
- El numero de descargas (45) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-nno-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
