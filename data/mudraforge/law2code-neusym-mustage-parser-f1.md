# MudraForge/law2code-NeuSym-MuStage-Parser-F1

## Resumen

MudraForge law2code-NeuSym-MuStage-Parser-F1 es un componente de la pipeline neuro-simbolica NeuSym MuStage de MudraForge, orientada a la extraccion determinista de reglas a partir de textos legales (estatutos de derecho corporativo, comercial, bancario y fiscal de EE. UU.). Se publica como clasificador de tokens en formato ONNX cuantizado a INT8, disenado para ejecutarse en CPU y servir como estudiante neuronal dentro de un ensamblaje de seis modelos MiniLM-L6/L12-H384 destilados de profesores ModernBERT-base de 149M de parametros.

El modelo resuelve el problema del etiquetado de entidades legales de clase abierta (actores regulados, terminos definidos, operandos, operadores relacionales, verbos de accion y referencias cruzadas) que la capa simbolica basada en expresiones regulares no puede cubrir. Su relevancia actual radica en que la pipeline completa se presenta como un compilador de estatutos a AST jerarquico (USVM 4.1.0) con auditoria de perdida estructural y semantica en diez compuertas, lo que interesa a equipos de legaltech que necesitan trazabilidad verificable y ejecucion local sin GPU.

Los datos disponibles no detallan la arquitectura interna del checkpoint individual `law2code-NeuSym-MuStage-Parser-F1`; la model card describe el ensamblaje completo, no este artefacto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo MiniLM-L6/L12-H384 (destilado de ModernBERT-base), exportado a ONNX; tarea de token-classification |
| Parametros totales | No disponible para este checkpoint; el ensamblaje completo ocupa 153,5 MB en INT8 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El checkpoint pertenece a un ensamblaje neuro-simbolico en el que las cabezas neuronales son estudiantes de tipo Decision-Tree y Biaffine-Span basados en MiniLM-L6/L12-H384, destilados a partir de profesores ModernBERT-base de 149M de parametros. El ensemble activo consta de seis modelos INT8 ONNX (combo_v1_int8, operand_v1_int8, op_v1_int8, xref_v2_int8, entity_v1_int8 y stage1c_closed_class_int8), cada uno con un rol especifico: entidades y operadores nucleares, operandos de clase abierta, comparadores y modales deonticos, referencias cruzadas multinivel, actores y terminos definidos, y verbos de accion junto con marcas gramaticales de clase cerrada.

La capa simbolica complementa a los modelos con escaneres lexicos sin expresiones regulares, arbitraje de conflictos mediante DeferredSpanPool y un compilador USVM 4.1.0 que genera un AST jerarquico con `children[]`, `input` in-place y `appliesWhen`. La model card justifica el diseno hibrido indicando que aproximadamente el 53% del ingles legal corresponde a gramatica de clase cerrada y escalares exactos, que se tratan de forma determinista, mientras que el 47% restante es nucleo semantico de clase abierta y requiere los estudiantes neuronales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Se menciona una version anterior descartada de prototipo Python Proto-CBM de 3 modelos y 6,5 MB.

## Capacidades

- Etiquetado de tokens para entidades legales: actores regulados (ACTOR_SCOPE) y terminos definidos (DEFINED_TERM).
- Extraccion de operadores relacionales, modales deonticos, overrides y tipado de opcodes.
- Deteccion de operandos de clase abierta, metricas y sustantivos de negocio.
- Resolucion de referencias cruzadas estatutarias multinivel (section, sub-section, clause, Act).
- Identificacion de verbos de accion y marcas gramaticales de clase cerrada.
- Integracion con una capa simbolica determinista que cubre MONEY, RATE, DATE, DURATION, COUNT y numeros de serie de tablas.
- Compilacion del texto de un estatuto a logica de reglas ejecutable en un AST jerarquico USVM 4.1.0.
- Separacion de dependencias externas no resueltas en `unresolvedExternals[]` en lugar de alucinarlas.
- Auditoria de perdida estructural y semantica en diez compuertas, con validacion de paridad de barra lateral y geometria del grafo.
- Ejecucion en CPU sin dependencia de GPU, gracias al formato ONNX INT8.
- Solo soporta ingles; no se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Extraccion de reglas fiscales para analisis normativo: procesar secciones del Income-tax Act (por ejemplo s.194C o s.194Q) y obtener un AST con clausulas operativas etiquetadas y sin tokens sin asignar, util para auditoria interna de cumplimiento.
- Conversion de textos estatutarios a logica ejecutable: la pipeline compila el texto de un estatuto en un grafo de reglas con `evaluateLiveRuleGraph`, lo que permite simular condiciones de aplicabilidad sobre casos concretos en entornos de legaltech.
- Construccion de bases de conocimiento legales trazables: las etiquetas de actores, terminos definidos y referencias cruzadas permiten generar grafos de dependencias entre secciones y detectar externos no resueltos (`unresolvedExternals[]`).
- Revision de contratos y politicas internas: reutilizar los escaneres simbolicos y los estudiantes para marcar operadores deonticos y de override, facilitando la deteccion de polaridad negativa (`unless`) en clausulas.
- Despliegue en infraestructura sin GPU: al ejecutarse en ONNX INT8 sobre CPU con un tamano de repo de 0,2 GB, es adecuado para entornos de desarrollo, prototipado o procesamiento por lotes en portatiles o servidores modestos.
- Investigacion en parsing legal neuro-simbolico: el modelo sirve como base reproducible para experimentos de destilacion de ModernBERT a MiniLM y para comparar enfoques deterministas frente a neuronales en dominios de derecho corporativo y comercial.
- Validacion de perdida de informacion en pipelines de IA legal: las diez compuertas descritas (cobertura de tokens, offsets, brackets balanceados, integridad del AST) pueden aplicarse como test de regresion al cambiar de modelo o version del compilador.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Si incluye una tabla de atribucion atomica por seccion compilada en vivo (15 secciones, 8.940 tokens, 6.231 atomos, 0 sin etiquetar), con porcentajes de contribucion de cada capa. Extracto de las filas reproducidas en la informacion disponible:

