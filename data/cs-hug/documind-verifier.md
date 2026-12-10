# cs-hug/documind-verifier

## Resumen

DocuMind claim verifier (M2) es un clasificador de texto en ingles desarrollado por el usuario cs-hug como componente del proyecto DocuMind, un asistente documental de codigo abierto. Su funcion es determinar si un pasaje de un documento respalda una afirmacion concreta, devolviendo una de tres etiquetas: `yes` (el pasaje respalda la afirmacion), `partial` (el nucleo esta presente pero falta un detalle) o `no` (el pasaje no respalda la afirmacion). Se trata, por tanto, de un verificador de evidencia de granularidad fina orientado a la deteccion de alucinaciones en sistemas RAG.

El modelo deriva de `cross-encoder/nli-deberta-v3-xsmall`, un cross-encoder de DeBERTa-v3 en su variante xsmall, afinado sobre 1054 pares (pasaje, afirmacion) y exportado a ONNX para ejecutarse en CPU sin PyTorch. Su relevancia practica reside en el patron de uso: DocuMind lo consulta primero y solo recurre a un LLM para las afirmaciones en las que el clasificador tiene baja confianza, lo que reduce coste y latencia en la verificacion de respuestas.

El modelo es deliberadamente pequeno y especializado: no genera texto, no razona de forma abierta y solo trabaja con pasajes en ingles truncados a 384 tokens. Su publicacion es reciente (diciembre de 2026) y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3 xsmall (text-classification) |
| Parametros totales | no disponible (modelo base DeBERTa-v3-xsmall; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Pasaje truncado a 384 tokens; longitud maxima del modelo base no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el autor no detalla variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) + `tokenizer.json` + `verifier.json` (mapeo indice de salida a etiqueta) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe el par (pasaje, afirmacion) de forma conjunta y produce una clasificacion de tres clases (`yes`, `partial`, `no`). Parte de `cross-encoder/nli-deberta-v3-xsmall`, una variante reducida de DeBERTa-v3 entrenada originalmente para inferencia de lenguaje natural. El autor lo ha afinado con los scripts de `training/m2_verifier/` del repositorio DocuMind, ejecutables en CPU gratuita o en GPU de Kaggle/Colab, y lo ha exportado a ONNX Runtime para inferencia en CPU sin dependencia de PyTorch.

El conjunto de entrenamiento consta de 1054 pares (pasaje, afirmacion). Las afirmaciones, de fidelidad mixta, fueron generadas por un LLM sobre pasajes de documentos de dominio publico, y cada par fue etiquetado por el verificador LLM de DocuMind, comprobando la cita de evidencia contra el pasaje. La particion train/test se realiza por pasaje para evitar filtracion. Ademas, 72 pares de test fueron etiquetados manualmente. No se documenta el uso de RLHF ni DPO; el etiquetado es automatico con validacion manual parcial.

## Capacidades

