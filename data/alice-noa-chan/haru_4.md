# alice-noa-chan/haru_4

## Resumen

Haru v4 es un modelo de lenguaje causal de tipo decoder-only, de arquitectura transformer densa, desarrollado por alice-noa-chan y publicado en Hugging Face. Con 19.358.528 parametros, esta disenado especificamente para la continuacion de cuentos cortos en coreano: recibe una apertura narrativa en texto plano y genera la continuacion, sin ajuste por instrucciones ni por chat.

El modelo parte del dataset psymon/Tiny-Ko-Stories (CC BY 4.0), filtrado y depurado por el autor, y se entrena como un base model puro de continuación de historias. Su relevancia radica en que es un modelo compacto, publicable y ejecutable en hardware modesto, con un proceso de entrenamiento documentado (estructura de capas, ventana de entrenamiento, funcion de perdida y metricas de validacion), lo que lo convierte en una pieza util para estudiar modelado de lenguaje a pequena escala y para generar narrativa coreana en entornos con recursos limitados.

El modelo se distribuye junto con una familia asociada (variantes Large, Student y Reasoning) y un repositorio GitHub con CLI de inferencia y verificacion de checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (RoPE parcial, QK-norm, head gates, SwiGLU, embeddings atados) |
| Parametros totales | 19.358.528 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 configurados; ventana maxima de entrenamiento de 256 objetivos |
| Tipos de cuantizacion | No disponible (pesos publicados en float32 safetensors) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | Safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con 11 capas, anchura oculta 384, 12 cabezas de query y 2 cabezas key-value, anchura feed-forward 976 y vocabulario de 8.192 tokens. Incorpora posiciones rotatorias parciales, normalizacion en query y key, compuertas de atencion por cabeza, activacion SwiGLU y embeddings atados entre entrada y salida. Los pesos se almacenan en float32, aunque el entrenamiento se realizo en BF16 combinando Muon y AdamW, con 620 pasos de calentamiento y decaimiento coseno posterior.

El entrenamiento se ejecuto durante 30.985 actualizaciones (seleccionadas sobre un total de 30.985), procesando 217.614.029 objetivos de prediccion, con un lote de 64 ventanas. Los datos proceden de una particion depurada de cuentos coreanos de psymon/Tiny-Ko-Stories, con eliminacion de duplicados y registros marcados, separacion de historias de validacion y codificacion de cada documento en ventanas independientes. El checkpoint seleccionado minimiza la perdida sobre 1.024 historias de validacion. En un conjunto adicional de 9.078 historias reservadas, la NLL media fue de 1,8549 nats por objetivo no padding y la perplejidad de 6,39. En una metrica de bits por byte UTF-8 sobre el texto previo al primer espacio de esas historias, obtuvo 0,35322 bits por byte. La tokenizacion propia del modelo usa padding en el ID 0 y EOS en el ID 1.

## Capacidades

- Continuacion de cuentos cortos en coreano a partir de una frase de apertura en texto plano.
- Generacion de texto autoregresiva con muestreo configurable (temperatura, top_p, numero de tokens nuevos).
- Modelo base sin ajuste por instrucciones ni por chat: no responde preguntas ni sigue ordenes en formato conversacional.
- Sin soporte de tool calling ni function calling.
- Sin soporte conocido de agentes o razonamiento multi-paso (el modulo de razonamiento existe en una variante separada, haru_4_reasoning).
- Sin capacidades de vision ni audio.
- Capacidad multilingue limitada al coreano (idioma etiquetado: ko).
- Variante opcional de razonamiento con cinco niveles de esfuerzo (none, low, medium, high, xhigh), que ejecutan 0, 1, 2, 4 y 8 pasadas extra; los tests del autor indican que mas pasadas no mejoraron la puntuacion de hechos emparejados.

## Casos de uso

