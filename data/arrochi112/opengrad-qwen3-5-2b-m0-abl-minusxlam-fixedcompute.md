# arrochi112/OpenGrad-Qwen3.5-2B-M0-ABL-MinusXLAM-FixedCompute

## Resumen

OpenGrad-Qwen3.5-2B-M0-ABL-MinusXLAM-FixedCompute es un ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor arrochi112 dentro del proyecto OpenGrad. El modelo no es un artefacto de produccion, sino un experimento de ablacion disenado para medir el efecto de eliminar la fuente xLAM del corpus de entrenamiento Canonical-v2. Dado que en dicho corpus xLAM alimenta todos los registros de tipo CALL_PREDICTION, la eliminacion de xLAM suprime simultaneamente una fuente de datos y el unico canal de supervision de prediccion de llamadas del corpus.

El modelo se entrena durante 2.400 pasos (presupuesto fijo de computo del run de referencia) sobre el dataset OpenGrad-ToolPolicy-Canonical-v2-minus-xlam. Su interes es principalmente metodologico: documenta un resultado negativo verificable, en el que el modelo se vuelve mas conservador (mayor precision, menor sobrellamada) pero pierde capacidad de recall de llamadas a herramientas, por debajo incluso del modelo base sin entrenar.

Se publican cuatro checkpoints (600, 1200, 1800 y 2400), siendo el de 1200 el seleccionado mediante la particion DEV. La model card advierte explicitamente de que no es un modelo promocionado, no esta alineado ni ajustado en seguridad, y no debe usarse para uso autonomo de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B) |
| Parametros totales | 2B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | composite-per-source (pesos derivados de Qwen3.5-2B bajo Apache 2.0; datos con terminos CC-BY-4.0 y Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revision 15852e8c) y aplica un ajuste fino supervisado de parametros completos sobre el dataset Canonical-v2 con xLAM eliminado. El entrenamiento se ejecuta durante 2.400 pasos con lotes presupuestados por tokens, lo que implica que el numero de tokens supervisados por paso no es constante. Segun la model card, este brazo registro 7.683.301 tokens supervisados, frente a los 5.678.531 del run de referencia (1,19 veces mas en el brazo de exposicion emparejada y aproximadamente 1,53 veces mas pasadas sobre el corpus en este brazo).

La innovacion metodologica del experimento es la separacion entre identidad de fuente y tipo de supervision. En Canonical-v2, xLAM mapea a todos los registros CALL_PREDICTION y las otras tres fuentes a COMPLETE_TRAJECTORY, de modo que eliminar xLAM elimina tambien el canal completo de supervision de prediccion de llamadas. El autor senala que no puede extraerse ninguna conclusion causal especifica sobre xLAM a partir de este modelo, y que para separar ambas variables haria falta otra fuente de CALL_PREDICTION respaldada por evidencia. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y ajuste fino para politicas de uso de herramientas (tool calling y function calling) sobre el esquema de Qwen3.5.
- Prediccion de llamadas a herramientas en el marco del corpus Canonical-v2, con dos modos de supervision: CALL_PREDICTION y COMPLETE_TRAJECTORY.
- Comportamiento de clarificacion (clarify) ante ambiguedad, medido en la particion confirmatoria.
- Capacidad de respuesta directa sin llamada a herramienta: no medida, ya que la poblacion de evaluacion no contiene ejemplos de respuesta directa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso, agentes, vision, audio o modo thinking: no disponible.

## Casos de uso

- Investigacion sobre ablaciones de datos: el modelo sirve como brazo de control en experimentos que estudian como la eliminacion de una fuente de supervision afecta al comportamiento de llamada a herramientas, comparando contra el run de referencia y el modelo base B0.
- Reproducibilidad de resultados negativos: permite verificar los numeros publicados (call_f1, precision, recall, over_call) sobre la particion confirmatoria de 1.277 ejemplos.
- Estudio de calibracion de umbrales de llamada: al presentar una precision alta (0,7893) y un recall bajo (0,4879), es util para analizar el compromiso entre conservadurismo y cobertura en politicas de invocacion de herramientas.
- Analisis de sobrellamada (over-calling): su tasa de over_call de 0,0716 frente a 0,6238 del modelo base lo convierte en referencia para estudiar cuando un modelo deja de invocar herramientas innecesariamente.
- Docencia y formacion en evaluacion de modelos: ejemplifica como un checkpoint puede ser rechazado por una puerta de regresion (regression.call_recall) pese a mejorar en otras metricas.
- Auditoria de procedencia y trazabilidad: los metadatos de commit, marcas git_dirty y eventos de run permiten estudiar practicas de registro experimental en pipelines de SFT.

