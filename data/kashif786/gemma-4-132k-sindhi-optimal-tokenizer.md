# Kashif786/gemma-4-132k-sindhi-optimal-tokenizer

## Resumen

Gemma 4 – Sindhi Optimal Tokenizer (132K) es un tokenizador extendido y optimizado para la arquitectura Gemma 4 de Google, desarrollado por Kashif Ali Turk (usuario `Kashif786`). No es un modelo de lenguaje completo, sino un componente de tokenizacion: amplia el vocabulario base de 131.072 tokens a 132.608 mediante la adicion de 1.536 tokens nuevos orientados al sindhi (`sd`), una lengua de bajos recursos escrita en alfabeto perso-arabe.

El problema que aborda es la fragmentacion excesiva de subpalabras en sindhi: un mismo termino se divide en varios tokens, lo que alarga las secuencias e incrementa el coste computacional en entrenamiento e inferencia. Segun las mediciones del autor sobre 19.208 lineas limpias de Wikipedia en sindhi, el tokenizador extendido reduce el numero total de tokens de 23.031.496 a 17.509.730, es decir, un 23,97 % menos, con una tasa de activacion de los tokens nuevos del 22,44 %.

Su relevancia actual reside en que permite adaptar la familia Gemma 4 a una lengua de bajos recursos sin reconstruir el vocabulario desde cero y preservando el comportamiento de tokenizacion en urdu, arabe e ingles en los ejemplos de control evaluados. La licencia declarada en la model card es Apache 2.0, aunque el propio autor matiza que el uso queda sujeto a los terminos de licencia del modelo base aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE con extension de vocabulario, compatible con configuraciones de tokenizador de Gemma 4 E2B / E4B |
| Parametros totales | No aplica (es un tokenizador, no un modelo de pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo Gemma 4 al que se asocie) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Sindhi (`sd`), urdu (`ur`), arabe (`ar`), ingles (`en`) |
| Licencia | Apache 2.0 (sujeta a los terminos de licencia del modelo base aplicable) |
| Formato de pesos | No aplica (ficheros de tokenizador de Hugging Face `transformers`) |

Datos adicionales del tokenizador: vocabulario base de 131.072 tokens (tokenizador Gemma 4 podado), vocabulario extendido de 132.608 tokens, 1.536 tokens nuevos, y tamano de vocabulario divisible por 128 (132.608 = 1.036 x 128) para alineacion de dimensiones. El tamano del repositorio es de 0,0 GB.

## Arquitectura y entrenamiento

Se trata de un tokenizador basado en BPE (Byte Pair Encoding) construido sobre un tokenizador Gemma 4 podado de 131.072 tokens. La extension se realizo mediante analisis de frecuencia sobre corpus, investigacion del arbol de merges BPE y restricciones de preservacion entre lenguas. No hay entrenamiento de pesos neuronales ni fases de RLHF o DPO, ya que el artefacto no contiene parametros de red.

La innovacion tecnica principal es la seleccion de 1.536 tokens especificos de sindhi atendiendo a caracteres exclusivos del alfabeto sindhi frente a otras lenguas de escritura perso-arabe (por ejemplo `ٻ`, `ڄ`, `ڏ`, `ڳ`, `ٺ`, `ڦ`, `ڇ`, `ڃ`, `ڱ`, `ڻ`, `ڌ`, `ڍ`, `ڙ`, `ڪ`, `ڀ`). El filtrado combino restricciones sobre caracteres Unicode exclusivos del sindhi, analisis de combinaciones ortograficas, cierre de cadenas padre en BPE para dependencias de merge validas y pruebas de regresion entre lenguas. El tamano de 132.608 se identifico como el punto de corte optimo en los experimentos de optimizacion del autor.

## Capacidades

- Tokenizacion BPE de texto en sindhi con menor fragmentacion de subpalabras que el tokenizador base de Gemma 4.
- Compresion de texto: reduccion del 23,97 % en el numero de tokens sobre el corpus evaluado de Wikipedia en sindhi.
- Preservacion de la tokenizacion en urdu, arabe e ingles en los ejemplos de control evaluados (0 % de cambio en el recuento de tokens).
- Compatibilidad directa con la API `AutoTokenizer` de Hugging Face `transformers`.
- Integracion con las configuraciones de tokenizador de Gemma 4 E2B y E4B.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo de pensamiento: esas capacidades dependen del modelo de lenguaje Gemma 4 con el que se empareje el tokenizador.

## Casos de uso

