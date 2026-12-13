# dastharak/python-Q4_K_M

## Resumen

Python-Q4_K_M es una cuantizacion en formato GGUF del modelo Qwen2.5-Coder-3B-Instruct, afinada mediante LoRA sobre 1500 ejemplos de codigo Python extraidos del dataset iamtarun/python_code_instructions_18k_alpaca. El autor, identificado en Hugging Face como dastharak, publica el resultado en cuantizacion Q4_K_M con un tamano de repositorio de 2,0 GB, lo que lo hace apto para inferencia en hardware de consumo. El modelo base, Qwen2.5-Coder-3B-Instruct, es un transformer decoder-only de 3.085.938.688 parametros desarrollado por el equipo Qwen de Alibaba.

La relevancia de esta publicacion es doble: por un lado, demuestra un flujo de trabajo de fine-tuning ligero (LoRA con rango 16 y perdida final de 0,5865) sobre un modelo pequeno de codigo; por otro, entrega los pesos ya cuantizados en GGUF, listos para su uso con llama.cpp o llama-server, como indica el propio autor en la model card. No obstante, se trata de un artefacto de naturaleza experimental, sin pipeline declarado, sin idiomas documentados y con una licencia heredada del modelo base (qwen.research.license) que condiciona su uso comercial.

Conviene subrayar que esta ficha describe el artefacto publicado y su modelo base, no un modelo nuevo entrenado desde cero. Los datos de arquitectura, contexto y capacidades corresponden a Qwen2.5-Coder-3B-Instruct, mientras que el fine-tuning especifico y la cuantizacion son aportaciones del autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (3,09 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card sugiere `-c 4096` en llama-server) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF y safetensors, no publicadas en este repo |
| Idiomas soportados | no disponible |
| Licencia | qwen.research.license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (unico formato publicado en este repositorio) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,09 mil millones de parametros. Sobre el se aplico un fine-tuning con LoRA de rango 16 utilizando 1500 ejemplos de instrucciones de codigo Python procedentes de iamtarun/python_code_instructions_18k_alpaca. La perdida final reportada por el autor es de 0,5865, un valor que sugiere convergencia en la tarea de ajuste, aunque no se documentan hiperparametros adicionales, numero de epocas, tasa de aprendizaje ni composicion exacta del subconjunto de datos.

Tras el ajuste, los pesos se fusionaron y se cuantizaron a Q4_K_M, un esquema de cuantizacion por bloques de 4 bits con mezcla de precision que preserva las capas mas sensibles en mayor resolucion. El resultado es un unico archivo GGUF de aproximadamente 2,0 GB, disenado para ejecutarse con llama.cpp. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias del modelo base.

## Capacidades

- Generacion de codigo Python: el fine-tuning se centro en instrucciones de programacion en Python, por lo que el modelo esta especializado en tareas de sintesis y completado de codigo en ese lenguaje.
- Instrucciones conversacionales: hereda el formato instruct del modelo base, con soporte para dialogos multi-turno.
- Razonamiento sobre codigo: el modelo base Qwen2.5-Coder esta disenado para explicar, depurar y transformar fragmentos de codigo.
- Tool calling y function calling: capacidad heredada del modelo base, no validada especificamente tras el fine-tuning en la informacion disponible.
- Capacidades multilingues: no documentadas para este artefacto; el modelo base soporta multiples lenguajes naturales, pero el fine-tuning se limita a Python.
- Modo thinking: no disponible; no se documenta ninguna etiqueta think ni modo de razonamiento extendido.
- Vision y audio: no soportados.

## Casos de uso

