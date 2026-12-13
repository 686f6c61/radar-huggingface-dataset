# cstr/camel-morph-msa-v1.0

## Resumen

Camel Morph MSA v1.0 (CrispEmbed bundle) es un paquete de datos, no un modelo de lenguaje. Redistribuye la base de datos morfologica ALMOR del analizador Camel Morph MSA v1.0, desarrollado por el laboratorio CAMeL de la Universidad de Nueva York en Abu Dabi (NYUAD) y publicado en LREC-COLING 2024. El repositorio lo mantiene el usuario cstr y sirve como dependencia de datos para el port nativo en C de `camel_tools` que ofrece CrispEmbed (`crispembed_ar_morph_*`), bajo licencia MIT. El contenido del repo son ficheros de base de datos y un binario mapeable en memoria; no incluye codigo ni pesos neuronales.

El recurso resuelve un problema concreto de ingenieria: permitir que aplicaciones que enlazan contra la ABI C de CrispEmbed realicen analisis morfologico del arabe estandar moderno (MSA) sin depender del stack Python de `camel_tools`. Para ello empaqueta la base ALMOR en tres variantes autocontenidas (`full/`, `noprob/` y `proofing-bin/`), cada una con un `manifest.json` que fija tamano y SHA-256 de cada fichero y registra la procedencia upstream (repositorio, commit y ruta exactos).

Su relevancia es de nicho pero clara: el analizador Camel Morph MSA cubre lexico, morfologia y etiquetado POS del arabe, y esta redistribucion facilita su integracion en pipelines de correccion ortografica, lematizacion y anotacion morfologica en entornos nativos. El repo ocupa 0,2 GB y no publica pipeline, metadatos de entrenamiento neuronal ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (base de datos morfologica ALMOR, no red neuronal) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica (formatos de datos: `.db` SQLite y `.cmorph` binario mapeable en memoria) |
| Idiomas soportados | arabe (ar), concretamente arabe estandar moderno (MSA) |
| Licencia | cc-by-4.0 (obra original de NYUAD; el port de codigo de CrispEmbed es MIT) |
| Formato de pesos | no aplica; artefactos: `camel_morph_msa_v1.0.db`, `camel_morph_msa_v1.0.noprob.db`, `camel_morph_msa_v1.0.proofing.cmorph`, `manifest.json` |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento en el sentido habitual. El recurso es una base de datos lexica y morfologica: la base ALMOR de Camel Morph MSA, sembrada a partir de CALIMA-Star/SAMA y reelaborada manualmente segun el paper de LREC-COLING 2024. La herramienta `db_maker.py` de camel_morph genera los campos `lex_logprob` y `pos_lex_logprob` a partir de probabilidades logaritmicas estimadas sobre el split de entrenamiento del Penn Arabic Treebank; el campo `pos_logprob` esta declarado pero no contiene valores.

El bundle ofrece tres variantes. `full/` contiene el `.db` byte a byte identico al release upstream (SHA-256 `110e03baa282874062d076e23d9671e985b6f76520b891d58cba4e55de0b8f60`, commit `aaa39653c2a53ebacf087f0b98e7f7cfb55cca81`). `noprob/` elimina los valores derivados del treebank para quien prefiera estadisticas no condicionadas por ese corpus; camel_tools devuelve la constante -99.0 en esos campos, de modo que el ranking por verosimilitud recae en sus criterios de desempate. `proofing-bin/` es la variante noprob convertida al formato binario mapeable de CrispEmbed, reducida a los rasgos que usa la correccion: diac, lex, root, pos, prc3, prc2, prc1, prc1.5, prc0, per, asp, vox, mod, form_gen, gen, form_num, num, stt, cas, enc0, enc1, enc2, rat y source.

## Capacidades