- Continuacion de preentrenamiento en sindhi: el tokenizador reduce la longitud de las secuencias un 23,97 % en el corpus evaluado, lo que disminuye el coste de entrenamiento y permite procesar mas texto por paso en el mismo presupuesto de contexto.
- Ajuste fino de instrucciones en sindhi: al emparejarlo con un Gemma 4 E2B o E4B, las instrucciones y respuestas en sindhi ocupan menos tokens, dejando mas espacio en la ventana de contexto para ejemplos y historial de conversacion.
- Sistemas de recuperacion y busqueda en sindhi: la menor fragmentacion mejora la coherencia de los tokens indexados y reduce el tamano de los indices invertidos sobre colecciones de Wikipedia u otros corpus sindhis.
- Procesamiento de texto historico en sindhi: en el ejemplo del autor sobre texto historico, la frase pasa de 20 a 12 tokens (40,0 % de reduccion), lo que resulta util para digitalizacion y analisis de archivos.
- Pipelines multilingues sd/ur/ar/en: al preservar el comportamiento en urdu, arabe e ingles en los controles, el tokenizador puede usarse en aplicaciones que mezclan estas lenguas sin reentrenar tokenizadores separados.
- Investigacion en tokenizacion de lenguas de bajos recursos: sirve como referencia reproducible de metodologia de extension de vocabulario con restricciones de preservacion entre lenguas.
- Prototipado de modelos Gemma 4 adaptados al sindhi: permite validar la ganancia de eficiencia antes de invertir en preentrenamiento continuado a gran escala.

## Benchmarks y rendimiento

Evaluacion a nivel de corpus sobre 19.208 lineas limpias de Wikipedia en sindhi (`Kashif786/Sindhi-Wikipedia-Clean-CPT-2026`), frente al tokenizador base podado de 131.072 tokens:

| Metrica | Base (131K) | Extendido (132K) |
|---|---:|---:|
| Numero de tokens del corpus | 23.031.496 | 17.509.730 |
| Tamano de vocabulario | 131.072 | 132.608 |
| Activacion de tokens nuevos | 0 % | 22,44 % |
| Reduccion de longitud de secuencia | linea base | 23,97 % |

Evaluacion a nivel de frase:

| Ejemplo | Base | Extendido | Reduccion |
|---|---:|---:|---:|
| Sindhi – texto historico | 20 | 12 | 40,0 % |
| Sindhi – tecnologia de IA | 32 | 21 | 34,4 % |

Preservacion entre lenguas (ejemplos de control):

| Idioma | Base | Extendido | Cambio |
|---|---:|---:|---:|
| Urdu | 21 | 21 | 0 % |
| Arabe | 26 | 26 | 0 % |
| Ingles | 19 | 19 | 0 % |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto es un tokenizador y no un modelo de pesos.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizador en si; el consumo depende del modelo Gemma 4 E2B o E4B con el que se empareje.
- GPU recomendadas: no aplica al tokenizador; para el modelo asociado, las necesidades dependen de su tamano y cuantizacion, datos no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no aplica al tokenizador; depende del modelo Gemma 4 asociado.
- Despliegue: carga mediante `AutoTokenizer.from_pretrained("Kashif786/gemma-4-sindhi-optimal-tokenizer-132k")` en Hugging Face `transformers`. No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles. El autor advierte que la alineacion del vocabulario a multiplos de 128 no implica por si sola mejoras de rendimiento en hardware, y que estas dependen de la implementacion y la configuracion.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Lenguas objetivo | Reduccion en sindhi | Licencia |
|---|---:|---|---|---|
| Gemma 4 – Sindhi Optimal Tokenizer (132K) | 132.608 | sd, ur, ar, en | 23,97 % en corpus evaluado | Apache 2.0 (sujeta a terminos del modelo base) |
| Tokenizador Gemma 4 podado (base) | 131.072 | multilingue (Gemma 4) | linea base | terminos de Gemma 4 |
| Tokenizador Gemma 4 estandar | no disponible en la informacion proporcionada | multilingue (Gemma 4) | no disponible | terminos de Gemma 4 |

No se dispone en la informacion proporcionada de datos comparativos con otros tokenizadores extendidos para sindhi (por ejemplo, adaptaciones de mBERT, XLM-R o Llama), por lo que la comparativa se limita al tokenizador base de Gemma 4 frente al que se midio la mejora.

## Limitaciones y advertencias

- El artefacto es un tokenizador, no un modelo de lenguaje: no genera texto ni resuelve tareas por si mismo.
- Los resultados de preservacion entre lenguas se basan en ejemplos de control concretos; el propio autor indica que no establecen equivalencia universal en todo texto posible.
- Los benchmarks se limitan a un corpus de Wikipedia en sindhi (19.208 lineas); el comportamiento en otros dominios (tecnico, juridico, conversacional) no esta documentado.
- La licencia declarada es Apache 2.0, pero la model card especifica que el uso queda sujeto a los terminos de licencia del modelo base aplicable (Gemma 4), lo que debe verificarse antes de uso comercial.
- Posibles colisiones o cambios de tokenizacion en textos mixtos sd/ur/ar no evaluados en los controles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es de 0,0 GB, lo que sugiere que los ficheros del tokenizador podrian no estar subidos o no reflejarse en la metadata; conviene verificar la integridad del repositorio antes de usarlo en produccion.
- La model card muestra una inconsistencia en el identificador usado en los ejemplos de codigo (`Kashif786/gemma-4-sindhi-optimal-tokenizer-132k`) frente al identificador del repositorio (`Kashif786/gemma-4-132k-sindhi-optimal-tokenizer`); debe comprobarse cual resuelve correctamente.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en contextos largos, al no tratarse de un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kashif786/gemma-4-132k-sindhi-optimal-tokenizer
- Corpus de evaluacion citado: `Kashif786/Sindhi-Wikipedia-Clean-CPT-2026` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
