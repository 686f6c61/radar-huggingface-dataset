# eightman999/j72-tokenizer-v3

## Resumen

`j72-tokenizer-v3` (nombre interno `j-reversible-sp-unigram-72k-R3t1`) es un tokenizador SentencePiece Unigram en japones con un vocabulario de 72.000 piezas, desarrollado por el usuario `eightman999` como tercera iteracion de la serie `j-llm/j72-tokenizer`. No es un modelo de lenguaje completo, sino la capa de tokenizacion que alimentaria a un LLM en japones; se distribuye unicamente como artefacto de tokenizador bajo libreria `sentencepiece`.

La version V3, entrenada el 23 de octubre de 2026 sobre aproximadamente 97 millones de caracteres, reequilibra el corpus de entrenamiento: reduce la proporcion de novelas web del 87 % al 66 % y aumenta vocabulario general, tecnico y clasico. El resultado es una mejora de la tasa de compresion en documentos tecnicos (+19,4 % en chars/token frente a v2), vocabulario lexico (+18,4 %) y OCR de textos clasicos (+11,3 %), a cambio de una perdida del 5,6-6,4 % en narrativa web.

Su interes practico radica en que incorpora 515 caracteres extranos de JIS X 0213, 80 tokens reservados y un adaptador de reversibilidad (`ReversibleSentencePieceAdapter`, esquema `escape-e000-v2`) que garantiza la reconstruccion exacta del texto original sin fallos en los conjuntos de evaluacion, algo poco habitual en tokenizadores japoneses de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SentencePiece Unigram |
| Parametros totales | no disponible (no aplica; es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.model` (SentencePiece), con `special_tokens.json`, `required_chars.txt` y `tokenizer_adapters.py` |

Especificaciones adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 72.000 piezas |
| Tokens especiales basicos | `<unk>=0`, `<s>=1`, `</s>=2`, `<pad>=3` |
| Tokens reservados | 80 |
| Byte fallback | Si |
| Normalizacion | identity |
| Dummy prefix | No |
| SHA-256 de `tokenizer.model` | `4153f56da1b0326453e87f9f2c20c53b9a1c24d4823311ff0655846fcd5863d1` |
| Corpus de entrenamiento | ~97 millones de caracteres (no redistribuido) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Unigram de SentencePiece con 72.000 piezas, byte fallback activado y normalizacion de tipo identity, sin dummy prefix. Mantiene los cuatro tokens especiales de control estandar y reserva 80 posiciones adicionales declaradas en `special_tokens.json`. El archivo `required_chars.txt` documenta la inclusion de 515 caracteres de JIS X 0213 poco frecuentes, lo que evita fragmentaciones en nombres propios y lexico clasico japones.

El entrenamiento se realizo el 23 de octubre de 2026 con un corpus de unos 97 millones de caracteres. Respecto a la version anterior (`j-llm/j72-tokenizer-v2`), se bajo el peso de las novelas web del 87 % al 66 % e incorporo mas material general, tecnico y clasico. El corpus crudo (`train_input_mix93.escaped.txt`) no se distribuye por motivos de derechos de autor. La reversibilidad se logra emparejando el tokenizador con `ReversibleSentencePieceAdapter` (`escape-e000-v2`, en `tokenizer_adapters.py`), que escapa secuencias conflictivas antes de tokenizar para permitir la reconstruccion literal; segun el autor, el resultado es de cero fallos de ida y vuelta en los conjuntos de evaluacion.

## Capacidades

- Tokenizacion y detokenizacion de texto japones con vocabulario de 72.000 piezas.
- Reconstruccion exacta del texto original mediante `ReversibleSentencePieceAdapter` (esquema `escape-e000-v2`).
- Cobertura completa de 515 caracteres extranos de JIS X 0213.
- Byte fallback para caracteres fuera del vocabulario.
- Gestion de 80 tokens reservados configurables en `special_tokens.json`.
- No realiza generacion de texto, razonamiento, codigo ni vision: es exclusivamente un tokenizador.
- No soporta tool calling ni agentes.
- No es multilingue: la etiqueta de idioma es solo `ja`, aunque el byte fallback permite codificar otros alfabetos sin garantia de eficiencia.

## Casos de uso

- Tokenizacion de corpus tecnicos en japones: la tasa de 2,052 chars/token en documentos tecnicos (+19,4 % sobre v2) reduce la longitud de secuencia y el coste de atencion al entrenar o hacer inferencia sobre manuales, documentacion de API y articulos cientificos.
- Preprocesamiento de modelos japoneses de nueva generacion: el vocabulario de 72.000 piezas con 515 caracteres JIS X 0213 incluidos encaja con arquitecturas de 7-13 B, donde el coste de embeddings es manejable y se evitan fragmentaciones innecesarias.
- Digitalizacion de textos clasicos con OCR: la tasa de 1,679 chars/token (+11,3 % sobre v2) en `古典籍 OCR` reduce el numero de tokens respecto a v2 y v1 (1,508 y 1,596), util en pipelines de preservacion documental.
- Indice y busqueda lexica: la mejora de +18,4 % en `lexical_ja` (2,441 chars/token) favorece tareas de retrieval, coincidencia de entidades y BUSQUEDA de nombres propios con caracteres poco frecuentes.
- Entrenamiento reproducible con verificacion de integridad: el SHA-256 publicado de `tokenizer.model` y los archivos auxiliares (`special_tokens.json`, `required_chars.txt`) permiten fijar el artefacto como dependencia determinista en scripts de entrenamiento.
- Serializacion reversible de datos: pipelines que deben devolver el texto exacto al usuario (por ejemplo, transcripcion de documentos o anotacion linguistica) pueden usar el adaptador `escape-e000-v2` sin perdida, con cero fallos reportados por el autor en sus conjuntos de evaluacion.
- Investigacion en compresion y vocabulario: la tabla comparativa v1/v2/V3 sobre cinco dominios sirve como punto de partida para estudiar el equilibrio entre narrativa web y texto tecnico en tokenizadores japoneses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el artefacto es un tokenizador, no un modelo generativo. El autor si publica una comparativa de tasa de compresion:

| Conjunto de datos | v1 (chars/token) | v2 (chars/token) | V3 (chars/token) | V3 vs v2 |
|---|---:|---:|---:|---:|
| Datos retenidos de v2 (web novel, mayoritariamente) | 2,543 | 2,653 | 2,504 | -5,6 % |
| Novelas SFW | 2,630 | 2,763 | 2,587 | -6,4 % |
| Documentos tecnicos | 1,759 | 1,719 | 2,052 | +19,4 % |
| Lexico japones (`lexical_ja`) | 2,073 | 2,061 | 2,441 | +18,4 % |
| OCR de libros clasicos | 1,596 | 1,508 | 1,679 | +11,3 % |

Cifra adicional reportada por el autor: cero fallos de ida y vuelta en la evaluacion con `ReversibleSentencePieceAdapter`.

## Requisitos de hardware

- VRAM para inferencia: no disponible; un tokenizador SentencePiece de 72.000 piezas ronda unos pocos MB y no requiere GPU.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta tipicamente en CPU.
- Uso en GPU de consumo: no aplica (el artefacto cabe en RAM de cualquier maquina).
- Opciones de despliegue: libreria `sentencepiece` (referenciada por el campo `library_name`), con el adaptador `tokenizer_adapters.py` para el modo reversible. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Caracteristica | j72-tokenizer-v3 | j-llm/j72-tokenizer-v2 | j-llm/j72-tokenizer (v1) | j-llm/j72-tokenizer-v3 |
|---|---|---:|---:|---:|
| Tipo | SentencePiece Unigram, 72k | SentencePiece Unigram, 72k | SentencePiece Unigram, 72k | no disponible |
| Corpus de entrenamiento | ~97 M caracteres (66 % novelas web) | ~97 M caracteres (87 % novelas web) | no disponible | no disponible |
| Documentos tecnicos (chars/token) | 2,052 | 1,719 | 1,759 | no disponible |
| Lexico `lexical_ja` | 2,441 | 2,061 | 2,073 | no disponible |
| OCR de clasicos | 1,679 | 1,508 | 1,596 | no disponible |
| Novelas SFW | 2,587 | 2,763 | 2,630 | no disponible |
| Reversibilidad | `escape-e000-v2`, 0 fallos | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |

No se proporcionan datos de otros tokenizadores japoneses de terceros (por ejemplo, vocabularios tipo 32k/64k de modelos japoneses populares), por lo que no es posible una comparativa cruzada fuera de la propia familia.

## Limitaciones y advertencias

- La tasa de compresion empeora en narrativa web y novelas SFW (-5,6 % y -6,4 % frente a v2); no es la mejor opcion si el dominio principal es ficcion.
- Solo cubre japones (`ja`); otros idiomas dependen del byte fallback y producen secuencias largas y poco eficientes.
- El corpus de entrenamiento no se distribuye y su composicion solo se conoce de forma agregada (66 % novelas web), por lo que no se puede auditar completamente la procedencia de los datos.
- No hay informacion publicada sobre sesgos, alucinacion o comportamiento en dominios especificos; al ser un tokenizador, el riesgo de alucinacion no aplica directamente, pero la calidad de la tokenizacion condiciona al modelo que lo use.
- El adaptador de reversibilidad (`tokenizer_adapters.py`) no forma parte del formato estandar SentencePiece: cualquier pipeline debe integrarlo explicitamente o perdera la propiedad de reconstruccion exacta.
- Los tokens reservados (80) y los tokens especiales fijados (`<unk>=0`, `<s>=1`, `</s>=2`, `<pad>=3`) deben respetarse al construir el modelo consumidor; cambiarlos rompe la compatibilidad con el artefacto.
- El proyecto se presenta como de investigacion y experimental (el autor lo describe asi en la model card); no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- No se indica soporte en herramientas estandar de inferencia (llama.cpp, vLLM, TGI); la integracion requiere cargar `tokenizer.model` con SentencePiece.
- Uso comercial: la licencia Apache 2.0 lo permite, pero debe verificarse la situacion legal del corpus de entrenamiento, no distribuido y con proporcion relevante de novelas web.

## Enlaces

- Hugging Face: https://huggingface.co/eightman999/j72-tokenizer-v3
- Informe comparativo de tokenizadores (junto, publicacion del autor): https://eightman999.com/jtok-v5-report-20261226/tokenizers.html
- Referencias de la familia anteriores citadas en la model card: `j-llm/j72-tokenizer` (v1) y `j-llm/j72-tokenizer-v2` (v2), sin URL directa en la informacion disponible.
- Archivos auxiliares en el repositorio: `REPORT.md`, `eval_72k_R3t1.txt`, `special_tokens.json`, `required_chars.txt`, `tokenizer_adapters.py` (enlaces directos no disponibles en la informacion proporcionada).
