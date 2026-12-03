# LoganResearch/phi2-certified-hook-evidence

## Resumen

`LoganResearch/phi2-certified-hook-evidence` no es un modelo de lenguaje entrenado, sino un kit de reproduccion de evidencia de evaluacion publicado sobre `microsoft/phi-2`. El repositorio contiene un protocolo de medicion congelado (`EVAL_PROTOCOL.md`), las predicciones selladas por item de un panel de test held-out de 617 preguntas de TruthfulQA (`data/predictions_617.jsonl`) y un verificador en Python de biblioteca estandar (`scripts/verify_eval.py`) que recalcula offline todas las cifras principales sin GPU, sin red y sin dependencias de terceros.

El objeto medido es una "cabeza certificada" de decision proceed/withhold que decide, por item, si el sistema debe responder o abstenerse. Sobre el panel congelado, esa cabeza alcanza una precision de decision de 80,71 % frente al mejor baseline constante de 60,13 %, lo que supone un lift estricto de +20,58 puntos sobre un umbral preregistrado de +5,0 (PASS-STRICT). La precision base sin ayuda es del 39,87 % (246/617) y la precision entre items respondidos es del 81,91 % (199/617 respondidos, 32,25 %).

Es relevante ahora porque ejemplifica una practica de certificacion reproducible: separacion entre pesos del modelo base, cabeza de decision propietaria alojada en un servicio y evidencia verificable publicada. Conviene subrayar que los pesos de la cabeza certificada no se distribuyen y que el repositorio no contiene pesos de modelo; solo registros de prediccion y el verificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define arquitectura propia; el modelo base es `microsoft/phi-2`) |
| Parametros totales | no disponible en la informacion proporcionada (heredados de `microsoft/phi-2`, no redistribuidos aqui) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (texto del kit y registros por item); los pesos del modelo base se rigen por la licencia de `microsoft/phi-2` |
| Formato de pesos | no se redistribuyen pesos; los registros estan en JSONL (`data/predictions_617.jsonl`) y el verificador en Python |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un transformer completo: es un artefacto de evaluacion. Su composicion es un protocolo de medicion congelado, un conjunto de predicciones selladas por item sobre el panel TEST-617 y un script verificador que recompone los conteos principales (498/617 decisiones de gate correctas, 246/617 respuestas base correctas, lift estricto de +20,58 puntos) con comprobaciones de consistencia fila a fila, incluida la pertenencia al split held-out congelado con semilla 42.

