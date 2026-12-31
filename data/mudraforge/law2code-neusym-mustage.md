# MudraForge/law2code-NeuSym-MuStage

## Resumen

MudraForge NeuSym MuStage (`MudraForge/law2code-NeuSym-MuStage`) es un pipeline neuro-simbolico de compilacion normativa disenado para la extraccion determinista de reglas, el anclaje estructural y la compilacion de codigo en formato de arbol abstracto de sintaxis (AST) bajo el estandar propietario USVM 4.1.0. El modelo combina una capa neural formada por seis estudiantes ONNX cuantizados en INT8 con una capa simbolica determinista que incluye escaneres lexicos sin expresiones regulares, invariantes sintacticos de clase cerrada y un arbitro de conflictos denominado `DeferredSpanPool`.

El conjunto de estudiantes neurales se deriva de profesores `ModernBERT-base` de 149M parametros (destilacion) y se construye sobre variantes de `MiniLM-L6/L12-H384`. La tarea principal publicada en Hugging Face es `token-classification`, orientada al dominio legal (`legal-nlp`, `statutory-parsing`). El modelo esta optimizado para CPU, con un total declarado en la model card de 153,5 MB en INT8, y cubre estatutos de derecho mercantil, societario, bancario y tributario en ingles.

Su relevancia actual radica en que propone una arquitectura hibrida que separa el texto legal ingles en dos mitades: la gramatica de clase cerrada y los valores escalares exactos (aproximadamente un 53% del texto), que se resuelven de forma simbolica para evitar alucinaciones y cambios de polaridad, y el nucleo semantico de dominio abierto (aproximadamente un 47%), que se delega a los estudiantes neurales. La model card declara una cobertura lexica del 100% (8.940 de 8.940 tokens etiquetados) y 15/15 comprobaciones superadas en una auditoria de 10 puertas, con frontera de ejecucion `isAuthorizedToDisburse: false`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble neuro-simbolico: seis estudiantes ONNX INT8 derivados de `MiniLM-L6/L12-H384` (destilados de `ModernBERT-base` de 149M) mas capa simbolica determinista sin regex (escaneres lexicos, `DeferredSpanPool`, compilador `compile_bare_act_ast.mjs` hacia USVM 4.1.0) |
| Parametros totales | No disponible de forma desglosada por estudiante; la model card indica 153,5 MB en CPU INT8 para el conjunto de seis estudiantes |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El sistema es un pipeline hibrido de dos capas. La capa neural esta formada por seis estudiantes ONNX cuantizados en INT8: `combo_v1_int8` (estudiante multitarea de etapa 1B para entidades normativas, operadores y pistas de referencia cruzada), `operand_v1_int8` (estudiante de spans de etapa 1,5 para operandos de dominio abierto, metricas y sustantivos de negocio), `op_v1_int8` (cabeza de operadores de etapa 1B para comparadores relacionales, modales deonticos, anulaciones y tipado de opcodes), `xref_v2_int8` (estudiante de citas de etapa 1B para referencias cruzadas multinivel: `section`, `sub-section`, `clause`, `Act`), `entity_v1_int8` (cabeza de actores y terminos de etapa 1B para `ACTOR_SCOPE` y `DEFINED_TERM`) y `stage1c_closed_class_int8` (estudiante de verbos y sintaxis de etapa 1C para `ACTION_VERB` y marcas gramaticales de clase cerrada).

La capa simbolica y determinista comprende escaneres lexicos sin regex para `MONEY`, `RATE`, `DATE`, `DURATION`, `COUNT`, seriales de tabla (por ejemplo `2I-6`), invariantes de parentesis y arbitraje de conflictos mediante `DeferredSpanPool`. El compilador `compile_bare_act_ast.mjs` realiza la division de clausulas consciente de parentesis y tablas y genera el arbol jerarquico `operativeRuleFrames` de USVM 4.1.0, con `input` en su sitio y `appliesWhen`. Los estudiantes se destilaron a partir de profesores `ModernBERT-base` de 149M parametros. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Etiquetado de tokens (`token-classification`) para entidades normativas, operadores, referencias cruzadas, actores, terminos definidos y verbos de accion.
- Extraccion determinista de reglas a partir de texto legal, sin expresiones regulares en la capa simbolica.
- Compilacion de texto de estatutos a AST jerarquico bajo el estandar USVM 4.1.0 (`children[]`, `input` en su sitio, `appliesWhen`).
- Captura de escalares lexicos: importes monetarios (`MONEY`), tipos (`RATE`), fechas (`DATE`), duraciones (`DURATION`), recuentos (`COUNT`) y seriales de tabla.
- Gestion de referencias cruzadas multinivel (`section`, `sub-section`, `clause`, `Act`) y exposicion explicita de dependencias externas no resueltas en `unresolvedExternals[]`.
- Arbitraje de conflictos de spans mediante `DeferredSpanPool`.
- Soporte de paridad de barras laterales (sidebar) y evaluacion en vivo del grafo de reglas (`evaluateLiveRuleGraph`).
- Frontera de ejecucion permanente `isAuthorizedToDisburse: false`.
- Capacidades de tool calling, agentes o razonamiento multietapa: no disponibles en la informacion proporcionada.
- Soporte multilingue: limitado a ingles (`en`).

## Casos de uso

