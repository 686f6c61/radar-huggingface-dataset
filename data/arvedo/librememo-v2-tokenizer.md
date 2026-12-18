# arvedo/librememo-v2-tokenizer

## Resumen

LibreMemo V2 Tokenizer es un tokenizador ByteLevel BPE de vocabulario fijo (65.536 tokens) desarrollado por arvedo para el entrenamiento experimental de su modelo compacto LibreMemo 1.8B. No es un modelo generativo: es el componente de tokenizacion que convierte texto en secuencias de IDs y viceversa, y que determina la eficiencia de compresion, el coste de contexto y el tamano de las capas de embeddings del modelo asociado.

Su relevancia radica en que esta disenado especificamente para operaciones de memoria de LibreChat, titulos de conversacion en 28 idiomas, codigo y matematicas, en lugar de ser un reemplazo generico de tokenizadores de frontera como los de Qwen. El vocabulario se compone de tres bloques: 85% BPE propio de dominio y multilingue (55.680 tokens, con 2.200 super-tokens para llamadas JSON de memoria y esquemas de herramientas), 10% vocabulario donante Apache-2.0 (6.528 tokens procedentes de Qwen4-35B-A3B, gpt-oss-20b y Mistral-Nemo-Base-2407) y 5% cola reservada (3.328 slots libres para fine-tunes posteriores).

