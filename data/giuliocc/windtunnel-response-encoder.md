# Giuliocc/windtunnel-response-encoder

## Resumen

`Giuliocc/windtunnel-response-encoder` es un encoder de frases experimental derivado por fine-tuning de `sentence-transformers/all-MiniLM-L6-v2`, publicado por el autor Giuliocc dentro del proyecto TACITUS. Su proposito no es la generacion de texto ni la recuperacion semantica generica, sino la reproduccion determinista de distribuciones de respuesta a encuestas: dado un instrumento de encuesta concreto (pregunta, opciones y celda demografica), el modelo estima la distribucion de respuestas registradas.

El proyecto lo etiqueta explicitamente como `diagnostic-only`: es un artefacto de investigacion sobre distribucion de respuestas, no un servicio de prediccion de opinion publica. La model card documenta un limite de transferencia externo severo: en cuatro preguntas del U.S. Census HTOPS (junio de 2025) el encoder obtuvo un error total variation de 42,0627 % frente a 42,0623 % de un predictor uniforme, es decir, ligeramente peor que adivinar al azar.

Su relevancia es metodologica y de gobernanza de modelos: ilustra un caso de modelo publicado con puertas de promocion cerradas, evaluacion negativa documentada y replay verificado por hash, lo que resulta util como referencia para diseno de evaluaciones y para entender los limites de los encoders de frases aplicados a datos de encuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (fine-tuning de `sentence-transformers/all-MiniLM-L6-v2`) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base MiniLM-L6 tiene del orden de 22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base MiniLM-L6 soporta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explicitamente; el repo ocupa 0,0 GB y el runtime carga artefactos verificados por SHA-256 junto con ficheros del modelo base MiniLM colocados en `path/base/` |
| Pipeline | no disponible |
| Relacion con modelo base | fine-tune de `sentence-transformers/all-MiniLM-L6-v2` |
| Revision citada en Quickstart | `500e701541f0a11e484613ced7df0a48d92a6340` |
| Fecha de creacion | 2026-11-27 |
| Ultima actualizacion | 2026-12-05 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder de frases compacto basado en MiniLM, y se presenta como un fine-tune del mismo (`base_model_relation: finetune`). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO; esos datos figuran como no disponibles. Lo que si se documenta es el mecanismo de inferencia: el modulo `runtime.py` expone `predict(model_dir, request)`, que verifica cada artefacto cargado y el mapeo de identificadores de opcion, y que exige un manifiesto SHA-256 de confianza, un ID de pregunta, un hash completo del instrumento, una celda demografica gruesa y un modo explicito.

El diseno es deliberadamente conservador: ante cambios de redaccion, contexto previo, idioma, opciones, celdas no soportadas o modos de oleadas futuras, el runtime devuelve abstencion. Las probabilidades emitidas son distribuciones de respuestas registradas (incluida la incertidumbre ofrecida) condicionadas a responder; los registros ausentes, omitidos o no preguntados se excluyen. El replay de linea base y entre oleadas usa solo la biblioteca estandar de Python. Los pesos aprendidos originales no cambiaron en la ultima actualizacion, que anadio evidencia de replay local verificado y evaluacion; los candidatos de reemplazo no superaron las puertas de promocion.

## Capacidades

- Estimacion de distribuciones de respuesta a items de encuesta para instrumentos exactos y celdas demograficas soportadas (12 celdas CES: cuatro bins de edad por tres bins de educacion).
- Replay determinista de instrumentos: verificacion de integridad por SHA-256 de manifiestos, artefactos y mapeos de opciones.
- Abstenccion explicita ante instrumentos modificados, celdas no soportadas, cambios de idioma o modos de oleadas futuras.
- Replay de linea base y entre oleadas usando unicamente la biblioteca estandar de Python.
- Salida de distribuciones de respuestas registradas condicionadas a responder, con incertidumbre ofrecida incluida.
- No soporta generacion de texto, razonamiento libre, codigo, matematicas, vision, tool calling ni comportamiento de agente; el pipeline no esta definido en Hugging Face.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Auditoria metodologica de modelos de encuesta: el modelo sirve como caso de estudio reproducible para evaluar como se documenta una puerta de promocion cerrada, con evaluacion negativa publicada y hashes que identifican bytes concretos.
- Replay de resultados historicos: un investigador puede reproducir distribuciones de respuesta registradas sobre instrumentos CES exactos usando `runtime.py::predict` con el manifiesto SHA-256 y el hash completo del instrumento, sin dependencias externas mas alla de la biblioteca estandar.
- Control de integridad en pipelines de investigacion: el mecanismo de verificacion de artefactos y mapeos de opciones puede reutilizarse como patron para garantizar que una evaluacion se ejecuta sobre la revision exacta del modelo y del instrumento.
- Deteccion de deriva de instrumentos: al abstenerse ante cambios de redaccion, contexto o opciones, el runtime actua como salvaguarda que impide extrapolar predicciones a preguntas reformuladas.
- Referencia negativa en benchmarks de transferencia: el resultado en HTOPS (42,0627 % de error total variation frente a 42,0623 % uniforme) sirve como linea base documentada para comparar futuros encoders de distribucion de respuestas.
- Docencia y formacion en evaluacion de modelos: el caso ilustra por que un modelo con pesos publicados y licencia permisiva puede no ser apto para uso prospectivo, y como se comunica esa restriccion en la model card.
- Analisis de sesgo de cobertura: al documentar que CES es un panel opt-in emparejado con `commonweight` y no una muestra probabilistica, el modelo ayuda a explicar que las distribuciones no incorporan sesgo de cobertura ni de no respuesta.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden a la evaluacion de transferencia externa a HTOPS (cuatro preguntas del U.S. Census, junio de 2025, tres familias):

