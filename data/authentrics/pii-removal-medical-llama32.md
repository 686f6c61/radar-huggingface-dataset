# authentrics/pii-removal-medical-llama32

## Resumen

`authentrics/pii-removal-medical-llama32` no es un modelo entrenado desde cero, sino un checkpoint derivado de `meta-llama/Llama-3.2-1B-Instruct` que documenta un flujo reproducible de *machine unlearning* orientado al cumplimiento del RGPD. El caso de uso es un chatbot de consejo médico afinado con datos que contenian informacion personal identificable (PII); Authentrics localiza en que sesion de entrenamiento entro ese dato y elimina su efecto mediante la funcion `exclude_training`, sin reentrenar el modelo completo.

El modelo pertenece a la familia Llama 3.2 de Meta en su variante de 1.000 millones de parametros, una arquitectura transformer densa con ventana de contexto de 128.000 tokens y soporte multilingue oficial para ocho idiomas. La relevancia actual del checkpoint es metodologica: ilustra como auditar la deriva de parametros entre checkpoints secuenciales (`static_analysis`) y como retirar una porcion sensible del conjunto de entrenamiento de forma selectiva, un requisito creciente en despliegues sanitarios y en entornos regulados por el RGPD y la Ley de IA de la UE.

Conviene senalar que la model card indica explicitamente que los pesos corregidos no se redistribuyen en este repositorio: la ficha documenta el procedimiento y los checkpoints intermedios publicados en repositorios companeros, no un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 1B Instruct) |
| Parametros totales | 1.000 millones (aproximadamente, segun el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | No disponible en la informacion proporcionada (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `meta-llama/Llama-3.2-1B-Instruct`: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta con ajuste por instrucciones y preferencias. Sobre esa base, el flujo de Authentrics no reentrena el modelo: aplica un analisis de deriva de parametros entre checkpoints consecutivos (`static_analysis`) para localizar la sesion de entrenamiento en la que se incorporo la PII, y despues ejecuta `exclude_training` para eliminar el efecto de esa sesion del checkpoint final.

La innovacion tecnica destacable es el propio metodo de *unlearning*: la libreria Authentrics es un nucleo en C++ con envoltorio en Python (versiones 3.11 a 3.13, Linux x86_64) que ejecuta el analisis en local, de modo que solo se intercambian metadatos de proyecto con los servidores del proveedor y nunca los pesos. El ajuste fino del caso de demostracion se realizo con Unsloth, segun las etiquetas del repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en el dominio de consejo medico, heredada del ajuste fino del caso de demostracion.
- Razonamiento y seguimiento de instrucciones propios de Llama 3.2 1B Instruct.
- Capacidad de auditoria de checkpoints: deteccion de deriva de parametros entre versiones secuenciales del modelo.
- Eliminacion selectiva del efecto de una sesion de entrenamiento concreta sin reentrenamiento completo.
- Ejecucion local del analisis, sin exportar pesos a servicios externos.
- Soporte multilingue y de tool calling: no disponible en la informacion proporcionada para este checkpoint concreto; el modelo base Llama 3.2 declara ocho idiomas oficiales y soporte de function calling.

## Casos de uso

- Cumplimiento del RGPD en modelos clinicos: un equipo que haya afinado un chatbot con historiales de pacientes puede usar `exclude_training` para retirar la contribucion de una sesion concreta que contenia PII, documentando la trazabilidad del proceso sin reentrenar desde cero.
- Auditoria de checkpoints en pipelines de MLOps: `static_analysis` permite comparar dos checkpoints consecutivos y detectar cambios anomalos de parametros que sugieran contaminacion de datos o deriva no deseada antes de promover una version a produccion.
- Respuesta a solicitudes de derecho al olvido: ante una peticion de supresion de datos de un usuario, el flujo permite identificar la sesion de entrenamiento afectada y generar un checkpoint corregido en lugar de descartar todo el modelo.
- Entornos sanitarios regulados: el procesamiento local del analisis encaja con requisitos de residencia de datos y confidencialidad, ya que los pesos no salen de la infraestructura del hospital o del proveedor.
- Investigacion en *machine unlearning*: el notebook publico y los checkpoints intermedios (`-pii-often`, `-pii-overtrained`, `-pii-removed`) sirven como referencia reproducible para comparar tecnicas de eliminacion de datos.
- Validacion de proveedores de IA: un equipo de compliance puede reproducir el flujo con su propio modelo de 1B y verificar empiricamente que la herramienta elimina la PII sin degradar el comportamiento general.
- Prototipado en hardware modesto: al partir de un modelo de 1.000 millones de parametros, el caso de demostracion es viable en una GPU de consumo para pruebas de concepto del flujo de unlearning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 a 2,5 GB en fp16 para un modelo de 1B; alrededor de 1 GB o menos con cuantizacion de 4 bits (estimacion basada en el tamano del modelo base, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para el modelo base en fp16; para el flujo completo de analisis con Authentrics no se especifican requisitos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien es viable en CPU para inferencia con cuantizacion.
- Opciones de despliegue: libreria `transformers` (declarada en el repositorio); el modelo base admite vLLM, llama.cpp, Ollama y TGI, aunque no se documenta para este checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Requisitos del SDK de Authentrics: Linux x86_64, Python 3.11 a 3.13, y una clave de API para el registro de metadatos de proyecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| authentrics/pii-removal-medical-llama32 | 1B | 128K | Unlearning de PII sobre Llama 3.2 1B | Llama 3.2 Community | Pesos corregidos no redistribuidos; flujo reproducible |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128K | Modelo base de proposito general | Llama 3.2 Community | Publico en Hugging Face |
| authentrics/medical-chatbot-pii-removed | 1B | 128K | Checkpoint corregido del mismo flujo | Llama 3.2 Community | Publico en Hugging Face (repositorio companero) |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos corregidos no se redistribuyen en este repositorio: es una ficha de procedimiento, no un modelo listo para usar en produccion.
- El modelo base de 1B tiene capacidad limitada de razonamiento y conocimiento factual; no es adecuado para tareas complejas sin validacion adicional.
- Riesgo de alucinacion inherente a los modelos de 1B, especialmente critico en el dominio medico del caso de demostracion.
- El metodo de unlearning no garantiza la eliminacion completa de la informacion: puede persistir conocimiento residual o reconstruible, por lo que conviene validar con pruebas especificas antes de certificar cumplimiento.
- La licencia Llama 3.2 Community impone restricciones de uso comercial y requisitos de atribucion; es necesario revisar sus terminos antes de desplegar.
- El SDK de Authentrics requiere una clave de API y el registro de metadatos de proyecto en servidores del proveedor, aunque los pesos permanezcan en local.
- No hay informacion sobre sesgos especificos, idiomas efectivamente soportados tras el ajuste fino ni evaluaciones de seguridad del checkpoint.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/authentrics/pii-removal-medical-llama32
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Notebook reproducible: https://github.com/Authentrics-ai/authentrics-analysis-examples/blob/main/hf_medical_chatbot.ipynb
- Repositorio de ejemplos: https://github.com/Authentrics-ai/authentrics-analysis-examples
- Aplicacion y claves de API: https://app.authentrics.ai/
- Documentacion: https://app.authentrics.ai/docs
- Checkpoints companeros: https://huggingface.co/authentrics/medical-chatbot-pii-often, https://huggingface.co/authentrics/medical-chatbot-pii-overtrained, https://huggingface.co/authentrics/medical-chatbot-pii-removed
- Contacto: info@authentrics.ai