- Asistente de autocompletado en editores: el modelo, al ser un GGUF de 2 GB, puede ejecutarse localmente junto a un IDE para sugerir lineas y funciones Python con baja latencia, sin enviar codigo a servicios externos.
- Generacion de scripts de automatizacion: util para producir scripts Python de tareas repetitivas (procesamiento de ficheros, scraping sencillo, automatizacion de tareas del sistema) a partir de descripciones en lenguaje natural.
- Docencia y aprendizaje de Python: el modelo puede explicar fragmentos de codigo y proponer ejercicios, aprovechando el ajuste sobre instrucciones de codigo.
- Prototipado rapido en entornos con recursos limitados: al caber en GPU de consumo y en CPU, permite desplegar un asistente de codigo en portatiles o estaciones de trabajo sin GPU dedicada de gama alta.
- Integracion en pipelines de CI ligeros: puede emplearse para generar tests unitarios o documentacion de funciones Python en un paso previo a la revision humana, con la cautela de validar siempre la salida.
- Chatbot de soporte para dudas de programacion en Python: su formato instruct permite mantener conversaciones multi-turno acotadas a preguntas tecnicas, con contexto limitado a la ventana configurada en el servidor (la model card sugiere 4096 tokens).
- Despliegue local con llama-server: la model card incluye el comando de arranque (`llama-server -m python-Q4_K_M.gguf -t 6 -c 4096 --port 8080`), lo que facilita montar un endpoint HTTP compatible con clientes OpenAI en una maquina modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida final de entrenamiento (0,5865) del proceso LoRA, que no es comparable con metricas estandar como HumanEval, MBPP o MMLU.

## Requisitos de hardware

- VRAM estimada: en torno a 2,0-2,5 GB para el archivo Q4_K_M, mas el espacio de contexto y el overhead del runtime; con 4096 tokens de contexto el consumo tipico se situa entre 3 y 4 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en GPU profesionales, A100 o H100 funcionan sin problema pero estan sobredimensionadas para este modelo.
- GPU de consumo: si, cabe holgadamente en tarjetas consumer de gama media y baja, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (mediante importacion del GGUF), y otros runtimes compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requeririan los pesos en safetensors del modelo base.
- Latencia y throughput: no disponibles; dependen del hardware y del numero de hilos. La model card sugiere `-t 6` (6 hilos) para la ejecucion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dastharak/python-Q4_K_M | 3,09 B | no disponible (sugerido 4096) | GGUF Q4_K_M | qwen.research.license | Fine-tuning LoRA en Python sobre Qwen2.5-Coder-3B-Instruct |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09 B | 32 768 tokens (segun model card del base) | safetensors, GGUF | qwen.research.license | Modelo base sin ajuste especifico en Python |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 32 768 tokens (segun model card del base) | safetensors, GGUF | qwen.research.license | Alternativa mas ligera de la misma familia |
| deepseek-ai/deepseek-coder-1.3b-instruct | 1,3 B | 16 384 tokens | safetensors, GGUF | deepseek license | Alternativa de codigo de tamano similar |

La comparativa se limita a datos publicos de los modelos base; no hay benchmarks del artefacto afinado que permitan una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: la qwen.research.license impone condiciones al uso comercial; es imprescindible revisar el texto completo antes de desplegar el modelo en produccion.
- Fine-tuning acotado: el ajuste se realizo sobre solo 1500 ejemplos de Python, lo que puede provocar sobreajuste a ese subconjunto y degradar capacidades generales del modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar codigo sintacticamente plausible pero incorrecto; la validacion mediante tests es obligatoria.
- Contexto limitado en la configuracion de referencia: la model card sugiere 4096 tokens, muy por debajo de los 32 768 del modelo base, lo que reduce la capacidad de manejar repositorios o conversaciones largas.
- Idiomas no documentados: no se especifica que lenguajes naturales soporta el artefacto; el fine-tuning se centro en Python como lenguaje de programacion, no en idiomas naturales.
- Sin pipeline declarado ni evaluacion publica: no hay benchmarks, evaluaciones de seguridad ni documentacion de sesgos.
- Artefacto experimental: creado en diciembre de 2026, con 0 likes y 435 descargas; no hay evidencia de uso en produccion ni mantenimiento continuado.
- Formato unico: solo se publica GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones en el repositorio, lo que limita la flexibilidad de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dastharak/python-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Dataset de fine-tuning: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