- Generacion de cuentos infantiles en coreano: el modelo recibe una apertura como "어느 날, 작은 토끼가 숲속에서 반짝이는 열쇠를 발견했어요" y continua la narracion hasta 64 o mas tokens nuevos, lo que encaja con su entrenamiento especifico sobre cuentos cortos.
- Prototipado de herramientas de escritura creativa: integrado en un editor que sugiere continuaciones de una historia en coreano, aprovechando que el modelo solo necesita texto plano como entrada y no requiere plantillas de chat.
- Investigacion en modelado de lenguaje a pequena escala: su tamano (19,3 M de parametros) y su documentacion detallada (NLL, perplejidad, bits por byte) permiten reproducir experimentos de entrenamiento y evaluacion en una unica GPU de consumo.
- Generacion de datos sinteticos de narrativa coreana: el modelo puede producir continuaciones de cuentos para aumentar corpus de entrenamiento o para pruebas de calidad de datos, con revision humana obligatoria por el riesgo de repeticiones e invenciones.
- Docencia y formacion: un modelo de 11 capas y 384 de anchura oculta es adecuado para explicar en clase el funcionamiento interno de un transformer causal, desde la atencion hasta la decodificacion autoregresiva.
- Evaluacion de estrategias de muestreo: con temperatura 0,8 y top_p 0,92 como valores de referencia, sirve para comparar el efecto de distintos hiperparametros de decodificacion sobre la coherencia narrativa en coreano.
- Base para ajuste fino (fine-tuning): al ser un base model sin instrucciones, puede adaptarse a tareas concretas como generacion de dialogos o resumenes de cuentos coreanos mediante ajuste supervisado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| NLL media por objetivo no padding | 1,8549 nats | 9.078 historias de validacion reservadas |
| Perplejidad | 6,39 | 9.078 historias de validacion reservadas |
| Bits por byte UTF-8 | 0,35322 | 7.548.036 bytes de texto previo al primer espacio |
| Diagnostico interno de preguntas emparejadas | 0 de 48 correctas | 48 pares de preguntas; misma respuesta en 47 pares |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas de perplejidad y bits por byte dependen del tokenizador y no son comparables directamente con modelos de vocabulario distinto. El diagnostico interno de 0 de 48 preguntas emparejadas indica que el modelo no muestra razonamiento factual general, segun los propios tests del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en float32 ocupa aproximadamente 77 MB (19,3 M de parametros x 4 bytes), mas el overhead de activaciones y cache KV para una ventana de 1.024 tokens; la inferencia cabe con holgura en cualquier GPU con mas de 1 GB de VRAM y en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100, H100 ni RTX 4090. Una RTX 3060 o incluso una GPU integrada es suficiente.
- Cabe en GPU de consumo: si, en practicamente todas, incluida cualquier NVIDIA con CUDA, y tambien en CPU.
- Opciones de despliegue: la model card proporciona inferencia con la libreria transformers (AutoModelForCausalLM con trust_remote_code=True y AutoTokenizer) y una CLI propia en el repositorio GitHub (python -m haru.hub_inference) que descarga los safetensors y verifica los checksums. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requisitos de entorno: Python 3.11 o superior para la CLI del repositorio; es necesario revisar los archivos Python incluidos antes de habilitar el codigo personalizado (trust_remote_code).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haru v4 (este modelo) | 19,3 M | 1.024 configurados / 256 de entrenamiento | Coreano | MIT | Hugging Face y GitHub |
| Haru v4 Large | No disponible | No disponible | Coreano (segun la familia) | MIT (segun la familia) | Hugging Face (enlace en la model card) |
| Haru v4 Student | No disponible | No disponible | Coreano (segun la familia) | MIT (segun la familia) | Hugging Face (enlace en la model card) |
| Haru v4 Reasoning | No disponible | No disponible | Coreano (segun la familia) | MIT (segun la familia) | Hugging Face (enlace en la model card) |

No se dispone de datos de parametros ni de rendimiento de las variantes Large, Student y Reasoning; los enlaces aparecen en la model card pero no se detallan sus especificaciones. No se conocen otros modelos comparables de continuacion de cuentos en coreano en la informacion disponible.

## Limitaciones y advertencias

- El modelo puede repetir texto, inventar detalles y contradecir hechos anteriores de la historia.
- Puede generar material inapropiado; la model card recomienda revisar las salidas antes de compartirlas con menores.
- El filtrado del dataset no garantiza seguridad ni privacidad.
- No es un modelo de instrucciones ni de chat: introducir preguntas o formatos conversacionales no produce respuestas utiles.
- El diagnostico interno de razonamiento factual fue de 0 de 48 preguntas emparejadas correctas, lo que indica ausencia de razonamiento general fiable.
- Contextos mas largos que los usados en entrenamiento (ventana maxima de 256 objetivos) permanecen sin probar.
- Las metricas de perplejidad y bits por byte no son comparables entre tokenizadores distintos.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Restricciones de licencia: los pesos y el codigo incluido se publican bajo licencia MIT, compatible con uso comercial; el dataset de origen (psymon/Tiny-Ko-Stories) mantiene su licencia separada CC BY 4.0, por lo que sus condiciones se aplican a los datos originales.
- Caveat de produccion: el repo usa codigo personalizado (trust_remote_code) y la model card aconseja revisar los archivos Python antes de habilitarlo; ademas, el modelo tiene 0 descargas y 0 likes en el momento de consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alice-noa-chan/haru_4
- Variante Large: https://huggingface.co/alice-noa-chan/haru_4_large
- Variante Student: https://huggingface.co/alice-noa-chan/haru_4_student
- Variante Reasoning: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Coleccion Haru: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Documentacion de comparativa de prompts: https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset de origen: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
