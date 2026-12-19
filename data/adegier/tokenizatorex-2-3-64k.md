# adegier/tokenizatorex-2.3-64k

## Resumen

TOKENIZATOREX 2.3 (64k) es un tokenizador BPE de nivel de byte, sin pérdida, con un vocabulario de 65.536 tokens, desarrollado por el usuario adegier y publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje: es la pieza que convierte texto en tokens y viceversa, diseñada específicamente para modelos que operan como agentes, es decir, que invocan herramientas, leen JSON, escriben código y ejecutan comandos de terminal.

La versión 2.3 parte de la receta de la 2.2 y sustituye aproximadamente un 10 % del texto de entrenamiento en polaco por código, llamadas a funciones, JSON y salida de terminal. El resultado es una mejora medida de 20,8 % más bytes por token en sesiones de agente (intervalo de confianza del 95 %: 18,3–23,7), equivalente a un 17,3 % menos de tokens, a cambio de una pérdida media del 2,14 % en frases en polaco (IC 95 %: 1,85–2,43). Es relevante porque los tokenizadores especializados para trazas de agente son escasos y porque el autor publica todos los números de medición junto con el artefacto.

El proyecto está orientado a quien entrene un modelo nuevo desde cero para tareas de agente y código en polaco o inglés. El autor advierte explícitamente de que no ha entrenado ningún modelo con este tokenizador, por lo que no puede afirmar nada sobre la calidad del modelo resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE de nivel de byte (byte-level BPE), sin pérdida |
| Parametros totales | no disponible (no es un modelo de lenguaje; es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (el vocabulario es de 65.536 tokens; el contexto lo fija el modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | polaco (pl) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (librería `tokenizers` de Hugging Face) |
| Tamano de vocabulario | 65.536 tokens |
| Token especial | `<|endoftext|>` (id 65535); se omite por defecto al decodificar salvo con `skip_special_tokens=False` |
| SHA-256 de `tokenizer.json` | `18dad4731165039e4eafb764298185166d4ba17e0a9211cb16855ef6f00a4136` |
| Ficheros incluidos | `tokenizer.json`, `pomiary.json` (todas las mediciones de la model card) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE de nivel de byte con un vocabulario de 65.536 tokens y garantía de reconstrucción exacta: el texto codificado y decodificado es idéntico byte a byte. La receta de entrenamiento es la de la versión 2.2 con una modificación: alrededor del 10 % del corpus en polaco se reemplaza por código, llamadas a herramientas, JSON y salida de terminal. El autor probó también proporciones del 20 % y del 30 %, que produjeron pérdidas en polaco del 3,69 % y del 5,61 % respectivamente; como el umbral fijado antes de medir era del 3 %, se optó por el 10 %.

Los datos de entrenamiento provienen de seis conjuntos públicos más ejemplos de rutas de fichero generados con un script propio: `SlayerLab/hplt-v3-pl-cleaned` (aproximadamente el 90 %, páginas web en polaco de HPLT v3, licencia `hplt-v3-derived`), `codeparrot/github-code-clean` (Python, JS/TS, shell y SQL, restringido a ficheros con licencia MIT, Apache, BSD, CC0 o Unlicense), `NousResearch/hermes-function-calling-v1` (Apache-2.0), `lockon/xlam-function-calling-60k` (CC-BY-4.0, con atribución obligatoria a xLAM Function Calling 60k / APIGen, Salesforce AI Research), `Lite-Coder/LiteCoder-Terminal-SFT` (MIT) y `gretelai/synthetic_text_to_sql` (Apache-2.0). No se aplicó RLHF, DPO ni ningún otro ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Tokenización y detokenización sin pérdida de texto en polaco e inglés, con reconstrucción exacta byte a byte.
- Compresión notablemente mejor que la versión 2.2 en código: +54,8 % de bytes por token en Python de HumanEval, +42,9 % en Python de MBPP, +57,0 % en Rust y +59,0 % en scripts de shell.
- Compresión muy superior en llamadas a herramientas: +75,4 % de bytes por token en el conjunto Glaive (de 2,42 a 4,24 bytes por token).
- Mejora del 25,6 % en tareas matemáticas (GSM8K), de 2,49 a 3,13 bytes por token.
- Soporte de vocabulario para trazas de agente, JSON, SQL, salida de terminal y rutas de fichero.
- Un único token especial, `<|endoftext|>` en la posición 65535.
- No es un modelo de lenguaje: no genera texto, no razona, no hace tool calling por sí mismo ni tiene modo de pensamiento. Su función es exclusivamente la segmentación en tokens.

## Casos de uso

- Entrenamiento de un modelo de agente desde cero: si se va a preentrenar un LLM destinado a invocar herramientas, leer JSON y ejecutar comandos, este tokenizador reduce el número de tokens necesarios para representar esas trazas en un 17,3 % respecto a la versión 2.2, lo que se traduce directamente en menor coste de entrenamiento y menor longitud efectiva de las secuencias.
- Modelos de código para Python, Rust y shell: la ganancia de entre 42,9 % y 59,0 % en bytes por token en esos lenguajes permite que un mismo límite de contexto albergue más código fuente, útil en tareas de autocompletado, revisión de parches y generación de scripts.
- Agentes de terminal y automatización de operaciones: el tokenizador está entrenado con `LiteCoder-Terminal-SFT`, de modo que las secuencias de comandos, rutas y salidas de consola se segmentan de forma más compacta, algo crítico cuando el bucle del agente acumula muchas iteraciones en el contexto.
- Generación de SQL a partir de lenguaje natural: el corpus incluye `gretelai/synthetic_text_to_sql`, por lo que las consultas y los esquemas de base de datos ocupan menos tokens que con un tokenizador entrenado solo con texto general.
- Tokenización de corpus polacos con requisito de fidelidad: la reconstrucción byte a byte y el soporte de polaco con acentos y caracteres propios lo hacen apto para indexación, búsqueda y almacenamiento de texto en polaco sin riesgo de pérdida de información.
- Evaluación comparativa de tokenizadores en pipelines internos: el fichero `pomiary.json` incluido en el repositorio permite reproducir las mediciones de bytes por token sobre los conjuntos públicos y compararlas con otros tokenizadores candidatos antes de comprometerse con uno.
- Integración en un pipeline de datos para modelos de razonamiento matemático: la mejora del 25,6 % en GSM8K reduce la longitud de los problemas y las soluciones paso a paso, lo que ayuda a mantener las cadenas de razonamiento dentro del contexto del modelo.

## Benchmarks y rendimiento

El autor publica mediciones de bytes por token (más es mejor, porque indica más texto comprimido en cada token) comparando la versión 2.3 con la 2.2:

| Conjunto | 2.2 | 2.3 | Cambio |
|---|---:|---:|---:|
| Llamadas a herramientas (Glaive) | 2,42 | 4,24 | +75,4 % |
| Código Python (HumanEval) | 1,90 | 2,94 | +54,8 % |
| Código Python (MBPP) | 1,65 | 2,36 | +42,9 % |
| Scripts de shell | 1,81 | 2,88 | +59,0 % |
| Código Rust | 1,79 | 2,80 | +57,0 % |
| Tareas matemáticas (GSM8K) | 2,49 | 3,13 | +25,6 % |
| Wikipedia en polaco | 4,62 | 4,54 | −1,7 % |
| Preguntas en polaco (PoQuAD) | 5,50 | 5,36 | −2,5 % |
| Polaco, KLEJ dyk | 4,89 | 4,79 | −2,1 % |
| Polaco, KLEJ polemo | 5,53 | 5,41 | −2,2 % |
| Polaco, KLEJ psc | 6,36 | 6,18 | −2,9 % |

Resumen agregado: en una muestra de 319 sesiones de agente privadas, la versión 2.3 encaja un 20,8 % más de texto por token (IC 95 %: 18,3–23,7), es decir, requiere un 17,3 % menos de tokens. En 2.000 frases en polaco de OPUS-100 encaja un 2,14 % menos (IC 95 %: 1,85–2,43).

No hay resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval como precisión, GSM8K como exactitud) porque el artefacto es un tokenizador y el autor no ha entrenado ningún modelo con él. Las cifras anteriores miden compresión, no calidad de modelo.

## Requisitos de hardware

- VRAM: no aplica. Un tokenizador BPE de 65.536 tokens es un fichero `tokenizer.json` de unos pocos megabytes que se carga en memoria RAM, no en VRAM.
- GPU: no requiere GPU. La tokenización se ejecuta en CPU; la librería `tokenizers` de Hugging Face está escrita en Rust y ofrece paralelismo en CPU.
- GPU de consumo: irrelevante para el tokenizador en sí; los requisitos vendrán del modelo de lenguaje con el que se empareje.
- Despliegue: se usa mediante la librería `tokenizers` (`Tokenizer.from_file("tokenizer.json")`). No procede vLLM, llama.cpp, Ollama ni TGI para el tokenizador; esos motores lo consumirían indirectamente a través del modelo que lo use.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un BPE implementado en Rust, la tokenización es del orden de millones de tokens por segundo en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de comparaciones con tokenizadores de otros autores: el autor indica explícitamente que no compara su tokenizador con los de otros desarrolladores. La única comparación publicada es interna, frente a la versión 2.2 del mismo proyecto:

| Criterio | TOKENIZATOREX 2.2 | TOKENIZATOREX 2.3 (64k) |
|---|---|---|
| Vocabulario | no disponible en la información proporcionada | 65.536 tokens |
| Código y llamadas a herramientas | No vio código durante el entrenamiento | ~10 % del corpus en polaco sustituido por código, JSON y terminal |
| Bytes por token en Glaive | 2,42 | 4,24 (+75,4 %) |
| Bytes por token en Python (HumanEval) | 1,90 | 2,94 (+54,8 %) |
| Bytes por token en polaco (KLEJ psc) | 6,36 | 6,18 (−2,9 %) |
| Reconstrucción sin pérdida | Sí | Sí |
| Licencia | Apache-2.0 | Apache-2.0 |
| Disponibilidad | No disponible en la información proporcionada | Hugging Face (`adegier/tokenizatorex-2.3-64k`) |

Recomendación del autor: elegir la 2.3 al entrenar un modelo nuevo para herramientas y código; permanecer en la 2.2 si el polaco es la prioridad o si ya existe un modelo entrenado con la 2.2, ya que un tokenizador no se puede sustituir en un modelo ya entrenado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona. Cualquier expectativa de rendimiento en tareas de MMLU, HumanEval o GSM8K debe referirse al modelo que lo use, no al tokenizador.
- El autor no ha entrenado ningún modelo con este tokenizador, por lo que no hay evidencia de que menos tokens se traduzca en mejor calidad de modelo.
- Las sesiones de agente usadas para la medición principal son privadas; ese resultado y su intervalo de confianza no se pueden reproducir a partir de los ficheros publicados.
- Regresión en polaco: entre un 1,7 % y un 2,9 % menos de bytes por token en los conjuntos polacos medidos (Wikipedia, PoQuAD, KLEJ dyk, KLEJ polemo, KLEJ psc). Es pequeña, pero real.
- Cobertura de medición incompleta: se midieron 11 de los 15 conjuntos de la tabla del autor; faltan Wikipedia en alemán, inglés, español y francés.
- No hay comparación con tokenizadores de otros autores, lo que impide situar el modelo frente a alternativas de la comunidad.
- Un documento de 3.000 del conjunto Glaive estaba también en los datos de entrenamiento; al eliminarlo, el resultado cambió menos de 0,001 bytes por token, según el autor.
- El primer conjunto de mediciones se repitió porque en la exportación faltaba la regla de segmentación de fechas de la versión 2.2.
- Licencia Apache-2.0 para los ficheros del tokenizador, pero los datos de entrenamiento tienen licencias heterogéneas: `hplt-v3-derived` (los derechos de los textos siguen siendo de los autores de las páginas), Apache-2.0, MIT y CC-BY-4.0. La licencia CC-BY-4.0 de xLAM Function Calling 60k exige atribución a xLAM Function Calling 60k / APIGen, Salesforce AI Research, con ejemplos seleccionados y transformados por el autor.
- El código de `codeparrot/github-code-clean` se filtró a ficheros con licencia MIT, Apache, BSD, CC0 o Unlicense, pero la licencia es por fichero y no homogénea en el conjunto.
- Uso comercial: el tokenizador es Apache-2.0, pero el usuario debe verificar las obligaciones de atribución derivadas de los datos de entrenamiento antes de redistribuir un modelo entrenado con él.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adegier/tokenizatorex-2.3-64k
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
  - https://huggingface.co/datasets/codeparrot/github-code-clean
  - https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
  - https://huggingface.co/datasets/lockon/xlam-function-calling-60k
  - https://huggingface.co/datasets/Lite-Coder/LiteCoder-Terminal-SFT
  - https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Librería `tokenizers`: https://github.com/huggingface/tokenizers
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
