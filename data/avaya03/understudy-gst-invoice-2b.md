# Avaya03/understudy-gst-invoice-2b

## Resumen

Understudy GST invoice 2B es un modelo de extraccion de informacion derivado de Qwen/Qwen3.5-2B y ajustado mediante LoRA por el proyecto Understudy (Avaya03). Su unica tarea es convertir el texto de una factura con GST indio en JSON estructurado de 11 campos. El modelo forma parte de un kit de destilacion cuyo objetivo es que un modelo pequeno asuma una tarea muy acotada que antes resolvia un modelo grande (Qwen3.5-9B como profesor).

La relevancia practica esta en el coste y la latencia: con 2B parametros y una ventana de contexto heredada de la familia Qwen3.5, puede ejecutarse en una unica GPU consumer o incluso en CPU, y segun la model card alcanza un 99,3 % de acierto completo en un conjunto de prueba sintetico de 150 facturas. Todos los datos de entrenamiento y evaluacion son sinteticos, generados por un unico generador, por lo que el resultado no equivale a una validacion en facturas reales.

El modelo se publica bajo licencia Apache-2.0 y en formato GGUF cuantizado Q8_0, con el adaptador LoRA incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B); ajuste fino con LoRA de rango 16 |
| Parametros totales | 2B (segun el nombre del modelo y el modelo base; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); adaptador LoRA sin cuantizar en `lora/` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo fusionado Q8_0) y safetensors/LoRA adapter |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros, y se especializa mediante LoRA de rango 16 durante 2 epocas con tasa de aprendizaje 2e-4, entrenado con Unsloth sobre una GPU L40S en aproximadamente 25 minutos (incluyendo etiquetado y pruebas). El repositorio ocupa 2,1 GB e incluye el modelo fusionado en GGUF Q8_0 y el adaptador LoRA.

El conjunto de entrenamiento consta de 1.673 ejemplos de facturas sinteticas. Todas las respuestas fueron generadas por Qwen3.5-9B (Apache-2.0) y solo se conservaron las que pasaron un conjunto de reglas de validacion (caracter de control del GSTIN, aritmetica de impuestos y coherencia de los valores impresos). No se empleo salida de Gemini ni de otros modelos cerrados. La tarea se define con un prompt de sistema fijo (`system_prompt.txt`) y un mensaje de usuario concreto, con el modo de razonamiento desactivado y temperatura 0.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de facturas GST indias en JSON con 11 campos.
- Generacion de texto en ingles, heredada del modelo base.
- Salida restringida a un esquema fijo; no esta entrenado para tareas generales de conversacion.
- No soporta vision: no lee PDFs, escaneos ni fotos.
- No se documenta soporte de tool calling ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo de razonamiento desactivado obligatoriamente (`reasoning_effort: none`); la model card indica que las etiquetas think deben estar desactivadas.

## Casos de uso

- Automatizacion de cuentas por pagar: el modelo extrae los 11 campos de facturas GST en JSON para alimentar un ERP o un sistema contable, reduciendo el trabajo manual de introduccion de datos.
- Clasificacion y validacion previa de facturas: al devolver JSON estructurado, se pueden aplicar reglas posteriores (caracter de control del GSTIN, aritmetica de impuestos) y derivar solo las facturas que fallan a un modelo mayor, tal como propone el propio proyecto Understudy.
- Procesamiento por lotes en infraestructura limitada: con 2B parametros y GGUF Q8_0 puede ejecutarse en una GPU consumer o en CPU, lo que permite procesar volumenes altos de facturas sin coste de API.
- Integracion en pipelines de documentos: combinado con un OCR previo que extraiga el texto de la factura, el modelo completa la fase de estructuración en un flujo ETL.
- Pruebas y prototipado de sistemas de extraccion: al ser Apache-2.0 y ejecutable localmente, sirve para validar arquitecturas de extraccion antes de invertir en modelos mayores.
- Despliegue en Ollama: la model card incluye un `Modelfile`, por lo que se puede levantar un endpoint compatible con OpenAI en minutos para demos o entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 150 facturas sinteticas en tres disenos no vistos en entrenamiento ("fully right" = los 11 campos coinciden con la clave):

| Modelo | Fully right | Fully right en el primer examen |
|---|---:|---:|
| Este modelo (v3) | 99,3 % | 98,7 % |
| Gemini 3.1 Flash-Lite | 99,3 % | 99,3 % |
| Qwen3.5-9B (profesor) | 93,3 % | 81,3 % |
| Qwen3.5-2B (antes del ajuste) | 60,0 % | 46,0 % |

Advertencias del propio autor: es la tercera version (la segunda fallo sus pruebas y se modificaron los disenos de entrenamiento y una regla de comprobacion tras revisar los errores, por lo que no es un resultado totalmente ciego); un unico generador produjo tanto las facturas de entrenamiento como las de prueba; y uno de los tres disenos del primer examen se anadio posteriormente al entrenamiento (aunque no las facturas de prueba concretas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 2B parametros en Q8_0 el peso ronda los 2 GB, por lo que la inferencia cabe holgadamente en GPUs consumer de 6-8 GB; el dato exacto no esta publicado.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se hizo en una L40S, pero la inferencia no la requiere.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU via llama.cpp/Ollama.
- Opciones de despliegue: Ollama (la model card incluye `Modelfile` y ejemplo de creacion), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF; el endpoint de Ollama es compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Understudy GST invoice 2B | 2B | No disponible | 99,3 % fully right (sintetico) | Apache-2.0 | Hugging Face, GGUF + LoRA |
| Qwen3.5-9B (profesor) | 9B | No disponible | 93,3 % fully right | Apache-2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | No disponible | 60,0 % fully right | Apache-2.0 | Hugging Face |
| Gemini 3.1 Flash-Lite | No disponible | No disponible | 99,3 % fully right | Propietaria | API de Google |

La comparativa se limita a los modelos incluidos en la model card; no hay datos de otros modelos especializados en extraccion de facturas GST indias.

## Limitaciones y advertencias

- Todos los datos de entrenamiento y prueba son sinteticos; el modelo no se ha probado con facturas reales.
- Solo texto: no lee PDFs, escaneos ni fotos; requiere un paso previo de OCR.
- Solo facturas GST indias y solo 12 disenos conocidos de entrenamiento; se esperan mas errores en formatos alejados de esos disenos.
- El resultado del 99,3 % no es completamente ciego: hubo ajustes tras revisar los fallos de la version anterior y un diseno de prueba se incorporo despues al entrenamiento.
- Un unico generador produjo entrenamiento y prueba, con listas de productos, nombres y estilos numericos compartidos.
- La model card recomienda validar cada respuesta con reglas (GSTIN, aritmetica, valores impresos) y escalar los fallos a un modelo mayor; usar el modelo sin esas comprobaciones es bajo responsabilidad del usuario.
- No es asesoramiento contable ni fiscal.
- Licencia Apache-2.0: uso comercial permitido, pero el modelo base Qwen3.5-2B impone sus propios terminos que conviene revisar.
- Idioma limitado al ingles; no hay garantia de comportamiento en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Avaya03/understudy-gst-invoice-2b
- Repositorio de Understudy: https://github.com/Avaya02/understudy
- Ollama: https://ollama.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
