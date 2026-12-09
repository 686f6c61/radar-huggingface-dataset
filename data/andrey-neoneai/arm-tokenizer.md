# andrey-neoneai/arm-tokenizer

## Resumen

ARM Tokenizer es un tokenizador de tipo byte-level BPE desarrollado por NeoneAI en el marco del proyecto de investigación ARM. No es un modelo de lenguaje, sino el componente de tokenización que lo acompaña: convierte texto en secuencias de identificadores para un modelo aún no publicado. Su vocabulario es de 65 536 entradas y está diseñado explícitamente para ruso, inglés y emoji, un perfil poco habitual en el ecosistema abierto, dominado por tokenizadores anglocéntricos.

El problema que aborda es la ineficiencia de los tokenizadores ingleses sobre texto ruso. Según la model card, comprime el ruso 3,3 veces mejor que el tokenizador de GPT-2 y supera a Gemma-2, con un vocabulario cuatro veces menor (65k frente a 256k), en eficiencia global. Esa relación entre tamaño de vocabulario y compresión es el argumento central del proyecto: menos tokens por carácter implica menor coste de inferencia y mayor longitud efectiva de contexto para un mismo presupuesto.

La relevancia actual es acotada pero concreta: quien entrene o adapte modelos bilingües ruso-inglés puede reutilizar este tokenizador bajo licencia Apache 2.0. El repositorio tiene 31 descargas y 1 like, por lo que se trata de un artefacto de investigación en fase temprana, sin modelo asociado publicado ni documentación sobre el corpus de entrenamiento del propio tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (tokenizador byte-level BPE) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No disponible (no aplica a tokenizadores) |
| Idiomas soportados | Ruso (ru) e ingles (en); emoji |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (Hugging Face Tokenizers) |

| Parametro adicional | Valor |
|---|---|
| Tamano de vocabulario | 65 536 |
| Algoritmo | Byte-level BPE |
| Tokens especiales | `<|endoftext|>`, `<|pad|>`, `<|user|>`, `<|assistant|>`, `<|system|>`, `<|bos|>`, `<|eos|>` |
| Libreria | Hugging Face Tokenizers |
| Descargas / likes | 31 / 1 |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE, es decir, parte de la representacion en bytes UTF-8 y aplica fusiones BPE hasta construir un vocabulario de 65 536 piezas. El enfoque byte-level garantiza cobertura completa de cualquier cadena Unicode sin tokens de fallback, lo que explica el soporte de emoji declarado en la model card. La inclusión de tokens especiales de rol (`<|user|>`, `<|assistant|>`, `<|system|>`) y de delimitadores de secuencia (`<|bos|>`, `<|eos|>`, `<|pad|>`) indica que está pensado para modelos conversacionales con formato de chat.

La informacion disponible no detalla el corpus de entrenamiento del tokenizador: no se indica numero de documentos, composicion del dataset ni proporcion entre ruso, inglés y emoji. Lo que sí se documenta es el conjunto de evaluación: 1000 textos reales muestreados aleatoriamente (500 en ruso, 500 en inglés) con semilla fija 42 y margen de error declarado de ±1 %. Los scripts de prueba (`test_gpt-2.py`, `test_gemma-2.py`) y el generador de datos (`build_test_data.py`) se incluyen en el repositorio, y las muestras provienen de Project Gutenberg (5000 textos en inglés) y RuHeritage-Corpus (5000 textos en ruso). No se menciona entrenamiento con RLHF ni DPO, algo que no aplica a un tokenizador.

## Capacidades

- Tokenizacion y detokenizacion de texto en ruso e inglés con cobertura byte-level del rango Unicode completo.
- Soporte nativo de emoji sin tokens de byte de reserva.
- Plantilla de chat mediante tokens especiales de rol (sistema, usuario, asistente) y delimitadores de secuencia.
- Compresion de texto ruso 3,3 veces superior a la del tokenizador de GPT-2, segun la model card.
- Eficiencia global un 8,16 % superior a la de Gemma-2 (256k) con un vocabulario de 65k, y un 12 % superior en ruso.
- Integracion directa con la libreria `tokenizers` de Hugging Face y con cualquier framework que consuma `tokenizer.json`.
- No incluye capacidades de generacion, razonamiento, codigo, vision, audio ni tool calling: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos bilingües ruso-inglés desde cero: el tokenizador reduce el numero de tokens necesarios para representar texto ruso, lo que disminuye el coste computacional por documento y permite cubrir más corpus dentro de un mismo presupuesto de tokens.
- Ampliacion de contexto efectivo en modelos con ventana fija: al comprimir el ruso 3,3 veces mejor que GPT-2, un modelo con 8k tokens de contexto procesa aproximadamente el triple de texto ruso real que con un tokenizador anglocéntrico.
- Fine-tuning de modelos existentes sobre corpus rusos: sustituir el tokenizador y reajustar los embeddings de entrada puede mejorar la eficiencia por token, aunque requiere reentrenar la capa de embeddings y el head de salida.
- Preprocesado de pipelines de datos multilingües: el formato `tokenizer.json` se carga con `Tokenizer.from_file` y encaja en flujos de limpieza, deduplicacion y calculo de estadisticas de corpus sin dependencias adicionales.
- Procesamiento de redes sociales y mensajeria con emoji: la cobertura byte-level evita la fragmentacion excesiva de secuencias con emoji, frecuentes en contenido generado por usuarios.
- Evaluacion comparativa de tokenizadores: los scripts incluidos y el muestreo con semilla fija permiten reproducir los benchmarks y contrastar cualquier tokenizador candidato bajo la misma metodologia.
- Investigacion sobre eficiencia de vocabulario: el par 65k frente a 256k de Gemma-2 ofrece un punto de comparacion util para estudiar el equilibrio entre tamano de vocabulario, compresion y coste de la capa de embeddings.

