# mdba/libras-temporal-sign-activity-detector

## Resumen

El modelo `mdba/libras-temporal-sign-activity-detector` es un clasificador temporal experimental orientado a la deteccion de actividad de sinalizacion (posible uso de lengua de signos brasileña, Libras) en videos. Lo publica el autor `mdba` en Hugging Face bajo la libreria `libras-translation`, con pipeline declarado `video-classification` y pesos serializados en formato `joblib`. No es un modelo neuronal de gran escala con una arquitectura publica y documentada: la model card describe un artefacto de clasificacion por ventanas temporales sobre caracteristicas de pose, manos y flujo de movimiento, con un esquema de features denominado `temporal-landmark-flow-v1` y una version `temporal-window-activity-v1`.

El problema que aborda es acotado: recorrer un video y marcar intervalos donde puede haber sinalizacion, devolviendo intervalos ordenados con estado, una margen no calibrada y la opcion de abstenerse cuando la evidencia es insuficiente. Es relevante como pieza de preprocesado en un pipeline mayor de traduccion o anotacion de Libras: sirve para descartar tramos sin actividad y reducir el coste de pasos posteriores de reconocimiento o glosado. El propio autor advierte de que el modelo no identifica Libras de forma validada, no valida traducciones textuales y no aprueba la idoneidad de conjuntos de datos.

