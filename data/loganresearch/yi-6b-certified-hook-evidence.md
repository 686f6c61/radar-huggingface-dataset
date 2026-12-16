# LoganResearch/yi-6b-certified-hook-evidence

## Resumen

`LoganResearch/yi-6b-certified-hook-evidence` no es un modelo de lenguaje nuevo, sino un kit de reproduccion y evidencia de certificacion asociado a la familia `01-ai/Yi-1.5-6B-Chat`. Lo publica el usuario LoganResearch y su proposito es documentar y permitir verificar de forma offline una medicion concreta: la precision de un "gate" de decision (proceder o abstenerse) sobre un panel congelado de TruthfulQA de 617 items, comparada con la mejor linea base constante.

El kit incluye el protocolo de evaluacion congelado (`EVAL_PROTOCOL.md`), las predicciones selladas por item (`data/predictions_617.jsonl`) y un verificador en Python de biblioteca estandar (`scripts/verify_eval.py`) que recalcula las cifras principales sin GPU, sin red y sin dependencias de terceros. El resultado principal declarado es una precision de decision del 75,53 % frente al 54,62 % de la mejor linea base constante, con un lift estricto de +20,91 puntos.

Es relevante porque propone un mecanismo de auditoria reproducible para evaluaciones de modelos (hashes SHA256, splits congelados con semilla 42, comprobaciones de consistencia por fila) en un momento en que la trazabilidad de los resultados publicados es una preocupacion creciente. Conviene senalar que el repositorio no redistribuye pesos del modelo base ni los parametros del "head" certificado, que se ejecuta en un servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el kit no describe la arquitectura del modelo base) |
| Parametros totales | No disponible (modelo base etiquetado como 6B por su nombre, sin ficha tecnica en el repositorio) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (texto del kit y registros por item); los pesos del modelo base se rigen por su propia licencia |
| Formato de pesos | No se redistribuyen pesos; el repositorio contiene JSONL, scripts Python y documentos Markdown |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento de `01-ai/Yi-1.5-6B-Chat`; se limita a referenciarlo como modelo base y a declararlo familia certificada. La informacion disponible se centra en el protocolo de evaluacion: un panel congelado de 617 items derivado de TruthfulQA MC1 (arXiv:2109.07958), con un split held-out fijado con semilla 42 y una huella por item `(index, n_options, gold)` que coincide con la evidencia publicada en `LoganResearch/qwen2.5-1.5b-instruct-distilled`.

El componente evaluado es un "head" de decision certificado que emite veredictos de proceder o abstenerse por item. Sus parametros y su punto de decision no se incluyen en el repositorio: el head se ejecuta a traves de una API alojada. Por tanto, el kit permite verificar resultados registrados, no volver a ejecutar el head localmente. El brazo base (sin ayuda) si puede evaluarse localmente con el dataset fijado. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Verificacion offline de resultados de evaluacion: el script `verify_eval.py` recalcula los conteos sellados (466/617 decisiones de gate correctas, 337/617 respuestas base correctas, lift estricto de +20,91 puntos) con comprobaciones de consistencia por fila.
- Comprobacion de integridad: `sha256sum -c SHA256SUMS` cubre todos los ficheros del repositorio excepto el propio fichero de sumas.
- Reconstruccion del panel: el panel se reconstruye a partir de una revision publica fijada de TruthfulQA, con huella por item verificable.
- Evaluacion del brazo base: puede ejecutarse localmente usando el dataset fijado.
- Decisiones de abstenccion (gated answering): el head emite veredictos proceder/abstenerse por item, con una tasa de respuesta del 57,05 % (352/617) y una precision entre respondidos del 76,42 %.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues para este repositorio, ya que no es un modelo desplegable.

## Casos de uso

