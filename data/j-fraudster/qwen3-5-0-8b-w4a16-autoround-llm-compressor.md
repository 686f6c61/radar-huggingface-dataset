# J-Fraudster/Qwen3.5-0.8B-W4A16-AutoRound-LLM-Compressor

## Resumen

Qwen3.5-0.8B-W4A16-AutoRound-LLM-Compressor es una version cuantizada a 4 bits del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario J-Fraudster en Hugging Face. Se trata de una compresion W4A16 (pesos en enteros de 4 bits, activaciones en FP16) generada con AutoRound, el metodo de cuantizacion basado en descenso de gradiente con signo desarrollado por Intel, y exportada en formato GPTQ para maximizar la compatibilidad con el ecosistema existente. El modelo base pertenece a la familia Qwen3.5 de Alibaba y esta orientado a tareas multimodales imagen-texto, segun declara el pipeline del repositorio.

La relevancia de esta ficha reside en que reduce aproximadamente un 50 % el consumo de memoria respecto al modelo en FP16, con una configuracion de calibracion agresiva (1000 iteraciones, 512 muestras, longitud de secuencia 2048) pensada para conservar la precision en un modelo de tan solo 853 millones de parametros, donde el margen de error por cuantizacion es especialmente estrecho. El resultado es un artefacto de 2,4 GB adecuado para despliegue en el borde, inferencia de baja latencia y entornos con recursos limitados.

No obstante, la informacion publicada es muy escasa: la model card remite al modelo base para arquitectura y capacidades, no declara idiomas soportados ni resultados de evaluacion, y el repositorio acumula 59 descargas y ningun "like", lo que sugiere una validacion comunitaria practicamente nula. Esta ficha documenta lo que consta de forma explicita y marca como no disponible todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 852.985.920 (aproximadamente 0,85 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones FP16), formato GPTQ, group size 128, simetrica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (exportacion en formato GPTQ) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; unicamente indica que se trata de Qwen/Qwen3.5-0.8B y que el pipeline declarado es image-text-to-text, lo que implica un transformer multimodal con codificador visual y modulo de proyeccion hacia el espacio del modelo de lenguaje. El tag `qwen3_5` confirma la pertenencia a la familia Qwen3.5. Cualquier detalle sobre numero de capas, dimension oculta, mecanismo de atencion o composicion del dataset de preentrenamiento debe consultarse en la pagina del modelo base, ya que no se reproduce aqui.

El proceso de cuantizacion si esta documentado con precision: AutoRound con 1000 iteraciones de optimizacion de los parametros de redondeo, 512 muestras de calibracion, longitud de secuencia 2048, esquema simetrico con group size 128 y `torch.compile` habilitado. Los pesos se exportan en el formato GPTQ estandar, lo que permite cargarlos con AutoGPTQ, vLLM, SGLang y cualquier backend compatible con GPTQ. No se menciona en la informacion disponible ningun proceso de RLHF, DPO o ajuste posterior sobre esta version cuantizada.

## Capacidades

