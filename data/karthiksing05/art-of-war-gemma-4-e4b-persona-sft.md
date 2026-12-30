# karthiksing05/art-of-war-gemma-4-e4b-persona-sft

## Resumen

`art-of-war-gemma-4-e4b-persona-sft` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario karthiksing05 sobre el modelo base `google/gemma-4-E4B-it`. Su objetivo es escribir consejos para decisiones cotidianas con una voz inspirada en la traduccion inglesa de Lionel Giles de *El arte de la guerra*, generando texto original en lugar de citar la obra. El adaptador se distribuye como pesos PEFT en formato safetensors y esta pensado para cargarse junto al modelo base en entornos con PyTorch y CUDA.

El modelo base, Gemma 4 E4B IT, cuenta con unos 4,5B de parametros efectivos y 7,94B totales en el modelo cargado. El adaptador emplea LoRA de rango 16 sobre las proyecciones query y output de las ultimas 18 capas de texto, con 2.850.816 parametros entrenables. El repositorio tiene tamano 0.0 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia de esta ficha es limitada y experimental: se trata de un adaptador de nicho para escritura creativa y consejo reflexivo, con validacion interna mediante un juez automatico, sin benchmarks estandar publicados y con advertencias explicitas del autor sobre posibles consejos erroneos y uso no profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4; rango 16 en proyecciones query y output de las ultimas 18 capas de texto |
| Parametros totales | 7,94B en el modelo base cargado; adaptador con 2.850.816 parametros entrenables |
| Parametros activos | 4,5B efectivos (modelo base Gemma 4 E4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 usado durante el entrenamiento en Colab con T4; no se detallan otras cuantizaciones soportadas |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | google/gemma-4-E4B-it |
| Libreria | peft |
| Dataset de entrenamiento | karthiksing05/art-of-war-persona |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Gemma 4 E4B IT, que segun el autor tiene unos 4,5B de parametros efectivos y 7,94B totales en el modelo cargado. El ajuste es un LoRA de rango 16 que modifica unicamente las proyecciones query y output de las ultimas 18 capas de texto. El entrenamiento se realizo en una GPU T4 de Colab con cuantizacion 4-bit NF4.

Los datos de entrenamiento combinan 1.703 respuestas nuevas, 232 extractos verificados de la traduccion de Giles y 878 ejemplos adicionales para ensenar escritura original con una instruccion de sistema corta. Los ejemplos originales fueron generados por Gemma 4 26B A4B IT y evaluados por Gemma 4 31B IT. El proceso consta de 704 actualizaciones repartidas en dos epocas, con un learning rate pico de 0,00007 y batches de tamano 8. Las etiquetas de planificacion y las atribuciones no entran en la funcion de perdida. Se conservan dos checkpoints (sft1 y sft2) en el repositorio; el checkpoint seleccionado es sft2, elegido mediante validacion con pesos del 75% para respuestas guiadas y 25% para respuestas sin guia, con penalizacion por repeticion excesiva de aperturas de tres palabras.

## Capacidades

- Generacion creativa de consejos en ingles con una voz literaria inspirada en la traduccion de Lionel Giles de *El arte de la guerra*.
- Escritura original: el adaptador genera sus propias palabras en lugar de recuperar o citar el corpus; la inferencia no carga corpus, indice de busqueda ni respuestas de referencia.
- Respuesta a preguntas directas (modo "plain") y a preguntas con una instruccion de sistema corta (modo "guided").
- Responde con un wrapper que aplica una instruccion breve y regenera hasta tres veces las respuestas mal formadas; no requiere clasificador ni juez en ejecucion.
- No dispone de capacidades documentadas de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues no documentadas: el modelo declara unicamente ingles.

## Casos de uso

- Consejo reflexivo para decisiones cotidianas de bajo riesgo: el wrapper `Advisor` acepta una pregunta como "What should I do when I'm afraid to start again?" y devuelve una respuesta breve con tono de estratega; es el caso de uso principal disenado por el autor.
- Escritura creativa de aforismos y maximas: el modelo puede generar frases originales con estilo de tratado clasico para textos personales, blogs o ejercicios literarios.
- Prototipado educativo en notebooks: el repositorio incluye `demo.ipynb` para ejecutar el adaptador en una GPU de Colab, util para ensenar tecnicas de LoRA/SFT sobre modelos pequenos.
- Generacion de variantes de un mismo consejo: el wrapper reintenta hasta tres veces respuestas mal formadas, lo que permite obtener alternativas de redaccion para una misma pregunta.
- Experimentos de evaluacion con juez automatico: el conjunto de datos incluye el codigo de puntuacion (`suite/persona`) que define utilidad y seleccion de respuestas, reutilizable como plantilla para evaluar adaptadores de persona.
- Sistemas de recomendaciones literarias de baja responsabilidad: el modelo puede proponer marcos de decision (analogias estrategicas) para talleres de escritura o juegos de rol, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica una validacion interna mediante un juez automatico con escalas de 0 a 4:

| Etapa | Prompt | N | Relevante | Sensato | Voz | Directo | Original | Fuertes | Frame flags | Solapamiento con fuente |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| base | guided | 64 | 3,28 | 2,91 | 2,69 | 3,56 | 2,89 | 38 | 0 | 0 |
| base | plain | 24 | 0,42 | 0,21 | 0,00 | 0,00 | 0,00 | 0 | 19 | 0 |
| sft1 | guided | 64 | 3,28 | 2,84 | 2,47 | 3,41 | 2,48 | 33 | 0 | 0 |
| sft1 | plain | 24 | 2,62 | 2,46 | 2,00 | 2,54 | 2,08 | 9 | 0 | 0 |
| sft2 | guided | 64 | 3,31 | 2,86 | 2,27 | 3,34 | 2,39 | 25 | 0 | 0 |
| sft2 | plain | 24 | 3,12 | 3,00 | 2,38 | 3,29 | 2,29 | 11 | 0 | 0 |

Las cinco columnas de calidad son medias del juez (0-4). "Fuertes" exige al menos 3 en relevancia, juicio, voz y directez sin frame detectado ni truncamiento. "Solapamiento con fuente" cuenta respuestas con secuencias de al menos nueve palabras normalizadas compartidas con Giles. Los resultados son de primera pasada, antes de reintentos, con un unico juez y sesgos compartidos de familia de modelo y recompensa.

## Requisitos de hardware

- El adaptador se entreno en una GPU T4 de Colab con 4-bit NF4 y PyTorch CUDA; los requisitos de VRAM dependen del modelo base.
- El autor indica que el modelo base cargado tiene 7,94B de parametros totales y 4,5B efectivos; no se especifica VRAM exacta de inferencia.
- No se documentan GPU recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; el uso en T4 en 4-bit sugiere viabilidad en GPU de consumo con cuantizacion, pero no esta confirmado.
- Opciones de despliegue: inferencia via PyTorch CUDA con el wrapper `Advisor` (`infer.py`) distribuido en el dataset; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos comparables. El propio modelo base, `google/gemma-4-E4B-it`, es la referencia directa:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| art-of-war-gemma-4-e4b-persona-sft | ~4,5B efectivos / 7,94B totales (base) | no disponible | Validacion interna con juez; sin benchmarks estandar | no disponible | Adaptador PEFT en Hugging Face |
| google/gemma-4-E4B-it | ~4,5B efectivos / 7,94B totales | no disponible | Base de referencia con validacion interna en la model card | no disponible | Modelo base en Hugging Face |

Otros adaptadores de persona comparables: no disponible.

## Limitaciones y advertencias

- El autor advierte que el modelo puede inventar aforismos, repetir lenguaje de entrenamiento o dar consejos desacertados; cada salida debe tratarse como escritura nueva salvo verificacion contra el libro original.
- Puede abusar de metaforas, resultar excesivamente severo o ignorar el contexto social.
- No debe usarse para emergencias ni para asesoramiento profesional.
- Solo soporta ingles.
- La licencia del adaptador no esta indicada en la model card; debe verificarse la licencia del modelo base Gemma 4 E4B IT antes de cualquier uso comercial.
- El detector de "frame flags" es heuristico y los scores de validacion provienen de un unico juez, con sesgos de familia de modelo y de recompensa.
- Los modos "plain" tienen un subconjunto de validacion menor (N=24) y el checkpoint sft2 reduce el numero de respuestas "fuertes" en modo guiado respecto al base (25 frente a 38).
- El repositorio no tiene pipeline definido ni datos registrados de descargas o likes en el momento de la consulta.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/karthiksing05/art-of-war-gemma-4-e4b-persona-sft
- Dataset y codigo: https://huggingface.co/datasets/karthiksing05/art-of-war-persona
- Implementacion de puntuacion: https://huggingface.co/datasets/karthiksing05/art-of-war-persona/tree/main/suite/persona
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Demo en notebook: `demo.ipynb` (incluido en el repositorio del adaptador)
- Creditos: `ATTRIBUTION.md` (incluido en el repositorio del adaptador)
