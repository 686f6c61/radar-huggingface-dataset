# melchzd/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos publicado por OpenAI, el miembro de menor tamano de la serie gpt-oss junto a gpt-oss-120b. Esta orientado a inferencia de baja latencia en entornos locales o especializados: 21B parametros totales con 3,6B parametros activos, lo que indica una arquitectura MoE (mixture of experts) optimizada para eficiencia computacional.

El modelo se distribuye bajo licencia Apache 2.0, un marco permisivo que permite uso comercial sin restricciones copyleft ni riesgos de patentes. Incorpora entrenamiento en el formato de respuesta harmony (formato de chat estructurado obligatorio para su correcto funcionamiento) y aplica cuantizacion MXFP4 a los pesos del MoE, lo que le permite ejecutarse en aproximadamente 16 GB de memoria. Ofrece esfuerzo de razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento (via etiquetas think), y capacidades agenticas nativas como function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas.

El repositorio `melchzd/gpt-oss-20b` es una copia o variante del modelo original de OpenAI, con un tamano de repositorio de 41,3 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (MoE inferida por los parametros activos) |
| Parametros totales | 21B (segun model card) |
| Parametros activos | 3,6B |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 (usada en post-entrenamiento); tag indica 8-bit y mxfp4 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (mixture of experts) con 21B parametros totales y 3,6B parametros activos, disenada para reducir la latencia y el coste computacional respecto a un modelo denso del mismo tamano. Los pesos del MoE fueron cuantizados en formato MXFP4 durante el post-entrenamiento, lo que permite que el modelo se ejecute dentro de 16 GB de memoria, incluso en GPUs de consumo.

El entrenamiento se realizo sobre el denominado formato de respuesta harmony, un esquema de formato de chat estructurado que el modelo requiere de forma obligatoria para funcionar correctamente. El modelo incorpora capacidades de razonamiento configurable (esfuerzo bajo, medio o alto) y expone la cadena de pensamiento completa a traves de etiquetas think, lo que facilita la depuracion e inspeccion del proceso de razonamiento. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de uso general (pipeline `text-generation`).
- Razonamiento configurable en tres niveles de esfuerzo (bajo, medio, alto) adaptables a requisitos de latencia.
- Cadena de pensamiento completa accesible mediante etiquetas think, orientada a depuracion y trazabilidad (no pensada para mostrarse al usuario final).
- Function calling y soporte para capacidades agenticas nativas.
- Navegacion web y ejecucion de codigo Python como herramientas integradas.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino (fine-tuning) completo por parametros para personalizacion.
- Compatibilidad con el formato harmony, necesario para el uso correcto del modelo.

## Casos de uso

- Agentes autonomos con tool calling: el modelo puede invocar funciones y herramientas de forma nativa, lo que lo hace adecuado para pipelines agenticos donde se requiere planificacion multi-paso y uso de herramientas externas.
- Asistentes de desarrollo con ejecucion de codigo: gracias al soporte nativo de ejecucion de Python y salidas estructuradas, puede integrarse en flujos de automatizacion de tareas de programacion.
- Atencion al cliente en produccion local: su reducido requisito de memoria (16 GB en MXFP4) permite desplegarlo en infraestructura propia con baja latencia, sin depender de servicios en la nube.
- Aplicaciones de investigacion con inspeccion del razonamiento: el acceso completo a la cadena de pensamiento (etiquetas think) permite auditar y depurar el proceso de razonamiento en configuraciones experimentales.
- Despliegue en GPUs de consumo: con cuantizacion MXFP4 y 3,6B parametros activos, es viable ejecutarlo en hardware de consumo para prototipado y desarrollo local.
- Flujos de automatizacion con respuestas estructuradas: las Structured Outputs permiten generar salidas en formatos definidos por esquema, integrables en pipelines de datos o APIs.
- Agentes con acceso a navegacion web: la capacidad nativa de browsing permite construir asistentes que consultan informacion en linea de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB de memoria en cuantizacion MXFP4 (dato de la model card).
- GPU recomendadas: el modelo esta disenado para ejecutarse dentro de 16 GB; por tanto es apto para GPUs de gama alta de consumo (por ejemplo, RTX 4080/4090 con 16-24 GB) y para inferencia en servidores con GPUs de mayor capacidad.
- Consumer GPU: si, cabe en GPUs de consumo con al menos 16 GB de memoria en MXFP4.
- Opciones de despliegue: Transformers, vLLM (version `0.10.1+gptoss`), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`) y `transformers serve`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el modelo mas grande de la serie, gpt-oss-120b, requiere una unica GPU de 80 GB (H100 o MI300X); el 20b esta orientado a baja latencia y uso local.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Memoria requerida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | 21B | 3,6B | ~16 GB (MXFP4) | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-120b | 117B | 5,1B | ~80 GB en una GPU (H100, MI300X) | Apache 2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa disponible es con gpt-oss-120b, que ofrece mayor capacidad (117B totales, 5,1B activos) a cambio de un requisito de hardware notablemente superior (una GPU de 80 GB). Para el resto de modelos de la misma categoria no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo debe usarse obligatoriamente con el formato harmony; de lo contrario no funcionara correctamente.
- La cadena de pensamiento completa no esta pensada para mostrarse a usuarios finales.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de rendimiento publicadas en la informacion disponible.
- Riesgo de alucinacion: no se aportan datos especificos; como cualquier modelo generativo es susceptible de generar contenido incorrecto.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permisiva y apta para uso comercial, sin restricciones copyleft ni riesgos de patentes segun la model card.
- El repositorio `melchzd/gpt-oss-20b` tiene 0 descargas y 0 likes, y un tamano de 41,3 GB; se recomienda verificar la integridad y procedencia de los pesos frente al repositorio oficial `openai/gpt-oss-20b` antes de usarlo en produccion.
- La informacion de parametros no esta verificada segun la metadata del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/melchzd/gpt-oss-20b
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
- Modelo gpt-oss-120b: https://huggingface.co/openai/gpt-oss-120b
- Coleccion gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio del modelo: https://gpt-oss.com
- Guides / cookbook: https://cookbook.openai.com/topic/gpt-oss
- Paper (model card): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guia de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guia de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guia de Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
