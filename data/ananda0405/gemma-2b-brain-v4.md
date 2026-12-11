# ananda0405/gemma-2b-brain-v4

## Resumen

gemma-2b-brain-v4 es un ajuste fino (finetune) del modelo multimodal unsloth/gemma-4-E2B-it-unsloth-bnb-4bit, publicado por el usuario ananda0405 en Hugging Face. A pesar del nombre "2b", los pesos reales en safetensors suman 5.123.178.051 parametros (aproximadamente 5,1 mil millones), lo que sugiere que el nombre comercial no refleja el tamano real del checkpoint, probablemente por herencia de la familia Gemma 4 E2B sobre la que se construye. Se distribuye tanto en formato nativo (safetensors, libreria transformers) como en GGUF cuantizado para llama.cpp, con soporte explicito para modelos vision-language.

El modelo resuelve el caso de uso de inferencia local de un VLM conversacional de tamano medio: acepta entradas de imagen y texto y genera respuestas, con un pipeline image-text-to-text declarado. Su relevancia practica radica en que combina un checkpoint base ya cuantizado en 4 bits por Unsloth con una conversion a GGUF (Q4_K_M y un proyector multimodal F16 separado), lo que permite desplegarlo en hardware de consumo mediante llama.cpp u Ollama, aunque con las limitaciones que se detallan mas abajo.

La informacion publicada por el autor es muy escasa: la model card se limita a instrucciones de uso con llama-cli y llama-mtmd-cli, la lista de ficheros GGUF disponibles y una nota sobre la gestion de ficheros mmproj en Ollama. No se documentan datos de entrenamiento, hiperparametros del finetune, benchmarks ni composicion del dataset, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Gemma 4 E2B; detalles de atencion no disponibles |
| Parametros totales | 5.123.178.051 (segun safetensors) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y proyector multimodal F16 (mmproj); checkpoint base en bnb-4bit |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | unsloth/gemma-4-E2B-it-unsloth-bnb-4bit |
| Tamano del repo | 14,7 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint unsloth/gemma-4-E2B-it-unsloth-bnb-4bit, que a su vez es una version cuantizada en 4 bits (bitsandbytes) del modelo instructivo Gemma 4 E2B. La arquitectura subyacente es, por tanto, la de Gemma 4 en su variante E2B, un transformer multimodal con torre de vision y proyector hacia el espacio de embeddings del modelo de lenguaje. El autor no documenta si el finetune se aplico sobre el modelo completo, sobre adaptadores LoRA fusionados o sobre modulos especificos; Unsloth se menciona unicamente como herramienta de entrenamiento y conversion a GGUF, no como prueba de la tecnica concreta empleada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La unica innovacion observable es de caracter operativo: la separacion del proyector multimodal en un fichero mmproj independiente en F16, lo que permite cargar la parte de vision en llama.cpp sin cuantizarla, preservando la calidad de las representaciones visuales mientras el LLM se ejecuta en Q4_K_M.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del checkpoint instructivo Gemma 4 E2B.
- Procesamiento de imagenes y texto (image-text-to-text): responde a preguntas sobre imagenes de entrada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el uso de `--jinja` en llama-cli sugiere plantillas de chat compatibles con herramientas, pero no se documenta explicitamente.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.
- Modo thinking: no documentado.
- Vision: si, mediante el fichero mmproj F16 y llama-mtmd-cli.

## Casos de uso

- Asistente conversacional local en ingles: desplegado con llama.cpp u Ollama en un equipo de sobremesa, el modelo puede mantener dialogos multi-turno sin conexion a internet, usando la plantilla jinja para el formateo de chat.
- Descripcion y analisis de imagenes en local: con llama-mtmd-cli y el fichero mmproj F16, se pueden enviar capturas o fotografias y obtener descripciones textuales, util para prototipos de accesibilidad o catalogacion de imagenes.
- Extraccion de informacion de documentos escaneados: el modelo puede recibir una imagen de un recibo o formulario y devolver los campos relevantes en texto, siempre que la calidad de la imagen y la longitud del contenido quepan en el contexto no documentado.
- Prototipado rapido de aplicaciones VLM: al estar disponible en GGUF Q4_K_M, se puede integrar en un pipeline de investigacion para validar ideas antes de invertir en modelos mayores, con un coste de hardware bajo.
- Educacion y demostraciones: su tamano manejable permite ejecutarlo en portatiles con GPU de gama media para talleres sobre modelos multimodales y cuantizacion.
- Generacion de codigo asistida: aunque no esta especializado, el checkpoint instructivo subyacente puede resolver tareas sencillas de programacion en ingles; conviene validar la salida antes de usarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M de un modelo de ~5,1 mil millones de parametros ocupa aproximadamente 3-4 GB; el proyector mmproj F16 anade unos cientos de MB. Para el checkpoint en safetensors completo se necesitarian del orden de 10-11 GB en bf16/fp16.
- GPU recomendadas: RTX 3060 12 GB o superior para la version GGUF Q4_K_M con vision; A100 o H100 solo si se necesita el checkpoint completo en precision alta.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM para el GGUF cuantizado; en CPU mediante llama.cpp con RAM suficiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (con la salvedad del Modelfile para vision), y transformers para el formato safetensors.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-2b-brain-v4 | 5,12 B | no disponible | apache-2.0 | Hugging Face (safetensors + GGUF) |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit (base) | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 4 E2B instructivo (original) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de especificaciones completas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre "gemma-2b" no coincide con el tamano real del checkpoint (5,12 B parametros); conviene verificar el consumo de recursos antes de desplegarlo.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos web es probable que herede sesgos del corpus original.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La licencia apache-2.0 se declara en el repositorio, pero el modelo base y los pesos de Gemma pueden estar sujetos a terminos adicionales; conviene revisar la licencia del checkpoint original antes de uso comercial.
- Ollama no soporta ficheros mmproj separados para vision; es necesario crear un modelo unificado en bf16 con el Modelfile, lo que incrementa los requisitos de memoria.
- No hay informacion sobre la longitud de contexto, lo que impide garantizar el manejo de entradas largas o conversaciones extensas.
- El repositorio tiene muy pocas descargas (128) y ningun "like", por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ananda0405/gemma-2b-brain-v4
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