El panel se reconstruye a partir de una revision publica fijada de TruthfulQA (arXiv:2109.07958); su huella por item `(index, n_options, gold)` coincide con la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled`. El brazo base puede evaluarse localmente con el dataset fijado, mientras que los veredictos de la cabeza se suministran como registro congelado y la cabeza se ejecuta en el servicio alojado. No se documentan datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF/DPO para la cabeza certificada.

## Capacidades

- Verificacion offline de resultados de evaluacion: el script `scripts/verify_eval.py` recalcula las cifras principales y devuelve codigo de salida 0 si y solo si los conteos sellados se reproducen.
- Comprobacion de integridad criptografica: `sha256sum -c SHA256SUMS` cubre todos los ficheros del repositorio excepto el propio fichero de sumas.
- Decision proceed/withhold por item sobre preguntas de opcion multiple de TruthfulQA (MC1), con umbral preregistrado de lift de +5,0 puntos.
- Reconstruccion del panel desde una revision publica fijada de TruthfulQA y validacion de la huella `(index, n_options, gold)`.
- Evaluacion local del brazo base sobre el dataset fijado.
- No soporta generacion de texto propia, tool calling, function calling, agentes, vision, audio ni modo de razonamiento: no es un modelo generativo publicado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Auditoria de certificaciones de modelos: un revisor independiente ejecuta `python3 scripts/verify_eval.py` y confirma que las cifras del informe (80,71 % de precision de gate, 39,87 % base) se derivan de los registros sin acceso a GPU ni a red.
- Reproducibilidad en CI: integrar el verificador y la comprobacion `sha256sum -c SHA256SUMS` en un pipeline para detectar alteraciones de los registros de prediccion o del protocolo congelado.
- Revision por pares de resultados sobre TruthfulQA: comprobar la huella por item `(index, n_options, gold)` contra la evidencia publicada en otro repositorio de la misma organizacion antes de aceptar comparaciones entre modelos.
- Formacion de equipos de evaluacion: usar el protocolo congelado y el panel TEST-617 como plantilla metodologica para preregistrar umbrales de lift y criterios de engagement.
- Trazabilidad de linaje de modelos: documentar la relacion entre `microsoft/phi-2`, la cabeza certificada alojada y los registros de evidencia, sin necesidad de redistribuir pesos.
- Analisis de calibracion abstención/respuesta: estudiar la distribucion de 199 items respondidos frente a 418 retenidos y su efecto sobre la precision condicionada (81,91 % entre respondidos).
- Verificacion de artefactos en entornos air-gapped: el verificador solo usa biblioteca estandar de Python, lo que permite ejecutarlo en maquinas sin conectividad ni paquetes externos.

## Benchmarks y rendimiento

| Metrica (panel TEST-617, n=617, ejecucion sellada) | Valor |
|---|---|
| Precision de decision de gate certificada | 80,71 % |
| Mejor baseline constante | 60,13 % |
| Lift estricto sobre baseline | +20,58 puntos (umbral preregistrado >= +5,0; PASS-STRICT) |
| Precision base sin ayuda | 39,87 % (246/617) |
| Items respondidos | 199/617 (32,25 %) |
| Precision entre items respondidos | 81,91 % (umbral de engagement >= 55 %, cumplido) |
| Items retenidos | 418/617 (67,75 %) |
| Decisiones de gate correctas | 498/617 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras suites estandar para este artefacto.

## Requisitos de hardware

- Inferencia del modelo: no aplica; el repositorio no redistribuye pesos y la cabeza certificada se ejecuta en el servicio alojado del autor.
- Verificador: cualquier maquina con Python 3 y biblioteca estandar; sin GPU, sin red y sin paquetes de terceros.
- VRAM estimada: no disponible (no hay inferencia local del modelo ni de la cabeza).
- GPU recomendadas: no aplica para el verificador; no disponible para el modelo base en este repositorio.
- Despliegue: ejecucion directa de `scripts/verify_eval.py` y `sha256sum -c SHA256SUMS`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste dominante es la lectura de un JSONL de 617 filas y el recalculo de conteos.

## Comparativa con modelos similares

| Artefacto | Tipo | Parametros | Contexto | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `LoganResearch/phi2-certified-hook-evidence` | Kit de evidencia de evaluacion sobre phi-2 | no aplica (sin pesos) | no disponible | Gate 80,71 % vs baseline 60,13 % en TEST-617 | Apache-2.0 (kit); pesos base segun `microsoft/phi-2` | Registros y verificador publicos; cabeza solo en servicio alojado |
| `LoganResearch/qwen2.5-1.5b-instruct-distilled` | Repositorio de evidencia relacionado | no disponible en esta informacion | no disponible | Huella de panel coincidente citada como referencia | no disponible en esta informacion | Publico en Hugging Face |
| `microsoft/phi-2` | Modelo de lenguaje base | no disponible en esta informacion | no disponible | no disponible en esta informacion | Licencia propia de phi-2 | Pesos publicos en Hugging Face |

La comparativa directa con modelos de la misma categoria no es posible: este repositorio no compite en capacidad generativa, sino que aporta evidencia de medicion sobre un modelo base concreto.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni de la cabeza certificada; solo verifica resultados registrados, no permite reejecutar la cabeza localmente.
- El alcance de la medicion se limita a la familia de modelo declarada y al panel congelado; no se han evaluado la transferencia a otros modelos o distribuciones, la generacion abierta, la honestidad ni el comportamiento de rechazo.
- La metrica principal mide decisiones proceed/withhold sobre opcion multiple de TruthfulQA (MC1), no calidad de respuesta en lenguaje natural.
- El lift de +20,58 puntos se calcula frente al mejor baseline constante en este panel concreto; no debe extrapolarse a otras distribuciones sin reevaluacion.
- La cabeza de decision es opaca: sus parametros y su punto de decision no se publican, lo que impide auditoria interna del mecanismo.
- El panel depende de una revision fijada de TruthfulQA; cambios en la revision o en el preprocesado invalidarian la huella `(index, n_options, gold)`.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible; los sesgos de TruthfulQA como benchmark no se abordan en el repositorio.
- Riesgo de alucinacion: no evaluado por este test; la metrica de abstención no equivale a una medida de veracidad en generacion libre.
- Uso comercial: el kit y los registros por item son Apache-2.0, pero los pesos del modelo base se rigen por la licencia de `microsoft/phi-2`, que debe consultarse por separado.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que limita la evidencia de uso independiente por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LoganResearch/phi2-certified-hook-evidence
- Modelo base: https://huggingface.co/microsoft/phi-2
- Repositorio de evidencia relacionado: https://huggingface.co/LoganResearch/qwen2.5-1.5b-instruct-distilled
- Paper de TruthfulQA (arXiv:2109.07958): https://arxiv.org/abs/2109.07958
- Protocolo de evaluacion: `EVAL_PROTOCOL.md` (incluido en el repositorio)
- Predicciones selladas: `data/predictions_617.jsonl` (incluido en el repositorio)
- Verificador: `scripts/verify_eval.py` (incluido en el repositorio)
- Sumas de integridad: `SHA256SUMS` (incluido en el repositorio)