- Extraccion y compilacion de clausulas fiscales en el Impuesto sobre la Renta (Income-tax Act): el pipeline procesa apartados como `s.194C`, `s.194Q`, `s.37` y `s.77` y produce un AST jerarquico con los marcos operativos (`operativeRuleFrames`) listos para evaluacion. Es adecuado porque la arquitectura separa escalares deterministas de semantica abierta, reduciendo el riesgo de alucinacion.
- Auditoria de statutory parsing sobre textos "bare-act": la auditoria de 10 puertas y la tabla de atribucion a nivel de atomo permiten verificar cobertura lexica (100%) y ausencia de micro-nodos basura, por lo que el modelo sirve para validar pipelines legales existentes.
- Extraccion de obligaciones en derecho societario y comercial: las cabezas `entity_v1_int8` y `stage1c_closed_class_int8` identifican actores regulados (`ACTOR_SCOPE`), terminos definidos (`DEFINED_TERM`) y verbos de accion (`ACTION_VERB`) para construir reglas de cumplimiento.
- Gestion de referencias cruzadas en legislacion bancaria y tributaria: `xref_v2_int8` resuelve citas multinivel y demarca las dependencias externas (`s.140`, `s.263(1)`, `Schedule VII`) en lugar de inventarlas.
- Procesamiento de tablas normativas: los escaneres simbolicos reconocen seriales como `2I-6` y mantienen invariantes de parentesis, util para estatutos con anexos y cuadros.
- Evaluacion de reglas de forma estricta (`appliesWhen`): el compilador USVM 4.1.0 permite describir reglas con polaridad (`unless` verificado sobre `s.199(3)`) y mantener la cobertura de barras laterales (`coveredSidebarClauses >= totalOpFrames`), lo que resulta util para pruebas de conformidad.
- Despliegue en CPU: el ensemble INT8 de 153,5 MB permite ejecutar la extraccion de reglas en infraestructuras sin GPU, como servicios internos de analisis legal.

## Benchmarks y rendimiento

La model card presenta una tabla de atribucion a nivel de atomo sobre 15 apartados verificados (2 del Income-tax Act, 1961 y 13 del Income-tax Act, 2025; 8.940 tokens, 6.231 atomos, 0 sin etiquetar). Los datos disponibles son:

| Apartado | Tokens | Atomos | Neural directo (1B ONNX) | Reparado por pool | Simbolico y clase cerrada | Operandos y verbos | Sin etiquetar |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s.194C (1961)` | 1.134 | 834 | 27,3% (228) | 0,8% (7) | 45,1% (376) | 26,7% (223) | 0 |
| `s.194Q (1961)` | 426 | 313 | 30,0% (94) | 0,3% (1) | 46,3% (145) | 23,3% (73) | 0 |
| `s.37 (2025)` | 641 | 424 | 22,2% (94) | 0,5% (2) | 50,2% (213) | 27,1% (115) | 0 |
| `s.77 (2025)` | 489 | 351 | 16,0% (56) | 0,0% (0) | 56,1% (197) | 27,9% (98) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La auditoria de 10 puertas declara 15/15 PASS, pero no se ofrecen comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada: no aplica si se ejecuta en CPU; el conjunto declarado ocupa 153,5 MB en INT8 y el repo completo pesa 0,2 GB.
- GPU recomendadas: no se especifican en la informacion disponible; el diseño es CPU-nativo.
- Cabida en GPU de consumo: si, dado el tamano de 153,5 MB, aunque no se dan recomendaciones concretas.
- Opciones de despliegue: inferencia ONNX (Runtime) en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno de ejecucion del compilador: `compile_bare_act_ast.mjs`, que implica un runtime de Node.js junto con los ONNX.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria (parsing legal neuro-simbolico) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Cobertura idiomatica limitada a ingles; no se declara soporte para otros idiomas.
- El dominio de entrenamiento y validacion se centra en estatutos de India (Income-tax Act, 1961 y 2025), por lo que la generalizacion a otras jurisdicciones no esta verificada.
- Los estudiantes se destilaron de profesores `ModernBERT-base` y el ensemble se evaluo sobre 15 apartados; existe riesgo de que el comportamiento en textos legales fuera de esa muestra no sea equivalente.
- Riesgo de alucinacion en la capa neural: la model card insiste en que la capa simbolica se emplea para eliminar alucinacion y cambios de polaridad en la mitad de clase cerrada, lo que indica una exposicion residual en la mitad semantica abierta.
- La frontera `isAuthorizedToDisburse: false` es una restriccion de diseño del compilador, no una garantia de cumplimiento legal; la model card aclara explicitamente que el sistema compila el texto escrito de un estatuto, no software hecho para satisfacer requisitos de producto.
- Dependencias externas no resueltas (`s.140`, `s.263(1)`, `Schedule VII`) se exponen en `unresolvedExternals[]` y no se completan, por lo que la evaluacion de reglas en vivo puede ser incompleta sin resolverlas.
- Licencia Apache-2.0: permite uso comercial, pero no se detallan restricciones adicionales sobre el estandar USVM 4.1.0 ni sobre el compilador `compile_bare_act_ast.mjs`.
- La model card indica que una version previa (prototipo Proto-CBM de 3 modelos, 6,5 MB) esta superada; conviene verificar que las integraciones no apunten a esa version antigua.
- No se declaran datos de sesgo, robustez frente a adversariales ni latencia en produccion.
- La informacion sobre la tabla de atribucion esta truncada en la model card proporcionada (solo aparecen cuatro apartados), por lo que el rendimiento exacto en el resto de los 15 apartados no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage
- Contacto declarado en la model card: hello@mudraforge.in
- Otros enlaces (papers, blogs, repositorios, demos): no disponibles en la informacion proporcionada.
