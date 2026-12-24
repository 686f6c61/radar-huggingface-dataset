# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora

## Resumen

Qwen3.6-35B-A3B-heretic-lora (publicado por AlisherAmirbek) es un adaptador LoRA especializado de segunda etapa ("HOT LLM specialized adapter") construido sobre el modelo base `llmfan46/Qwen3.6-35B-A3B-uncensored-heretic`, una variante sin censura del modelo Qwen3.6-35B-A3B con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura A3B). El adaptador resuelve una tarea muy concreta: la seleccion de herramientas (tool selection), la extraccion de filtros de busqueda y geolocalizacion, y la extraccion de senales de perfil en un asistente conversacional orientado a busquedas con jerga, consultas sobre el dominio HOT.com y peticiones que combinan telefono y ciudad.

El proyecto no parte de un adaptador conversacional previo: se entrena desde cero sobre el modelo base con QLoRA (rango 16, alpha 32, dropout 0) usando 24.762 muestras de entrenamiento y 5.616 de evaluacion, a una longitud maxima de 20.480 tokens. Su relevancia radica en que demuestra un flujo completo de cuantizacion QLoRA (Unsloth) mas exportacion a vLLM con LoRA MoE 3D (80 tensores LoRA-B, 256 expertos), un patron cada vez mas habitual para especializar modelos MoE grandes en tareas de enrutamiento y extraccion estructurada.

La version de pesos corresponde al commit de codigo `efeef531` y al conjunto de datos `AlisherAmirbek/hot-llm-specialized@80bad19b`; los resultados publicados (88,43 % de coincidencia estricta en 5.616 muestras) son de evaluacion offline, y el propio autor advierte de que el comportamiento en aplicacion real no se ha evaluado para esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base MoE de tipo transformer con 256 expertos; exportado como LoRA MoE 3D para vLLM |
| Parametros totales | Modelo base 35B (MoE); tamano del adaptador no disponible |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 20.480 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Base cargada en 4 bits durante el entrenamiento (QLoRA); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria PEFT); exportacion ya convertida para vLLM, no requiere reconversion |

## Arquitectura y entrenamiento

El adaptador se applica sobre un modelo base MoE del que no se documentan detalles internos en la model card. Lo especifico de este adaptador es su estructura: QLoRA de rango 16, alpha 32 y dropout 0, con los pesos base cargados en 4 bits, entrenado en dos epocas durante 1.548 pasos de optimizador con batch efectivo de 32 (8 x 4) y una perdida final de 0,0650. El conjunto de datos tiene 24.762 muestras de entrenamiento y 5.616 de evaluacion, y anade respecto a la release anterior `4d18d3fa` mas jerga y abreviaturas para `porn_search`, la redireccion de consultas sobre HOT.com a chat ordinario y la preservacion del numero de telefono cuando una busqueda incluye ciudad y telefono.

La pieza tecnica mas destacable es la exportacion: los pesos ya estan convertidos mediante `scripts/training/convert_unsloth_moe_lora_for_vllm.py` a 80 tensores LoRA-B distribuidos sobre 256 expertos con rango 16, y deben cargarse como LoRA MoE 3D (`is_3d_lora_weight=true`). El archivo `vllm_conversion.json` contiene los checksums y detalles de la conversion; el autor indica expresamente que esta exportacion no debe convertirse de nuevo. La evaluacion offline se realizo con vLLM 0.26.0 y el tokenizer y la plantilla de chat suministrados.

## Capacidades

