# maplemagilabs/Mimir-tokenizer-v1

## Resumen

Mimir-tokenizer-v1 es un tokenizador BPE de dos etapas (formato propio `4.0-superbpe`) publicado por maplemagilabs (M.A.P.L.E MAGI Labs) como componente fundacional y bloqueado del proyecto YGGDRASIL / MIMIR-1. No es un modelo de lenguaje sino un vocabulario de 49.152 tokens (42.659 merges de etapa A más 6.014 "superword merges" de etapa B) empaquetado en un fichero JSON de 2,26 MB.

Su propuesta técnica es la tokenización sin pérdidas al 100 % con alta compresión en vietnamita (Unicode NFC), inglés, matemáticas/LaTeX y código fuente. Según el informe del autor, alcanza 1,152 tokens por palabra en prosa vietnamita (4,327 caracteres/token y 5,307 bytes/token) y supera 205/205 pruebas de ida y vuelta, incluido un decodificador en streaming.

Es relevante porque los tokenizadores especializados en vietnamita con buena fertilidad son escasos en el ecosistema abierto, y porque el formato propio obliga a usar un cargador específico: `tokenizers.Tokenizer.from_file()` de Hugging Face no puede leer `mimir49k_base.json` directamente, lo que condiciona su integración en pipelines. Su licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE de dos etapas (`4.0-superbpe`): 42.659 merges de etapa A + 6.014 superword merges de etapa B |
| Parametros totales | No aplica (no es un modelo neuronal; vocabulario de 49.152 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (Unicode NFC), ingles y codigo (matematicas/LaTeX) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON propio (`mimir49k_base.json`, 2,26 MB), con SHA-256 bloqueado `1b79e6d7cf7a40a0e4e563d7dd585d92c9f2a262c439db12b892ecf91b179b24` |

## Arquitectura y entrenamiento

El tokenizador aplica un esquema BPE en dos fases: una primera etapa de 42.659 merges sobre unidades base y una segunda etapa de 6.014 merges de "superword", que unen secuencias de tokens A en tokens compuestos. El resultado es un vocabulario de 49.152 entradas optimizado para comprimir morfemas largos del vietnamita sin sacrificar la fidelidad de reconstrucción: el autor reporta 205/205 pruebas de ida y vuelta (100 %) y 5/5 en el decodificador en streaming, con casos que cubren vietnamita precompuesto y descompuesto, dígitos fuera de ASCII, emojis y formulas matematicas.

El corpus de entrenamiento se describe solo a nivel de metadatos: 38.000 documentos abiertos muestreados, desglosados en `vi_wiki` (25.000), `en_wiki` (4.000), `code_open` (5.000), `vn_chat_open` (4.000) y 400 tokens semilla de STEM/codigo. El autor declara que no se incluyo ningun dato del conjunto de evaluacion VMLU. La compresion verificada (informe `mimir49k_report.json`) es de 4,327 caracteres/token y 1,152 tokens/palabra en prosa vietnamita, 2,543 caracteres/token en Python, 1,549 en LaTeX y 1,398 en C++/JSON, medido sobre muestras muy pequenas (2 a 3 documentos en la mayoria de dominios).

## Capacidades

- Tokenizacion y detokenizacion sin perdidas de texto vietnamita en Unicode NFC, con normalizacion obligatoria previa.
- Compresion de morfemas y palabras compuestas vietnamitas mediante la capa de superword merges.
- Manejo de texto mixto ingles/vietnamita en el mismo flujo.
- Tokenizacion de codigo fuente (Python, C++, JSON) y de formulas LaTeX.
- Decodificacion en streaming verificada (5/5 pruebas).
- Soporte de caracteres fuera de ASCII, emojis y vietnamita combinado.
- Cargador Python independiente (`mimir_tokenizer.py`) con API `load`, `encode`, `decode` y `vocab_size`.
- No incluye: generacion de texto, tool calling, agentes, vision ni audio, por ser un tokenizador y no un modelo de lenguaje.

## Casos de uso

- Integracion en modelos vietnamitas desde cero: el tokenizador sirve como vocabulario base bloqueado de un LLM propio, evitando el coste en tokens de los vocabularios genericos en vietnamita (1,152 tokens/palabra).
- Preprocesado de corpus de entrenamiento: `encode` y `decode` verificados permiten validar la integridad del dataset antes de entrenar, con normalizacion NFC obligatoria.
- Reduccion de coste en inferencia con contexto largo: al comprimir a unos 4,3 caracteres/token en prosa vietnamita, se envian menos tokens por peticion y se amplia el alcance efectivo de la ventana del modelo al que se asocie.
- Tokenizacion de repositorios de codigo: las tasas medidas en Python (2,543 caracteres/token) y C++/JSON (1,398) lo hacen util en pipelines de indexacion o fine-tuning de modelos de codigo multilingues.
- Etiquetado y preprocesado de formulas LaTeX en aplicaciones cientificas o educativas en vietnamita, con reconstruccion exacta de la fuente.
- Evaluacion comparativa de tokenizadores: las metricas de fertilidad por dominio y las pruebas de ida y vuelta permiten contrastarlo con tokenizadores de terceros dentro de un benchmark propio.
- Servicios de conversacion en vietnamita: al conservar intactos emojis y texturas Unicode, adecuado para normalizar y tokenizar logs de chat reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si publica metricas de compresion, verificadas por el eje "chars/token" y por las pruebas de ida y vuelta:

| Dominio | Muestras | Round-trip | Chars / token | Bytes / token | Tokens / palabra |
|---|---:|---:|---:|---:|---:|
| Prosa vietnamita | 50 | 50/50 | 4.327 | 5.307 | 1.152 |
| QA / chat en vietnamita | 2 | 2/2 | 3.265 | 4.133 | 1.169 |
| Codigo Python | 2 | 2/2 | 2.543 | 2.543 | 2.442 |
| Matematicas LaTeX | 3 | 3/3 | 1.549 | 1.549 | 4.433 |
| C++ / JSON | 2 | 2/2 | 1.398 | 1.398 | 3.879 |

## Requisitos de hardware

- No requiere GPU: el fichero `mimir49k_base.json` ocupa 2,26 MB y se carga en memoria en CPU o GPU sin distincion.
- VRAM estimada: menos de 100 MB en cualquier dispositivo; no aplica el concepto de cuantizacion.
- Compatible con cualquier maquina capable de ejecutar Python, incluido portatil de bajo consumo.
- No se despliega en vLLM, llama.cpp, Ollama ni TGI como entidad independiente: es un componente de tokenizacion dentro de un modelo o servicio de inferencia.
- Latencia y throughput: no disponibles en la documentacion.
- Integracion: requiere `mimir_tokenizer.py`; `tokenizers.Tokenizer.from_file()` falla con el formato `4.0-superbpe`.

## Comparativa con modelos similares

| Criterio | Mimir-tokenizer-v1 | Tokenizadores BPE genericos (tipo GPT-4/Llama) | Tokenizador de referencia del ecosistema Hugging Face |
|---|---|---|---|
| Tipo | BPE en dos etapas con superwords, formato propio | BPE de una etapa | BPE parametrizable (SentencePiece/BPE) |
| Tamano de vocabulario | 49.152 | Habitualmente 100.000-128.000 | Configurable |
| Enfoque linguistico | Vietnamita NFC, ingles, codigo, LaTeX | Generico, orientado a ingles | Segun corpus |
| Compresion en vietnamita | 1,152 tokens/palabra (dato del autor) | No disponible en la informacion | No disponible en la informacion |
| Carga estandar | No (requiere cargador propio) | Si | Si |
| Licencia | Apache-2.0 | Variada | Apache-2.0 en la mayoria de componentes |
| Disponibilidad | Publicado el 2026-12-30, 0 descargas | Amplia | Amplia |

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto, no razona y no ofrece capacidades de agente.
- El formato `4.0-superbpe` impide el uso de `tokenizers.Tokenizer.from_file()`; hay que adoptar `mimir_tokenizer.py`, con el coste de portabilidad que implica.
- La normalizacion a Unicode NFC es obligatoria antes de codificar; texto en NFD puede romper la ida y vuelta.
- Las metricas de compresion se apoyan en muestras muy reducidas (2 a 3 documentos en varios dominios), por lo que no son extrapolables sin validacion propia.
- No hay benchmarks con modelos comparables ni evaluacion de sesgos; el tokenizador puede heredar sesgos del corpus de Wikipedia y chat abierto usado.
- No hay datos sobre cobertura de idiomas distintos de vietnamita e ingles: el comportamiento en otros idiomas de Europa del Este o asiaticos no se ha medido.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto llama al tokenizador "bloqueado"; conviene confirmar con el autor si "bloqueado" implica estabilidad de version o alguna restriccion de modificacion, porque el texto no lo aclara.
- Riesgo de alucinacion no aplica directamente al tokenizador, pero si los modelos entrenados con este vocabulario heredan la fertilidad heterogenea entre dominios, el coste de tokens para texto no vietnamita o no inglés puede crecer de forma no prevista.
- Sin uso documentado en produccion ni descargas al momento de publicar, lo que implica un nivel de madurez bajo.

## Enlaces

- Hugging Face: https://huggingface.co/maplemagilabs/Mimir-tokenizer-v1
- No se han encontrado en la busqueda web otros enlaces (paper, blog, repositorio de codigo o demo) ademas de la pagina de Hugging Face citada.
