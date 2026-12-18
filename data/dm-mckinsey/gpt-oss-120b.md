# dm-mckinsey/gpt-oss-120b

## Resumen

`gpt-oss-120b` es un modelo de lenguaje de pesos abiertos publicado por OpenAI dentro de la familia gpt-oss, disenado para razonamiento, tareas agenticas y casos de uso generales de desarrollador. La ficha de Hugging Face analizada corresponde al repositorio `dm-mckinsey/gpt-oss-120b`, un espejo o redistribucion del modelo original `openai/gpt-oss-120b` publicado bajo licencia Apache 2.0.

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de 117.000 millones de parametros totales y 5.100 millones de parametros activos por token, lo que permite ejecutarlo en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantizacion MXFP4 aplicada durante el post-entrenamiento. Su relevancia actual radica en que combina licencia permisiva, razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento y capacidades nativas de function calling, navegacion web y ejecucion de codigo Python.

El modelo se entreno sobre el denominado formato de respuesta harmony y debe utilizarse con ese formato; segun la model card, no funciona correctamente fuera de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 117.000 millones (117B) |
| Parametros activos | 5.100 millones (5,1B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 (post-entrenamiento); etiqueta 8-bit en el repo |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); compatible con vLLM, Ollama y LM Studio |

## Arquitectura y entrenamiento

`gpt-oss-120b` emplea una arquitectura de mezcla de expertos con 117.000 millones de parametros totales y 5.100 millones activos por token. Los pesos de los expertos se cuantizaron a MXFP4 durante el post-entrenamiento, lo que reduce el requisito de memoria hasta permitir la inferencia en una unica GPU de 80 GB. Todas las evaluaciones publicadas por OpenAI se realizaron con esa misma cuantizacion MXFP4.

El modelo se entreno sobre el formato de respuesta harmony, que define la estructura de mensajes y roles, y debe invocarse siempre a traves de ese formato (el chat template de Transformers lo aplica automaticamente o puede usarse el paquete `openai-harmony`). La model card menciona acceso completo a la cadena de pensamiento y esfuerzo de razonamiento configurable en tres niveles (bajo, medio y alto), pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Tampoco se especifica en la informacion disponible la longitud de contexto soportada.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento configurable con tres niveles de esfuerzo (bajo, medio, alto) para ajustar latencia y calidad.
- Acceso completo a la cadena de pensamiento (etiquetas think), pensado para depuracion y no para mostrarse al usuario final.
- Function calling nativo y salidas estructuradas (Structured Outputs).
- Navegacion web integrada segun la documentacion del repositorio oficial.
- Ejecucion de codigo Python en el bucle agentico.
- Capacidades agenticas multi-paso.
- Ajuste fino completo (fine-tuning) permitido por la licencia Apache 2.0.
- Compatibilidad con endpoints estilo OpenAI mediante vLLM y Transformers Serve.

## Casos de uso

- Agentes autonomos de resolucion de tareas: el modelo puede encadenar llamadas a herramientas, navegar por la web y ejecutar codigo Python en un bucle agentico multi-paso, aprovechando sus 5,1B de parametros activos para mantener latencia contenida.
- Asistentes de programacion en produccion: con function calling nativo y salidas estructuradas, se integra en pipelines de CI/CD para revision de codigo, generacion de parches y ejecucion de pruebas dentro del flujo del agente.
- Razonamiento complejo con presupuesto de latencia ajustable: en escenarios de analisis financiero o legal, el nivel de esfuerzo de razonamiento se puede fijar en alto para tareas criticas y en bajo para consultas rapidas sin cambiar de modelo.
- Automatizacion de atencion al cliente con herramientas: el modelo puede consultar sistemas internos via function calling y mantener conversaciones multi-turno, siempre que se aplique el formato harmony en el chat template.
- Generacion de codigo y scripts de analisis de datos: la capacidad de ejecutar Python permite construir agentes que escriben y ejecutan codigo para responder preguntas sobre datasets.
- Despliegue en infraestructura propia con requisitos de soberania de datos: al caber en una unica GPU de 80 GB y tener licencia Apache 2.0, es adecuado para entornos on-premise con H100 o MI300X sin dependencia de API externa.
- Fine-tuning especifico de dominio: la licencia permisiva y la disponibilidad de pesos en safetensors permiten adaptar el modelo a dominios verticales (sanidad, legal, industrial) sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card citada no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; unicamente indica que todas las evaluaciones se realizaron con la cuantizacion MXFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 80 GB en cuantizacion MXFP4, segun la model card (disenado para una unica GPU de 80 GB). El tamano del repositorio es de 195,8 GB, lo que refleja los pesos sin cuantizar o en varios formatos.
- GPU recomendadas: NVIDIA H100 (80 GB) o AMD MI300X (192 GB) para produccion; el modelo cabe en una sola unidad de 80 GB.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) en su configuracion completa; para hardware de consumo la alternativa de la familia es `gpt-oss-20b`, que cabe en 16 GB de memoria.
- Opciones de despliegue: vLLM (recomendado, con wheel especifico `vllm==0.10.1+gptoss`), Transformers con `pipeline`, Transformers Serve (servidor compatible con OpenAI), Ollama (`ollama pull gpt-oss:120b`), LM Studio (`lms get openai/gpt-oss-120b`) y las implementaciones de referencia en PyTorch y Triton del repositorio `openai/gpt-oss`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-120b | 117B / 5,1B (MoE) | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| gpt-oss-20b | 21B / 3,6B (MoE) | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| Otras alternativas MoE de pesos abiertos | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa documentada en la informacion proporcionada es con `gpt-oss-20b`, la variante menor de la misma familia, orientada a baja latencia y casos de uso locales o especializados, con 21.000 millones de parametros totales y 3.600 millones activos, y que cabe en 16 GB de memoria. No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato harmony; segun la model card, no funciona correctamente si se invoca fuera de ese formato.
- La cadena de pensamiento completa es accesible, pero no esta pensada para mostrarse a usuarios finales; exponerla puede filtrar razonamiento interno o informacion sensible.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fiabilidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingue sin evaluacion propia.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificarla en la configuracion del modelo antes de disenar aplicaciones con ventanas largas.
- Requisito de hardware elevado: ~80 GB de VRAM en MXFP4, lo que excluye GPUs de consumo para la variante de 120B.
- El repositorio analizado (`dm-mckinsey/gpt-oss-120b`) es una redistribucion con 0 descargas y 0 likes; para produccion se recomienda usar el repositorio oficial `openai/gpt-oss-120b`, que es el referenciado en la documentacion.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones de copyleft, pero conviene revisar los terminos de uso aceptable de OpenAI asociados al modelo original.

## Enlaces

- Repositorio analizado: https://huggingface.co/dm-mckinsey/gpt-oss-120b
- Repositorio oficial: https://huggingface.co/openai/gpt-oss-120b
- Variante menor: https://huggingface.co/openai/gpt-oss-20b
- Coleccion gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio oficial: https://gpt-oss.com
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Pagina de modelos abiertos de OpenAI: https://openai.com/open-models
- Paper / model card: https://arxiv.org/abs/2508.10925
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Guia de Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guia de vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guia de Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