## Benchmarks y rendimiento

Particion confirmatoria, 1.277 ejemplos, evaluada una sola vez sobre checkpoint-1200:

| Run | call_f1 | precision | recall | over_call | clarify | unsupp |
|---|---:|---:|---:|---:|---:|---:|
| B0 (sin entrenar) | 0,6264 | 0,4618 | 0,9735 | 0,6238 | 0,1186 | 0,0177 |
| Referencia (corpus completo) @1800 | 0,7470 | 0,7350 | 0,7594 | 0,1505 | 0,7682 | 0,5430 |
| Este brazo (computo fijo) @1200 | 0,6030 | 0,7893 | 0,4879 | 0,0716 | 0,8059 | 0,6026 |
| Brazo de exposicion emparejada @1060 | 0,5557 | 0,8067 | 0,4238 | 0,0558 | 0,8194 | 0,6203 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. La model card indica que la precision de seleccion de herramienta, la validez de argumentos y la validez de esquema no se computaron, y que su ausencia no equivale a cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 2B en precision completa se situaria en el orden de 4-5 GB, y en cuantizacion de 8 bits o 4 bits en torno a 2-3 GB, aunque estas cifras no aparecen en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la libreria declarada es transformers; el tag endpoints_compatible sugiere despliegue mediante Inference Endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 22,6 GB, coherente con la publicacion de cuatro checkpoints completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | call_f1 (confirmatoria) | Licencia | Estado |
|---|---|---|---|---|---|
| Este modelo (ablacion, computo fijo) | 2B | no disponible | 0,6030 | composite-per-source | Artefacto de investigacion, rechazado en puerta |
| OpenGrad referencia (corpus completo) | 2B | no disponible | 0,7470 | no disponible | Rechazado en puerta |
| Brazo de exposicion emparejada | 2B | no disponible | 0,5557 | no disponible | Rechazado en puerta |
| Qwen/Qwen3.5-2B (B0, sin entrenar) | 2B | no disponible | 0,6264 | Apache 2.0 | Modelo base |

Las tres alternativas pertenecen al mismo experimento OpenGrad y comparten modelo base, por lo que la comparacion aisla el efecto del corpus y del presupuesto de computo. No se dispone de comparaciones con otros modelos de tool calling de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de produccion: el autor lo describe explicitamente como artefacto de investigacion sin alineacion ni ajuste de seguridad, no apto para uso autonomo de herramientas.
- Todos los checkpoints de este brazo estan rechazados (REJECTED) en la puerta de regresion regression.call_recall frente a B0; los checkpoints 1800 y 2400 tambien fallan call_f1_retention. Todos los checkpoints del run de referencia fueron igualmente rechazados.
- Recall muy degradado (0,4879 frente a 0,9735 del modelo base): el modelo deja de emitir llamadas que deberia realizar.
- La ablacion no es limpia: elimina xLAM y el canal CALL_PREDICTION a la vez, por lo que no permite afirmaciones causales sobre xLAM.
- Semilla unica: las diferencias pequenas entre brazos requieren replicacion.
- Problemas de procedencia documentados: el brazo de exposicion emparejada se lanzo con cambios sin commitear (git_dirty: true) y existe discrepancia entre el commit registrado en run_start (95a8225) y el de experiment.json, ademas de incoherencia en el flag git_dirty.
- Comportamientos no medidos: precision de seleccion de herramienta, validez de argumentos y validez de esquema; la poblacion de evaluacion carece de ejemplos de respuesta directa.
- El control de exposicion no es concluyente: los pasos no fijan los tokens supervisados, y los checkpoints evaluados vieron menos tokens supervisados que el checkpoint de referencia (3,80M frente a 4,27M).
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; el modelo hereda las limitaciones de sus fuentes publicas, incluidos datos sinteticos e invocaciones de herramientas no verificadas.
- Licencia compuesta: los pesos derivan de Qwen3.5-2B bajo Apache 2.0 (conservar licencia y avisos, indicar modificacion), mientras que los datos de entrenamiento tienen terminos CC-BY-4.0 y Apache-2.0 con atribucion obligatoria; ninguna licencia unica cubre todos los componentes.
- Idiomas soportados no especificados: el rendimiento fuera del comportamiento de frontera de decision para el que fue entrenado sera deficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arrochi112/OpenGrad-Qwen3.5-2B-M0-ABL-MinusXLAM-FixedCompute
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base (revision 15852e8c): https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/LICENSE
- Repositorio del proyecto OpenGrad: https://github.com/arjhinety/OpenGrad
- Dataset de entrenamiento: https://huggingface.co/datasets/arrochi112/OpenGrad-ToolPolicy-Canonical-v2-minus-xlam
