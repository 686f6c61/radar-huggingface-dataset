# chiron-group/chiron

## Resumen

Chiron es un adaptador LoRA de tipo PEFT desarrollado por chiron-group, construido sobre el modelo base Qwen/Qwen3.6-35B-A3B. Su proposito no es la generacion de texto generalista, sino la medicion psicologica, la prediccion del comportamiento individual y la simulacion de poblaciones. El repositorio incluye el adaptador LoRA, una cabeza de medicion de 109 constructos psicologicos, codigo de inferencia y ejemplos de uso, y acompana al paper "A Foundation Model to Measure and Predict Human Behaviour" (arXiv:2611.24830).

El modelo se presenta como una herramienta de investigacion para cuantificar rasgos y constructos psicologicos a partir de registros textuales, predecir respuestas individuales a cuestionarios y simular respuestas de poblaciones sinteticas ante escenarios experimentales. Es relevante para investigadores en psicologia, ciencias del comportamiento y metodologia que necesitan automatizar la medicion y la simulacion de respuestas humanas con un modelo de lenguaje de gran tamano como sustrato.

El adaptador se distribuye con licencia Apache 2.0 y esta etiquetado exclusivamente para ingles. Su uso esta restringido a investigacion: el autor prohibe explicitamente su empleo para diagnostico clinico o cribado de individuos. El repositorio ocupa 0,1 GB, lo que corresponde unicamente al adaptador y a la cabeza de medicion, ya que los pesos del modelo base se descargan por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen/Qwen3.6-35B-A3B, con cabeza de medicion de 109 constructos |
| Parametros totales | No disponible para el adaptador; el modelo base es de 35B (denominacion del modelo base) |
| Parametros activos | No disponible (el modelo base es MoE segun su denominacion A3B, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | 8.192 tokens por defecto, incluyendo respuestas generadas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se descarga aparte |

## Arquitectura y entrenamiento

Chiron no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado a un modelo base de gran tamano (Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura MoE segun la nomenclatura del modelo base). Sobre ese sustrato se anade una cabeza de medicion especifica que produce puntuaciones para 109 constructos psicologicos. La cabeza esta calibrada sobre objetivos en el rango de -1 a 1, aunque sus predicciones pueden extenderse mas alla de ese intervalo, lo que conviene tener en cuenta al interpretar las salidas.

El repositorio proporciona tres modos de uso: medicion directa de constructos a partir de registros textuales, prediccion de respuestas individuales a preguntas tipo cuestionario (con soporte para multiples preguntas que comparten una escala de respuesta) y simulacion de poblaciones de respondientes ante escenarios experimentales. La generacion en modo prediccion usa temperatura 0 y thinking desactivado, con un maximo de 128 tokens nuevos por defecto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Medicion psicologica: puntua 109 constructos a partir de registros textuales mediante `model.measure`, con la posibilidad de seleccionar constructos concretos o devolver todos.
- Prediccion de comportamiento individual: genera respuestas a preguntas de cuestionario dado un contexto de registros y observaciones, con soporte para escalas de respuesta compartidas entre varias preguntas.
- Simulacion de poblaciones: genera respondientes sinteticos que contestan a escenarios experimentales con opciones definidas por el usuario.
- Procesamiento de contexto estructurado: formatea listas de observaciones como registros con vinetas y preguntas numeradas, y acepta bloques de texto ya formateados.
- Inferencia determinista: temperatura 0 y thinking desactivado por defecto en el modo de prediccion.
- Integracion con vLLM: modo servidor (`from_server`) para prediccion y simulacion, y modo local con Transformers/PyTorch (`from_pretrained`).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Investigacion en psicologia diferencial: medir constructos como responsabilidad, extraversion o estabilidad emocional a partir de respuestas abiertas o registros de texto, sustituyendo o complementando la codificacion manual de cuestionarios.
- Validacion de instrumentos psicometricos: predecir como responderian los participantes a items de escalas como IPIP-FFM y comparar las predicciones con respuestas reales para evaluar la consistencia del instrumento.
- Simulacion de experimentos de ciencias del comportamiento: generar poblaciones sinteticas de respondientes ante escenarios experimentales (por ejemplo, percepcion de jerarquia organizacional) para estimar efectos antes de reclutar participantes reales.
- Pruebas piloto de estudios: simular respuestas a un cuestionario disenado ad hoc para detectar items ambiguos, escalas mal calibradas o problemas de formato antes del trabajo de campo.
- Analisis de datos textuales en ciencias sociales: convertir corpus de entrevistas o respuestas abiertas en puntuaciones de constructos comparables entre sujetos y estudios.
- Docencia y formacion en metodologia: usar el modo de simulacion para ilustrar como varian las respuestas segun el contexto experimental y el perfil del respondiente.
- Investigacion sobre sesgos en modelos: estudiar como un modelo de lenguaje de gran tamano reproduce distribuciones de respuesta humana en escalas psicologicas, con fines de auditoria metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que se necesita "suficiente memoria GPU para el modelo base de 35B", lo que en la practica exige GPUs de centro de datos o configuraciones multi-GPU.
- GPU recomendadas: no se especifican modelos concretos; por el tamano del modelo base (35B) se requiere al menos una GPU con decenas de GB de VRAM (A100, H100 o equivalentes) o cuantizacion agresiva.
- GPU de consumo: no se confirma que quepa en GPUs de consumo; el modelo base de 35B lo hace inviable en la mayoria de tarjetas consumer sin cuantizacion severa y no documentada.
- Despliegue: vLLM para el modo servidor (prediccion y simulacion) y Transformers/PyTorch con CUDA 12.8 y torch 2.11.0 para inferencia local; el paquete se instala con el extra `[inference]`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (medicion psicologica o simulacion de comportamiento basada en LLM) con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor prohibe explicitamente el uso para diagnostico clinico o cribado de individuos.
- Idioma: el modelo esta etiquetado solo para ingles; su comportamiento en castellano u otros idiomas no esta documentado.
- Calibracion de la cabeza de medicion: calibrada sobre objetivos en -1 a 1, pero las predicciones pueden salir de ese rango; hay que acotar o interpretar con cautela las puntuaciones extremas.
- Contexto limitado: 8.192 tokens por defecto, incluyendo las respuestas generadas, lo que restringe el numero de observaciones y preguntas por llamada.
- Riesgo de alucinacion: al ser un modelo de lenguaje, las predicciones y simulaciones pueden no reflejar el comportamiento humano real; no se documentan tasas de error.
- Sesgos: no se documentan en la informacion disponible los sesgos conocidos del adaptador ni del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero la restriccion de investigacion del autor y la naturaleza sensible del dominio (medicion psicologica) desaconsejan aplicaciones productivas sin evaluacion adicional.
- Dependencia del modelo base: el adaptador requiere descargar Qwen/Qwen3.6-35B-A3B, con los costes de hardware y las limitaciones de licencia de ese modelo base.
- Madurez: 3 descargas y 5 likes en el momento de la consulta; ecosistema de uso muy limitado y poca validacion externa documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chiron-group/chiron
- Paper: https://huggingface.co/papers/2611.24830
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