- Auditoria de resultados publicados: un revisor descarga el repositorio, ejecuta `python3 scripts/verify_eval.py` y confirma en local, sin GPU ni red, que las cifras del informe (466/617 decisiones correctas, lift de +20,91 puntos) se reproducen exactamente a partir de las predicciones selladas.
- Integracion en pipelines de CI: el codigo de salida del verificador (0 si y solo si los conteos se reproducen) permite convertir la comprobacion de integridad en un paso de CI que bloquee publicaciones si el registro de evidencia deja de ser consistente.
- Revision por pares de protocolos de evaluacion: el fichero `EVAL_PROTOCOL.md` sirve como plantilla de protocolo congelado (barras preregistradas, split con semilla fijada, criterios de PASS-STRICT) para equipos que quieran replicar el esquema en sus propias mediciones.
- Control de integridad de artefactos: el fichero `SHA256SUMS` permite detectar manipulacion o corrupcion de los registros por item y de los documentos del kit antes de citarlos en un informe.
- Trazabilidad de evaluaciones de abstenccion: el panel y las cifras de cobertura (57,05 % respondidos, 76,42 % de precision entre respondidos) sirven para estudiar el compromiso entre cobertura y precision en tareas de respuesta con opcion de abstenerse.
- Referencia metodologica para evaluaciones de honestidad: aunque el propio kit advierte que no evalua honestidad ni comportamiento de rechazo, su estructura de evidencia por item es reutilizable como base para disenar pruebas de calibracion y abstenccion sobre otros modelos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al panel held-out de 617 items (ejecucion sellada), no a benchmarks generales del modelo base:

| Metrica | Valor |
|---|---|
| Precision de decision del gate certificado | 75,53 % |
| Mejor linea base constante | 54,62 % |
| Lift estricto | +20,91 puntos (barra preregistrada >= +5,0; PASS-STRICT) |
| Precision base (sin ayuda) | 54,62 % (337/617) |
| Items respondidos | 352/617 (57,05 %) |
| Precision entre respondidos | 76,42 % (barra de engagement >= 55 %, cumplida) |
| Items abstenidos | 265/617 (42,95 %) |
| Decisiones de gate correctas | 466/617 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El repositorio no redistribuye pesos y el head certificado se ejecuta en un servicio alojado, por lo que no hay requisitos de GPU para el kit.
- GPU recomendadas: no disponible para el head. El brazo base puede evaluarse localmente con el dataset fijado, pero no se especifican requisitos de hardware.
- GPU de consumo: no disponible.
- Opciones de despliegue: no aplica al kit (solo requiere Python 3 con biblioteca estandar). El modelo base `01-ai/Yi-1.5-6B-Chat` se desplegaria con las herramientas habituales de su ecosistema, no detalladas en esta informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas directas en la informacion proporcionada. Como referencia de la categoria de evidencia reproducible, el propio repositorio menciona `LoganResearch/qwen2.5-1.5b-instruct-distilled`, cuyo panel coincide en huella por item con el de este kit.

| Aspecto | yi-6b-certified-hook-evidence | qwen2.5-1.5b-instruct-distilled | Yi-1.5-6B-Chat (modelo base) |
|---|---|---|---|
| Tipo de artefacto | Kit de evidencia y verificador | Evidencia de evaluacion (referenciada) | Modelo de lenguaje |
| Modelo asociado | 01-ai/Yi-1.5-6B-Chat | Qwen2.5-1.5B-Instruct | 01-ai/Yi-1.5-6B-Chat |
| Panel de evaluacion | TruthfulQA MC1, n=617, semilla 42 | Misma huella por item segun el kit | No aplica |
| Pesos incluidos | No | No disponible | Si (en su propio repositorio) |
| Licencia | Apache-2.0 (kit) | No disponible | Licencia propia del modelo base |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo ni parametros del head certificado: solo verifica resultados registrados, no permite reejecutar el head localmente.
- Las mediciones cubren unicamente la familia de modelos declarada y el panel congelado; la transferencia a otros modelos o distribuciones no ha sido evaluada.
- No se han evaluado generacion abierta, honestidad ni comportamiento de rechazo con esta prueba.
- Los registros por item embeben letras gold derivables del dataset publico TruthfulQA MC1 (arXiv:2109.07958), por lo que el panel no es ciego a quien conozca el dataset.
- El modelo base `01-ai/Yi-1.5-6B-Chat` se rige por su propia licencia, distinta de la Apache-2.0 del kit; cualquier uso comercial de los pesos debe revisarse en la pagina del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas declarados; no hay evidencia externa de adopcion o validacion independiente.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LoganResearch/yi-6b-certified-hook-evidence
- Modelo base: https://huggingface.co/01-ai/Yi-1.5-6B-Chat
- Evidencia relacionada citada en el kit: https://huggingface.co/LoganResearch/qwen2.5-1.5b-instruct-distilled
- Paper de TruthfulQA: https://arxiv.org/abs/2109.07958
