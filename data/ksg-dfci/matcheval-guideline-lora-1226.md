# ksg-dfci/MatchEval-Guideline-LoRA-1226

## Resumen

MatchEval-Guideline-LoRA-1226 es un adaptador LoRA (PEFT) sobre el modelo base ksg-dfci/MatchEval-1226, desarrollado por ksg-dfci, que responde a una unica pregunta clinica por nota: si la nota documenta que se realizo un paso concreto de un protocolo de estudio (por ejemplo, "CT de torax", "test de HER2" o "colonoscopia"). Cada respuesta es una probabilidad de "si" que se obtiene en un solo forward pass, evaluando todos los pasos de workup de un paciente simultaneamente sobre la misma nota.

El adaptador se ha destilado a partir de etiquetas a nivel de nota generadas por NVIDIA Nemotron 3.5 Super sobre pacientes sinteticos y pasos de las guias NCI PDQ, y forma parte de la release MatchMiner-AI 1226. Su relevancia practica reside en que habilita comprobaciones de concordancia con guias clinicas (guideline-concordance) sin evaluacion autonoma paso a paso por clínicos, actuando como senal de cribado para revision posterior.

Es un adaptador muy ligero (el repositorio ocupa 0,0 GB en disco) que debe fusionarse sobre una copia privada de MatchEval-1226; el modelo base original se deja intacto para puntuacion paciente-trial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre MatchEval-1226; tipo exacto del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA ligero; repo de 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible; las notas de mas de 24.000 caracteres se trocean en partes con solapamiento de 500 caracteres |
| Tipos de cuantizacion | No disponible; la carga oficial usa bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | other (lfm1.0) |
| Formato de pesos | safetensors (PEFT/LoRA) sobre ksg-dfci/MatchEval-1226 |

## Arquitectura y entrenamiento

MatchEval-Guideline-LoRA-1226 es un adaptador LoRA que se fusiona sobre el modelo base MatchEval-1226 (revision `6de6f5ece6c2ef387f1076a80066d23335fd46f0`). El base expone una API propia (`System One`) accesible via `engine`, que recibe una instruccion fija (`prompts/decision.workup_note.state.txt`), la nota con cabecera formateada (numero, fecha y tipo) y, para cada paso de workup, una instruccion de pregunta (`prompts/decision.workup_note.done.txt`) con nombre y detalles. Las respuestas se emiten como valores tipo `noul` (probabilidad de "si"). El adaptador fue destilado a partir de etiquetas a nivel de nota generadas por NVIDIA Nemotron 3.5 Super sobre pacientes sinteticos emparejados con pasos de las guias NCI PDQ.

Los datos de entrenamiento proceden del dataset `ksg-dfci/mmai-synthetic-1226`: 3.400 pacientes sinteticos muestreados con semilla 23 (3.000 de train, 200 de validacion, 200 de test; tras eliminar dos pacientes sin pasos de workup quedan 2.998, 200 y 200). Se usan todas las notas sinteticas de cada paciente (46.317 notas), que se convierten en 40.753 unidades de nota en train, 2.791 en validacion y 2.774 en test. Los pasos de guia provienen de los catalogos NCI PDQ construidos por el pipeline de guias de MatchMiner-AI y publicados en el mismo dataset bajo `guideline_catalogs/pdq/`; cada paciente se empareja con su espacio de guia PDQ mas cercano segun similitud coseno de TrialSpace-1226. No se documenta en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Clasificacion binaria (probabilidad de "si") de si una nota clinica documenta un paso concreto de un protocolo de workup oncológico, en un solo forward pass.
- Evaluacion simultanea de multiples pasos de workup de un paciente sobre la misma nota.
- Distincion semantica entre estados: "hecho/resultado/administrado/realizado antes" (Yes) frente a "solicitado/programado/planificado/recomendado/ofrecido/rechazado/comentado/pendiente" (No).
- Manejo de notas largas mediante troceado en partes con solapamiento de 500 caracteres; la respuesta de la nota es el maximo entre sus partes.
- Agregacion a nivel de paciente en codigo: el maximo P(done) sobre las notas del paciente, con umbral configurable (0,5 por defecto).
- Integracion con el paquete `matchminer_ai` (`review_patient_workup_note_by_note`) para obtener estado (met, not met, unknown) y evidencia por paso.
- Integracion directa con Transformers y PEFT mediante `trust_remote_code=True`.
- No disponible evidencia de soporte de tool calling, agentes, multimodalidad, thinking mode u otras capacidades generales.

## Casos de uso

