# MudraForge/law2code-msparser-mspmf1

## Resumen

MudraForge/law2code-msparser-mspmf1 es el artefacto publicado en Hugging Face bajo el paraguas del pipeline MudraForge NeuSym MuStage, una cadena de compilacion estatutaria neuro-simbolica orientada a la extraccion determinista de reglas, el anclaje estructural y la compilacion a AST mediante USVM 4.1.0 en estatutos corporativos, comerciales, bancarios y fiscales de Estados Unidos. El modelo expuesto en el repositorio es un componente de token-classification en formato ONNX cuantizado a INT8, integrado en un ensemble de seis estudiantes neuronales derivados de MiniLM-L6/L12-H384 y destilados desde profesores ModernBERT-base de 149M de parametros.

El pipeline completo ocupa 153,5 MB en CPU con INT8 y combina esa capa neuronal con escaneres lexicos sin regex, invariantes sintacticos de clase cerrada en ingles y un pool de arbitraje de conflictos (`DeferredSpanPool`) que alimenta un compilador `USVM 4.1.0`. El modelo resuelve la parte semantica de mundo abierto del lenguaje legal (actores, terminos definidos, operadores, referencias cruzadas y verbos de accion), mientras que los escalares exactos y la gramatica cerrada se delegan a reglas deterministas. Su relevancia radica en que evita la alucinacion en polaridad y comparadores legales, y expone explicitamente las dependencias externas no resueltas en lugar de inventarlas.

El repositorio tiene 0,2 GB, 59 descargas y 0 likes en el momento de la consulta, con licencia Apache 2.0 y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 6 estudiantes neuronales de token-classification (MiniLM-L6/L12-H384, destilados de ModernBERT-base de 149M) con capa simbolica determinista y compilador USVM 4.1.0 |
| Parametros totales | No disponible de forma desglosada; el ensemble INT8 completo ocupa 153,5 MB en CPU |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El sistema es un pipeline neuro-simbolico hibrido de seis estudiantes ONNX INT8 con arquitectura MiniLM-L6/L12-H384, destilados a partir de profesores ModernBERT-base de 149M de parametros. Cada estudiante cumple una funcion especializada: `combo_v1_int8` cubre entidades estatutarias, operadores y pistas de referencia cruzada; `operand_v1_int8` extrae operandos de mundo abierto, metricas y sustantivos de negocio; `op_v1_int8` tipifica comparadores relacionales, modales deonticos, overrides y opcodes; `xref_v2_int8` resuelve referencias cruzadas multi-nivel (section, sub-section, clause, Act); `entity_v1_int8` identifica actores regulados (`ACTOR_SCOPE`) y terminos definidos (`DEFINED_TERM`); y `stage1c_closed_class_int8` detecta verbos de accion (`ACTION_VERB`) y marcas gramaticales de clase cerrada.

Sobre esa capa neuronal se sitúa una capa simbolica sin regex compuesta por escaneres lexicos para `MONEY`, `RATE`, `DATE`, `DURATION`, `COUNT`, seriales de tabla como `2I-6`, invariantes de parentesis y el `DeferredSpanPool` para arbitraje de conflictos. El compilador `compile_bare_act_ast.mjs` realiza el troceado de clausulas consciente de parentesis y tablas, genera el arbol jerarquico `operativeRuleFrames` con `input` in-place y `appliesWhen`, y aplica de forma permanente la restriccion `isAuthorizedToDisburse: false`. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Token-classification de entidades legales estatutarias: actores regulados, terminos definidos, operandos, metricas y sustantivos de negocio.
- Extraccion de operadores relacionales, comparadores, modales deonticos y overrides con tipificacion de opcodes.
- Resolucion de referencias cruzadas estatutarias multi-nivel (section, sub-section, clause, Act).
- Deteccion de verbos de accion y marcas gramaticales de clase cerrada en ingles legal.
- Escaneo simbolico determinista de importes monetarios, tasas, fechas, duraciones, conteos y seriales de tabla.
- Compilacion de texto estatutario a AST jerarquico en USVM 4.1.0 con `input` in-place y `appliesWhen`.
- Trazabilidad de dependencias externas no resueltas mediante `unresolvedExternals[]`.
- Auditoria de perdida estructural y semantica mediante un estandar de 10 puertas.
- Restriccion de seguridad que fuerza `isAuthorizedToDisburse: false` en toda compilacion.
- No dispone de generacion de texto, razonamiento conversacional, vision ni audio segun la informacion disponible.

## Casos de uso