## Benchmarks y rendimiento

Los datos proceden de la model card: 1000 textos reales (500 en ruso, 500 en inglés), semilla 42, margen de error ±1 %.

| Metrica | ARM (65k) | GPT-2 (50k) | Gemma-2 (256k) |
|---|---|---|---|
| Tokens totales | 153 473 | 414 971 | 167 105 |
| Tokens por caracter (media) | 0,2965 | 0,8018 | 0,3198 |
| Tokens en ruso (500 textos) | 111 803 | 371 960 | 126 941 |
| Tokens en inglés (500 textos) | 41 670 | 43 011 | 40 164 |
| Victorias (vs. rival) | 928 vs. GPT-2; 791 vs. Gemma-2 | 16 | 108 |
| Empates | 56 vs. GPT-2; 101 vs. Gemma-2 | — | — |

| Comparativa agregada | Resultado declarado |
|---|---|
| ARM frente a GPT-2 | 63,02 % ±1 % mas eficiente en total |
| ARM frente a GPT-2 en ruso | 3,3× mas eficiente |
| ARM frente a Gemma-2 | 8,16 % ±1 % mas eficiente en total |
| ARM frente a Gemma-2 en ruso | 12 % ±1 % mas eficiente |
| ARM frente a Gemma-2 en inglés | Ligeramente peor (41 670 frente a 40 164 tokens) |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un tokenizador y no un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y su huella en memoria es de unos pocos megabytes (vocabulario de 65 536 entradas).
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Compatibilidad con GPU de consumo: irrelevante, funciona en cualquier CPU moderna.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (via `Tokenizer.from_file`), `transformers` mediante `PreTrainedTokenizerFast`, y cualquier runtime que consuma el formato `tokenizer.json`. No se distribuyen pesos en GGUF ni safetensors porque no es un modelo.
- Latencia y throughput: no disponibles de forma explicita; al ser byte-level BPE con 65k fusiones, la tokenizacion es de orden lineal en el numero de caracteres y adecuada para preprocesado por lotes en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Algoritmo | Idiomas objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| ARM Tokenizer | 65 536 | Byte-level BPE | Ruso, inglés, emoji | Apache 2.0 | `tokenizer.json` |
| GPT-2 | 50 257 | Byte-level BPE | Inglés (principalmente) | MIT | `tokenizer.json`, `vocab.json` + `merges.txt` |
| Gemma-2 | 256 000 | SentencePiece (BPE) | Multilingüe | Gemma Terms of Use | SentencePiece / `tokenizer.json` |
| LLaMA 3 | 128 256 | BPE (tiktoken) | Multilingüe | Llama 3 Community License | `tokenizer.json`, `tokenizer.model` |

En eficiencia sobre ruso, ARM supera a GPT-2 por un factor de 3,3 y a Gemma-2 en un 12 %, con un vocabulario cuatro veces menor que este ultimo. En inglés, Gemma-2 es marginalmente mejor (40 164 frente a 41 670 tokens), por lo que la ventaja de ARM se concentra en el ruso. No se dispone de comparacion con tokenizadores especificamente rusos (por ejemplo, YandexGPT o ruGPT) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a instrucciones; solo tokeniza. Cualquier expectativa de inferencia generativa queda fuera de su alcance.
- El rendimiento en inglés es ligeramente inferior al de Gemma-2 (41 670 frente a 40 164 tokens en la muestra de 500 textos), por lo que no es la mejor opción si el corpus es predominantemente anglófono.
- No se documenta el corpus de entrenamiento del tokenizador, lo que impide evaluar sesgos de dominio (legal, médico, técnico) ni la representatividad de las lenguas minoritarias de Rusia.
- Solo se declaran ruso e inglés; no hay evidencia de calidad en otras lenguas eslavas, ucraniano, bielorruso ni en alfabetos no cirílicos más alla del byte-level.
- Los benchmarks proceden del propio autor y no han sido replicados de forma independiente; el margen de ±1 % y la muestra de 1000 textos limitan la precision de las cifras.
- El repositorio tiene 31 descargas y 1 like, sin modelo asociado publicado: es un artefacto de investigación temprano sin validacion externa.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero al integrarlo en un modelo propio hay que reentrenar la capa de embeddings y el head de salida, lo que invalida los pesos preentrenados de tokenizadores anteriores.
- Riesgo de alucinacion: no aplica al tokenizador en si, pero cualquier modelo que lo use hereda los riesgos habituales de generacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andrey-neoneai/arm-tokenizer
- Libreria Hugging Face Tokenizers: https://github.com/huggingface/tokenizers
- Documentacion de `Tokenizer.from_file`: https://huggingface.co/docs/tokenizers
- Project Gutenberg (fuente de las muestras en inglés): https://www.gutenberg.org/
- RuHeritage-Corpus (fuente de las muestras en ruso): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo del proyecto ARM: no disponible