| Seccion | Tokens | Atomos | Neural directo (1B ONNX) | Pool reparado | Simbolico y clase cerrada | Operandos y verbos | Sin etiquetar |
|---|---:|---:|---:|---:|---:|---:|---:|
| s.194C (1961) | 1.134 | 834 | 27,3% (228) | 0,8% (7) | 45,1% (376) | 26,7% (223) | 0 |
| s.194Q (1961) | 426 | 313 | 30,0% (94) | 0,3% (1) | 46,3% (145) | 23,3% (73) | 0 |
| s.37 (2025) | 641 | 424 | 22,2% (94) | 0,5% (2) | 50,2% (213) | 27,1% (115) | 0 |
| s.77 (2025) | 489 | 351 | 16,0% (56) | 0,0% (0) | 56,1% (197) | 27,9% (98) | no disponible |

Ademas, se reporta cobertura lexica del 100,00% (8.940 de 8.940 tokens, 0 sin etiquetar) y un resultado de 15/15 PASS en la auditoria estandar de diez compuertas.

## Requisitos de hardware

- VRAM estimada: no aplica en su configuracion de referencia; el ensemble completo ocupa 153,5 MB en INT8 sobre CPU.
- GPU recomendadas: no se indican GPU concretas; el diseno es CPU-native (ONNX INT8).
- Cabe en GPU de consumo: el artefacto es lo bastante pequeno para ejecutarse en cualquier GPU modesta, aunque no se documenta soporte ni configuracion GPU especifica.
- Opciones de despliegue: runtime ONNX (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.
- El repo ocupa 0,2 GB, lo que incluye los pesos ONNX y artefactos auxiliares.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| law2code-NeuSym-MuStage-Parser-F1 | Token classification legal (ONNX INT8, MiniLM) | No disponible (ensemble de 153,5 MB) | No disponible | Ingles | Apache 2.0 | CPU |
| Modelos legales generalistas tipo Legal-BERT o LEGAL-BERT-SC | Encoder legal (BERT) | No disponible en la informacion | No disponible | Ingles | No disponible | CPU/GPU |
| LLM generalistas para analisis legal (por ejemplo variantes de Mistral o Llama) | Decoder | No disponible en la informacion | No disponible | Multilingue | No disponible | GPU |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas; las filas distintas de la primera son referencias genericas de categoria y carecen de metricas verificadas en este contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se orienta a estatutos estadounidenses de ambito corporativo, comercial, bancario y fiscal, lo que limita la generalizacion a otras jurisdicciones.
- Riesgo de alucinacion: la model card afirma mitigar la alucinacion mediante la capa simbolica determinista, pero las cabezas neuronales pueden producir etiquetados incorrectos en textos fuera de dominio o con estructuras atipicas.
- Limitaciones de contexto e idioma: solo ingles; no se especifica la longitud maxima de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- Caveat de producto: la model card subraya que la pipeline compila el texto escrito de un estatuto y no es software de cumplimiento normativo ("compliance-by-design"); fija `isAuthorizedToDisburse: false` de forma permanente, por lo que no debe emplearse para autorizar pagos ni decisiones financieras.
- Versionado: la documentacion menciona un prototipo anterior de 3 modelos y 6,5 MB sustituido por el ensemble actual, lo que puede generar confusion sobre que artefactos corresponden a cada version.
- Rendimiento de este checkpoint concreto: los datos de la model card corresponden al ensemble completo de seis modelos; no hay metricas aisladas para `law2code-NeuSym-MuStage-Parser-F1`.
- Dependencias externas entre secciones no se resuelven automaticamente; se exponen en `unresolvedExternals[]` y requieren tratamiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage-Parser-F1
- Contacto del autor: mailto:hello@mudraforge.in
- Model card con la tabla de atribucion y detalles del ensemble: https://huggingface.co/MudraForge/law2code-NeuSym-MuStage-Parser-F1
- No se han encontrado papers, repositorios ni demos adicionales en la informacion proporcionada.