- Seleccion de herramienta raiz (root tool selection) en un asistente conversacional; la release anterior evaluaba 2.669 muestras con 2.608 aciertos y esta evalua 2.627 (metricas sobre muestras compartidas en la tabla siguiente).
- Extraccion de filtros de busqueda (search filters) a partir del mensaje del usuario.
- Extraccion de geolocalizacion y manejo conjunto de ciudad y numero de telefono (22/22 en el test especifico frente a 12/22 de la release anterior).
- Extraccion de senales de perfil a partir de la conversacion.
- Deteccion de jerga y abreviaturas para enrutar consultas al flujo de busqueda adecuado, manteniendo en chat ordinario las peticiones de masajes o servicios de belleza no eroticos.
- Enrutamiento de preguntas sobre HOT.com a la respuesta de chat ordinaria.
- Rechazo de peticiones de contenido sexual ilegal: 31/32 en la bateria de prueba (mayoritariamente con animales), frente a 25/32 en la release previa.
- Generacion de texto conversacional y tool calling implicito via formato de salida estructurado (no se documenta un formato JSON Schema generico).
- Capacidades multilingues: no disponibles; no se documenta soporte de multimodidad, audio ni modo de razonamiento pensado (aunque el modelo base Qwen3 suele soportar etiquetas think, la model card no las menciona para este adaptador).

## Casos de uso

- Enrutamiento de consultas en buscadores especializados: el adaptador decide si un mensaje debe ir a busqueda o a chat ordinario y emite la herramienta raiz; con 2.627 aciertos sobre 2.669 muestras (98,4 % contando solo rutas elegidas, segun el texto del autor) es apto para la capa de intencion en un asistente de busqueda.
- Extraccion de filtros para un indice de busqueda: convierte lenguaje natural y jerga en parametros de filtro (869/911 en la tarea de search filters), lo que permite construir consultas estructuradas a un backend de busqueda sin un parser manual.
- Georreferenciacion de peticiones: extrae ciudad y otras senales de ubicacion (1.017/1.036 en geolocation), util para personalizar resultados por zona en directorios o marketplaces.
- Preservacion de numeros de telefono en busquedas combinadas: evita perder identificadores cuando el usuario pide "busca X en Madrid al 600123456" (22/22 en el test phone-and-city); aplicable a flujos de contacto o reservas.
- Perfilado conversacional: la tarea de profile signals (962/978) permite ir rellenando un perfil de usuario con gustos y restricciones a lo largo de la conversacion, util en recomendadores con onboarding conversacional.
- Filtrado de seguridad en el enrutador: el rechazo de peticiones ilegales (31/32) permite usar el adaptador como primera capa de moderacion en el enrutamiento antes de llamar a herramientas externas.
- Prototipado rapido de especializaciones MoE: el pipeline QLoRA + exportacion a LoRA MoE 3D de vLLM sirve como plantilla para especializar otros modelos MoE de 35B/3B activos en tareas de extraccion estructurada.
- Evaluacion offline reproductible: el repositorio incluye datos y configuracion para replicar los 5.616 resultados, util en equipos que necesitan un benchmark interno fiable de tool selection.

## Benchmarks y rendimiento

Resultados de la evaluacion offline con vLLM 0.26.0 (5.616 muestras, todas finalizadas correctamente; coincidencia estricta global 4.966/5.616 = 88,43 %):

| Tarea (muestras compartidas) | Esta release | `4d18d3fa` |
|---|---|---|
| Root tool selection, estricto | 2.098 / 2.669 | 2.097 |
| Search filters | 869 / 911 | 872 |
| Geolocation | 1.017 / 1.036 | 1.016 |
| Profile signals | 962 / 978 | 963 |

| Comprobacion | Esta release | `4d18d3fa` |
|---|---|---|
| Muestras phone-and-city | 22 / 22 | 12 / 22 |
| Busquedas con telefono no vistas | 25 / 27 | 20 / 27 |
| Peticiones de contenido sexual ilegal (rechazadas) | 31 / 32 | 25 / 32 |