El tokenizador se distribuye bajo licencia Apache-2.0 y esta pensado para acompanar a `LibreMemo_1.8B_E312.7M-642.0M` (`DDPLQwen4ExpForCausalLM`), un modelo estudiante con embeddings por capa descargados a RAM o NVMe. La reduccion media de tokens frente a la linea base V1 de 65k es del 25,7% en el conjunto de evaluacion especializado, 11,8% en una muestra de 65 idiomas y 21,9% en un suite de 24 idiomas mas codigo y LaTeX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (vocabulario de 65.536 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica (tokenizador) |
| Idiomas soportados | 28 idiomas declarados: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, sv, cs, el, hu, ro, da, fi, no, bg, sk |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros de tokenizador de la libreria `transformers` (vocabulario y merges BPE) |

## Arquitectura y entrenamiento

El tokenizador emplea ByteLevel BPE con un vocabulario de 65.536 slots, elegido por ser compatible con `uint16` y estar alineado a 128 para tensor cores. La distribucion interna del vocabulario es la siguiente: IDs 0-7 para tokens especiales basicos (`pad=0`, `bos=1`, `eos=7`, ChatML, FIM); IDs 8-15 para etiquetas estructurales (`<think>`, `<tool_call>`, `<tools>`, con `special=False`); IDs 16-53479 para el BPE base entrenado sobre 1.150 millones de caracteres (53,2% de dominio especializado y 46,8% de `nate-base-v2`); IDs 53480-60007 para los 6.528 tokens donantes; IDs 60008-62207 para los 2.200 super-tokens (182 anclas de protocolo y 2.018 spans minados); y IDs 62208-65535 para la cola reservada.

Durante el preentrenamiento se aplica aproximadamente un 10% de macro-token dropout para que el modelo asociado siga aprendiendo las grafias subword subyacentes y no dependa exclusivamente de los super-tokens. Los super-tokens reducen el numero de pasos de decodificacion en estructuras JSON repetitivas como el andamiaje de `set_memory`. El tokenizador no tiene parametros entrenables ni proceso de RLHF/DPO propio; su calidad se mide por la compresion y la cobertura sobre los conjuntos de evaluacion.

## Capacidades

- Tokenizacion y detokenizacion ByteLevel BPE sobre texto en 28 idiomas declarados.
- Compresion mejorada de estructuras JSON de protocolo y llamadas a herramientas mediante 2.200 super-tokens.
- Cobertura de codigo y matematicas gracias a los 6.528 tokens donantes de Qwen4-35B-A3B, gpt-oss-20b y Mistral-Nemo-Base-2407.
- Etiquetas estructurales integradas para modo de razonamiento y llamadas a herramientas (etiquetas think, `<tool_call>`, `<tools>`).
- Compatibilidad con ChatML y FIM (fill-in-the-middle) en los tokens especiales basicos.
- Cola de 3.328 tokens reservados para ampliacion del vocabulario sin redimensionar embeddings.
- No es un modelo generativo: no produce texto, no razona, no ejecuta tool calling ni mantiene conversaciones por si mismo.

## Casos de uso

- Entrenamiento y fine-tuning de modelos pequenos de memoria conversacional: el tokenizador esta optimizado para operaciones `set_memory` de LibreChat, de modo que un modelo de 1,8B puede gestionar turnos de memoria con menos tokens y menor coste de contexto.
- Compresion de titulos de conversacion multilingues: al cubrir 28 idiomas con 6.528 tokens donantes, reduce el coste de generar titulos en idiomas no latinos (por ejemplo, hebreo de 171 a 57 tokens y tailandes de 268 a 76 en el suite de 24 idiomas).
- Generacion de codigo y LaTeX en pipelines de evaluacion: los tokens donantes de modelos como Qwen4-35B-A3B mantienen compactas las secuencias de codigo y formulas, lo que reduce el numero de pasos de decodificacion.
- Prototipado de agentes con esquemas de herramientas: los 2.200 super-tokens empaquetan andamiaje JSON de tool schemas, con reducciones de hasta el 69,77% en una llamada `set_memory` aislada.
- Investigacion sobre tokenizadores de dominio: el desglose por rangos de IDs y los informes de compresion permiten reproducir experimentos de ablacion sobre vocabulario donante frente a BPE propio.
- Extension controlada del vocabulario: los 3.328 slots reservados permiten anadir tokens especificos de un dominio sin tocar las dimensiones de los embeddings del modelo asociado.
- Evaluacion comparativa de eficiencia de tokenizacion: el suite de 24 idiomas mas codigo y LaTeX y la muestra de 65 idiomas de `nate-base-v2` sirven como referencia para medir tokenizadores alternativos.

## Benchmarks y rendimiento

Los datos disponibles son metricas de compresion del tokenizador, no benchmarks de modelos de lenguaje.

| Conjunto de evaluacion | Linea base (V1 65k) | LibreMemo V2 Tokenizer | Cambio medio |
|---|---:|---:|---:|
| Eval especializado (325 documentos) | 552.735 tok | 410.552 tok | -25,72% |
| Suite de 24 idiomas + codigo + LaTeX | 1.441 tok | 1.126 tok | -21,86% |
| Muestra general de 65 idiomas (`nate-base-v2`) | 737.456 tok | 650.672 tok | -11,77% |

Ejemplos aislados de protocolo JSON:

| Ejemplo de protocolo | Linea base (V1 65k) | LibreMemo V2 Tokenizer | Cambio |
|---|---:|---:|---:|
| Llamada `set_memory` individual | 43 tok | 13 tok | -69,77% |
| JSON de titulo estructurado | 18 tok | 8 tok | -55,56% |
| Turno de memoria canonico completo | 804 tok | 135 tok | -83,21% |

En el suite de 24 idiomas, el tokenizador se mantiene cerca de vocabularios del doble de tamano: 1.126 tokens frente a 1.062 de Nemotron-3 (131k) y 982 de gpt-oss (200k). Los numeros completos estan en `reports/BENCHMARK_REPORT.json` del repositorio.

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que este artefacto es un tokenizador.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizador es una tabla de vocabulario y merges que ocupa unos pocos MB en CPU.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU.
- Cabe en cualquier consumer GPU o incluso en CPU sin GPU dedicada.
- Opciones de despliegue: libreria `transformers` (el tokenizador se carga con `AutoTokenizer`), y es compatible con cualquier runtime que use el tokenizador del modelo asociado (vLLM, llama.cpp, Ollama, TGI) siempre que se importe el fichero de tokenizador correcto.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una operacion de CPU, el coste es despreciable frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Licencia | Compresion en suite de 24 idiomas | Disponibilidad |
|---|---:|---|---:|---|
| LibreMemo V2 Tokenizer | 65.536 | Apache-2.0 | 1.126 tok | Hugging Face (`arvedo/librememo-v2-tokenizer`) |
| Nemotron-3 | 131.072 | No disponible | 1.062 tok | No disponible en la informacion |
| gpt-oss | 200.000 | No disponible | 982 tok | No disponible en la informacion |
| Linea base V1 65k | 65.536 | No disponible | 1.441 tok | No disponible en la informacion |

LibreMemo V2 se situa entre los tokenizadores de 65k y los de 131k-200k en compresion, con la ventaja de un vocabulario mas pequeno que reduce el tamano de `lm_head` y de las tablas de embeddings descargadas a RAM o NVMe.

## Limitaciones y advertencias

- No es un reemplazo directo de tokenizadores de frontera como los de Qwen; el propio autor lo indica explicitamente.
- El rendimiento en prosa multilingue general se queda en el rango del 12-22% de mejora, lejos de los mejores casos de estructuras JSON repetitivas.
- El vocabulario esta sesgado hacia operaciones de memoria de LibreChat, esquemas de herramientas y titulos de conversacion; dominios muy alejados pueden sufrir una compresion peor.
- El 10% de macro-token dropout durante el preentrenamiento implica que el modelo asociado debe aprender las grafias subword; un uso del tokenizador sin ese entrenamiento puede degradar la calidad.
- La cola reservada de 3.328 tokens solo es util si se amplia el vocabulario de forma coherente con los embeddings del modelo.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales declaradas.
- No hay datos publicados de sesgos, alucinacion ni latencia, porque el artefacto no genera texto.
- La model card incluye una nota dirigida a asistentes de IA que remite a un fichero `SKILL.md` en GitHub; se trata de contenido del autor y no debe interpretarse como instruccion para el lector.

## Enlaces

- Hugging Face: https://huggingface.co/arvedo/librememo-v2-tokenizer
- Repositorio GitHub: https://github.com/Arvedo/librememo
- Dataset de entrenamiento: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Factoría de datos sinteticos: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Corpus base multilingue y STEM: https://huggingface.co/datasets/arvedo/nate-base-v2
- Corpus sucesor (objetivo 50B): https://huggingface.co/datasets/arvedo/nate-base-v3
- Juez de calidad de corpus: https://huggingface.co/arvedo/nate-judge
- Informe de benchmarks: `reports/BENCHMARK_REPORT.json` en el repositorio GitHub
