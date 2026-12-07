# Fgendre/PARTAGES-Camembertav2-Base-QAT-W8A8E32

## Resumen

PARTAGES-Camembertav2-Base-QAT-W8A8E32 es un modelo de lenguaje en frances especializado en el dominio medico, desarrollado por el usuario Fgendre en el contexto del proyecto PARTAGES. Se trata de un fine-tuning de almanach/camembertav2-base (la version v2 de CamemBERT, basada en la arquitectura DeBERTa-v2) sobre el dataset HealthDataHub/PARCOMED_research_only, un corpus de datos clinicos en frances. El modelo resultante se ha sometido a un proceso de cuantizacion consciente del entrenamiento (QAT) para producir pesos INT8 con activaciones INT8 y acumulacion en FP32 (esquema W8A8E32), orientado a inferencia eficiente en produccion.

La tarea declarada en el pipeline es fill-mask, lo que indica que el modelo se ha entrenado o adaptado como modelo de lenguaje enmascarado (MLM) y no como modelo generativo causal. Esto lo situa en la categoria de encoders especializados en comprension del lenguaje biomedico en frances, util para clasificacion, extraccion de entidades, resolucion de ambiguedades terminologicas y otras tareas de NLP clinico.

El modelo es relevante por tres motivos: aplica QAT (una tecnica mas robusta que la cuantizacion post-entrenamiento para preservar calidad en INT8), se especializa en un dominio de alto valor como es el texto clinico en frances, y se publica con licencia MIT aunque el acceso al repositorio esta restringido (gated) y el dataset de entrenamiento es de solo investigacion, lo que introduce una tension importante entre la licencia declarada y las condiciones reales de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer), base CamemBERT v2 |
| Parametros totales | no disponible (CamemBERT v2 base, orden de ~110M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con QAT, esquema W8A8E32 (pesos INT8, activaciones INT8, acumulacion FP32) |
| Idiomas soportados | frances (fr) |
| Licencia | MIT (repositorio con acceso restringido/gated) |
| Formato de pesos | no disponible (repo de 0.0 GB; integracion via transformers) |

## Arquitectura y entrenamiento

El modelo parte de almanach/camembertav2-base, un encoder transformer de la familia DeBERTa-v2 adaptado al frances. Sobre esa base se ha realizado un fine-tuning orientado a la tarea fill-mask utilizando el dataset HealthDataHub/PARCOMED_research_only, un corpus de datos de salud en frances de acceso restringido a investigacion. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas adicionales como DPO o RLHF (poco habituales en encoders MLM).

La innovacion tecnica principal es la cuantizacion consciente del entrenamiento (QAT) con esquema W8A8E32: durante el ajuste fino se simula la cuantizacion a INT8 en pesos y activaciones, manteniendo la acumulacion en FP32 para reducir el error numerico. Esto permite desplegar el modelo con pesos de 8 bits sin la degradacion tipica de la cuantizacion post-entrenamiento (PTQ) en dominios especializados como el medico, donde los terminos poco frecuentes son sensibles a la perdida de precision. No se dispone de informacion sobre el proceso de calibracion, el numero de epocas de QAT ni los hiperparametros empleados.

## Capacidades

- Relleno de mascaras (fill-mask) en frances: prediccion de tokens enmascarados en texto clinico.
- Comprension del lenguaje biomedico en frances: terminologia medica, abreviaturas clinicas y expresiones propias de informes.
- Extraccion de representaciones contextuales utiles para tareas downstream (clasificacion, NER, similitud semantica) mediante fine-tuning adicional o uso como encoder.
- Inferencia eficiente en INT8 gracias a QAT, con menor huella de memoria que la version FP32.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un encoder MLM, no un modelo generativo).
- Capacidades multilingues: limitadas al frances.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Relleno asistido de informes clinicos: dado un texto medico con terminos enmascarados u omitidos, el modelo sugiere el token mas probable segun el contexto, util para autocompletado en herramientas de dictado clinico en frances.
- Extraccion de entidades y normalizacion terminologica: usar las representaciones del encoder como base para un clasificador de entidades (enfermedades, farmacos, procedimientos) en corpus de salud en frances, aprovechando el preentrenamiento de dominio.
- Clasificacion de documentos clinicos: fine-tuning ligero sobre las representaciones del modelo para tareas como codificacion CIM-10, triaje de informes o deteccion de hallazgos relevantes.
- Busqueda semantica en historiales medicos: generar embeddings de fragmentos clinicos para recuperacion de informacion en sistemas de historia clinica electronica en frances, con inferencia INT8 para reducir coste por consulta.
- Desambiguacion de abreviaturas medicas: el modelo puede resolver el significado de siglas ambiguas en contexto mediante la cabeza MLM, apoyando pipelines de normalizacion de texto clinico.
- Prototipado de investigacion en NLP clinico: al estar restringido a investigacion y entrenado sobre PARCOMED, sirve como punto de partida reproducible para experimentos academicos en procesamiento de lenguaje medico frances.
- Despliegue en entornos con recursos limitados: la cuantizacion W8A8E32 permite ejecutar el modelo en CPU o GPU modestas para tareas de inferencia por lotes, reduciendo requisitos de memoria frente a FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un encoder base (~110M parametros) en INT8 cabe holgadamente en menos de 1 GB de pesos, pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) seria suficiente para un encoder base cuantizado, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de un encoder base y la cuantizacion INT8, aunque no se confirma en la informacion.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| PARTAGES-Camembertav2-Base-QAT-W8A8E32 | no disponible (~base) | no disponible | fill-mask | MIT (gated) | QAT INT8, dominio medico frances |
| almanach/camembertav2-base | no disponible (~base) | no disponible | MLM general | no disponible | Modelo base sin especializar ni cuantizar |
| CamemBERT (original) | ~110M | 512 tokens (referencia habitual) | MLM general | MIT | Frances general, sin dominio medico |
| DrBERT (modelo biomedico frances) | no disponible | no disponible | MLM biomedico | no disponible | Alternativa de dominio medico en frances |

Los datos de la comparativa para los modelos alternativos no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Tension licencia/dataset: aunque la licencia declarada es MIT, el entrenamiento usa HealthDataHub/PARCOMED_research_only, un dataset de solo investigacion. Conviene verificar las condiciones reales antes de cualquier uso comercial.
- Modelo MLM, no generativo: no esta disenado para generacion de texto libre, agentes ni razonamiento multi-paso; su uso esta acotado a relleno de mascaras y representaciones.
- Solo frances: no soporta otros idiomas, lo que restringe su aplicabilidad en entornos multilingues.
- Riesgo de alucinacion en terminos medicos: como cualquier MLM, puede predecir tokens plausibles pero clinicamente incorrectos; no debe usarse como fuente de verdad medica sin supervision experta.
- Sesgos del corpus: los datos clinicos pueden contener sesgos demograficos, de codificacion o de practica clinica que se reflejen en las predicciones.
- Falta de informacion tecnica: no se publican detalles de contexto maximo, parametros exactos, formato de pesos ni evaluacion de calidad tras la cuantizacion.
- Escasa validacion externa: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso o validacion por la comunidad.
- Caveat de produccion: al no haber benchmarks publicados, cualquier despliegue deberia acompanarse de una evaluacion propia en el dominio objetivo antes de confiar en el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fgendre/PARTAGES-Camembertav2-Base-QAT-W8A8E32
- Modelo base: https://huggingface.co/almanach/camembertav2-base
- Dataset de entrenamiento: https://huggingface.co/datasets/HealthDataHub/PARCOMED_research_only
