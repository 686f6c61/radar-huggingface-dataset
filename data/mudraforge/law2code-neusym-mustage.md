# MudraForge/law2code-NeuSym-MuStage

## Resumen

Law2code-NeuSym-MuStage es un pipeline neuro-simbolico de compilacion de legislacion desarrollado por MudraForge, publicado en Hugging Face bajo el identificador `MudraForge/law2code-NeuSym-MuStage`. Transforma texto legal en bruto (PDF, XML, HTML o texto plano) en particiones de tokens tipadas con cobertura sin perdidas, ASTs de tipo USVM 4.0.0 y especificaciones formales en Catala (`.catala_en`), pasando por grafos de reglas interactivos.

El sistema se anuncia como "zero-regex" y "zero-Python": la ingestion de PDF y XML se hace mediante WebAssembly (Artifex `mupdf`) y los extractores simbolicos usan escaneo de caracteres en espacio de estados finitos. La etapa neural consta de seis modelos ONNX cuantizados a INT8 (153.5 MB en total) que operan en Node (`onnxruntime-node`) o en navegador (`onnxruntime-web`).

Su relevancia radica en que evita entrenar una segunda etapa neural de gran tamano: al lograr cobertura completa de tokens con marcas de puntuacion tipadas y aristas de testigo, la estructura del ingles estatutario se puede resolver con una gramatica formal determinista. El modelo declara resultados verificados sobre secciones 194C y 194Q de la Income-tax Act de 1961 con 100 % de cobertura y 0 tokens sin etiquetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa neuro-simbolico: ingestion WebAssembly (mupdf), extractores simbolicos deterministicos y seis modelos ONNX INT8 para clasificacion de tokens y estructuras |
| Parametros totales | no disponible (pesos ONNX INT8 de 153.5 MB en total entre seis ficheros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 en todos los modelos ONNX |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); manifiesto con digests SHA-256 en `models_manifest.json` |

## Arquitectura y entrenamiento

El sistema se organiza en etapas encadenadas. La etapa 0 realiza la ingestion de PDF con Artifex `mupdf` compilado a WebAssembly, usando geometria de spans (tamano de fuente, coordenadas y del cuadro delimitador, comprobaciones de rango CMap/Unicode) para extraer texto; tambien incluye descargadores para XML britanico, eCFR estadounidense, USLM y HTML. La etapa 1A aplica extractores simbolicos deterministicos sin expresiones regulares para `MONEY`, `RATE`, `COUNT`, `DATE` y `DURATION`.

Las etapas 1B, 1C y 1.5 emplean seis modelos ONNX INT8 especializados: `combo_v1_int8.onnx` (32.4 MB, especialista estructural y de escalares multi-atomo), `operand_v1_int8.onnx` (33.1 MB, extractor de operandos y subhojas de 5 tarjetas), `stage1c_closed_class_int8.onnx` (22.3 MB, verbos de accion y sintaxis de clase cerrada), `op_v1_int8.onnx` (21.9 MB, opcodes deonticos, matematicos, logicos y de anulacion), `entity_v1_int8.onnx` (21.9 MB, alcance de actores y terminos definidos) y `xref_v2_int8.onnx` (21.9 MB, referencias cruzadas legislativas y enlaces de explicacion).

Entre las innovaciones destacables figuran el `DeferredSpanPool` con red de testigos, que resuelve candidatos solapados, construye estructuras de operandos de cinco tarjetas, anade aristas anafonicas, etiqueta marcas estructurales explicitas de `PUNCT` y exige cero tokens sin etiquetar. La etapa 2 es un compilador deterministico sin componente neural que compila los spans de la capa 1 en marcos de reglas hohfeldianos, separa `operativeRuleFrames` de `definitionsSymbolTable`, emite `unresolvedExternals[]` y produce ASTs de tipo USVM 4.0.0 que despues se bajan a grafos de reglas y a Catala. No se proporciona informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Clasificacion de tokens para dominio legal en ingles (pipeline `token-classification`).
- Extraccion tipada de escalares legales: importes, tasas, recuentos, fechas y duraciones.
- Compilacion de texto legislativo en bruto en ASTs de tipo USVM 4.0.0 con separacion entre marcos de reglas operativas y tabla de simbolos de definiciones.
- Generacion de especificaciones formales en Literate Catala (`.catala_en`).
- Generacion de grafos de reglas interactivos a partir de los AST.
- Deteccion y clasificacion de estructuras deonticas (obligaciones, excepciones, provisiones `Provided that` como anulaciones).
- Gestion de referencias cruzadas legislativas, con esqueletos `unresolvedExternals[]` cuando se enlaza a otra norma (por ejemplo, la seccion 44AE).
- Enlaces de explicacion y definiciones inline mediante patrones como `means` o `includes`.
- Verificacion de politica con la restriccion `isAuthorizedToDisburse: false`.
- Capacidad de ejecucion en navegador y en Node, sin Python ni expresiones regulares en `src/`.
- No se declara soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Normalizacion de legislacion fiscal: ingerir secciones de la Income-tax Act desde PDF o XML del boletin oficial, limpiando plantillas de gaceta y notas a pie de encomienda, y obtener ASTs verificables con cobertura completa de tokens.
- Generacion de especificaciones ejecutables en Catala a partir de textos normativos, para auditoria formal de reglas de calculo de datos fiscales.
- Construccion de grafos de reglas interactivos para explorar condiciones, excepciones y provisiones de un articulo legal en una herramienta de analisis.
- Analisis de cumplimiento en finanzas corporativas y derecho mercantil: clasificar deberes, exenciones y anulaciones de una norma y verificar que no se autoriza el desembolso (`isAuthorizedToDisburse: false`).
- Auditoria de referencias cruzadas: detectar enlaces entre secciones, marcar esqueletos externos cuando falta la norma referenciada y mantener una tabla de simbolos de definiciones separada de las reglas operativas.
- Procesamiento en cliente sin servidor: usar los modelos ONNX INT8 en el navegador mediante `onnxruntime-web` para previsualizar la particion typeada de un documento legal sin enviar el texto a terceros.
- Integracion en pipelines de publicacion normativa: exponer el compilador determinista como paso de verificacion con sumas SHA-256 pinneadas en `models_manifest.json` y comprobaciones de cobertura de tokens.