- Compilacion de estatutos corporativos a reglas ejecutables: el pipeline transforma el texto de una seccion estatutaria en un AST jerarquico con `operativeRuleFrames` que puede evaluarse mediante `evaluateLiveRuleGraph`, lo que permite automatizar la vigilancia normativa en areas de derecho societario y fiscal.
- Extraccion estructurada de clausulas fiscales para sistemas de cumplimiento: las secciones de tipo TDS o retenciones se analizan distinguiendo operandos, tasas, fechas y actores, con deteccion explicita de codigos de comparacion ilegales y fugas de copia TDS.
- Auditoria de integridad documental en despachos legales: el estandar de 10 puertas valida cobertura lexica del 100 % y perdida semantica nula, lo que permite comprobar de forma automatica si una seccion se ha procesado sin omisiones.
- Generacion de grafos de dependencia entre secciones: `xref_v2_int8` identifica remisiones como `s.140`, `s.263(1)` o `Schedule VII` y las expone en `unresolvedExternals[]` para que el equipo juridico las complete manualmente en lugar de alucinar su contenido.
- Analisis de contratos y politicas internas en banca y finanzas: el estudiante `operand_v1_int8` generaliza a terminos de mundo abierto como `authorised dealer`, `eligible start-up` o `book profit`, lo que permite reutilizar el pipeline con documentos internos no estatutarios.
- Analisis de regimenes de ciclo fiscal: la capa simbolica detecta y valida `DATE_FISCAL_CYCLE` (`tax year`, `financial year`) sin duplicar unidades de duracion, util para conciliar calendarios fiscales en documentacion contable.
- Integracion en procesos de CI/CD documental: el ensemble INT8 de 153,5 MB se ejecuta en CPU y puede invocarse como verificador en pipelines de revision antes de publicar una politica o un texto legal en un repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible ni resultados comparativos con modelos similares. La model card si documenta metricas de auditoria interna sobre 15 secciones verificadas: cobertura lexica del 100 % (`8.940 / 8.940` tokens, 0 tokens sin etiquetar), 6.231 atomos y superacion de las 10 puertas de auditoria (`15/15 PASS`). La tabla de atribucion por seccion incluye datos parciales como `s.194C (1961)` con 1.134 tokens, 834 atomos, 27,3 % de atribucion neuronal directa, 0,8 % reparados por `DeferredSpanPool`, 45,1 % simbolicos y 26,7 % de operandos y verbos de accion. No obstante, esos datos son de auditoria del pipeline y no de benchmarks publicos, por lo que no se ofrecen cifras comparativas.

## Requisitos de hardware

- VRAM estimada: el ensemble INT8 completo ocupa 153,5 MB en CPU, por lo que la inferencia puede ejecutarse sin GPU.
- GPU recomendadas: no disponible; el diseño es CPU-nativo y no requiere acelerador.
- Compatibilidad con GPU de consumo: si cabe en cualquier GPU de consumo (por ejemplo, RTX 4090, RTX 3090, RTX 3060) y tambien en equipos sin GPU.
- Opciones de despliegue: el modelo se sirve como grafo ONNX INT8; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- `compile_bare_act_ast.mjs` requiere un entorno Node.js para la fase de compilacion a AST, adicional a la ejecucion ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MudraForge/law2code-msparser-mspmf1 | Ensemble MiniLM-L6/L12-H384 INT8, 153,5 MB | No disponible | Token-classification legal + compilacion AST | Apache 2.0 | Hugging Face, 59 descargas |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion disponible modelos publicos comparables en la misma tarea concreta (token-classification estatutaria con compilacion a AST jerarquico).

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos, pero el modelo se entreno solo sobre ingles legal de Estados Unidos y puede degradarse en otras jurisdicciones o registros.
- Riesgo de alucinacion: el pipeline esta disenado para mitigarla en la capa simbolica, pero la medida de atribucion neuronal directa es del 16 % al 30 % segun la seccion, por lo que el resto de decisiones depende de capas deterministas y del arbitraje de conflictos; conviene auditar cada compilacion con el estandar de 10 puertas.
- Cobertura incompleta en la model card: la tabla de atribucion aparece truncada en la seccion `s.77 (2025)`, de modo que las cifras completas de las 15 secciones verificadas no estan disponibles en el texto publicado.
- Limitacion de contexto: no se especifica la longitud de ventana; las secciones procesadas individualmente abarcan entre 426 y 1.134 tokens.
- Restriccion de licencia: Apache 2.0 permite uso comercial siempre que se mantenga el aviso de licencia.
- Restriccion de seguridad: `isAuthorizedToDisburse` se fuerza a `false` de forma permanente, de modo que el pipeline no compila logicas de autorizacion de desembolsos.
- Alcance: el modelo compila el texto escrito de un estatuto a logica ejecutable; no es software de cumplimiento normativo ("compliance-by-design") ni sustituye la revision juridica.
- Dependencias externas: enlaces como `s.140`, `s.263(1)` o `Schedule VII` quedan sin resolver y se listan en `unresolvedExternals[]`, por lo que no deben interpretarse como resueltos automaticamente.
- Idiomas: exclusivamente ingles; carece de soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MudraForge/law2code-msparser-mspmf1
- Repositorio MudraForge NeuSym MuStage: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage
- Contacto del autor: mailto:hello@mudraforge.in
