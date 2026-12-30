# maplemagilabsvietnam/Mimir-tokenizer-v1

## Resumen
Mimir-tokenizer-v1 es un tokenizador BPE de tipo SuperBPE con un vocabulario de 49.152 tokens, desarrollado por M.A.P.L.E MAGI Labs dentro de los proyectos YGGDRASIL y MIMIR-1. No es un modelo de lenguaje, sino el componente de tokenizacion pensado para modelos que trabajen con vietnamita, ingles, matematicas/LaTeX y codigo fuente. Su artefacto principal es un unico JSON de 2,26 MB (`mimir49k_base.json`) publicado bajo licencia Apache-2.0, sin restricciones de acceso.

El problema que aborda es la fragmentacion excesiva del vietnamita en tokenizadores multilingues genericos: los diacriticos y las silabas se parten en varios subtokens, lo que alarga las secuencias, incrementa el coste de entrenamiento y reduce la longitud efectiva del contexto y la memoria de la cache KV. Mimir-tokenizer-v1 logra 1,152 tokens por palabra (4,327 caracteres/token, 5,307 bytes/token) en prosa vietnamita, con una decodificacion sin perdidas verificada en 205 de 205 casos, incluidos texto NFC y NFD, digitos no ASCII, emojis y simbolos matematicos.

