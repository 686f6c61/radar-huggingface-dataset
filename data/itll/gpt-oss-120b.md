# ITLL/gpt-oss-120b

## Resumen

gpt-oss-120b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, disenado para razonamiento de alta capacidad, tareas agenticas y casos de uso generales en produccion. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de copyleft. El repositorio `ITLL/gpt-oss-120b` es una copia del modelo original `openai/gpt-oss-120b`, publicado por el usuario ITLL sin modificaciones aparentes ni documentacion adicional propia.

El modelo emplea una arquitectura Mixture of Experts (MoE) con 117.000 millones de parametros totales y 5.100 millones de parametros activos por token, lo que permite ejecutarlo en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantizacion MXFP4 de los pesos del MoE aplicada durante el post-entrenamiento. Forma parte de la serie gpt-oss junto al modelo menor gpt-oss-20b.

Es relevante porque combina razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento, capacidades de function calling y ejecucion de codigo, todo ello con un formato de respuesta armonizado (harmony) que OpenAI exige para su correcto funcionamiento. La ficha se basa en la model card del modelo original de OpenAI, ya que el repositorio de ITLL no aporta informacion tecnica adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 117.000 millones |
| Parametros activos | 5.100 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (post-entrenamiento de los pesos del MoE); pesos en 8-bit y mxfp4 segun tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture of Experts: de los 117.000 millones de parametros totales, solo 5.100 millones se activan por token, lo que reduce el coste computacional por inferencia manteniendo una gran capacidad de representacion. Los pesos del MoE fueron cuantizados a MXFP4 durante el post-entrenamiento, y todas las evaluaciones publicadas se realizaron con esa misma cuantizacion, lo que permite ejecutar el modelo en una unica GPU de 80 GB.

El modelo fue entrenado con el formato de respuesta harmony de OpenAI y debe utilizarse exclusivamente con ese formato, ya que de lo contrario no funciona correctamente. Se distribuye como modelo ajustable mediante fine-tuning de parametros. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO aplicados.

## Capacidades

- Generacion de texto y razonamiento de alta capacidad, con esfuerzo de razonamiento configurable (bajo, medio, alto) segun latencia y caso de uso.
- Acceso completo a la cadena de pensamiento (etiquetas think), orientado a depuracion y confianza en las salidas, no a mostrarse al usuario final.
- Function calling nativo y soporte de agentes.
- Navegacion web integrada.
- Ejecucion de codigo Python.
- Salidas estructuradas (Structured Outputs).
- Fine-tuning completo de parametros.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento de alta complejidad en produccion: el modelo puede resolver problemas de varios pasos con esfuerzo de razonamiento alto, adecuado para analisis tecnico y cientifico donde la precision prima sobre la latencia.
- Agentes autonomos con herramientas: gracias al function calling nativo y a la ejecucion de codigo Python, puede construir pipelines que consulten APIs, ejecuten scripts y encadenen pasos multi-turno.
- Generacion y depuracion de codigo: la ejecucion de Python integrada permite validar fragmentos generados antes de devolverlos, util en asistentes de desarrollo.
- Navegacion web automatizada: el soporte de browsing permite construir flujos de investigacion y extraccion de informacion actualizada.
- Salidas estructuradas para integracion en sistemas: la capacidad de Structured Outputs facilita generar JSON validado para backends y pipelines de datos.
- Despliegue en una unica GPU de 80 GB: al caber en una H100 o MI300X con cuantizacion MXFP4, es viable para entornos de produccion con requisitos de privacidad que exigen inferencia on-premise.
- Ajuste fino para dominios especializados: al ser fine-tunable y tener licencia Apache 2.0, puede adaptarse a verticales concretas sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo original indica que gpt-oss-120b cabe en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) con cuantizacion MXFP4. No se dispone de estimaciones para otras cuantizaciones.
- GPU recomendadas: NVIDIA H100 (80 GB) y AMD MI300X (80 GB) para el modelo completo.
- GPU de consumo: no se confirma que quepa en GPUs consumer; el modelo menor de la serie (gpt-oss-20b) esta pensado para 16 GB de memoria, pero gpt-oss-120b no.
- Opciones de despliegue: Transformers (pipeline y `transformers serve`), vLLM (version 0.10.1+gptoss con wheels especificos), PyTorch/Triton con implementaciones de referencia, Ollama (`ollama pull gpt-oss:120b`) y LM Studio (`lms get openai/gpt-oss-120b`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b | 117.000 M | 5.100 M | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-20b | 21.000 M | 3.600 M | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada en la informacion disponible es con gpt-oss-20b, el modelo menor de la misma serie, orientado a menor latencia y uso local o especializado.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato harmony; de lo contrario no funciona correctamente.
- La cadena de pensamiento completa no esta pensada para mostrarse al usuario final.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero conviene revisar los terminos del modelo original de OpenAI.
- El repositorio `ITLL/gpt-oss-120b` es una copia sin documentacion tecnica propia; para produccion conviene referenciar el repositorio oficial `openai/gpt-oss-120b`.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face (copia): https://huggingface.co/ITLL/gpt-oss-120b
- Repositorio oficial del modelo: https://huggingface.co/openai/gpt-oss-120b
- Coleccion gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Model card (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del modelo: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
