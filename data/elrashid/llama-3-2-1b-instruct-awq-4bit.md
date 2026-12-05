# elrashid/Llama-3.2-1B-Instruct-AWQ-4bit

## Resumen

Llama-3.2-1B-Instruct-AWQ-4bit es una cuantizacion de 4 bits mediante AWQ (Activation-aware Weight Quantization) del modelo alpindale/Llama-3.2-1B-Instruct, que a su vez deriva del Llama 3.2 1B Instruct publicado por Meta. Lo distribuye el usuario elrashid en Hugging Face y su proposito es reducir el peso en memoria y el coste de inferencia del modelo original manteniendo un comportamiento cercano al de referencia. El modelo tiene 1.235.814.400 parametros (aproximadamente 1,24 mil millones) y el repositorio ocupa 1,0 GB en formato safetensors.

La relevancia de esta ficha es practica: se trata de un checkpoint cuantizado pensado para despliegues con recursos limitados, como GPU de consumo o entornos de CPU con llama.cpp, donde el modelo original en bf16 (unos 2,5 GB) puede resultar incomodo. La cuantizacion AWQ aplica escalado por canal basado en activaciones para preservar las capas mas sensibles, con un tamano de grupo de 128, lo que suele traducirse en una perdida de calidad menor que la cuantizacion naive a 4 bits.

El modelo base es un transformer decoder-only denso de la familia Llama 3.2, con una ventana de contexto de 128.000 tokens en su version original. Esta cuantizacion no modifica la arquitectura ni el tokenizador, solo los pesos, por lo que hereda las capacidades y limitaciones del modelo de origen. No se han publicado datos de benchmarks especificos para esta version cuantizada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | AWQ 4 bits, group size 128 |
| Idiomas soportados | no disponibles (el modelo base Llama 3.2 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (AWQ) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 1B Instruct: un transformer decoder-only denso con atencion multi-cabeza agrupada (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta con un pipeline que incluye preentrenamiento en un corpus multilingue de gran escala, ajuste supervisado y optimizacion por preferencias humanas (RLHF/DPO). El modelo base alpindale/Llama-3.2-1B-Instruct es una reproduccion o conversion del checkpoint oficial de Meta; esta version no anade entrenamiento adicional.

La unica transformacion aplicada es la cuantizacion AWQ realizada con GPTQModel 7.12.2, sobre torch 2.13.0 y transformers 5.20.2. El proceso uso un tamano de grupo de 128 y un conjunto de calibracion derivado de mit-han-lab/pile-val-backup en la revision 2f5e46ae6a69cf0dce4b12f78241c408936ca0e4 con semilla 42. El repositorio incluye un fichero `calibration_record.txt` con el numero de piezas de calibracion y la marca temporal de la cuantizacion. AWQ preserva las activaciones mas relevantes mediante escalado por canal, lo que en la practica reduce el error de cuantizacion en comparacion con esquemas de solo pesos.

## Capacidades

- Generacion de texto en ingles y otros idiomas del modelo base, con calidad adecuada para tareas de asistente.
- Razonamiento basico y respuesta a instrucciones, heredado del ajuste instruct del modelo original.
- Generacion de codigo y respuesta a preguntas tecnicas de complejidad baja a media, limitada por el tamano de 1B parametros.
- Soporte de tool calling y function calling en el formato de Llama 3.2, siempre que la plantilla de chat se aplique correctamente.
- Capacidad de razonamiento multi-paso y uso como agente en pipelines sencillos, aunque con menor fiabilidad que modelos de mayor tamano.
- Capacidades multilingues limitadas a los idiomas cubiertos por el modelo base; el espanol esta entre ellos segun la documentacion de Meta.
- No incluye vision, audio ni modo de pensamiento explicito; es un modelo de texto puro.

## Casos de uso

- Asistente conversacional embebido: el modelo puede gestionar dialogos multi-turno con contexto moderado en dispositivos con poca VRAM, gracias a su tamano de 1,24B parametros y su cuantizacion a 4 bits, que reduce el peso a aproximadamente 0,7-0,9 GB.
- Clasificacion y extraccion de informacion: se puede usar para etiquetar textos, extraer entidades o resumir documentos cortos en pipelines de procesamiento por lotes donde el coste por token es critico.
- Generacion de codigo asistida en entornos locales: integrado en editores o scripts de automatizacion, puede completar funciones simples y explicar fragmentos de codigo, aunque no es adecuado para tareas de ingenieria complejas.
- Prototipado rapido de agentes: su soporte de tool calling permite construir demostraciones de agentes que consultan APIs o bases de datos antes de invertir en modelos mayores.
- Filtrado y moderacion de contenido: puede clasificar mensajes o generar respuestas de rechazo en sistemas de moderacion de bajo coste, con la ventaja de ejecutarse en CPU o GPU de consumo.
- Educacion y demos interactivas: sirve para desplegar chatbots de demostracion en portatiles o entornos sin GPU dedicada, usando llama.cpp u Ollama con el formato GGUF derivado de la cuantizacion.
- Traduccion y reescritura ligera: para pares de idiomas cubiertos por el modelo base, puede realizar traducciones simples o parafraseo en flujos de trabajo con requisitos de latencia bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas de la version cuantizada frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,9 GB para los pesos en AWQ 4 bits, mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2,5 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060, RTX 4090 o A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: vLLM (soporte AWQ), TGI, llama.cpp (requiere conversion a GGUF), Ollama (mediante GGUF) y transformers con kernels AWQ.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-1B-Instruct-AWQ-4bit | 1,24B | 128.000 | AWQ 4 bits | llama3.2 | Hugging Face |
| alpindale/Llama-3.2-1B-Instruct (base) | 1,24B | 128.000 | bf16 | llama3.2 | Hugging Face |
| Llama-3.2-1B-Instruct (Meta) | 1,24B | 128.000 | bf16 | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | bf16 / GPTQ / AWQ | Apache 2.0 | Hugging Face |

La comparativa se limita a alternativas de tamano similar; no se dispone de datos de rendimiento comparativo para esta cuantizacion concreta.

## Limitaciones y advertencias

- La cuantizacion AWQ a 4 bits introduce una perdida de calidad respecto al modelo en bf16, especialmente en tareas de razonamiento y generacion de codigo; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de 1B parametros, agravado por la cuantizacion en tareas de conocimiento factual.
- El modelo base tiene un conocimiento limitado y una ventana de contexto efectiva menor que la nominal de 128.000 tokens; el rendimiento decae en contextos muy largos.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; es necesario revisar los terminos antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de la calidad de la cuantizacion.
- No se dispone de informacion sobre sesgos especificos del checkpoint cuantizado; los sesgos del modelo base pueden persistir o amplificarse.
- El modelo no incluye vision ni audio, y su soporte multilingue es limitado en comparacion con modelos mas recientes.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Llama-3.2-1B-Instruct-AWQ-4bit
- Modelo base: https://huggingface.co/alpindale/Llama-3.2-1B-Instruct
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Conjunto de calibracion: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- GPTQModel: https://github.com/ModelCloud/GPTQModel
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
