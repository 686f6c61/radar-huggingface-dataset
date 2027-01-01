# MudraForge/law2code-MuStage-Parser-F1

## Resumen

MudraForge NeuSym MuStage (`MudraForge/law2code-MuStage-Parser-F1`) es un componente de clasificacion de tokens (token-classification) en formato ONNX INT8 que forma parte de un pipeline neuro-simbolico de compilacion de estatutos legales. Lo desarrolla MudraForge y esta orientado a la extraccion determinista de reglas, el anclaje estructural y la compilacion a AST mediante USVM 4.1.0 en textos legales de derecho corporativo, comercial, bancario y fiscal.

La pieza neural es un conjunto de seis estudiantes ONNX cuantizados en INT8 basados en MiniLM-L6/L12-H384 (arboles de decision y biaffine-span), destilados de profesores ModernBERT-base de 149 millones de parametros, con un total de 153,5 MB en CPU INT8. Se combina con una capa simbolica sin expresiones regulares y un compilador (`compile_bare_act_ast.mjs`) que descompone clausulas respetando parentesis y tablas, y genera un arbol jerarquico `operativeRuleFrames` con `input` in-place y `appliesWhen`.

Es relevante porque separa el ingles juridico en dos mitades: gramatica de clase cerrada y escalares exactos (aproximadamente 53 %), resueltos de forma determinista, y nucleo semantico de mundo abierto (aproximadamente 47 %), resuelto por los seis estudiantes neuronales. El modelo opera con `isAuthorizedToDisburse: false` de forma permanente y compila el texto escrito de un estatuto a logica de reglas ejecutable, no software de cumplimiento de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 6 estudiantes transformer MiniLM-L6/L12-H384 (clasificacion de tokens, decision-tree y biaffine-span) en ONNX, destilados de ModernBERT-base; capa simbolica determinista sin regex y compilador USVM 4.1.0 |
| Parametros totales | No disponible de forma desagregada; profesores ModernBERT-base de 149M parametros como referencia |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

El sistema es un ensemble de seis estudiantes neuronales ONNX INT8 con roles diferenciados: `combo_v1_int8` (estudiante multitarea Stage 1B para entidades estatutarias, operadores y senales de referencia cruzada), `operand_v1_int8` (Stage 1.5, operandos de mundo abierto, metricas y sustantivos de negocio), `op_v1_int8` (cabezal de operadores: comparadores relacionales, modales deonticos, overrides y tipado de opcodes), `xref_v2_int8` (referencias cruzadas multinivel: section, sub-section, clause, Act), `entity_v1_int8` (actores regulados `ACTOR_SCOPE` y terminos definidos `DEFINED_TERM`) y `stage1c_closed_class_int8` (verbos de accion `ACTION_VERB` y marcadores gramaticales de clase cerrada). Estos estudiantes se destilaron de profesores ModernBERT-base de 149 millones de parametros, con un total de 153,5 MB en CPU INT8.

Sobre la parte neural se superpone una capa simbolica determinista sin expresiones regulares que resuelve `MONEY`, `RATE`, `DATE`, `DURATION`, `COUNT`, seriales de tabla (`2I-6`), invariantes de parentesis y arbitraje de conflictos mediante `DeferredSpanPool`. El compilador `compile_bare_act_ast.mjs` realiza el troceado de clausulas consciente de parentesis y tablas, construye el arbol jerarquico `operativeRuleFrames` de USVM 4.1.0 con `input` in-place y `appliesWhen`, y deja las dependencias externas entre secciones (por ejemplo `s.140`, `s.263(1)`, `Schedule VII`) expuestas en `unresolvedExternals[]` en lugar de inventarlas. No se detalla en la informacion disponible el proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Clasificacion de tokens para entidades estatutarias, operadores, referencias cruzadas, actores regulados y terminos definidos.
- Extraccion determinista de reglas de texto legal americano (Income-tax Act, 1961 y 2025) a logica de reglas ejecutable.
- Deteccion y arbitraje de conflictos de spans mediante `DeferredSpanPool`.
- Compilacion a AST jerarquico (USVM 4.1.0) con `input` in-place y `appliesWhen`.
- Reconocimiento exacto de escalares simbolicos: importes (`MONEY`), tasas (`RATE`), fechas (`DATE`), duraciones (`DURATION`), conteos (`COUNT`) y seriales de tabla.
- Deteccion de referencias cruzadas multinivel: seccion, subseccion, clausula y Acta.
- Capacidad de auditoria de perdida estructural y semantica mediante el estandar de 10 puertas (`validateLosslessAst`, `evaluateLiveRuleGraph`).
- Operacion nativa en CPU (INT8 ONNX).
- Sin capacidades de generacion de texto libre, vision, audio ni tool calling.

## Casos de uso

