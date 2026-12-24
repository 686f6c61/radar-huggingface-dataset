# d33bs/omnimorphic

## Resumen

Omnimorphic es un prototipo de investigacion de tipo *world-model* desarrollado por d33bs (repositorio asociado a WayScience) que predice como se veria una imagen de fluorescencia 3D tras aplicar ediciones locales propuestas sobre mascaras de nucleos, y utiliza esas predicciones para puntuar las ediciones. No es un modelo de lenguaje: es un renderizador de imagenes aprendido acompanado de rankers directos y predictivos, entrenado sobre nueve volumenes anotados de BlastoSPIM.

El bundle publicado (job-148) contiene un renderizador de imagen aprendido y dos rankers entrenados con datos de microscopia de fluorescencia de un solo canal. Su relevancia es metodologica: demuestra que un renderizador aprendido puede reducir el error de imagen frente a un render analitico (0,134 frente a 0,163 de error absoluto medio en validacion), aunque esa mejora de imagen no se traduce en mejoras fiables de segmentacion.

El autor lo posiciona explicitamente como evidencia de investigacion y no como generador de mascaras de produccion: no hay test que muestre una ganancia fiable de segmentacion completa, y la transferencia externa a BBBC050 falla (0,056 frente a 0,508 de panoptic quality). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Renderizador de imagen aprendido mas rankers directos y predictivos (tipo world-model); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision sobre imagenes de microscopia) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`scorers.safetensors`), con ficheros JSON de calibracion, recibo de entrenamiento y checksums SHA-256 |

## Arquitectura y entrenamiento

La arquitectura combina un renderizador de imagen aprendido y rankers (directo y predictivo) que evaluan ediciones propuestas sobre mascaras de nucleos. El modelo opera sobre imagenes de fluorescencia 3D de un solo canal en una unica pasada. La documentacion disponible no detalla el tipo de red, el numero de capas ni el numero de parametros, por lo que esos datos deben consultarse en `docs/model-card.md` del repositorio de GitHub.

El entrenamiento se realizo sobre nueve volumenes anotados de BlastoSPIM (paquete de entrenamiento publico, licencia CC0), con imagenes del archivo de entrenamiento de BlastoSPIM 1.0. No se documenta en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni el uso de RLHF o DPO (no aplica a este tipo de modelo). Como innovacion tecnica destaca el uso de un renderizador aprendido para puntuar ediciones de mascaras en lugar de un criterio heurico o analitico.

## Capacidades

- Prediccion de la apariencia de una imagen de fluorescencia 3D tras ediciones locales propuestas sobre mascaras de nucleos.
- Puntuacion (ranking) de ediciones candidatas mediante ranker directo y ranker predictivo.
- Renderizado de imagen de un solo canal de fluorescencia en una sola pasada.
- Evaluacion comparativa frente a un renderizador analitico (metricas de error absoluto medio).
- Evaluacion de panoptic quality sobre ediciones, orientada a investigacion.
- No dispone de generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en segmentacion 3D de nucleos: usar el renderizador para estimar el efecto visual de ediciones candidatas sobre una mascara y estudiar si la prediccion correlaciona con la calidad de segmentacion real.
- Validacion de pipelines de edicion de mascaras: aplicar ediciones locales propuestas sobre un volumen y obtener una puntuacion automatica antes de ejecutar anotacion manual costosa.
- Benchmark metodologico de world-models biologicos: comparar el error de imagen del renderizador aprendido (0,134 MAE) con un renderizador analitico (0,163 MAE) en datos de validacion.
- Estudio de transferencia externa: evaluar el comportamiento del modelo en datasets distintos de BlastoSPIM (por ejemplo BBBC050) para medir generalizacion, dado que la transferencia documentada es insuficiente (0,056 frente a 0,508 PQ).
- Analisis de sensibilidad a ediciones de borde: reproducir los experimentos de boundary-edit descritos en el repositorio para caracterizar que ediciones afectan mas a la imagen predicha.
- Prototipado academico de rankers para seleccion de candidatos: integrar el ranker directo o predictivo en un bucle de propuesta y seleccion de mascaras dentro de un entorno de investigacion controlado.
- Replicacion de resultados: descargar `scorers.safetensors`, los ficheros de calibracion `calibration-E4.json` y `calibration-E8.json` y el registro `inference-verified.json` para reproducir la inferencia con pesos recargados y verificar checksums con `weights.sha256`.

## Benchmarks y rendimiento

Los unicos datos disponibles son controles de ingenieria del bundle job-148:

| Check (solo ingenieria) | Resultado |
|---|---|
| Error de imagen en validacion, render aprendido vs analitico | 0,134 vs 0,163 de error absoluto medio |
| Panoptic quality en evaluacion, scorer aprendido vs sin ediciones (6 fotogramas) | 0,324 vs 0,309, intervalo pareado al 95 % de −0,012 a +0,039 |
| Transferencia a BBBC050 (variante analitica de borde) | 0,056 vs 0,508 PQ; no transferido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no aplican al dominio de microscopia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB y no se publica el numero de parametros ni el tamao de los tensores).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria `omnimorphic` (library_name declarado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-models para microscopia o puntuacion de ediciones de mascaras de nucleos).

## Limitaciones y advertencias

- Uso limitado a evaluacion de investigacion; el autor advierte explicitamente de que no deben utilizarse las salidas como mascaras de produccion.
- No existe test que demuestre una ganancia fiable de segmentacion completa: el intervalo de confianza pareado del panoptic quality (−0,012 a +0,039) incluye el cero.
- Mejor prediccion de imagen no implica mejor segmentacion, segun el propio autor.
- Transferencia externa fallida a BBBC050 (0,056 frente a 0,508 PQ), por lo que la generalizacion fuera de BlastoSPIM no esta establecida.
- Entrenado sobre nueve volumenes anotados de BlastoSPIM; dataset pequeno y de un solo dominio.
- Soporte para un solo canal de fluorescencia y una sola pasada; no apto para imagenes multicanal.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion de imagen: no se cuantifica; la prediccion del renderizador debe interpretarse como aproximacion.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion, pero los pesos y el codigo estan marcados como prototipo de investigacion.
- No utilizar para diagnostico clinico ni decisiones de anotacion sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/d33bs/omnimorphic
- Repositorio GitHub: https://github.com/WayScience/omnimorphic
- Documentacion del modelo en el repositorio: `docs/model-card.md` (https://github.com/WayScience/omnimorphic)
- Dataset de entrenamiento (BlastoSPIM 1.0, CC0): no se incluye URL directa en la informacion disponible
