# jevidence-lab/jevidence-probes

## Resumen

Jevidence-probes es un repositorio de pesos de sondas lineales (linear probes) publicado por jevidence-lab, no un modelo de lenguaje. Cada archivo contiene unos pocos cientos de numeros que convierten los patrones de atencion de un modelo de decision concreto en una puntuacion de evidencia por unidad de contexto (frase, linea o fila de tabla). El repositorio lo firman Andrew Cheng, Jonathan Geuter, David Alvarez-Melis y Adityanarayanan Radhakrishnan, y acompana al articulo arXiv:2611.36493.

La propuesta es relevante porque separa la decision de la explicabilidad: el modelo de decision responde en un solo forward pass y la sonda, entrenada sobre las atenciones de las ultimas posiciones del prompt, ordena las unidades del contexto segun su contribucion a esa respuesta. El repositorio incluye sondas para doce modelos de decision distintos (Jeff-1.1, Gemma 4, Qwen 3.5/3.6, pplx-decider-flash, d3, basal-omni y StartLux-Decision), con ventanas de atencion de 1 a 15 posiciones y entre 256 y 768 pesos por sonda.

Al no ser un modelo generativo, no tiene parametros en el sentido habitual, ni contexto propio, ni capacidad de generar texto: su utilidad depende por completo del modelo de decision al que va asociada cada sonda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas lineales sobre atencion (regresion sin sesgo sobre caracteristicas de atencion); no es un modelo de lenguaje |
| Parametros totales | Entre 256 y 768 pesos por sonda (2H, sin sesgo); no disponible el total agregado del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (depende del modelo de decision asociado) |
| Tipos de cuantizacion | No aplica (pesos en JSON de precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | JSON (un archivo por modelo de decision) |

## Arquitectura y entrenamiento

Cada sonda implementa una suma ponderada de caracteristicas de atencion. Para una unidad de contexto j, se construye el vector b_j concatenando la atencion desde la ultima posicion del prompt A_T[j, :] con la media de la atencion de las K posiciones anteriores, lo que da 2H caracteristicas (H cabezas leidas). La puntuacion es s_j = theta · b_j, con un peso por caracteristica y sin termino de sesgo. Las puntuaciones no estan normalizadas: solo su orden dentro de una misma pregunta tiene significado.

Las sondas cubren doce modelos de decision con configuraciones distintas de capa leida, numero de cabezas y ventana. Por ejemplo, jeff-1.1-large.json lee la capa 10 con H=320 y K=11 (640 pesos), mientras que gemma4-31b.json lee la capa 10 con H=320 y K=3 (640 pesos), y basal-omni-1.0-ultra.json usa K=1. Cada sonda pertenece a un unico modelo en la revision fijada en su archivo y con el formato de prompt del articulo; no transfiere a otro modelo. La model card no detalla el conjunto de entrenamiento de las sondas ni el numero de ejemplos utilizados.

## Capacidades

- Puntuacion de evidencia por unidad de contexto: asigna un valor a cada frase, linea o fila de tabla del contexto.
- Ranking de unidades: permite recuperar las top-k unidades mas relevantes para la decision (metodo `result.top(k)`).
- Decision con probabilidades: el modelo de decision asociado devuelve una opcion y su probabilidad (por ejemplo, `decision: true (p = 0.9995)`).
- Integracion con el codigo de Jevidence: carga directa mediante `Jevidence.load("qwen3.5-4b")`.
- Soporte para doce modelos de decision: Jeff-1.1 Large/Medium/Qwen-27B/Qwen-4B, Gemma 4 31B/12B, Qwen 3.6 27B, Qwen 3.5 4B, pplx-decider-flash-v1.3, d3, basal-omni-1.0-ultra y StartLux-Decision-v1.1-27B.
- No genera texto, no razona de forma autonoma, no soporta tool calling ni agentes, y no tiene capacidades multimodales propias.

## Casos de uso

- Verificacion de afirmaciones sobre documentacion cientifica: dado un claim y un documento (por ejemplo, un ensayo clinico), el modelo de decision responde si el documento lo respalda y la sonda ordena las frases que sustentan la respuesta. Es adecuado porque la sonda senala la evidencia concreta sin necesidad de generar una justificacion.
- Auditoria de respuestas de sistemas RAG: tras recuperar contexto y obtener una respuesta, la sonda puntua que fragmentos del contexto han pesado en la decision, lo que permite detectar respuestas apoyadas en pasajes irrelevantes.
- Revision de contratos y documentos legales: con contextos organizados en lineas o clausulas, la sonda identifica las clausulas que determinan una decision binaria (por ejemplo, si una clausula permite la renovacion automatica).
- Control de calidad en anotacion de datos: para tareas de clasificacion con opciones, la sonda ayuda a revisar si el modelo de decision se apoya en el texto relevante o en artefactos del prompt.
- Analisis de tablas y registros estructurados: al puntuar filas de tabla como unidades, se puede localizar la fila que justifica una decision sobre datos tabulares.
- Investigacion en interpretabilidad: comparar sondas entre modelos (por ejemplo, Qwen 3.5 4B frente a Gemma 4 12B) para estudiar que capas y cabezas concentran la atencion a la evidencia.
- Filtrado previo en pipelines de evaluacion: usar las puntuaciones para descartar contextos en los que ninguna unidad supera un umbral de evidencia antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un leaderboard y un visor de ejemplos, pero no incluye cifras de rendimiento en el texto proporcionado.

## Requisitos de hardware

- Las sondas en si ocupan unos pocos kilobytes (JSON de 256 a 768 numeros): no requieren VRAM apreciable.
- El requisito real lo marca el modelo de decision asociado. La model card indica que la sonda mas pequena (`qwen3.5-4b`) descarga unos 9 GB en el primer uso.
- Para modelos de decision de 27B o 31B (Qwen 3.6 27B, Gemma 4 31B, StartLux 27B, Jeff-1.1 Qwen 27B) se necesita una GPU con VRAM suficiente para el modelo completo o su cuantizacion; no se proporcionan cifras concretas de VRAM en la informacion disponible.
- No se especifican GPU recomendadas, latencia ni throughput.
- Opciones de despliegue: el paquete `jevidence` carga el modelo de decision y la sonda; para los cuatro modelos marcados como "weights only" (pplx-decider-flash-v1.3, d3, basal-omni-1.0-ultra y StartLux-Decision-v1.1-27B) el codigo liberado no incluye loader y hay que ejecutar el modelo con su propio codigo y capturar la atencion manualmente.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada alternativas comparables de sondas de evidencia publicadas con la misma interfaz.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas por si mismo; solo puntua unidades de contexto para un modelo de decision concreto.
- Cada sonda esta ligada a un modelo y a una revision fijada; no transfiere a otros modelos ni a otras versiones.
- Las puntuaciones no estan normalizadas y solo su orden dentro de una misma pregunta es interpretable; no deben compararse entre preguntas.
- Cuatro de las doce sondas no tienen loader en el codigo liberado y requieren capturar la atencion manualmente.
- El idioma soportado es unicamente ingles.
- La model card no documenta sesgos, tasa de alucinacion ni evaluacion cuantitativa; el ejemplo de uso incluye un resumen de ensayo ficticio, por lo que no debe tomarse como evidencia de rendimiento.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el modelo de decision subyacente depende de la licencia de cada uno de esos modelos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente y sin validacion externa publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jevidence-lab/jevidence-probes
- Articulo: https://arxiv.org/abs/2611.36493
- Codigo: https://github.com/andrewncheng/jevidence
- Leaderboard: https://huggingface.co/spaces/jevidence-lab/jevidence-leaderboard
- Ejemplos: https://huggingface.co/spaces/jevidence-lab/jevidence-viewer
- Datos: https://huggingface.co/datasets/jevidence-lab/jevidence-data
