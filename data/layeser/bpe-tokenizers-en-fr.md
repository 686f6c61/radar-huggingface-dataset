# layeser/bpe-tokenizers-en-fr

## Resumen

`layeser/bpe-tokenizers-en-fr` no es un modelo de lenguaje, sino un par de tokenizadores BPE (byte-pair encoding) de nivel de byte, del tipo GPT-2 (pre-division por regex y merges aprendidos a partir de los 256 bytes), implementados desde cero por Sekou Kaba (layeser). Uno se entrena sobre una novela en ingles (*Pride and Prejudice*) y otro sobre una en frances (*Le Comte de Monte-Cristo*, tomo I, primer 80 %), ambos textos de dominio publico de Project Gutenberg. Cada tokenizador tiene un vocabulario de 4.096 tokens.

El proposito es pedagogico: los propios autores indican que son pequenos y estan pensados para mostrar como se comporta BPE, no para servir a un modelo en produccion. Resultan utiles como material de referencia para entender la segmentacion subword, comparar el coste de tokenizacion entre idiomas y validar implementaciones propias.

La relevancia practica es limitada para despliegues reales, pero el artefacto es interesante como ejemplo reproducible: incluye el codigo de entrenamiento, tests que verifican que el entrenamiento incremental aprende exactamente los merges del algoritmo de libro de texto, y una demo web para comparar ambas segmentaciones en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de nivel de byte (estilo GPT-2, pre-division por regex) |
| Parametros totales | no disponible (no es un modelo neuronal; vocabulario de 4.096 tokens) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Ingles y frances (entrenados por separado, uno por idioma) |
| Licencia | MIT |
| Formato de pesos | JSON (`tokenizer_en.json`, `tokenizer_fr.json`) con los campos `pattern`, `merges` y `special_tokens` |

## Arquitectura y entrenamiento

Cada tokenizador sigue el esquema clasico de BPE de nivel de byte: primero se aplica una pre-division del texto mediante una expresion regular (el `pattern` del JSON, que usa clases como `\p{L}` y `\p{N}`), y despues se aplican los merges aprendidos. Los identificadores 0-255 corresponden a los bytes individuales; el merge numero k crea el token 256 + k. La codificacion de un fragmento aplica, entre los pares presentes, el merge aprendido antes, hasta que ninguno aplica.

Los merges se aprenden con una implementacion desde cero sobre un unico texto de dominio publico por idioma: *Pride and Prejudice* para el ingles y el primer 80 % de *Le Comte de Monte-Cristo* (tomo I) para el frances. El repositorio de codigo incluye tests que comprueban que el entrenamiento incremental aprende exactamente los merges del algoritmo de libro de texto. No hay datos de RLHF, DPO ni preentrenamiento neuronal: no es un modelo generativo.

## Capacidades

- Segmentacion de texto en subpalabras (encoding) y reconstruccion exacta del texto original (decoding) para ingles y frances.
- Cobertura total de bytes: al incluir los 256 bytes en el vocabulario, no existe palabra desconocida por construccion.
- Pre-division por regex con clases Unicode (`\p{L}`, `\p{N}`), lo que permite manejar texto con alfabetos no latinos a nivel de byte.
- Comparacion bilingue: permite medir el coste de tokenizacion de un idioma con un tokenizador entrenado en otro.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No incluye tokens especiales (el campo `special_tokens` esta vacio).

## Casos de uso

- Docencia y divulgacion de BPE: sirve para explicar paso a paso como se aprenden los merges y como se segmenta un texto, con la demo web del autor para visualizar dos segmentaciones en paralelo.
- Validacion de implementaciones propias: los tests del repositorio permiten contrastar una implementacion de BPE contra una referencia que reproduce el algoritmo de libro de texto.
- Analisis del coste de tokenizacion entre idiomas: medir cuantos tokens consume un texto frances con el tokenizador ingles frente al frances (534 frente a 316 tokens por 1.000 caracteres segun la model card).
- Estudio de la cobertura de vocabulario: comparar un vocabulario BPE de 4.096 tokens con un vocabulario a nivel de palabra del mismo tamano, que falla en el 13,5 % de las palabras de un libro no visto.
- Prototipado de pipelines de NLP en entornos con recursos minimos: al ser un JSON pequeno y sin dependencias de GPU, se puede cargar en cualquier entorno Python.
- Pruebas de robustez de tokenizadores: verificar el comportamiento ante texto con caracteres fuera del dominio de entrenamiento, ya que el nivel de byte garantiza la reconstruccion exacta.
- Referencia para construir tokenizadores propios: el codigo de entrenamiento y la estructura del JSON sirven de plantilla para entrenar variantes sobre otros corpus.

## Benchmarks y rendimiento

La model card no incluye benchmarks de modelos de lenguaje (no aplica). Si aporta dos medidas de compresion:

| Metrica | Valor |
|---|---|
| Tokens por 1.000 caracteres, texto frances, tokenizador frances | 316 |
| Tokens por 1.000 caracteres, texto frances, tokenizador ingles | 534 (69 % mas) |
| Palabras no cubiertas por un vocabulario a nivel de palabra de 4.096 tokens (libro no visto) | 13,5 % |
| Palabras no cubiertas por el tokenizador BPE de nivel de byte | 0 % (por construccion) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; es un tokenizador, no un modelo neuronal. No requiere GPU.
- GPU recomendadas: ninguna.
- Cabe en cualquier consumer GPU o incluso en CPU: el artefacto es un JSON con 4.096 tokens y sus merges.
- Despliegue: carga directa en Python con `json`, `regex` y `huggingface_hub`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la implementacion en Python del ejemplo, que no esta optimizada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| layeser/bpe-tokenizers-en-fr | 4.096 | en, fr (uno por idioma) | JSON propio | MIT |
| GPT-2 tokenizer | 50.257 | Multilingue (principalmente en) | JSON (vocab + merges) | MIT |
| Tokenizador de Llama 3 | 128.000 | Multilingue | tiktoken / BPE | Licencia Llama 3 |

La comparativa con tokenizadores de produccion es desigual por diseno: los vocabularios de GPT-2 y Llama 3 son ordenes de magnitud mayores y estan pensados para modelos generativos, mientras que este par es una implementacion didactica de 4.096 tokens entrenada sobre una sola novela por idioma. No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Entrenado sobre un unico libro por idioma, por lo que la distribucion de merges esta sesgada hacia el vocabulario y el estilo de esa obra concreta.
- El tokenizador ingles consume un 69 % mas de tokens que el frances sobre texto frances; usar el tokenizador equivocado penaliza la compresion.
- No incluye tokens especiales (inicio/fin de secuencia, relleno, etc.), por lo que no es directamente usable en un pipeline de entrenamiento sin anadirlos.
- El codigo de ejemplo usa la libreria `regex` (no `re`) por las clases `\p{L}` y `\p{N}`; sustituirla por `re` altera la pre-division.
- La licencia MIT cubre el artefacto y el codigo; los textos de entrenamiento son de dominio publico (Project Gutenberg).
- No apto para produccion segun los propios autores; su valor es pedagogico y de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/layeser/bpe-tokenizers-en-fr
- Demo web (ML from scratch): https://layeser.github.io/en/projects/ml-from-scratch/
- Repositorio de codigo: https://github.com/Layeser/ai-portfolio/tree/main/ml-from-scratch
- Documentacion del tokenizador BPE: https://github.com/Layeser/ai-portfolio/blob/main/ml-from-scratch/docs/bpe_tokenizer.md
- Web del autor: https://layeser.github.io
