# EnyaWoooo/VeloRad

## Resumen

VeloRad es un generador de informes de radiología no autorregresivo desarrollado por el usuario EnyaWoooo. A diferencia de los enfoques habituales basados en decodificadores LLM, VeloRad sintetiza la sección "Findings" de un informe de tomografía computarizada (TC) integrando una EDO de flow-matching en el espacio latente de un T5-small congelado, sin decodificador lingüístico explícito. El modelo parte de tokens de parches 3D producidos por un codificador de TC SigVLP congelado y genera el texto mediante integración diferencial.

El checkpoint publicado corresponde al paso 40k de entrenamiento sobre el conjunto CT-RATE y contiene aproximadamente 0,8B de parámetros (backbone de flow-matching más condicionamiento Perceiver/cross-attention). El codificador SigVLP de aproximadamente 0,3B no se incluye en el repositorio y debe obtenerse por separado. La relevancia del modelo reside en su planteamiento no autorregresivo: sustituye la generación token a token por una integración de EDO, lo que abre una vía alternativa para la generación de texto estructurado en dominios especializados.

El modelo se distribuye con licencia MIT, está implementado en PyTorch y se publica como pesos EMA del generador de informes, sin estado del optimizador. El repositorio ocupa 3,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching no autorregresivo sobre espacio latente de T5-small congelado, con condicionamiento Perceiver/cross-attention |
| Parametros totales | Aproximadamente 0,8B (backbone de flow-matching + condicionamiento); el codificador SigVLP (~0,3B) no se incluye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre CT-RATE, presumiblemente ingles medico, sin confirmacion en la model card) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); configuracion en `config.yml` |

## Arquitectura y entrenamiento

VeloRad es un generador no autorregresivo que opera en el espacio latente de un T5-small congelado. En lugar de decodificar token a token con un LLM, el modelo aprende un campo de velocidades de flow-matching que se integra mediante una EDO (64 pasos en la configuracion de referencia, con `time_schedule: logit_normal`, CFG 1 y self-conditioning CFG 1) para producir la representacion latente del informe, que posteriormente se decodifica con el T5-small congelado. La condicionamiento visual proviene de tokens de parches 3D generados por el codificador SigVLP, un codificador de TC 3D de aproximadamente 0,3B de parametros que no forma parte de este repositorio.

El entrenamiento se realizo sobre el conjunto CT-RATE (dataset `ibrahimhamamci/CT-RATE`), que aporta volúmenes de TC emparejados con informes radiologicos. El checkpoint publicado corresponde al paso 40k y contiene pesos EMA. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO (en un modelo de este tipo no seria el enfoque habitual). La innovacion principal es la sustitucion del decodificador autorregresivo por integracion de EDO en espacio latente congelado.

## Capacidades

- Generacion de la seccion "Findings" de informes de radiologia de TC a partir de tokens de parches 3D de un volumen.
- Generacion de texto no autorregresiva mediante flow-matching con integracion de EDO.
- Condicionamiento multimodal imagen 3D a texto (pipeline `image-to-text`).
- Control del proceso de muestreo mediante configuracion (metodo `ode`, numero de pasos, escalas CFG, self-conditioning, schedule temporal).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales como thinking, vision 2D, audio ni otros.

## Casos de uso

- Generacion automatizada de borradores de informes de TC: el modelo produce la seccion "Findings" a partir de los tokens de parches de un volumen, lo que permite al radiologo partir de un borrador estructurado en lugar de redactar desde cero.
- Investigacion en generacion medica no autorregresiva: sirve como referencia reproducible para estudiar la viabilidad de flow-matching en espacio latente frente a decodificadores LLM en dominios especializados.
- Evaluacion comparativa de encoders 3D: al depender de SigVLP, permite analizar como distintos codificadores de TC afectan a la calidad del informe generado.
- Prototipado en pipelines de investigacion clinica: integrable en scripts de generacion por lotes (`gen_full_val.py`) sobre indices de tokens de parches en formato parquet.
- Analisis de robustez del muestreo: la configuracion expone pasos de ODE y escalas CFG, lo que facilita experimentos de sensibilidad del proceso generativo.
- Docencia y formacion en IA medica: util para ilustrar arquitecturas generativas alternativas a los LLM en un caso de imagen 3D a texto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre validacion de CT-RATE (3.039 volumenes), metrica RadBERT de 18 clases con ponderacion por soporte, a 64 pasos de ODE, CFG 1 y self-conditioning CFG 1:

| Metrica | Valor |
|---|---|
| Precision (RadBERT 18-class, support-weighted) | 0,437 |
| Recall (RadBERT 18-class, support-weighted) | 0,377 |
| F1 (RadBERT 18-class, support-weighted) | 0,403 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (BLEU, METEOR, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 0,8B de parametros en el generador mas el codificador SigVLP (~0,3B), cabe previsiblemente en GPUs consumer de gama alta, aunque la model card no lo confirma.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada; el tamano del repositorio (3,2 GB) sugiere que el generador podria cargarse en GPUs con suficiente memoria, pero no hay datos oficiales.
- Opciones de despliegue: el codigo de referencia se ejecuta mediante `scripts/gen_full_val.py` del repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM autorregresivo).
- Latencia y throughput: no disponibles; dependen del numero de pasos de ODE (64 en la configuracion de referencia).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto, rendimiento y licencia. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeloRad | ~0,8B (+0,3B encoder) | No disponible | F1 0,403 (RadBERT 18-class) | MIT | Hugging Face + GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigacion: no esta validado para uso clinico ni se documenta evaluacion regulatoria; no debe emplearse para diagnostico sin supervision medica.
- Riesgo de alucinacion: como generador de texto, puede producir hallazgos no presentes en la imagen; la metrica F1 de 0,403 indica un margen de error considerable.
- Dependencia externa: requiere el codificador SigVLP (~0,3B) que no se incluye en el repositorio; sin el, el checkpoint no es funcional de extremo a extremo.
- Genera unicamente la seccion "Findings"; no se documenta generacion de otras secciones del informe.
- Idiomas soportados no documentados; el entrenamiento sobre CT-RATE sugiere dominio en ingles, sin confirmacion.
- Longitud de contexto y limites de tokens de entrada no disponibles.
- Estado del optimizador eliminado: el checkpoint no es reanudable para entrenamiento sin pasos adicionales.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, pero las consideraciones regulatorias de software medico siguen aplicando.
- Sin descargas ni likes en el momento de la consulta; ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/EnyaWoooo/VeloRad
- Repositorio de codigo: https://github.com/WongJiayi/VeloRad
- Paper SigVLP: https://arxiv.org/abs/2602.21735
- Dataset CT-RATE: https://huggingface.co/datasets/ibrahimhamamci/CT-RATE