| Metrica | Encoder | Predictor uniforme |
|---|---|---|
| Error total variation medio por familia (igual peso) | 42,0627 % | 42,0623 % |
| Half multiclass Brier esperado | 0,327794 | 0,327778 |

La prueba es retrospectiva y no condicionada, con una mezcla fija arbitraria sobre las 12 celdas CES del modelo, y deja la puerta de promocion cerrada. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al derivar de MiniLM-L6 (del orden de 22,7 M de parametros), la huella esperada es muy reducida, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles; el modelo no requiere GPU para el replay de linea base, que usa solo la biblioteca estandar de Python.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no hay confirmacion en la documentacion.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El unico camino documentado es el runtime propio (`runtime.py::predict`) con dependencias de `requirements.txt` y los ficheros del modelo base MiniLM colocados en `path/base/` segun `INSTALL.md`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Giuliocc/windtunnel-response-encoder` | no disponible (base MiniLM-L6) | no disponible (base: 512 tokens) | Distribucion de respuestas a encuestas (diagnostico) | Apache 2.0 | Hugging Face, 0 descargas |
| `sentence-transformers/all-MiniLM-L6-v2` | del orden de 22,7 M | 512 tokens | Embeddings de frases de proposito general | Apache 2.0 | Hugging Face, ampliamente usado |
| Predictor uniforme (linea base) | 0 | no aplica | Distribucion uniforme sobre opciones | no aplica | Referencia en la evaluacion HTOPS |

No se dispone de otros modelos comparables de distribucion de respuestas en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo marca como `diagnostic-only` y prohibe su uso como servicio de respuesta a preguntas nuevas, transferencia externa a instrumentos HTOPS o no CES como via cualificada, prevision prospectiva o adjudicada por humanos, persuasion, mensajeria politica personalizada o prediccion de personas nombradas.
- Rendimiento inferior al azar en la prueba de transferencia HTOPS: 42,0627 % frente a 42,0623 % de uniforme.
- CES es un panel opt-in emparejado con `commonweight`, no una muestra probabilistica; las celdas edad-educacion son gruesas (cuatro por tres) y no resuelven identidad politica, ubicacion, demografia detallada ni mecanismos causales.
- Los intervalos de referencia publicados condicionan a instrumentos y modelos fijos y excluyen sesgo de cobertura, no respuesta, variacion de entrenamiento e incertidumbre de preguntas o familias nuevas.
- El mismo multiplicador de encuestado se usa en todos los items de los bootstraps emparejados, lo que retiene dependencia entre preguntas repetidas pero no convierte baterias en dominios muestreados independientes.
- Los resultados registrados son historicos y publicos; el lanzamiento no es un estudio prospectivo ni adjudicado por humanos.
- Los hashes de modelo y fuente identifican bytes, no prueban validacion metodologica independiente.
- Solo ingles; cualquier cambio de idioma provoca abstenccion.
- Licencia Apache 2.0: permisiva para uso comercial desde el punto de vista legal, pero las restricciones de uso metodologico de la model card deben respetarse en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de interpretar las distribuciones como predicciones de opinion real cuando son solo reproduccion de respuestas registradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/windtunnel-response-encoder
- Dataset de datos de respuesta original: https://huggingface.co/datasets/Giuliocc/windtunnel-response-data
- Dataset de datos CES entre oleadas: https://huggingface.co/datasets/Giuliocc/windtunnel-ces-cross-wave
- Pagina de investigacion Wind Tunnel: https://windtunnel.tacitus.me/research/response-lab
- Metodos de modelos y datos TACITUS: https://huggingface.co/datasets/Giuliocc/doxa-methods
- Evaluacion agregada de transferencia HTOPS: https://huggingface.co/datasets/Giuliocc/windtunnel-response-data/blob/49d71ee3e38e8dfd3924021b13eb2ce7c98af5d6/external/htops-transfer-v1/evaluation.json
- Protocolo y reproduccion HTOPS: https://huggingface.co/datasets/Giuliocc/windtunnel-response-data/blob/49d71ee3e38e8dfd3924021b13eb2ce7c98af5d6/external/htops-transfer-v1/README.md
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
