# janodis/GPT_2

## Resumen

GPT-2 Reuters Language Model es un modelo de lenguaje causal de pequeno tamano entrenado desde cero (sin pesos preentrenados) por el autor janodis sobre el dataset de articulos de Reuters. Se trata de un ejercicio academico desarrollado en el marco de la asignatura CS4681 Self-Supervised Learning, cuyo objetivo es demostrar el funcionamiento del entrenamiento autosupervisado mediante modelado de lenguaje causal sobre un corpus financiero especializado.

El modelo emplea una arquitectura GPT-2 reducida, con 6 capas de transformer, 8 cabezas de atencion y una dimension de embedding de 256, lo que da un total de 18.116.608 parametros. Su ventana de contexto es de solo 256 tokens, muy limitada en comparacion con los modelos actuales, y esta disenado exclusivamente para la generacion de texto financiero y la prediccion del siguiente token.

Su relevancia es fundamentalmente educativa y de investigacion a pequena escala: sirve como ejemplo reproducible de un pipeline completo de entrenamiento autosupervisado (tokenizacion, agrupacion de secuencias, entrenamiento con FP16 en una Tesla T4 y seleccion de checkpoint por perdida de validacion). No esta pensado para uso en produccion ni como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder causal) |
| Parametros totales | 18.116.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | unknown (no especificada) |
| Formato de pesos | safetensors |
| Capas de transformer | 6 |
| Cabezas de atencion | 8 |
| Dimension de embedding | 256 |
| Funcion de activacion | GELU |
| Dropout | 0.1 |
| Framework | PyTorch, Hugging Face Transformers |
| Inicializacion | pesos aleatorios (trained from scratch) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de GPT-2: un transformer decoder con atencion causal, 6 capas, 8 cabezas de atencion, dimension de embedding de 256 y activacion GELU, con un dropout de 0,1. Se inicializo con pesos aleatorios, sin reutilizar ningun checkpoint preentrenado de GPT-2, y se entreno con el objetivo de modelado de lenguaje causal (prediccion del siguiente token a partir de los anteriores).

El corpus de entrenamiento es el Reuters Articles Dataset, compuesto por 21.578 articulos (17.262 de entrenamiento, 2.158 de validacion y 2.158 de test) de noticias financieras y de negocio. El preprocesado concateno titulares y cuerpo, filtro articulos vacios o no aptos, tokenizo con el tokenizer especifico `ingeniumacademy/gpt2-reuters-tokenizer` y agrupo las secuencias en bloques fijos de 256 tokens. El entrenamiento se realizo durante 5 epocas con tasa de aprendizaje 3e-4, batch de 8, weight decay 0,01, semilla 42 y precision mixta FP16 sobre una NVIDIA Tesla T4 en Kaggle, con un tiempo total de 588,87 segundos. Se selecciono el checkpoint con menor perdida de validacion (epoca 5, validacion 4,394984, test 4,179670). No se aplicaron tecnicas de RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a noticias financieras y de negocio.
- Prediccion del siguiente token con salida de probabilidades (util para analisis de distribuciones).
- Completado de texto a partir de un prompt (titulares, fragmentos de articulos).
- Modelado de lenguaje causal entrenado de forma autosupervisada sobre un dominio concreto.
- No dispone de soporte de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No esta instruido ni alineado para conversacion (no es un asistente).
- Sin capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).
- Multilingue: no, unicamente ingles.

## Casos de uso

