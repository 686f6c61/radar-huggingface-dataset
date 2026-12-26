# MudraForge/law2code-MuStage-Parser-F1

## Resumen

MudraForge law2code-MuStage-Parser-F1 (también referido en su model card como MudraForge NeuSym MuStage) es un pipeline neuro-simbólico de etiquetado de tokens (token-classification) orientado a la compilación de legislación en texto plano hacia representaciones formales. Lo desarrolla MudraForge y se distribuye bajo licencia Apache 2.0 con pesos en formato ONNX cuantizados a INT8.

El sistema resuelve un problema concreto del NLP legal: convertir estatutos "bare-act" (PDF, XML, HTML o texto plano) en particiones tipadas de tokens 100% sin pérdida, AST sin pérdida según el estándar propietario USVM 4.0.0 y, a partir de ahí, grafos de reglas interactivos y especificaciones Catala (`.catala_en`). La propuesta clave es eliminar el modelo neuronal de "Stage 2": al conseguir cobertura total de tokens (0 tokens sin etiquetar), la estructura del inglés estatutario se reduce a una gramática formal determinista implementada sin expresiones regulares.

Es relevante ahora porque aborda una línea activa de investigación en IA interpretable aplicada a finanzas corporativas y derecho mercantil: pipelines auditables, sin regex, ejecutables en Node o en navegador vía WebAssembly, con verificación de política de tres puertas y una restricción explícita `isAuthorizedToDisburse: false`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline neuro-simbólico: 6 modelos ONNX de token-classification cuantizados a INT8 (etapas 1B, 1C y 1.5) más compilador determinista sin componente neuronal en la etapa 2 |
| Parámetros totales | No disponible (el repo ocupa 0,2 GB; los 6 ficheros ONNX suman 153,5 MB según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`combo_v1_int8.onnx`, `operand_v1_int8.onnx`, `stage1c_closed_class_int8.onnx`, `op_v1_int8.onnx`, `entity_v1_int8.onnx`, `xref_v2_int8.onnx`), con digests SHA-256 fijados en `models_manifest.json` |

## Arquitectura y entrenamiento

El pipeline se organiza en etapas secuenciales. La etapa 0 realiza la ingesta de PDF/XML mediante Artifex MuPDF compilado a WebAssembly, usando geometría de spans (tamaño de fuente, coordenadas y del cuadro delimitador, comprobaciones de rangos CMap/Unicode) para filtrar documentos en inglés, eliminar plantillas de boletines oficiales y notas de enmienda, y extraer tablas; también incluye fetchers de XML británico, eCFR y USLM estadounidense y HTML. La etapa 1A aplica extractores simbólicos deterministas (sin expresiones regulares) para `MONEY`, `RATE`, `COUNT`, `DATE` y `DURATION` mediante escaneo de caracteres con estados finitos y geometría morfológica.

Las etapas 1B, 1C y 1.5 ejecutan seis modelos ONNX INT8 en `onnxruntime-node` o `onnxruntime-web`: un especialista de combos estructurales y escalares (32,4 MB), un extractor de operandos y subhojas de 5 tarjetas (33,1 MB), un modelo de verbos de acción y sintaxis de clase cerrada (22,3 MB), un modelo de opcodes deónticos, matemáticos, lógicos y de anulación (21,9 MB), un especialista de alcance de actores y términos definidos (21,9 MB) y un modelo de referencias cruzadas legislativas y enlaces de Explanation (21,9 MB). Después, el `DeferredSpanPool` y el `Witness Lattice` resuelven candidatos solapados, construyen estructuras de operandos de 5 tarjetas, añaden aristas de testigo y anafóricas, etiquetan puntos de puntuación estructurales (`:`, `;`, `(`, `)`, `"`) y garantizan 0 tokens sin etiquetar.

La etapa 2 es un compilador determinista sin componente neuronal que convierte los spans sin pérdida en marcos de regla hohfeldianos, separa `operativeRuleFrames` de `definitionsSymbolTable` (bloques `Explanation`), emite `unresolvedExternals[]` y produce AST bare-act USVM 4.0.0 puros. Los objetivos de bajada (`compileAstToRuleGraph.js`, `compileAstToCatala.js`) generan grafos de reglas y Catala literario. La model card no proporciona detalles sobre el corpus de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Etiquetado de tokens jurídicos con cobertura declarada del 100% (0 tokens sin etiquetar, 0 ambiguos, 0 insatisfechos) sobre actas de ley.
- Extracción determinista de escalares: importes (`MONEY`), tipos (`RATE`), recuentos (`COUNT`), fechas (`DATE`) y duraciones (`DURATION`).
- Clasificación de marcos de regla deónticos (obligaciones, prohibiciones, exenciones como `NO_DUTY_EXEMPTION` y anulaciones `PROVISO`).
- Resolución de referencias cruzadas internas y externas (`XREF`, `EXTERNAL_XREF_IMPORT`, `unresolvedExternals[]`) y enlaces de `Explanation`.
- Gestión de definiciones en línea mediante `DEF_BIND` (`means`/`includes`) con tabla de símbolos (`definitionsSymbolTable`).
- Segmentación estructural con hitos de puntuación explícitos y etiqueta `PUNCT`.
- Salida hacia AST USVM 4.0.0, grafos de reglas interactivos y especificaciones Catala (`.catala_en`).
- Ejecución en Node (`onnxruntime-node`) y en navegador (`onnxruntime-web`), sin Python y sin expresiones regulares.
- Verificación de política de tres puertas con la restricción `isAuthorizedToDisburse: false`.
- Capacidades multimodales (visión, audio), tool calling, agentes y modo de razonamiento: no disponibles.