- Generacion de texto y conversacion multimodal imagen-texto, heredadas del modelo base Qwen3.5-0.8B (el pipeline del repositorio es `image-text-to-text`).
- Procesamiento de imagenes junto con instrucciones en lenguaje natural, segun el pipeline declarado.
- Razonamiento y codigo: previsiblemente soportados por ser un modelo de la familia Qwen3.5, aunque no se documentan de forma explicita en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio esta vacio.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en el borde y dispositivos con memoria limitada: con 2,4 GB de pesos en INT4, el modelo cabe en GPU integradas, NPUs y placas de gama baja, lo que permite ejecutar un modelo multimodal Qwen3.5 en hardware que no admitiria la version FP16.
- Clasificacion y descripcion de imagenes en local: el pipeline image-text-to-text permite generar pies de foto, etiquetas o resumenes de imagenes sin enviar datos a servicios externos, un requisito habitual en entornos con restricciones de privacidad.
- Asistente conversacional de baja latencia: al reducir el ancho de banda de memoria necesario para los pesos, el tiempo hasta el primer token disminuye en comparacion con FP16, lo que resulta adecuado para interfaces interactivas en tiempo real.
- Prototipado rapido de pipelines multimodales: al ser compatible con vLLM, SGLang y AutoGPTQ, sirve para validar arquitecturas de aplicaciones antes de escalar a variantes mayores de la familia Qwen3.5.
- Extraccion de informacion de documentos escaneados: combinacion de vision y generacion de texto para transcribir o estructurar contenido de facturas, formularios e imagenes, siempre que la calidad en tareas de OCR detallado se valide empiricamente.
- Despliegue en entornos aislados o air-gapped: la licencia Apache 2.0 y la ausencia de dependencias de servicios en la nube facilitan su integracion en infraestructuras sin conectividad externa.
- Educacion e investigacion sobre cuantizacion: el repositorio documenta de forma completa la configuracion de AutoRound, por lo que constituye una referencia util para reproducir experimentos de compresion W4A16 en modelos de menos de mil millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de perplejidad, MMLU, HumanEval, GSM8K ni comparaciones de perdida de precision frente al modelo base en FP16, pese a que la configuracion de calibracion se presenta como de "precision casi sin perdida". Tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,4 GB solo para los pesos en INT4; con cache KV, activaciones en FP16 y overhead del runtime, es razonable reservar entre 3 y 4 GB, aunque no se dispone de mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Para produccion con concurrencia, GPU de centro de datos como A100, H100, L40S o L4 ofrecen margen suficiente; para desarrollo, RTX 3060, RTX 4060, RTX 4070 y superiores.
- Compatibilidad con GPU de consumo: si, el modelo cabe holgadamente en cualquier GPU de consumo con 6 GB o mas, e incluso en soluciones integradas con memoria unificada compartida.
- Opciones de despliegue: transformers con AutoGPTQ, vLLM, SGLang y cualquier backend que soporte pesos en formato GPTQ. No se confirma soporte de llama.cpp u Ollama, ya que el repositorio no publica pesos en GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| J-Fraudster/Qwen3.5-0.8B-W4A16-AutoRound | 0,85 B | no disponible | W4A16 GPTQ (AutoRound) | Apache 2.0 | Objeto de esta ficha; 59 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,85 B | no disponible | FP16/BF16 | Apache 2.0 | Referencia de precision; mayor huella de memoria |
| Otras cuantizaciones del mismo base (GGUF, AWQ) | 0,85 B | no disponible | Q4_K_M, AWQ, etc. | Apache 2.0 | No verificadas en la informacion disponible |

No se dispone de datos de rendimiento comparado entre estas variantes, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks ni medicion de la perdida de precision frente al modelo base, por lo que la afirmacion de cuantizacion "casi sin perdida" no esta respaldada por datos publicados.
- Validacion comunitaria minima: 59 descargas y ningun "like" indican que el artefacto no ha sido contrastado de forma significativa por terceros.
- Autor individual: el repositorio pertenece a un usuario particular (J-Fraudster) y no a Alibaba o al equipo oficial de Qwen, lo que implica que no hay garantia de mantenimiento ni de soporte.
- Idiomas no declarados: el campo de idiomas esta vacio, de modo que no puede asumirse un rendimiento multilingue concreto sin evaluacion previa.
- Contexto desconocido: al no documentarse la longitud de contexto, no deben disenarse aplicaciones que dependan de ventanas largas sin verificarlo contra el modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; en un modelo de 0,85 B parametros la tasa de error factografico es previsiblemente alta y debe mitigarse con verificacion externa y recuperacion de informacion.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base y los del corpus de calibracion empleado por AutoRound.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero conviene verificar la licencia del modelo base y de los datos de calibracion por si impusieran condiciones adicionales.
- Idoneidad para produccion: la cuantizacion a 4 bits en un modelo de menos de mil millones de parametros puede degradar tareas sensibles a la precision numerica, como matematicas o generacion de codigo; se recomienda una evaluacion propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/J-Fraudster/Qwen3.5-0.8B-W4A16-AutoRound-LLM-Compressor
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de AutoRound (Intel): https://github.com/intel/auto-round