Su relevancia actual radica en que ofrece una alternativa compacta (49K de vocabulario frente a los 150K-200K de los tokenizadores multilingues al uso) con mejor compresion en vietnamita que los tokenizadores nativos vietnamitas comparados, a costa de un rendimiento peor en codigo y LaTeX. La version analizada se publico el 30 de diciembre de 2026 y registra 0 descargas y 1 like en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE en dos etapas (SuperBPE, formato `4.0-superbpe`): 42.659 fusiones base y 6.014 fusiones de superpalabra |
| Parametros totales | No aplica (tokenizador; vocabulario de 49.152 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | vietnamita (`vi`), ingles (`en`) y codigo fuente; incluye matematicas/LaTeX en el entrenamiento |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON propio (`mimir49k_base.json`, 2,26 MB) consumido por `mimir_tokenizer.py`; no es compatible con `tokenizers.Tokenizer.from_file()` |

Otras especificaciones: `split_digits=True` (separacion de digitos), comprobacion estricta de errores (los IDs desconocidos lanzan una excepcion durante la decodificacion), decodificador en streaming validado en 5 de 5 pruebas y suma SHA-256 del artefacto `1b79e6d7cf7a40a0e4e563d7dd585d92c9f2a262c439db12b892ecf91b179b24`.

## Arquitectura y entrenamiento
El tokenizador sigue un esquema SuperBPE en dos fases: una primera etapa de 42.659 fusiones BPE clasicas sobre caracteres y una segunda de 6.014 fusiones que permiten unir secuencias de palabras completas (superpalabras). El flag `split_digits=True` separa cada digito para no degradar el razonamiento numerico, y la normalizacion recomendada es Unicode NFC antes de codificar, aunque la decodificacion es sin perdidas tambien con entradas NFD. El formato `4.0-superbpe` requiere el cargador propio incluido en el repositorio (`mimir_tokenizer.py`).

Los datos de entrenamiento son 38.000 documentos abiertos muestreados: 25.000 de Wikipedia en vietnamita (`vi_wiki`), 4.000 de Wikipedia en ingles (`en_wiki`), 5.000 de codigo abierto (`code_open`) y 4.000 de conversaciones abiertas en vietnamita (`vn_chat_open`), mas 400 tokens semilla de STEM y codigo. Segun la model card, no se incluyeron datos de evaluacion de benchmarks como VMLU. No se documenta el uso de tecnicas de ajuste por preferencias (RLHF/DPO), algo logicamente inaplicable a un tokenizador.

## Capacidades
- Tokenizacion y detokenizacion sin perdidas en vietnamita compuesto y descompuesto (NFC y NFD), digitos no ASCII, emojis y simbolos matematicos: 205 de 205 pruebas superadas.
- Decodificacion en streaming, validada en 5 de 5 pruebas.
- Compresion optimizada para prosa vietnamita: 1,152 tokens por palabra y 4,327 caracteres por token en el conjunto de evaluacion.
- Cobertura de ingles, codigo Python, C++, JSON y LaTeX matematico, con rendimiento desigual entre dominios.
- Separacion de digitos individuales (`split_digits=True`) para preservar la exactitud en aritmetica y tareas numericas.
- Comprobacion estricta de tokens desconocidos: el decodificador lanza una excepcion en lugar de emitir caracteres de reemplazo.
- No dispone de capacidades de generacion de texto, razonamiento, vision, audio, tool calling ni agentes: es exclusivamente un componente de tokenizacion.

## Casos de uso
- Preentrenamiento de modelos de lenguaje en vietnamita: usar Mimir-tokenizer-v1 como tokenizador de un LLM nuevo reduce entre un 31,5 % y un 34,5 % el numero de tokens de prosa vietnamita frente a los tokenizadores nativos comparados, lo que rebaja directamente el coste de computo y los tokens de entrenamiento vistos por epoch.
- Fine-tuning de modelos existentes sobre corpus vietnamitas: al reducir la longitud de las secuencias en aproximadamente un tercio, caben documentos mas largos en la misma ventana de contexto y se reduce el uso de memoria de la cache KV durante la inferencia.
- Sistemas de busqueda semantica y recuperacion sobre documentos vietnamitas: la menor fragmentacion de diacriticos y silabas mejora la densidad de informacion por vector y reduce los costes de indexacion.
- Analisis de textos legales o administrativos en vietnamita: documentos largos que requieren exactitud literal pueden usar la decodificacion sin perdidas para conservar acentos, cifras y simbolos tras el proceso de ida y vuelta.
- Procesado de corpus mixtos vietnamita-ingles con fragmentos de codigo: los modelos altamente multilingues (vocabularios de 150K-200K) desperdician probabilidad en lenguas no usadas; un vocabulario de 49.152 tokens concentra la capacidad en los idiomas y dominios realmente presentes.
- Evaluacion comparativa de tokenizadores en nuevos corpus: el repositorio incluye `benchmark_tokenizers.py` y los resultados de 13 tokenizadores sobre 40 items, lo que sirve de plantilla reutilizable para medir la compresion de cualquier tokenizador candidato en un dominio concreto.
- Sanitizacion y validacion de pipelines de tokenizacion: la excepcion explicita ante IDs desconocidos y la comprobacion de integridad SHA-256 facilitan detectar desajustes entre el tokenizador y los pesos del modelo en produccion.

## Benchmarks y rendimiento
La model card publica un benchmark comparativo de 13 tokenizadores sobre 40 items, con tokens por parrafo (menor es mejor):

| Puesto | Tokenizador | Grupo | Vocab | vi_prose | en_prose | math_latex | code_json | Media | Stress |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `tiktoken/o200k_base` | general | 200.019 | 61,10 | 31,40 | 49,70 | 53,00 | 48,80 | 2/2 |
| 2 | `PaxiAI/vi-48k` | vi nativo | 48.000 | 53,40 | 35,50 | 48,70 | 59,40 | 49,25 | 1/2 |
| 3 | `Qwen3-0.6B` | multilingue | 151.669 | 59,40 | 31,60 | 50,90 | 56,30 | 49,55 | 1/2 |
| 4 | `Qwen2.5-0.5B` | multilingue | 151.665 | 59,40 | 31,60 | 50,90 | 56,30 | 49,55 | 1/2 |
| 5 | `SeaLLMs-v3-1.5B` | SEA | 151.646 | 59,40 | 31,60 | 50,90 | 56,30 | 49,55 | 1/2 |
| 6 | `vilm/vinallama-7b` | vi nativo | 46.305 | 55,60 | 40,60 | 45,10 | 59,70 | 50,25 | 0/2 |
| 7 | `Mimir-tokenizer-v1` | vi+en+codigo | 49.152 | 36,40 | 36,10 | 53,90 | 77,20 | 50,90 | 2/2 |
| 8 | `NlpHUST/gpt2-vi` | vi nativo | 50.258 | 53,10 | 54,00 | 46,30 | 65,90 | 54,83 | 2/2 |
| 9 | `VietAI/gpt-neo-vi` | vi nativo | 60.000 | 53,30 | 55,20 | 48,40 | 69,10 | 56,50 | 0/2 |
| 10 | `VietAI/vit5-base` | vi nativo | 36.096 | 54,40 | 63,30 | 56,40 | 78,20 | 63,08 | 0/2 |
| 11 | `tiktoken/cl100k_base` | general | 100.277 | 111,00 | 31,60 | 59,30 | 52,90 | 63,70 | 2/2 |
| 12 | `SmolLM2-360M` | general 49K | 49.152 | 173,80 | 31,70 | 78,70 | 62,90 | 86,78 | 2/2 |
| 13 | `tiktoken/gpt2` | general | 50.257 | 203,90 | 33,00 | 82,00 | 66,00 | 96,22 | 2/2 |

Mimir-tokenizer-v1 ocupa el puesto 1 en prosa vietnamita: 36,40 ± 3,07 tokens por parrafo (0,732 tokens/palabra) y gana en 10 de 10 parrafos, con entre un 31,5 % y un 34,5 % menos tokens que los tokenizadores nativos vietnamitas mas cercanos. En la media global queda septimo (50,90), penalizado por `code_json` (77,20) y `math_latex` (53,90), que la propia model card reconoce como objetivo de mejora para la version 2.

Tabla de compresion del propio tokenizador (`mimir49k_report.json`):

| Dominio | Muestras | Ida y vuelta | Caracteres/token | Bytes/token | Tokens/palabra |
|---|---:|---:|---:|---:|---:|
| Prosa vietnamita | 50 | 50/50 | 4,327 | 5,307 | 1,152 |
| QA / chat vietnamita | 2 | 2/2 | 3,265 | 4,133 | 1,169 |
| Codigo Python | 2 | 2/2 | 2,543 | 2,543 | 2,442 |
| LaTeX matematico | 3 | 3/3 | 1,549 | 1,549 | 4,433 |
| C++ / JSON | 2 | 2/2 | 1,398 | 1,398 | 3,879 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el artefacto es un tokenizador y no un modelo capacitado.

## Requisitos de hardware
- VRAM para inferencia: no aplica como modelo; el artefacto ocupa 2,26 MB en disco y se carga en memoria de CPU. En un entrenamiento o inferencia de un LLM que lo use, el ahorro de memoria se produce en la cache KV, al reducirse aproximadamente un tercio la longitud de las secuencias en vietnamita.
- GPU recomendadas: no aplica al tokenizador en si; el impacto en GPU depende del LLM que lo adopte.
- Cabe en cualquier equipo: es un fichero JSON de 2,26 MB, indiferente al hardware.
- Opciones de despliegue: cargador propio `mimir_tokenizer.py` incluido en el repositorio (`MimirTokenizer.load(Path("mimir49k_base.json"))`); no es compatible con `tokenizers.Tokenizer.from_file()`, vLLM, llama.cpp, Ollama ni TGI sin una conversion previa del formato `4.0-superbpe`.
- Latencia y throughput: no disponibles. Se valida el codigo de ejemplo con `verify_tokenizer.py` y el benchmark se reproduce con `python3 benchmark_tokenizers.py`.

## Comparativa con modelos similares

| Tokenizador | Vocab | Licencia | Enfoque | vi_prose (tokens/parrafo) | Media global | Comentarios |
|---|---:|---|---|---:|---:|---|
| Mimir-tokenizer-v1 | 49.152 | Apache-2.0 | vietnamita + ingles + codigo | 36,40 | 50,90 | Mejor en vietnamita; peor en codigo y LaTeX; formato propio |
| PaxiAI/vi-48k | 48.000 | no disponible | vietnamita nativo | 53,40 | 49,25 | Segunda posicion en vietnamita; stress 1/2 |
| NlpHUST/gpt2-vi | 50.258 | no disponible | vietnamita nativo | 53,10 | 54,83 | Peor en ingles (54,00) y codigo (65,90) |
| tiktoken/o200k_base | 200.019 | MIT (segun proyecto tiktoken) | general | 61,10 | 48,80 | Mejor media global y mejor en ingles; 4 veces mas vocabulario |
| Qwen3-0.6B | 151.669 | no disponible en esta ficha | multilingue | 59,40 | 49,55 | Buen equilibrio en ingles y codigo, mas vocabulario |
| vilm/vinallama-7b | 46.305 | no disponible | vietnamita nativo | 55,60 | 50,25 | Mejor en math_latex (45,10) pero falla las pruebas de stress (0/2) |

## Limitaciones y advertencias
- En `code_json` (77,20 tokens/parrafo) y `math_latex` (53,90) rinde peor que `tiktoken/o200k_base` y los tokenizadores de Qwen; la propia model card lo atribuye a `split_digits=True` y a una menor asignacion de tokens para codigo. Si el dominio principal es programacion o matematicas, no es la opcion recomendada.
- El formato `4.0-superbpe` no lo carga la libreria `tokenizers` estandar ni los servidores de inferencia habituales; integrarlo requiere el cargador propio o una conversion de formato.
- La compresion se mide sobre muestras pequenas (50 documentos de prosa vietnamita, 2 de QA, 2 de Python, 3 de LaTeX y 2 de C++/JSON), y el benchmark comparativo usa 40 items; los resultados tienen menos solidez estadistica que evaluaciones a gran escala.
- Las pruebas de ida y vuelta en NFD son sin perdidas, pero la compresion optima exige normalizar a NFC antes de codificar; pasar texto NFD sin normalizar puede degradar el numero de tokens.
- No se documentan sesgos conocidos ni riesgo de alucinacion, al no generar texto. No se detalla la composicion exacta de `vn_chat_open` ni el idioma o licencia de origen de los documentos de codigo.
- El repositorio tiene 0 descargas y 1 like, y la ficha se creo el 30 de diciembre de 2026; no hay evidencia de adopcion ni de mantenimiento a largo plazo.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, empty en el repositorio no consta una conversion oficial a formatos aceptados por frameworks de entrenamiento (por ejemplo, `tokenizer.json` de Hugging Face `tokenizers`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/maplemagilabsvietnam/Mimir-tokenizer-v1
- Benchmark comparativo detallado (`BENCHMARK.md`) y `benchmark_results.json`: en el propio repositorio de Hugging Face
- Script de tokenizacion (`mimir_tokenizer.py`), verificacion (`verify_tokenizer.py`) y reproduccion del benchmark (`benchmark_tokenizers.py`): en el propio repositorio de Hugging Face
- Artifact del tokenizador: `mimir49k_base.json` (SHA-256 `1b79e6d7cf7a40a0e4e563d7dd585d92c9f2a262c439db12b892ecf91b179b24`), en el propio repositorio de Hugging Face
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales.
