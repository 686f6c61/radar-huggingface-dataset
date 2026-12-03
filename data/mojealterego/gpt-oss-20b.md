# mojealterego/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, publicado bajo licencia Apache 2.0. Forma parte de la familia gpt-oss junto con el modelo mayor gpt-oss-120b, y esta disenado para casos de uso con baja latencia, despliegue local y aplicaciones especializadas. La version aqui referenciada corresponde a una reproduccion alojada por el usuario mojealterego en Hugging Face bajo el identificador mojealterego/gpt-oss-20b.

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE), con 20.914.757.184 parametros totales y aproximadamente 3.600 millones de parametros activos por token, segun la model card original de OpenAI. Los pesos se distribuyen cuantizados en formato MXFP4 para los pesos de las capas MoE, lo que permite ejecutar el modelo dentro de unos 16 GB de memoria, un requisito que lo situa al alcance de GPU de consumo.

Su relevancia actual radica en tres factores: la licencia permisiva Apache 2.0 sin restricciones de copyleft, el soporte nativo del formato de respuesta harmony de OpenAI para funciones de agente, y la posibilidad de ajustar el esfuerzo de razonamiento (low, medium, high) segun la latencia requerida. Todo ello lo convierte en una opcion practica para experimentacion, ajuste fino y despliegue comercial en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 20.914.757.184 (aprox. 21B) |
| Parametros activos | Aprox. 3.600 millones (3.6B) por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 (pesos MoE), 8-bit; soporte de cuantizacion adicional no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 41.3 GB); variantes GGUF via Ollama/LM Studio no confirmadas en la informacion |

## Arquitectura y entrenamiento

gpt-oss-20b es un transformer con mezcla de expertos (MoE) en el que solo una fraccion de los parametros (3.6B de 21B) se activa por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion elevada. Los pesos del modelo fueron post-entrenados con cuantizacion MXFP4 aplicada a las capas MoE, y todas las evaluaciones publicadas por OpenAI se realizaron con esa misma cuantizacion, de modo que el rendimiento reportado corresponde al modelo cuantizado y no a una version en precision completa.

El modelo fue entrenado sobre el formato de respuesta harmony de OpenAI, un esquema de conversacion que estructura los turnos, los canales de razonamiento y las llamadas a herramientas. Segun la model card, el modelo solo debe usarse con dicho formato, ya que de lo contrario no funciona correctamente. La model card menciona acceso completo a la cadena de pensamiento (chain-of-thought), capacidad de ajuste fino de parametros y un esfuerzo de razonamiento configurable. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con esfuerzo configurable (low, medium, high).
- Acceso completo a la cadena de pensamiento mediante etiquetas think, orientado a depuracion y no a exposicion al usuario final.
- Capacidades de agente: function calling nativo, navegacion web y ejecucion de codigo Python.
- Salidas estructuradas (Structured Outputs) para integracion en pipelines que requieren JSON u otros formatos validables.
- Ajuste fino completo de parametros para adaptacion a dominios especificos.
- Compatibilidad con el formato harmony de OpenAI, obligatorio para un funcionamiento correcto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes autonomos con llamadas a herramientas: el modelo soporta function calling nativo y salidas estructuradas, lo que permite construir agentes que consulten APIs, ejecuten codigo Python y encadenen pasos de razonamiento con esfuerzo ajustable segun la complejidad de la tarea.
- Asistentes de codigo en local: al ejecutarse en unos 16 GB de memoria, puede desplegarse en estaciones de trabajo para autocompletado, explicacion de codigo y generacion de tests sin enviar datos a servicios externos.
- Automatizacion de flujos con navegacion web: la capacidad de browsing integrada permite tareas de extraccion y sintesis de informacion de paginas web dentro de pipelines de investigacion o monitorizacion.
- Prototipado rapido de productos conversacionales: la licencia Apache 2.0 y la compatibilidad con vLLM y Transformers facilitan levantar un servidor compatible con la API de OpenAI para validar ideas sin coste de licencia.
- Ajuste fino para dominios verticales: al ser totalmente ajustable, equipos con datos propios (legal, sanitario, financiero) pueden adaptar el modelo y desplegarlo en infraestructura propia.
- Educacion y depuracion de razonamiento: el acceso a la cadena de pensamiento completa permite analizar como llega el modelo a una conclusion, util en entornos docentes y de investigacion sobre interpretabilidad.
- Procesamiento por lotes en GPU de consumo: con cuantizacion MXFP4 y 3.6B parametros activos, es viable ejecutar clasificacion, resumen o extraccion sobre grandes volumenes de texto en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper arXiv:2508.10925 para la evaluacion completa, pero los numeros concretos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con cuantizacion MXFP4, segun la model card de OpenAI.
- GPU recomendadas: NVIDIA H100 o AMD MI300X para el modelo mayor gpt-oss-120b; para gpt-oss-20b basta una GPU con 16 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo, RTX 4080, RTX 4090, RTX 5080/5090 segun disponibilidad).
- Opciones de despliegue: Transformers (pipeline y Transformers Serve), vLLM (version 0.10.1+gptoss con wheels especificos), Ollama (ollama pull gpt-oss:20b), LM Studio (lms get openai/gpt-oss-20b), y referencias en PyTorch/Triton del repositorio oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | 20.9B | 3.6B | No disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-120b | 117B | 5.1B | No disponible | Apache 2.0 | Hugging Face, vLLM, H100/MI300X |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada en la informacion proporcionada es con gpt-oss-120b, el modelo mayor de la misma familia, orientado a produccion y uso general con mayor razonamiento y que requiere una GPU de 80 GB. No se dispone de datos de benchmarks para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato harmony de OpenAI; usarlo con otras plantillas de chat puede producir respuestas incorrectas.
- La cadena de pensamiento completa no esta pensada para mostrarse al usuario final; exponerla puede revelar razonamiento interno y contenido no filtrado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas concretas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento uniforme fuera del ingles sin validacion previa.
- Longitud de contexto: no disponible, lo que impide planificar tareas de contexto largo sin verificacion empirica.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, conviene revisar las condiciones de los modelos base y de los datos de entrenamiento originales de OpenAI.
- La reproduccion alojada por mojealterego tiene un numero de descargas bajo (173) y cero likes; para produccion se recomienda contrastar la integridad de los pesos con el repositorio oficial openai/gpt-oss-20b.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mojealterego/gpt-oss-20b
- Repositorio oficial de OpenAI en Hugging Face: https://huggingface.co/openai/gpt-oss-20b
- Coleccion gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio oficial: https://gpt-oss.com
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Paper (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Cookbook de guias: https://cookbook.openai.com/topic/gpt-oss
- Lista de recursos de la comunidad: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