## Casos de uso

- Extracción de obligaciones tributarias: el pipeline convierte secciones completas de la Income-tax Act de 1961 (por ejemplo, la sección 194C con los apartados (1)–(7) y las explicaciones (i)–(iv)) en marcos de regla hohfeldianos, lo que permite alimentar sistemas de cumplimiento con obligaciones y exenciones etiquetadas de forma auditable.
- Verificación de gasto corporativo: la restricción `isAuthorizedToDisburse: false` y el verificador de política de tres puertas sirven para revisar normas de tesorería y marcar automáticamente cláusulas que habilitarían desembolsos no autorizados.
- Generación de reglas ejecutables: la bajada a Catala (`.catala_en`) permite obtener especificaciones formales verificables a partir de texto legal, útil para equipos que transforman políticas internas en código con trazabilidad.
- Construcción de grafos de conocimiento normativo: el AST USVM 4.0.0 con `operativeRuleFrames`, `definitionsSymbolTable` y `unresolvedExternals[]` es un formato de partida para índices de leyes con referencias cruzadas resueltas y enlaces externos pendientes.
- Ingesta documental en el navegador: al ejecutarse como WebAssembly con MuPDF, permite procesar PDFs legislativos en el propio cliente sin servidor Python, útil en herramientas de revisión legal distribuidas.
- Detección de enmiendas y notas editoriales: la etapa 0 aísla notas al pie de enmienda y elimina plantillas de boletines oficiales, lo que reduce el ruido en auditorías de versiones de normas consolidadas.
- Normalización de importes, tipos y plazos: los extractores simbólicos quedan disponibles para sistemas de cálculo de intereses, sanciones o plazos que necesiten valores estructurados en lugar de texto libre.
- Búsqueda jurídica estructural: los puntos de puntuación etiquetados y las aristas de testigo permiten construir índices por cláusula, subcláusula y proviso, mejorando la recuperación frente a búsqueda por párrafo.

## Benchmarks y rendimiento

La model card incluye resultados sobre dos estatutos reales, con la métrica de cobertura de tokens, marcos operativos, definiciones, referencias externas y validez del AST:

| Estatuto | Modo | Tokens cubiertos | Sin etiquetar | Marcos operativos | Definiciones | Referencias externas | AST valido |
|---|---|---:|---:|---:|---:|---:|---|
| Income-tax Act, 1961 — sección 194C (apartados (1)–(7) + Explanation (i)–(iv)) | Full bare act | 1.134 / 1.134 (100%) | 0 | 11 | 4 | 4 | `true` |
| Income-tax Act, 1961 — sección 194Q (apartados (1)–(5) + Explanation intermedia) | Cold zero-edit | 426 / 426 (100%) | 0 | No disponible | No disponible | No disponible | No disponible |

La segunda fila aparece truncada en la información suministrada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño total de los pesos: 153,5 MB repartidos en 6 modelos ONNX INT8; el repositorio completo ocupa 0,2 GB.
- VRAM estimada: el conjunto cabe con holgura en cualquier GPU con 2 GB de VRAM o más; también está pensado para ejecución en CPU con `onnxruntime-node`.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU de consumo actual (por ejemplo, RTX 3060 o superior) es sobrada, y el despliegue tiene sentido en CPU.
- Ejecución en GPU de consumo: sí, y también en navegador cliente.
- Opciones de despliegue: `onnxruntime-node` y `onnxruntime-web`, además de MuPDF compilado a WebAssembly para la etapa 0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información en la información proporcionada sobre modelos comparables de la misma categoría (etiquetado de tokens jurídicos hacia representaciones formales). Se indica "no disponible".

## Limitaciones y advertencias

- Idioma: solo inglés (`en`); los estatutos en otros idiomas no están soportados y la etapa 0 aplica un filtro que descarta documentos que no estén en inglés.
- Dominio restringido: la documentación se centra en legislación "bare act" y cita los dominios de finanzas corporativas y derecho mercantil; no hay evidencia de cobertura fuera de ese tipo de texto.
- Cobertura de benchmarks: solo se reportan dos secciones de la Income-tax Act de 1961; no hay evaluación en conjuntos públicos independientes.
- Riesgo de alucinación: los seis modelos neuronales ONNX realizan clasificación de tokens, pero las referencias externas no resueltas (`unresolvedExternals[]`) pueden propagarse como huecos si no se revisan aguas abajo.
- Licencia: Apache 2.0 permite uso comercial con atribución; conviene revisar las condiciones de la especificación USVM 4.0.0, cuyos validadores y verificador de política "se publicarán próximamente" en el repositorio `@mudraforge/statutory`, lo que deja la especificación en un estado incompleto.
- Estado del proyecto: los compiladores de `src/compilers/` se describen como consumidores independientes sin dependencia de paquetes externos; la dependencia de una especificación en publicación supone riesgo de cambios de formato.
- Integridad de pesos: la model card afirma digests SHA-256 fijados en `models_manifest.json`; en producción conviene verificarlos antes de desplegar.
- Descargas bajas (159) y ningún like en el momento de la consulta: menor validación comunitaria y menos señal sobre casos límite documentados.
- La model card no detalla sesgos conocidos, datos de entrenamiento ni evaluación de robustez frente a texto legal no inglés, ruido de OCR o tablas complejas.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-MuStage-Parser-F1
- Demo interactiva (Space): https://huggingface.co/spaces/yamero999/law2code
- Repositorio oficial mencionado en la model card (pendiente de publicación): `@mudraforge/statutory`
- Paper, blog técnico o repositorio de código adicionales: no disponibles en la información proporcionada.