- Revision de concordancia con guias en oncologia: dado un paciente con notas sinteticas (o reales bajo responsabilidad del usuario) y una lista de pasos NCI PDQ, el modelo devuelve P(done) por paso y nota, y el codigo agrega por paciente para identificar pasos documentados frente a no documentados.
- Cribado previo a revision clinica: la salida es una senal de cribado que ordena pasos candidatos a revision por un clinico, evitando revisar manualmente todas las notas y todos los pasos.
- Deteccion de pasos "solicitados pero no realizados": al distinguir explicitamente ordenes/solicitudes/planes frente a resultados documentados, permite alertar de pasos planificados sin evidencia de ejecucion.
- Control de calidad de documentacion clinica: ayuda a auditar si las notas documentan correctamente pruebas realizadas, ya que un paso hecho pero no documentado se lee como no hecho.
- Integracion en pipelines MatchMiner-AI: el adaptador se fusiona en una copia privada de MatchEval-1226 y se usa como `note_decision_model` para comprobaciones de guideline-concordance sin alterar el modelo base empleado en puntuacion paciente-trial.
- Procesamiento por lotes de notas largas: al trocear notas de mas de 24.000 caracteres en partes con solapamiento y usar el maximo de P(done), permite procesar historiales extensos sin perder evidencia repartida entre secciones.
- Evaluacion de pacientes sinteticos para investigacion: uso del dataset mmai-synthetic-1226 y del adaptador para reproducir experimentos de concordancia con guias sin exponer datos reales de pacientes.
- Carga ligera en entornos de investigacion: al ser un LoRA sobre MatchEval-1226 ejecutado en bfloat16 via Transformers, puede desplegarse en entornos con GPU donde no se requiere un servidor de inferencia de alto throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; el adaptador es ligero (repo de 0,0 GB) y se ejecuta fusionado sobre MatchEval-1226 en bfloat16, por lo que el requisito dominante es el del modelo base, cuyo tamano no se especifica.
- GPU recomendadas: no disponibles; el ejemplo oficial ejecuta el modelo en CUDA (`.to("cuda")`), sin especificar gama.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: Transformers + PEFT (`trust_remote_code=True`) en proceso; el autor indica que vLLM no sirve esta arquitectura.
- Latencia y throughput estimados: no disponibles.
- Nota de uso: fijar las revisiones del base (`6de6f5ece6c2ef387f1076a80066d23335fd46f0`) y del adaptador (`9aaf3d724a03af086181e9372c484649dfdb14f0`) al cargar.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. El referente directo es el modelo base ksg-dfci/MatchEval-1226 sobre el que se aplica el LoRA (el adaptador anade la tarea de decision de workup por nota). No disponible informacion de alternativas de la misma categoria.

## Limitaciones y advertencias

- Uso exclusivamente para investigacion (research use only): las respuestas son senales de cribado sujetas a revision por clinicos.
- Las salidas no constituyen juicios sobre la calidad de la atencion del paciente.
- Sesgo estructural de documentacion: un paso realizado pero no documentado en las notas se lee como no realizado.
- No evalua si un paso aplica al paciente; solo si esta documentado como hecho.
- Entrenado sobre pacientes y notas sinteticos (dataset mmai-synthetic-1226); el comportamiento sobre datos reales requiere validacion externa.
- Umbral de agregacion por paciente (0,5 por defecto) debe elegirse tras revisar resultados en datos reales.
- Dependencia de `trust_remote_code=True` y de codigo propio del modelo base; no soportado en vLLM segun el autor.
- Licencia "other" (lfm1.0): revisar terminos antes de uso comercial o distribucion.
- Idioma y cobertura linguistica no documentados.
- Es posible que el adaptador dependa de la revision concreta del modelo base para fusionarse correctamente; no fijar revisiones puede romper la carga.

## Enlaces

- [Hugging Face - ksg-dfci/MatchEval-Guideline-LoRA-1226](https://huggingface.co/ksg-dfci/MatchEval-Guideline-LoRA-1226)
- [Modelo base - ksg-dfci/MatchEval-1226](https://huggingface.co/ksg-dfci/MatchEval-1226)
- [Dataset - ksg-dfci/mmai-synthetic-1226](https://huggingface.co/datasets/ksg-dfci/mmai-synthetic-1226)
- [Coleccion MatchMiner-AI 1226](https://huggingface.co/collections/ksg-dfci/matchminer-ai-1226-6b02079780cbeb2146ee081c)
- [ArXiv 2412.17228](https://arxiv.org/abs/2412.17228)