No hay datos publicados sobre numero de parametros, longitud de contexto, idiomas soportados ni licencia. El repositorio ocupa 0.0 GB segun Hugging Face, con 0 descargas y 0 likes en el momento de la consulta, y el estado declarado es `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card describe clasificacion temporal por ventanas sobre features de pose, manos y flujo de movimiento: `temporal-landmark-flow-v1`); artefacto serializado con `joblib`, version `temporal-window-activity-v1` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (operacion por ventanas temporales de video, tamano de ventana no especificado) |
| Tipos de cuantizacion | No disponible (pesos `joblib`, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | No disponible (dominio de aplicación: Libras, portugues de Brasil en la documentacion) |
| Licencia | No disponible |
| Formato de pesos | `joblib` (`signing-activity-temporal-experimental-20261225T211000Z-temporal-v1.joblib`) con metadatos y SHA-256 en JSON |

## Arquitectura y entrenamiento

La model card no documenta una arquitectura neuronal concreta con capas, dimensiones o atencion. Lo que declara es el esquema de caracteristicas (`temporal-landmark-flow-v1`, es decir, evidencia temporal de pose, manos y movimiento) y el esquema de salida (`temporal-window-activity-v1`), empaquetados en un artefacto `joblib`. El modelo examina el video por ventanas y produce intervalos ordenados con estado, una margen no calibrada y una indicacion de incertidumbre, y puede abstenerse cuando la evidencia no sostiene una decision. No se especifica si emplea un modelo lineal, un arbol o un clasificador sobre embeddings preextraidos.

En el primer experimento descrito, los videos de V-LIBRASIL y MINDS-Libras se usaron como ejemplos preliminares de actividad, y videos de HMDB51 como candidatos a ejemplos negativos, no como prueba de ausencia de sinalizacion. Cada ventana heredo la etiqueta del video completo; especialistas no marcaron el inicio y el fin de cada signo. Se añadieron mezclas sinteticas para probar el comportamiento cerca de cortes, pero el autor advierte de que no sustituyen a ejemplos reales revisados por personas. Al proceder los positivos y los negativos candidatos de conjuntos distintos, el modelo puede haber aprendido diferencias de camara, resolucion o escenario. No se documenta RLHF, DPO ni un procedimiento de calibracion de probabilidades.

## Capacidades

- Deteccion de actividad candidata de sinalizacion en video mediante ventanas temporales, con salida de intervalos ordenados.
- Uso de evidencia temporal de pose, manos y movimiento de acuerdo con el esquema `temporal-landmark-flow-v1`.
- Salida con estado, margen no calibrada e indicacion de incertidumbre por tramo.
- Mecanismo de abstencion experimental: el modelo puede no decidir cuando la evidencia es debil.
- Preservacion de la proveniencia del video y del artefacto cargado.
- Procesado por lotes de carpetas de video mediante `predict_folder`.
- No confirmado: identificacion de la lengua Libras, validacion de traduccion textual, glosado, evaluacion de calidad de conjuntos de datos o calculo del score de Dataset Readiness (declarado como no implementado ni validado).
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multimodalidad texto-vision fuera del analisis del video.

## Casos de uso

- Curacion automatica de corpus de Libras: pasar una carpeta de videos por `predict_folder` para obtener intervalos candidatos con actividad y descartar las grabaciones sin movimiento relevante antes de la revision humana, reduciendo el volumen que llega a etiquetadores expertos.
- Segmentacion previa en pipelines de traduccion: dividir el video en tramos con actividad candidata para enviar solo esos tramos a un reconocedor o a un anotador de glosas, evitando procesar minutos de video estatico o sin sinalizacion.
- Control de calidad de grabaciones de campo: lanzar la inferencia sobre material nuevo y usar la salida de incertidumbre y abstencion para marcar que videos o tramos requieren revision manual prioritaria.
- Prototipado de lineas base academicas: emplear el modelo como referencia experimental comparable frente a clasificadores temporales propios, usando los mismos 1.862 videos de prueba citados por el autor y la metrica de balanced accuracy contra etiquetas heredadas.
- Filtrado en herramientas de anotacion asistida: integrar la API Python del SDK para precargar segmentos sugeridos en la interfaz de un etiquetador humano, que confirma, recorta o rechaza los intervalos propuestos.
- Analisis de archivos historicos o sin metadatos: extraer la proporcion de tiempo con actividad candidata en cada video para estimar si un lote de material grabado es aprovechable antes de invertir en transcripcion manual.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son sobre la tarea de clasificacion contra etiquetas debiles heredadas (no sobre identificacion validada de Libras):

| Prueba | Resultado |
|---|---|
| Balanced accuracy contra etiquetas debiles heredadas (videos fuera de entrenamiento) | 0.9758 |
| Balanced accuracy del modelo anterior sobre los mismos 1.862 videos | 0.9929 |
| Cobertura de decision con la regla experimental de abstencion | 79,29 % de las ventanas |
| Concordancia con etiquetas heredadas en las ventanas con decision | 99,67 % |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de benchmarks estandar de traduccion de lengua de signos. El autor indica que esta comparacion no mide el acierto en identificar Libras: las etiquetas no estan confirmadas por especialistas y las probabilidades no estan calibradas. Tampoco se pueden calcular falsos positivos y falsos negativos fiables para identificacion de Libras por falta de un conjunto de prueba revisado por especialistas.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no publica numero de parametros ni huella de memoria, y el repo ocupa 0.0 GB segun Hugging Face.
- GPU recomendadas: no disponibles; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; al no especificarse tamano de modelo ni extraccion de features, no puede afirmarse que quepa en una GPU concreta.
- Opciones de despliegue: integracion via SDK Python del proyecto (`python -m pip install ./sdk` y `libras_translation.model.hub.TemporalActivityHubModel`), y CLI local del proyecto con `uv run libras modelo validar --video ... --atividade-temporal ...`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencia critica: el resultado depende del pipeline de extraccion de pose, manos y flujo de movimiento que alimenta el esquema `temporal-landmark-flow-v1`; su coste computacional no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mdba/libras-temporal-sign-activity-detector` | Deteccion de actividad de sinalizacion en ventanas de video (`joblib`) | No disponible | No disponible | No disponible | Publico en Hugging Face, 0 descargas, 0 likes, estado experimental |
| Modelo anterior del mismo proyecto | Clasificacion de actividad por ventanas | No disponible | No disponible | No disponible | Cita el autor que obtuvo 0.9929 de balanced accuracy en los mismos 1.862 videos; no se identifican pesos publicados |
| Otros modelos de reconocimiento de lengua de signos | No aplicable a esta comparativa | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos publicados para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado explicitamente experimental y no validado cientificamente (`EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`).
- El modelo detecta actividad candidata: no identifica Libras de forma validada, no valida una traduccion textual y no decide la idoneidad para traduccion sin glosas.
- Sesgo probable por procedencia de los datos: los positivos provienen de V-LIBRASIL y MINDS-Libras y los negativos candidatos de HMDB51, de modo que puede haber aprendido diferencias de camara, resolucion o escenario en lugar de sinalizacion; el test realizado no elimina esa posibilidad.
- Etiquetado debil: cada ventana hereda la etiqueta del video completo y los limites de cada signo no fueron marcados por especialistas.
- Probabilidades no calibradas: la margen reportada no es interpretable como probabilidad.
- No existen falsos positivos y falsos negativos fiables para identificacion de Libras; falta un conjunto de prueba revisado por especialistas.
- La regla de abstencion deja sin decision el 20,71 % de las ventanas segun la cobertura publicada, lo que traslada ese volumen a revision humana.
- El score de Dataset Readiness esta declarado como no implementado ni validado.
- Licencia no disponible: no puede asumirse uso comercial antes de consultar al autor.
- La documentacion y los mensajes de la interfaz estan en portugues; el SDK y los nombres de artefactos pueden cambiar dado el caracter experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdba/libras-temporal-sign-activity-detector
- Conjunto de datos V-LIBRASIL (mencionado como fuente de ejemplos positivos): no disponible enlace directo en la informacion proporcionada
- Conjunto de datos MINDS-Libras (mencionado como fuente de ejemplos positivos): no disponible enlace directo en la informacion proporcionada
- Conjunto de datos HMDB51 (mencionado como fuente de candidatos negativos): no disponible enlace directo en la informacion proporcionada
- Repositorio del SDK `libras_translation`: no disponible enlace en la informacion proporcionada
