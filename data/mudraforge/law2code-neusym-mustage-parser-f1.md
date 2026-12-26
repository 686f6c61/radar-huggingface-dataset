# MudraForge/law2code-NeuSym-MuStage-Parser-F1

## Resumen

MudraForge NeuSym MuStage Parser F1 (`MudraForge/law2code-NeuSym-MuStage-Parser-F1`) es un componente de etiquetado de tokens (token-classification) perteneciente a una pipeline neuro-simbolica de compilacion de legislacion estatutaria desarrollada por MudraForge. El sistema convierte texto legal en bruto (PDF, XML, HTML o texto plano) en particiones tipadas de tokens sin perdida, ASTs sin perdida de USVM 4.0.0, grafos de reglas interactivos y especificaciones en Catala (`.catala_en`).

La caracteristica diferencial declarada por el autor es la ausencia total de expresiones regulares y de Python en la pipeline: los extractores simbolicos de importes, tasas, conteos, fechas y duraciones usan escaneo de caracteres por automatas finitos, y la ingesta de PDF se realiza con WebAssembly (Artifex `mupdf`). El checkpoint publico es un modelo ONNX cuantizado a INT8, uno de los seis modelos neuronales especializados (153,5 MB en total) que cubren etapas 1B, 1C y 1.5 de la pipeline.

El modelo esta orientado a dominios concretos: derecho societario y financiero y derecho mercantil en ingles. Su relevancia radica en que, segun el autor, al conseguir cobertura del 100% de tokens (0 tokens sin etiquetar), la fase 2 de compilacion puede ser determinista y no requiere un modelo neural adicional para clasificar clausulas, condiciones o excepciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint ONNX de token-classification; la model card no detalla la arquitectura interna de la red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (modelos cuantizados a INT8 en formato ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (weights `.onnx`; el repositorio ocupa 0,2 GB) |

## Arquitectura y entrenamiento

El modelo forma parte de una pipeline de multiples etapas documentada asi por el autor: Stage 0 de ingesta (WASM con `mupdf`, fetchers de XML del Reino Unido, eCFR de EE. UU., USLM y HTML), Stage 1A simbolica determinista (extraccion de `MONEY`, `RATE`, `COUNT`, `DATE`, `DURATION` mediante escaneo de caracteres sin regex), Stage 1B/1C/1.5 compuesta por seis modelos ONNX INT8, un `DeferredSpanPool` con `operand_cards.js` y `witness_lattice.js` para resolver solapamientos y construir estructuras de operandos de 5 cartas, y un Stage 2 de compilacion determinista sin componente neural que emite ASTs de USVM 4.0.0.

Los seis checkpoints ONNX listados en la model card, que suman 153,5 MB, son: `combo_v1_int8.onnx` (32,4 MB, especialista estructural y escalar multi-atomo), `operand_v1_int8.onnx` (33,1 MB, extractor de operandos y sub-hojas de 5 cartas), `stage1c_closed_class_int8.onnx` (22,3 MB, verbos de accion y sintaxis de clase cerrada), `op_v1_int8.onnx` (21,9 MB, opcodes deonticos, matematicos, logicos y de override), `entity_v1_int8.onnx` (21,9 MB, actor scope y terminos definidos) y `xref_v2_int8.onnx` (21,9 MB, referencias cruzadas legislativas y enlaces de Explanation). Los digests SHA-256 estan fijados en `models_manifest.json`.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens, el marco base de los modelos ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco especifica que rol exacto corresponde al checkpoint `Parser F1` dentro de los seis modelos anteriores.

## Capacidades

- Etiquetado de tokens estructural sobre texto legal en ingles: particiones tipadas sin perdida, con 0 tokens sin etiquetar declarados.
- Reconocimiento de marcos deonticos y opcodes juridicos (deber, permiso, exencion, override) segun la documentacion de la pipeline.
- Resolucion de referencias cruzadas legislativas y enlaces de bloques `Explanation`.
- Extraccion de terminos definidos y `definitionsSymbolTable`.
- Extraccion de operandos escalares (importes, tasas, conteos, fechas, duraciones) mediante componentes simbolicos y neuronales combinados.
- Generacion de estructuras de operandos de 5 cartas y aristas testigo/anaforicas dentro de la pipeline.
- Soporte de ejecucion en Node (`onnxruntime-node`) y en navegador (`onnxruntime-web`).
- Soporte de despliegue web mediante WebAssembly.
- No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas fuera del dominio legal ni vision.

## Casos de uso

- Extraccion estructurada de legislacion tributaria: procesar secciones completas de la Income-tax Act, 1961 (por ejemplo, la seccion 194C con 1.134 tokens en modo bare act) y obtener el AST y los frames operativos correspondientes sin edicion manual.
- Auditoria de cobertura documental: verificar que el 100% de los tokens de un texto legal quedan etiquetados; en las pruebas declaradas se obtuvieron 1.134/1.134 y 426/426 tokens cubiertos con 0 sin etiquetar.
- Compilacion a Catala para verificacion formal: usar la salida del modelo como entrada de `compileAstToCatala.js` para generar especificaciones `.catala_en` en las que se fuerza de forma incondicional `isAuthorizedToDisburse: false`.
- Visualizacion de reglas para analisis juridico: compilar los AST en grafos de reglas interactivos (`compileAstToRuleGraph.js`) utiles para revisar condiciones, excepciones y provisos de un estatuto.
- Integracion en herramientas corporativas de cumplimiento normativo en ingles: procesar textos de derecho mercantil y societario en un flujo escrito en JavaScript sin dependencias de Python.
- Despliegue en navegador para consulta normativa: ejecutar los modelos INT8 con `onnxruntime-web` y el ingestador WASM para analisis en cliente sin servidor de inferencia.
- Generacion de especificaciones ejecutables a partir de clausulas con `Provided that` y exenciones: el modelo permite separar marcos operativos, tablas de definiciones y referencias externas pendientes (`unresolvedExternals[]`).

## Benchmarks y rendimiento

La model card publica resultados de cobertura de tokens sobre dos secciones estatutarias (verificacion bare-act), no benchmarks estandar de NLP:

| Estatuto | Modo | Tokens cubiertos | Sin etiquetar | Frames operativos | Definiciones | XREF externas | AST valido |
|---|---|---:|---:|---:|---:|---:|---|
| Income-tax Act, 1961 - Section 194C (verbatim completo (1)-(7) + Explanation (i)-(iv)) | Full bare act | 1.134 / 1.134 (100%) | 0 | 11 | 4 | 4 | true |
| Income-tax Act, 1961 - Section 194Q (verbatim completo (1)-(5) + Explanation intermedia) | Cold zero-edit | 426 / 426 (100%) | 0 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, F1 de token-classification o similares) en la informacion disponible. La fila de la seccion 194Q aparece truncada en la model card en el momento de la consulta.