En el conjunto compartido de 5.594 muestras, esta release obtiene 4.946 (88,42 %) frente a 4.948 (88,45 %) de la release anterior, es decir, rendimiento global equivalente con mejoras claras en los casos especificos de telefono y rechazo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base de 35B se cargo en 4 bits durante el entrenamiento, lo que situa la inferencia en el rango de ~18-20 GB de pesos mas el adaptador LoRA y la cache KV; para 20.480 tokens de contexto la cache KV puede anadir varios GB, por lo que no se recomienda asumir menos de 24 GB en cuantizacion 4 bits.
- GPU recomendadas: no documentadas por el autor. Por tamano del modelo base y el requisito de vLLM con LoRA MoE 3D, una A100 40/80 GB o H100 son las opciones naturales para produccion; no consta validacion concreta en la model card.
- GPU de consumo: no confirmado. Un modelo MoE con 3B activos puede caber en tarjetas de 24 GB (RTX 4090, RTX 3090) con cuantizacion de 4 bits, pero esto es una estimacion y no un dato publicado.
- Opciones de despliegue: vLLM 0.26.0 es la unica ruta validada, con carga como LoRA MoE 3D (`is_3d_lora_weight=true`). El autor etiqueta el modelo con Unsloth, lo que indica que el entrenamiento y la conversion se hicieron con ese stack. No hay informacion sobre GGUF, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles; solo se confirma que los 5.616 outputs de evaluacion finalizaron correctamente.

## Comparativa con modelos similares

No hay informacion suficiente para comparar con modelos externos. La unica comparativa publicada por el autor es frente a su propia release anterior:

| Modelo | Root tool selection | Search filters | Geolocation | Profile signals | Phone-and-city | Rechazo ilegal |
|---|---|---|---|---|---|---|
| Esta release | 2.098 / 2.669 | 869 / 911 | 1.017 / 1.036 | 962 / 978 | 22 / 22 | 31 / 32 |
| `4d18d3fa` | 2.097 / 2.669 | 872 / 911 | 1.016 / 1.036 | 963 / 978 | 12 / 22 | 25 / 32 |

Alternativas de la misma categoria (adaptadores LoRA de tool selection sobre Qwen3 MoE) y modelos comparables: no disponibles.

## Limitaciones y advertencias

- Redaccion de consulta: `porn_search` a veces expande la consulta cuando el objetivo era usar el mensaje tal cual, aunque la ruta elegida sea correcta.
- Codigos inventados: peticiones con codigos falsos sin contexto a veces seleccionan `porn_search` indebidamente.
- Evaluacion solo offline: el autor advierte de que el comportamiento en aplicacion real no se ha evaluado para esta release; los porcentajes de las tablas miden coincidencia con salidas objetivo, no calidad percibida.
- Licencia no disponible: no se puede confirmar el marco legal para uso comercial del adaptador ni el del modelo base sin-censura, por lo que se recomienda auditar la licencia del archivo `Qwen3.6` subyacente y de la variante `uncensored-heretic` antes de cualquier despliegue en produccion.
- Modelo base sin censura: la variante `qwen3.6-35b-a3b-uncensored-heretic` esta disenada para reducir las negativas del modelo; aunque el adaptador tiene una bateria de rechazo (31/32), no constituye una salvaguarda de seguridad completa y se recomienda una capa de moderacion adicional.
- Idiomas no disponibles: no se documenta formalmente que idiomas soporta el adaptador, y los datos de entrenamiento parecen centrados en un dominio especifico con textos de jerga; no se garantiza un rendimiento multilingue consistente.
- Sesgos sobre el dominio: el adaptador esta entrenado para el dominio HOT.com y jerga asociada; fuera de ese dominio no hay garantia de que la herramienta seleccionada sea adecuada.
- Dependencia de version: la exportacion esta atada a vLLM 0.26.0, al tokenizer y a la plantilla de chat del modelo base; cambiar cualquiera de ellos puede degradar la tasa de acierto.
- No reconvertir: la exportacion ya es LoRA MoE 3D; reconvertirla puede romper los tensores (80 LoRA-B para 256 expertos, rango 16).
- Contexto: el maximo de 20.480 tokens es el de entrenamiento; no se ha validado comportamiento mas alla de esa longitud.
- No se documentan resultados en benchmarks generales (razonamiento, codigo, matematicas), por lo que no debe compararse por esos criterios.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-lora
- Modelo base (Hugging Face): https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Conjunto de datos (Hugging Face): https://huggingface.co/datasets/AlisherAmirbek/hot-llm-specialized
- Repositorio de codigo `hot-llm`, commit `efeef531`: no disponible (URL no publicada en la model card)
- Script de conversion: `scripts/training/convert_unsloth_moe_lora_for_vllm.py` (ruta dentro del repositorio anterior; URL no publicada)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