- Extraccion de reglas fiscales a partir de textos legales: el pipeline convierte el texto de una seccion (por ejemplo `s.194C` de 1.134 tokens y 834 atomos) en un arbol de marcos de regla operativa, con 0 tokens sin etiquetar, util para auditar normativa sin errores de polaridad.
- Analisis de retenciones (TDS) en derecho fiscal indio: el rol de `combo_v1_int8` y `op_v1_int8` permite tipar modales deonticos y comparadores, facilitando revisiones de secciones con obligaciones de retencion.
- Cumplimiento y auditoria de politica interna: el compilador aplica la misma logica neuro-simbolica sobre politicas corporativas en ingles, con cobertura estructural verificada (Gate 7: `coveredOperativeClauses === totalOpFrames`).
- Deteccion de referencias cruzadas y dependencias externas: `xref_v2_int8` resuelve referencias a `section`, `sub-section`, `clause` y `Act`, y `unresolvedExternals[]` expone las dependencias no resueltas para revision manual.
- Versionado y trazabilidad normativa: los atributos `sourceSha256`, offsets y parentesis equilibrados (`validateLosslessAst === true`) permiten vincular cada nodo del AST con el texto fuente exacto.
- Evaluacion en entorno de bajo coste: el ensemble INT8 ocupa 153,5 MB en CPU, lo que permite ejecutar la extraccion en maquinas sin GPU para tareas de validacion por lotes de secciones extensas (por ejemplo `s.194C` con 1.134 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card aporta metricas internas de auditoria en la tabla de atribucion de 15 secciones (2 de Income-tax Act, 1961 y 13 de Income-tax Act, 2025, con 8.940 tokens, 6.231 atomos y 0 sin etiquetar). Algunos valores documentados:

| Seccion | Tokens | Atomos | Neural directo (1B ONNX) | Reparado por Pool | Simbolico y clase cerrada | Operandos y verbos de accion | Sin etiquetar |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s.194C (1961)` | 1.134 | 834 | 27,3 % (228) | 0,8 % (7) | 45,1 % (376) | 26,7 % (223) | 0 |
| `s.194Q (1961)` | 426 | 313 | 30,0 % (94) | 0,3 % (1) | 46,3 % (145) | 23,3 % (73) | 0 |
| `s.37 (2025)` | 641 | 424 | 22,2 % (94) | 0,5 % (2) | 50,2 % (213) | 27,1 % (115) | 0 |
| `s.77 (2025)` | 489 | 351 | 16,0 % (56) | 0,0 % (0) | 56,1 % (197) | 27,9 % (98) | * |

Adicionalmente se documenta una auditoria de perdida estructural y semantica con 15/15 PASS en el estandar de 10 puertas y cobertura lexica del 100 % (8.940/8.940 tokens, 0 sin etiquetar).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el ensemble completo ocupa 153,5 MB en CPU INT8 (repositorio de 0,2 GB).
- GPU recomendadas: no aplica para inferencia; cualquier CPU moderna es suficiente para ejecutar el ensemble.
- Cabida en GPU de consumo: el ensemble cabe con holgura en cualquier GPU de consumo (su huella es de 153,5 MB en INT8), aunque el despliegue esta pensado para CPU.
- Opciones de despliegue: ONNX Runtime en CPU (formato nativo), con el compilador Node.js `compile_bare_act_ast.mjs` para la fase simbolica. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge MuStage-Parser-F1 | Ensemble ONNX INT8 (6 estudiantes MiniLM) | 153,5 MB totales | No disponible | Apache 2.0 | Hugging Face |
| Modelo comparable 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelo comparable 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria (clasificacion de tokens para compilacion de estatutos legales) en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado a ingles legal de Estados Unidos; el tag de idioma es `en` y no se documentan capacidades en otros idiomas.
- La cobertura de atribucion mostrada en la model card es de 15 secciones especificas (Income-tax Act, 1961 y 2025) y no cubre de forma verificada otras jurisdicciones o legislaciones.
- La cadena de la model card finaliza de forma truncada en la ultima fila de la tabla (`s.77 (2025)`), por lo que los valores de la ultima seccion no estan completos.
- El sistema no automatiza la resolucion de dependencias externas entre secciones: las referencias como `s.140`, `s.263(1)` o `Schedule VII` se exponen en `unresolvedExternals[]` para revision manual, lo que implica posibles huecos en cadenas de reglas complejas.
- El endurecimiento de seguridad `isAuthorizedToDisburse: false` es permanente; el modelo no esta disenado para autorizar desembolsos ni ejecutar decisiones de cumplimiento.
- La version previa (prototipo Python Proto-CBM de 3 modelos, `6.5 MB`, con `stage1_micro_qty_term.py` y `S1A-M1/M2/M3`) esta obsoleta frente al ensemble ONNX de 6 modelos.
- El pipeline asume texto de "bare act" verificado; no se documenta comportamiento con documentos legales ruidosos o con formatos que no sigan la convencion esperada.
- Riesgo de alucinacion: no aplica como generacion de texto (es un clasificador de tokens), pero los spans abiertos pueden requerir arbitraje ante conflictos; la capa simbolica y `DeferredSpanPool` estan disenados para mitigarlo, sin cifras de error publicadas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-MuStage-Parser-F1
- Contacto del autor: mailto:hello@mudraforge.in
- Repositorio o paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
