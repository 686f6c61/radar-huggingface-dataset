# junjun421/Paperazzi-9B-GGUF

## Resumen

Paperazzi-9B-GGUF es un modelo de traduccion especializado en convertir articulos academicos de informatica escritos en ingles a chino tradicional de Taiwan (zh-TW). Lo desarrolla el usuario junjun421 y parte del modelo base Qwen/Qwen3.5-9B, sobre el que se aplico un ajuste fino mediante LoRA con destilacion de conocimiento a nivel de secuencia. El resultado se distribuye en formato GGUF cuantizado para su uso con llama.cpp.

El modelo resuelve un problema muy concreto: la traduccion de literatura cientifica en ciencias de la computacion preservando terminologia tecnica, formulas, cifras y referencias bibliograficas. Su relevancia radica en que esta optimizado para un dominio estrecho y para una variante linguistica especifica (chino tradicional de Taiwan, con terminologia local y sin expresiones del chino continental), lo que lo hace adecuado para flujos de trabajo locales de lectura de papers.

Se publica bajo licencia Apache 2.0, heredada del modelo base, y se acompana de una interfaz web en GitHub que anade glosarios, formato de prompt y comprobaciones de calidad. La model card reporta metricas de calidad sobre un conjunto de test retenido y un rendimiento de unos 124 tokens por segundo en una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de atencion no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 16384 tokens en la configuracion de ejemplo de llama-server |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: paperazzi-9b-Q4_K_M.gguf, 5,8 GB) |
| Idiomas soportados | en, zh (traduccion de en a zh-TW) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA ya fusionada en el modelo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA y destilacion de conocimiento a nivel de secuencia: el conjunto de entrenamiento esta formado por parrafos de articulos de arXiv del area de informatica emparejados con traducciones al chino tradicional de Taiwan generadas por un modelo de mayor tamano. La LoRA se fusiono en los pesos finales, de modo que el GGUF distribuido no requiere cargar adaptadores adicionales.

El modelo se entrena en un formato sin modo de razonamiento, por lo que la model card recomienda desactivar el modo de pensamiento en la plantilla de chat (`enable_thinking: false`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO.

## Capacidades

- Traduccion de ingles a chino tradicional de Taiwan (zh-TW) de texto academico de ciencias de la computacion.
- Preservacion de elementos tecnicos: la model card reporta una tasa de retencion del 99,8 % en numeros, formulas y citas sobre el conjunto de test retenido.
- Consistencia terminologica: uso de glosario con una tasa de acierto del 100 % y ausencia de terminos propios del chino continental en las pruebas reportadas.
- Procesamiento de documentos largos hasta 16.384 tokens de contexto, suficiente para secciones completas de un paper.
- Integracion con llama.cpp y llama-server mediante plantilla de chat Jinja.
- Capacidades de generacion de texto general heredadas del modelo base, aunque no evaluadas especificamente para esta variante.
- No se documentan capacidades de tool calling, uso de agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de papers de arXiv para lectura personal: el modelo convierte secciones de articulos de informatica al chino tradicional manteniendo formulas, cifras y citas, lo que permite leer literatura cientifica en la lengua materna sin perder precision tecnica.
- Revision de literatura en grupos de investigacion: un equipo puede procesar lotes de articulos y obtener versiones en zh-TW homogeneas en terminologia, gracias al glosario y a la tasa de acierto terminologica reportada.
- Integracion en una interfaz web de lectura de PDF: el repositorio GitHub del autor incluye una interfaz que acepta texto pegado o PDF y conserva el formato original, pensada para ejecutarse en local.
- Traduccion de documentacion tecnica y notas de clase: el dominio de ciencias de la computacion cubre manuales, apuntes y guias tecnicas en ingles con vocabulario especializado.
- Flujos de trabajo offline y con privacidad: al ejecutarse con llama.cpp en una GPU de consumo, permite traducir documentos no publicos sin enviar datos a servicios en la nube.
- Generacion de versiones preliminares de articulos para divulgacion: sirve como primera pasada de traduccion que despues un humano revisa, reduciendo el tiempo de traduccion manual de papers tecnicos.
- Procesamiento por lotes en servidor local: llama-server expone una API HTTP en el puerto 8080, lo que facilita automatizar la traduccion de colecciones de documentos desde scripts.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.). Los unicos datos de evaluacion disponibles son internos, sobre un conjunto de test retenido y en una RTX 5070 Ti:

| Metrica | Resultado |
|---|---|
| Evaluacion ciega de errores graves | 0 errores graves |
| Retencion de numeros, formulas y citas | 99,8 % |
| Acierto de glosario | 100 % |
| Terminos de chino continental | 0 |
| Velocidad de generacion | ~124 tokens/s |
| Memoria de GPU empleada | ~6,7 GB |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6,7 GB con la cuantizacion Q4_K_M publicada (archivo de 5,8 GB), segun la medicion del autor en una RTX 5070 Ti.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M con todas las capas descargadas a GPU (`-ngl 99`). El autor reporta resultados en una RTX 5070 Ti.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 5070 Ti). En tarjetas de 6 GB seria necesario descargar parte de las capas a CPU.
- Opciones de despliegue: llama.cpp y llama-server (formato GGUF nativo); tambien compatible con frontends basados en llama.cpp como Ollama o LM Studio, aunque no se documentan configuraciones especificas.
- Latencia y throughput: aproximadamente 124 tokens por segundo en una RTX 5070 Ti con Q4_K_M, segun el autor.
- Configuracion de referencia: `llama-server -m paperazzi-9b-Q4_K_M.gguf --alias paperazzi -ngl 99 -c 16384 -fa on --jinja --chat-template-kwargs '{"enable_thinking": false}' --port 8080`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos publicados por el autor. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paperazzi-9B-GGUF | 9B | 16.384 tokens (config. de ejemplo) | Traduccion en->zh-TW de papers de informatica | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible en la informacion proporcionada | Modelo generalista multilingue | Apache 2.0 | Pesos en Hugging Face |
| Otros modelos de traduccion en->zh | no disponible | no disponible | Traduccion general | no disponible | no disponible |

El modelo base Qwen3.5-9B es la alternativa directa para tareas generales, pero no esta especializado en terminologia de informatica ni en la variante zh-TW. No se han identificado en la informacion proporcionada otros modelos comparables de traduccion especializada en este dominio.

## Limitaciones y advertencias

- Ambiguedad lexica: la model card advierte de que en casos de polisemia puede elegir mal el sentido; cita como ejemplo "bank" traducido como "banco" en un paper sobre envenenamiento de datos. Recomienda usar el glosario de la interfaz web para mitigarlo.
- Dominio restringido: solo se entreno y evaluo para papers de ciencias de la computacion; la calidad en otros dominios (medicina, derecho, humanidades) no ha sido evaluada.
- Direccion de traduccion unica: el modelo esta orientado a ingles como origen y chino tradicional de Taiwan como destino; no se documenta calidad en otras direcciones ni en chino simplificado.
- Modo de razonamiento: el modelo se entreno sin modo de pensamiento; usar la plantilla con razonamiento activado puede degradar la calidad. Es necesario pasar `enable_thinking: false`.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad semantica mas alla de la retencion de numeros, formulas y citas; conviene revisar traducciones de fragmentos criticos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-9B; conviene revisar la licencia del modelo base para obligaciones adicionales.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay historial de mantenimiento ni comunidad que lo respalde.
- Sin datos de cuantizaciones alternativas: solo se publica Q4_K_M; no hay versiones en Q8_0, Q5_K_M ni otras precisiones para comparar perdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junjun421/Paperazzi-9B-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Interfaz web y repositorio del proyecto: https://github.com/JunJun0421/Paperazzi