## Requisitos de hardware

- El repositorio ocupa 0,2 GB; el conjunto completo de los seis modelos ONNX INT8 ocupa 153,5 MB (32,4 + 33,1 + 22,3 + 21,9 + 21,9 + 21,9 MB).
- El checkpoint `Parser F1` es un modelo ONNX INT8 de token-classification; su tamano individual no se detalla en la informacion disponible.
- VRAM estimada: no disponible de forma explicita; por el tamano de los pesos (decenas de MB por modelo) es compatible con inferencia en CPU y en GPU de gama media, aunque no se publican cifras de memoria.
- GPU recomendadas: no disponible.
- Despliegue: `onnxruntime-node` en Node.js y `onnxruntime-web` en navegador; la pipeline tambien usa WebAssembly para la ingesta de PDF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables de token-classification legal, ni el guardado de este repositorio incluye referencias a alternativas con las que contrastar parametros, contexto o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MudraForge NeuSym MuStage Parser F1 | No disponible | No disponible | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo esta documentado para ingles (`en`); no hay soporte multilingue declarado.
- Dominio restringido a legislacion bare-act en el ambito de derecho societario, financiero y mercantil; no se documenta su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el sistema combina componentes simbolicos con modelos neuronales y la calidad depende de la cobertura declarada del 100% de tokens.
- Los resultados de cobertura se limitan a dos secciones de una misma ley (194C y 194Q de la Income-tax Act, 1961); no hay validacion publica sobre corpus mas amplios.
- El estado del AST, el OKF Linker y el 3-Gate Policy Verifier de USVM 4.0.0 estan pendientes de publicacion oficial segun la model card (`@mudraforge/statutory`), por lo que algunas piezas de validacion no estan disponibles todavia.
- La model card no detalla la arquitectura interna ni los datos de entrenamiento, lo que dificulta reproducibilidad y auditoria.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; no hay clausulas adicionales documentadas.
- Advertencia de produccion: la pipeline escribe especificaciones en Catala con `isAuthorizedToDisburse: false` de forma incondicional; cualquier uso en decision automatica de autorizaciones debe ajustarse a ese comportamiento de diseno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage-Parser-F1
- Studio interactivo: https://huggingface.co/spaces/yamero999/law2code
- Documentacion de referencia USVM 4.0.0 (`@mudraforge/statutory`): no disponible
- Paper, blog o demo adicionales: no disponible