## Benchmarks y rendimiento

Los resultados publicados en la model card son verificaciones de cobertura de tokens sobre estatuos concretos, no benchmarks generales de NLP:

| Estatuto | Modo | Tokens cubiertos | Sin etiquetar | Marcos operativos | Definiciones | XREF externas | AST valido |
|---|---|---:|---:|---:|---:|---:|---|
| Income-tax Act, 1961 — seccion 194C | Bare act completo | 1.134 / 1.134 (100 %) | 0 | 11 | 4 | 4 | true |
| Income-tax Act, 1961 — seccion 194Q | Cold zero-edit | 426 / 426 (100 %) | 0 | no disponible | no disponible | no disponible | no disponible |

La entrada correspondiente a la seccion 194Q aparece truncada en la informacion disponible (solo se confirman los 426/426 tokens y 0 sin etiquetar). No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el conjunto de pesos ONNX INT8 suma 153.5 MB, lo que sugiere requisitos de memoria muy reducidos, aunque no se especifica el pico de memoria durante la ejecucion.
- Ejecucion en CPU: declarada en Node via `onnxruntime-node` y en navegador via `onnxruntime-web`.
- GPU recomendadas: no disponible; por el tamano de los pesos, no se requiere GPU dedicada para el conjunto de modelos, aunque los fetchers y el parseo de PDF en WebAssembly consumen CPU y memoria del proceso.
- Compatibilidad con GPU de consumo: no se especifica, pero la huella de pesos es compatible con cualquier equipo con 200 MB libres de memoria para los modelos.
- Opciones de despliegue: Node.js con `onnxruntime-node`, navegador con `onnxruntime-web`, y el servicio interactivo alojado en Hugging Face Spaces `yamero999/law2code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MudraForge/law2code-NeuSym-MuStage | Pipeline neuro-simbolico ONNX INT8 | 153.5 MB de pesos ONNX | no disponible | 100 % cobertura en las secciones 194C y 194Q verificadas | Apache 2.0 | Hugging Face y Space `yamero999/law2code` |
| Modelos de `token-classification` juridicos generalistas | Transformer fine-tuned | no disponible | no disponible | no disponible | variable | no disponible |
| Stacks de legal NLP con etapa 2 neural | Transformer multi-etapa | millones de parametros en etapa 2 | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos publicados de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay soporte multilingue declarado.
- Restringido a derecho mercantil y financiero corporativo, con cobertura verificada unicamente en dos secciones de la Income-tax Act de 1961.
- El validador oficial de AST sin perdidas de USVM 4.0.0, el enlazador OKF y el verificador de politicas de tres puertas aun no se han publicado en el repositorio oficial `@mudraforge/statutory`; los compiladores de `src/compilers/` operan como consumidores independientes sin dependencias externas.
- No se proporciona informacion sobre sesgos, tasa de alucinacion ni evaluacion fuera de las estatutos citados.
- El uso comercial esta permitido por la licencia Apache 2.0, aunque no se documentan condiciones adicionales de la parte autora.
- La entrada de la seccion 194Q esta incompleta en la model card, por lo que los resultados de esa verificacion no se pueden reproducir por completo con los datos disponibles.
- No se detallan datos de entrenamiento, composicion de dataset ni proceso de validacion externa, lo que limita la confianza fuera de los casos verificados.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage
- Space interactivo: https://huggingface.co/spaces/yamero999/law2code
- Repositorio USVM (mencionado en la model card, no publicado): `@mudraforge/statutory`
