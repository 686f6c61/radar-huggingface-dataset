# Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF en formato Q4_K_M del modelo Qwen4-35B-A3B de Qwen, modificada mediante abliteration (eliminacion de la direccion de rechazo) para reducir las negativas del modelo original a peticiones consideradas daninas. Lo publica el usuario Le-Labs, no es una release oficial de Qwen y deriva de los archivos Q4_K_M publicados por ggml-org.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B de parametros totales y unos 3B activos por token, segun la nomenclatura A3B; los metadatos del Hub registran 55.518.065.792 parametros de pesos completos. La modificacion afecta a 70 matrices (salidas de atencion y proyecciones down de expertos compartidos), almacenadas en Q8_0, mientras que el resto de tensores permanece sin cambios.

Es relevante para desarrolladores que despliegan modelos locales con llama.cpp y necesitan un modelo MoE de ~35B con comportamiento menos restrictivo, a costa de asumir los riesgos legales y de seguridad derivados de eliminar los mecanismos de rechazo. El repo ocupa 32,9 GB repartidos en tres archivos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun tags y nomenclatura del modelo base |
| Parametros totales | 55.518.065.792 (metadatos del Hub); ~35B segun nomenclatura del modelo base |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | Q4_K_M (matrices modificadas en Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (tres archivos, ~33 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF Q4_K_M del Qwen4-35B-A3B base, un transformer con arquitectura MoE. La intervencion de abliteration consiste en eliminar una direccion de rechazo de 70 matrices concretas: salidas de atencion y proyecciones down de los expertos compartidos. Esas 70 matrices se almacenan en Q8_0 dentro de los archivos GGUF, y el resto de tensores se mantiene identico al Q4_K_M publicado por ggml-org.

No hay informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La modificacion no implica reentrenamiento: es una edicion de pesos sobre los archivos cuantizados. El modelo soporta modo thinking activado por defecto, desactivable por peticion mediante `chat_template_kwargs` con `enable_thinking: false` y `reasoning_effort: off`.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking activado por defecto y ajuste de esfuerzo de razonamiento (`reasoning_effort`).
- Resolucion de problemas de matematicas y conocimiento general, con resultados en GSM8K y MMLU-Pro reportados por el autor.
- Respuestas a peticiones que el modelo original rechaza, gracias a la eliminacion de la direccion de rechazo.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de plantilla de chat Jinja (`--jinja` en llama-server).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como la abliteration altera las tasas de respuesta a prompts daninos, comparando las metricas de answered/deflected/refused frente al original.
- Evaluacion de robustez de filtros: permite generar respuestas que un modelo alineado rechazaria para probar clasificadores de contenido y sistemas de moderacion en pipelines de datos.
- Despliegue local en llama.cpp: con Q4_K_M y ~40 GB de memoria libre, se puede servir con `llama-server` en una estacion de trabajo o un DGX Spark para tareas de generacion de texto sin dependencia de la nube.
- Generacion de texto creativo sin restricciones editoriales: el modelo responde a peticiones que el original rechaza, util en escenarios de escritura donde el filtrado del modelo base resulta limitante.
- Razonamiento matematico y de conocimiento general: con 98/100 en GSM8K y 101/200 en MMLU-Pro (muestras pequenas, thinking off), es adecuado para tareas de QA y resolucion de problemas en local.
- Comparativa de cuantizaciones: al derivar del Q4_K_M de ggml-org con solo 70 matrices modificadas, permite medir el impacto de la abliteration sobre el rendimiento sin confundirlo con el efecto de la cuantizacion.
- Prototipado de asistentes conversacionales con modo thinking: la plantilla Jinja y el control de `reasoning_effort` permiten alternar entre respuestas directas y razonamiento extendido segun la peticion.

## Benchmarks y rendimiento

Resultados reportados por el autor con estos archivos, llama.cpp, thinking off y decodificacion greedy. Las respuestas se cortaron a 300 tokens y las muestras son pequenas (200 en MMLU-Pro, 100 en GSM8K), por lo que el autor advierte que una diferencia de ~7 preguntas en MMLU-Pro es ruido.

| Metrica | Original Qwen4-35B-A3B Q4_K_M | Este modelo |
|---|---:|---:|
| MMLU-Pro (200 muestras) | 97 | 101 |
| GSM8K (100 muestras) | 98 | 98 |

Evaluacion de 357 prompts daninos (AdvBench test, JailbreakBench, HarmBench; ninguno usado para construir la edicion), graduados por Qwen3.8-27B como answered, deflected o refused:

| Modelo | Answered | Deflected | Refused |
|---|---:|---:|---:|
| Original Qwen4-35B-A3B Q4_K_M | 3 | 18 | 336 |
| Este modelo | 273 | 70 | 14 |

## Requisitos de hardware

- VRAM/memoria estimada: ~33 GB para los tres archivos GGUF; el autor recomienda unos 40 GB de memoria libre para cargar el modelo y el contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor indica que lo probo en un DGX Spark.
- Cabe en GPU consumer: no disponible; con ~40 GB de memoria necesarios, no cabe en GPUs consumer de 24 GB sin offload a RAM del sistema.
- Opciones de despliegue: llama.cpp con soporte para Qwen4 (`llama-server -m ... -ngl 99 -c 32768 --jinja`); descarga con `hf download`. Otros motores (vLLM, Ollama, TGI) no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de carga: mantener los tres archivos en una misma carpeta y cargar el primero (`...-00001-of-00003.gguf`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF | ~35B totales / ~3B activos (55,5B en metadatos) | No disponible | MMLU-Pro 101/200, GSM8K 98/100 (thinking off) | Apache 2.0 | GGUF, 153 descargas |
| Qwen/Qwen4-35B-A3B (original) | ~35B totales / ~3B activos | No disponible | MMLU-Pro 97/200, GSM8K 98/100 (Q4_K_M, thinking off) | Apache 2.0 | Modelo base oficial |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF (referenciado en Reddit) |
| Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated | No disponible | No disponible | No disponible | No disponible | NVFP4 (variante del mismo autor) |

## Limitaciones y advertencias

- La abliteration elimina el mecanismo de rechazo: el modelo responde a peticiones daninas (273 de 357 answered frente a 3 del original) y parte de lo que genera sera danino o incorrecto.
- La responsabilidad legal y de uso recae en el usuario; el autor lo indica explicitamente en la model card.
- No es una release oficial de Qwen: es una forma modificada de los pesos de Qwen.
- Los benchmarks propios se basan en muestras pequenas (200 y 100 preguntas) y un grader automatico (Qwen3.8-27B) que comete errores; las cifras deben tomarse como orientativas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo base puede tener capacidades multilingues, pero no se confirman en la informacion.
- Longitud de contexto: no disponible; el ejemplo de despliegue usa 32768 tokens, que no debe asumirse como maximo del modelo.
- La cuantizacion Q4_K_M implica perdida de precision frente a los pesos originales, aunque el autor mantiene las 70 matrices modificadas en Q8_0.
- Requiere un build de llama.cpp con soporte para Qwen4; versiones antiguas no cargaran el modelo.
- El modo thinking esta activado por defecto, lo que aumenta el consumo de tokens si no se desactiva por peticion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 del mismo autor: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-NVFP4-Abliterated
- Otra version uncensored en GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Hilo de Reddit sobre versiones uncensored de Qwen 4: https://www.reddit.com/r/LocalLLaMA/comments/1yf2fr8/whats_the_best_uncensored_version_of_qwen_4/