- Analisis morfologico del arabe estandar moderno: descomposicion en lexema, raiz, patron y afijos (procliticos prc3/prc2/prc1/prc1.5/prc0 y encliticos enc0/enc1/enc2).
- Etiquetado gramatical: POS, persona, aspecto, voz, modo, genero, numero, caso, estado y racionalidad.
- Generacion de formas: campo `form_gen` y `form_num` para producir variantes flexivas.
- Lematizacion y obtencion de raiz a partir de formas superficiales.
- Diacritizacion: campo `diac` para formas con vocalizacion.
- Soporte de correccion ortografica (proofing) mediante el binario reducido `proofing-bin/`.
- Ranking de analisis por verosimilitud cuando estan presentes `lex_logprob` y `pos_lex_logprob` (variante `full/`).
- Integracion nativa via ABI C de CrispEmbed (`crispembed_ar_morph_*`), sin dependencia de Python.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Correccion ortografica en arabe: cargar `proofing-bin/camel_morph_msa_v1.0.proofing.cmorph` mapeado en memoria y consultar los rasgos reducidos para detectar y proponer correcciones de palabras fuera de lexico en editores o procesadores de texto.
- Lematizacion en motores de busqueda: normalizar terminos a su lexema y raiz antes de indexar, de modo que variantes flexivas del MSA colapsen en la misma entrada.
- Anotacion morfologica de corpus: procesar textos arabes y enriquecer cada token con POS, caso, aspecto y afijos para tareas de linguistica computacional o entrenamiento de taggers.
- Analisis sintactico downstream: proporcionar la salida morfologica (POS y rasgos) que alimenta parsers y sistemas de extraccion de informacion en arabe.
- Ensenanza de arabe asistida por ordenador: mostrar la descomposicion en raiz, patron y afijos de una forma verbal o nominal para herramientas de aprendizaje.
- Procesamiento de texto en aplicaciones nativas: integrar el analizador en servicios escritos en C, Rust o Go a traves de la ABI de CrispEmbed, evitando el runtime de Python en produccion.
- Normalizacion previa a TTS o ASR en arabe: resolver ambiguedades de diacritizacion y forma antes de la sintesis o el reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, cobertura lexica ni comparativas cuantitativas con otros analizadores.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia neuronal. El recurso es CPU-only.
- Almacenamiento: el repo completo ocupa 0,2 GB; cada variante es autocontenida y puede desplegarse por separado.
- Memoria RAM: el binario `proofing-bin/` esta disenado para mapearse en memoria, por lo que el consumo efectivo depende de las paginas consultadas; la variante `.db` requiere acceso a SQLite.
- GPU: no se necesita ninguna GPU (ni A100, ni H100, ni RTX 4090).
- Cabe en cualquier equipo consumer, incluidos sistemas embebidos y contenedores ligeros.
- Despliegue: enlace contra la ABI C de CrispEmbed (`crispembed_ar_morph_*`) o uso de la base con `camel_tools` en Python; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Recurso | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Camel Morph MSA v1.0 (CrispEmbed bundle) | Base de datos morfologica ALMOR | ar (MSA) | cc-by-4.0 (datos), MIT (port) | `.db`, `.cmorph` | Redistribucion con manifiestos SHA-256; variante noprob y binario proofing |
| Camel Morph MSA v1.0 upstream (CAMeL-Lab) | Base de datos morfologica ALMOR | ar (MSA) | cc-by-4.0 | `.db` | Fuente original del bundle; requiere `camel_tools` |
| CALIMA-Star / SAMA | Lexico morfologico | ar | no disponible | no disponible | Origen del sembrado del lexico segun el paper |

No se dispone de datos de rendimiento comparativo entre estos recursos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni soporta tool calling; cualquier expectativa en ese sentido es un error de uso.
- Cobertura limitada al arabe estandar moderno (MSA); no cubre dialectos arabes ni otras lenguas.
- La variante `noprob/` elimina las probabilidades derivadas del Penn Arabic Treebank; camel_tools devuelve -99.0 en esos campos y el ranking cae en los criterios de desempate, lo que puede degradar la seleccion del analisis mas probable.
- La variante `proofing-bin/` esta reducida a los rasgos que usa la correccion ortografica; no sirve para analisis morfologico completo.
- El lexico sembrado desde CALIMA-Star/SAMA y reelaborado a mano puede presentar sesgos de cobertura hacia el dominio del treebank de origen.
- Riesgo de alucinacion: no aplica a un recurso deterministico, pero si puede producir analisis incompletos o vacios para formas fuera de lexico o no vocalizadas.
- Licencia CC BY 4.0: permite uso comercial con atribucion a NYUAD y a la publicacion de LREC-COLING 2024; es obligatorio citar. El codigo del port de CrispEmbed es MIT, pero el bundle no incluye codigo.
- El repositorio no declara pipeline ni metadatos de evaluacion; conviene verificar la integridad de los ficheros contra `manifest.json` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/camel-morph-msa-v1.0
- Repositorio upstream Camel Morph: https://github.com/CAMeL-Lab/camel_morph
- Herramientas camel_tools: https://github.com/CAMeL-Lab/camel_tools
- Paper LREC-COLING 2024: https://aclanthology.org/2024.lrec-main.240
- NYU Abu Dhabi: https://nyuad.nyu.edu
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