- Demostracion educativa de entrenamiento autosupervisado: el modelo sirve para ilustrar en clase el pipeline completo de CLM, desde la tokenizacion hasta la seleccion de checkpoint por perdida de validacion, con resultados reproducibles en una unica GPU T4.
- Generacion de titulares financieros sinteticos: dado un prompt con el estilo de Reuters (por ejemplo, un titular en mayusculas), el modelo completa texto con la estructura y el vocabulario propios del corpus, util para aumentar datos de entrenamiento en tareas de clasificacion de noticias.
- Analisis de probabilidad del siguiente token: la salida de logits permite estudiar distribuciones de tokens en contextos financieros concretos, por ejemplo para detectar terminologia inusual o medir perplejidad local en un fragmento.
- Experimentos de ajuste de hiperparametros a pequena escala: al entrenar en menos de 10 minutos, es un banco de pruebas economico para comparar tasas de aprendizaje, numero de epocas o estrategias de seleccion de checkpoint.
- Prototipado de autocompletado en herramientas editoriales internas: con 18 millones de parametros y contexto de 256 tokens, puede ejecutarse en CPU para sugerir continuaciones de frases en textos de noticias durante fases de diseno.
- Benchmark de referencia para modelos especializados en dominio: permite comparar la perplejidad de un modelo entrenado desde cero frente a un GPT-2 preentrenado y afinado, aislando el efecto de la inicializacion aleatoria.
- Generacion de datos de prueba para pipelines de procesamiento de lenguaje natural financiero: textos sinteticos con formato Reuters para validar tokenizadores, parsers o sistemas de extraccion de entidades antes de usar datos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta perdidas de validacion y test para tres configuraciones de entrenamiento:

| Experimento | Epocas | Tasa de aprendizaje | Perdida de validacion | Perdida de test |
|---|---:|---:|---:|---:|
| Experimento 1 | 2 | 3e-4 | 4,997416 | 4,768587 |
| Experimento 2 (baseline) | 5 | 3e-4 | 4,394984 | 4,179670 |
| Experimento 3 | 5 | 1e-4 | 5,014475 | 4,782456 |

Evolucion del entrenamiento del modelo seleccionado (experimento 2):

| Epoca | Perdida de entrenamiento | Perdida de validacion |
|---:|---:|---:|
| 1 | 5,820265 | 5,173639 |
| 2 | 4,781489 | 4,763097 |
| 3 | 4,429773 | 4,549838 |
| 4 | 4,221451 | 4,440464 |
| 5 | 4,100286 | 4,394984 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (18,1 millones de parametros, aproximadamente 72 MB de pesos) y en torno a 36 MB en FP16; el consumo real lo dominan las activaciones y el contexto, no los pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entreno en una NVIDIA Tesla T4, y tambien funciona en A100, H100, RTX 4090, RTX 3090 o GPUs integradas.
- Cabe holgadamente en cualquier GPU de consumo, incluida una GTX 1650 o incluso en CPU.
- Opciones de despliegue: Hugging Face Transformers (referencia del autor), Text Generation Inference (el modelo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo, la generacion en GPU deberia ser de milisegundos por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| janodis/GPT_2 | 18,1 M | 256 tokens | Desde cero, corpus Reuters | unknown | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | Preentrenado en WebText | MIT | Hugging Face, ampliamente disponible |
| DistilGPT-2 | 82 M | 1.024 tokens | Destilado de GPT-2 | Apache 2.0 | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1.024 tokens | Preentrenado en WebText | MIT | Hugging Face |

Frente a estas alternativas, el modelo de janodis es entre 4 y 20 veces mas pequeno, tiene un contexto cuatro veces menor y carece de preentrenamiento general, por lo que su rendimiento fuera del dominio financiero sera notablemente inferior. Su ventaja es la especializacion en el estilo de Reuters y su bajo coste de entrenamiento e inferencia.

## Limitaciones y advertencias

- El corpus de entrenamiento es pequeno (21.578 articulos), lo que limita la diversidad linguistica y la generalizacion.
- La arquitectura ligera restringe la capacidad de aprender relaciones semanticas complejas.
- La ventana de contexto de 256 tokens impide el razonamiento sobre documentos largos.
- Esta especializado en noticias financieras y de negocio; su rendimiento fuera de ese dominio sera pobre.
- Puede generar errores gramaticales, repeticiones, afirmaciones incoherentes e informacion financiera fabricada.
- No esta ajustado con instrucciones ni disenado como asistente conversacional; no debe usarse en atencion al cliente ni en tareas de dialogo.
- Riesgo elevado de alucinacion: el contenido generado no debe tratarse como informacion financiera verificada ni como noticia real.
- La licencia figura como "unknown", lo que impide confirmar si se permite el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- No se han publicado sesgos medidos ni evaluaciones de seguridad; al entrenarse solo con noticias de Reuters, puede heredar sesgos del medio y del periodo cubierto por el corpus.
- El modelo no incluye etiquetas think ni ningun modo de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janodis/GPT_2
- Dataset Reuters Articles: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizer especifico: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
