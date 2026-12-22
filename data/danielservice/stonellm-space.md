# danielservice/stoneLLM-space

## Resumen

Stone AI — Assistant Local es un espacio de Hugging Face (ID `danielservice/stoneLLM-space`) publicado por el usuario danielservice que empaqueta una interfaz Gradio para un asistente conversacional bilingüe frances/ingles apoyado en un modelo Llama fine-tuneado. El modelo subyacente se carga desde el directorio `artifacts/hf_finetuned/` y, segun la model card, corresponde a una arquitectura Llama de 30 capas con un vocabulario de 49.163 tokens y un tamano de pesos de aproximadamente 269 MB. El espacio declara el pipeline de inferencia a traves de `app.py` y referencia como modelo remoto el repositorio `danielservice/stoneLLM`.

El proyecto anade a la inferencia base una capa de memoria RAG, auto-formacion web y herramientas integradas, segun la descripcion del autor. Su relevancia practica radica en que documenta un patron de despliegue completo (Gradio + modelo fine-tuneado + RAG) en Hugging Face Spaces con GPU, aunque la informacion publica disponible es muy escasa: no se detallan parametros totales, longitud de contexto, dataset de entrenamiento ni resultados de evaluacion.

La ficha se ha elaborado exclusivamente con los metadatos de Hugging Face y el contenido del README; todo dato tecnico no presente en esas fuentes se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 30 capas |
| Parametros totales | no disponible (pesos ~269 MB, compatible con un modelo de ~130-150 M de parametros en fp16, dato no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances e ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con tokenizer y config en `artifacts/hf_finetuned/`) |
| Vocabulario | 49.163 tokens |
| SDK de despliegue | Gradio 4.0.0 sobre Hugging Face Spaces (GPU) |

## Arquitectura y entrenamiento

El modelo es un Llama fine-tuneado de 30 capas y vocabulario de 49.163 tokens, almacenado en formato safetensors junto con su tokenizer y su archivo de configuracion. La model card no especifica el numero exacto de parametros, la longitud de contexto nativa, la composicion del dataset de fine-tuning, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documenta si el fine-tuning fue completo o mediante adaptadores LoRA/QLoRA.

La capa aplicativa del espacio incorpora tres componentes adicionales sobre el modelo: memoria RAG, auto-formacion web y herramientas integradas. Se desconoce el vector store empleado, la estrategia de chunking, el modelo de embeddings y el mecanismo concreto de recuperacion, ya que el codigo de `app.py` no se reproduce en la informacion disponible. El despliegue se realiza como aplicacion Gradio 4.0.0 en Hugging Face Spaces con GPU.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Respuesta a preguntas con apoyo en memoria RAG (recuperacion aumentada), segun la descripcion del autor.
- Auto-formacion web: el asistente puede incorporar informacion obtenida de la web, aunque no se detalla el mecanismo.
- Uso de herramientas integradas, sin especificar cuales ni mediante que protocolo de tool calling.
- Interfaz de chat multi-turno a traves de Gradio.
- No se documentan capacidades de vision, audio, razonamiento multi-paso explicito, modo thinking ni function calling estandar.

## Casos de uso

- Asistente conversacional bilingue frances/ingles en Spaces: el espacio ya expone una interfaz Gradio lista para usar, por lo que puede servir como demo publica de un asistente local sin infraestructura adicional.
- Prototipado de pipelines RAG: la combinacion de modelo fine-tuneado y memoria RAG permite validar rapidamente una arquitectura de recuperacion sobre documentos propios antes de escalar a un modelo mayor.
- Educacion y demostraciones tecnicas: util como ejemplo didactico de como empaquetar un modelo safetensors, un tokenizer y una app Gradio en un unico repositorio de Space.
- Base para fine-tuning adicional: al estar bajo licencia MIT y en formato safetensors, el checkpoint puede reutilizarse como punto de partida para ajustes especificos en dominios concretos.
- Despliegue en entornos con recursos limitados: con ~269 MB de pesos, el modelo cabe en GPU de consumo y en CPU, lo que facilita pruebas locales con llama.cpp u Ollama si se convierte a GGUF.
- Integracion en flujos internos de atencion en frances o ingles: el asistente puede responder consultas frecuentes apoyandose en la memoria RAG configurada por el operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 dado el tamano de pesos de ~269 MB; en cuantizacion de 4 bits seria del orden de 100-150 MB, aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: Gradio sobre Hugging Face Spaces (GPU) segun la model card; tambien seria viable vLLM, llama.cpp, Ollama o TGI tras convertir los pesos a los formatos correspondientes, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa, ya que el autor no publica numero de parametros exacto, contexto, benchmarks ni detalles del fine-tuning. Como referencia cualitativa de la categoria (modelos Llama pequenos fine-tuneados para asistentes locales):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| danielservice/stoneLLM-space | no disponible (~269 MB de pesos) | no disponible | MIT | Hugging Face Spaces |
| Llama 3.2 1B Instruct | 1.240 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| TinyLlama 1.1B Chat | 1.100 M | 2.048 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5 0.5B Instruct | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparativa debe tomarse solo como orientacion de categoria: el proyecto de danielservice no publica los datos necesarios para una comparacion cuantitativa.

## Limitaciones y advertencias

- Informacion tecnica muy incompleta: no se publican parametros exactos, contexto, dataset ni evaluaciones, lo que impide estimar su calidad real.
- Riesgo de alucinacion: al tratarse de un modelo pequeno fine-tuneado sin benchmarks publicados, la fiabilidad factual es incierta.
- Cobertura idiomatica limitada a frances e ingles segun el autor; no hay evidencia de soporte para castellano u otros idiomas.
- La funcionalidad de auto-formacion web y uso de herramientas no esta documentada en detalle; en produccion habria que auditar el codigo de `app.py` antes de confiar en ella.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo Llama base del que deriva el fine-tuning, ya que puede imponer condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se especifica si el modelo remoto `danielservice/stoneLLM` referenciado en la model card esta efectivamente disponible ni su contenido.

## Enlaces

- Hugging Face Space: https://huggingface.co/danielservice/stoneLLM-space
- Modelo referenciado en la model card: https://huggingface.co/danielservice/stoneLLM (disponibilidad no verificada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