- Clasificacion de soporte de evidencia: dado un pasaje y una afirmacion, devuelve `yes`, `partial` o `no`.
- Deteccion de desajustes parciales: distingue entre respaldo completo y respaldo con un detalle ausente o incorrecto.
- Verificacion de fidelidad en pipelines RAG: pensado para comprobar si las respuestas generadas estan respaldadas por el contexto recuperado.
- Enrutamiento por confianza: el autor lo integra con un umbral de confianza (>= 0.96) para decidir que afirmaciones resuelve el clasificador y cuales se derivan al LLM.
- Inferencia en CPU: via ONNX Runtime, sin necesidad de GPU ni de PyTorch.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Verificacion de respuestas en sistemas RAG: tras recuperar pasajes y generar una respuesta, el modelo comprueba cada afirmacion contra el pasaje fuente y marca las no respaldadas antes de mostrarla al usuario.
- Filtrado previo a la llamada al LLM: con el umbral de confianza del autor, aproximadamente el 52% de las afirmaciones se resuelven sin invocar al LLM, lo que reduce coste y latencia en produccion.
- Auditoria de resumenes automaticos: comprobar si cada frase de un resumen esta respaldada por el documento original, detectando afirmaciones anadidas o distorsionadas.
- Control de calidad en atencion al cliente basada en documentacion: verificar que las respuestas del bot a preguntas sobre politicas o manuales se apoyan en el texto oficial.
- Validacion de citas en asistentes legales o administrativos: comprobar que una afirmacion sobre un documento publico esta efectivamente contenida en el pasaje citado.
- Etiquetado asistido de pares (pasaje, afirmacion): usar el modelo como preetiquetador en la construccion de datasets de fidelidad, derivando los casos de baja confianza a revision humana o a un LLM.
- Moderacion de contenido factual en foros o documentacion interna: senalar afirmaciones que no encuentran respaldo en la fuente de referencia.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Concordancia con el verificador LLM (pasajes reservados) | 83.0% |
| Concordancia binaria (respaldado vs no respaldado) | 84.4% (kappa 0.67) |
| Afirmaciones resueltas sin llamada al LLM (confianza >= 0.96) | 52%, con 94.0% de acierto |
| Conjunto etiquetado a mano: LLM / modelo / modelo+LLM | 88.9% / 80.6% / 90.3% |
| Velocidad por afirmacion en CPU | 135 ms |

El autor indica explicitamente que el modelo queda por debajo del objetivo del proyecto (90% de concordancia con el verificador LLM por si solo, frente al 83.0% obtenido), y que por ello solo se confia en el por encima del umbral de confianza. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX y esta disenado para ejecutarse en CPU sin PyTorch; el autor reporta 135 ms por afirmacion.
- VRAM estimada: no disponible; al ejecutarse en CPU via ONNX Runtime no requiere GPU.
- GPU recomendadas: no aplica para el flujo previsto; no se documentan requisitos de GPU.
- Cabe en GPU de consumo: si, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (flujo documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 135 ms por afirmacion en CPU segun el autor; el verificador LLM de referencia no ha sido cronometrado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DocuMind verifier (M2) | Cross-encoder DeBERTa-v3 xsmall | no disponible | 384 tokens de pasaje | Apache-2.0 | 83.0% de concordancia con verificador LLM; inferencia ONNX en CPU |
| `cross-encoder/nli-deberta-v3-xsmall` (base) | Cross-encoder NLI | no disponible | no disponible | no disponible en la informacion | Modelo base sin el ajuste especifico de verificacion de evidencia |
| Verificador LLM de DocuMind | LLM generativo | no disponible | no disponible | no disponible | Mayor precision en el conjunto manual (88.9%), pero con coste de llamada por afirmacion |

No se dispone de datos de otros verificadores de evidencia comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo procesa pasajes en ingles; no hay soporte multilingue declarado.
- El pasaje se trunca a 384 tokens, por lo que la evidencia situada mas alla de ese limite no se evalua.
- Las afirmaciones largas con multiples hechos son mas dificiles de clasificar correctamente.
- La etiqueta `partial` es la menos fiable, segun el propio autor; por eso los veredictos de baja confianza se derivan al LLM.
- La concordancia del 83.0% con el verificador LLM queda por debajo del objetivo del proyecto (90%); no debe usarse como unico mecanismo de verificacion.
- El etiquetado del conjunto de entrenamiento es automatico (generado por un LLM), con solo 72 pares de test revisados manualmente, lo que puede introducir sesgos del verificador de referencia.
- Riesgo de alucinacion: el modelo no genera texto, pero puede clasificar erroneamente como respaldada una afirmacion no soportada, especialmente con evidencia parcial o ambigua.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan garantias ni soporte.
- Modelo sin descargas ni validacion externa en el momento de la ficha; su madurez en produccion fuera del proyecto DocuMind no esta contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cs-hug/documind-verifier
- Repositorio DocuMind backend: https://github.com/cs-gitrp/documind-backend
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-xsmall
