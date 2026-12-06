# ertghiu256/qwen3.5-4b-hermes-tool-calling

## Resumen

Qwen3.5-4B-Hermes-Tool-Calling es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario ertghiu256 y publicado en Hugging Face. El modelo parte de la familia Qwen3.5 de Alibaba y ha sido entrenado con la librería Unsloth y TRL de Hugging Face, orientado especificamente a tareas de tool calling (llamada a funciones) en el contexto de instrucciones tipo Hermes. El pipeline declarado es image-text-to-text, lo que indica que conserva capacidad multimodal heredada del modelo base.

El modelo cuenta con aproximadamente 4.660 millones de parametros totales (4.659.865.088 segun los pesos en safetensors) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 9,3 GB, coherente con pesos en precision completa o media para un modelo de este tamano. Es relevante para desarrolladores que necesitan un modelo compacto, desplegable en hardware modesto, con capacidad de emitir llamadas a herramientas de forma estructurada.

La informacion publica disponible es escasa: la model card apenas describe el proceso de entrenamiento mas alla de mencionar Unsloth y TRL. No se detallan el dataset de ajuste, el numero de tokens de entrenamiento ni resultados de evaluacion, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors; compatible con cuantizacion via Unsloth/bitsandbytes) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen3.5-4B, que pertenece a la familia Qwen3.5 de Alibaba. La arquitectura subyacente es un transformer multimodal con capacidad image-text-to-text, segun el pipeline declarado en Hugging Face. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni sobre innovaciones especificas del modelo base en la informacion proporcionada.

El ajuste fino se realizo con Unsloth (que acelera el entrenamiento aproximadamente 2x) y la libreria TRL de Hugging Face. La model card no especifica el dataset utilizado, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El nombre del modelo sugiere un entrenamiento orientado a tool calling con formato de instrucciones Hermes, pero no se documenta el procedimiento con detalle.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: el ajuste esta orientado especificamente a emitir llamadas a herramientas estructuradas.
- Procesamiento image-text-to-text (multimodal), heredado del modelo base Qwen3.5-4B.
- Razonamiento multi-turno en conversaciones (pipeline conversational declarado).
- Compatibilidad con text-generation-inference y transformers.
- Capacidades multilingues: la model card solo declara ingles; no se confirman otros idiomas.
- No se documentan modos especiales como thinking mode, audio o decodificacion especulativa.

## Casos de uso

- Agentes con llamada a funciones: el modelo puede integrarse en un orquestador de agentes que reciba la intencion del usuario y emita la llamada JSON a la herramienta adecuada (APIs REST, bases de datos, busquedas), aprovechando su entrenamiento especifico en tool calling.
- Automatizacion de flujos internos: en pipelines donde un LLM debe decidir que accion ejecutar (crear ticket, consultar stock, enviar correo), el modelo actua como enrutador de herramientas con bajo coste de inferencia por su tamano de 4,66B.
- Asistentes de codigo con ejecucion: puede generar la llamada a un interprete o a un entorno de ejecucion controlado para tareas de calculo o validacion, integrándose en entornos de CI/CD como paso de decision.
- Prototipado rapido en local: al ser un modelo de ~4,7B, cabe en GPUs de consumo y permite iterar sobre disenos de agentes sin depender de APIs externas.
- Extraccion estructurada de informacion: combinado con herramientas de parsing, el modelo puede transformar texto libre en llamadas a funciones de extraccion de entidades o campos.
- Chatbot con acceso a herramientas de consulta: atencion al cliente donde el modelo decide cuando consultar un CRM o una base de conocimiento mediante function calling, manteniendo conversaciones multi-turno.
- Demos multimodales: al conservar el pipeline image-text-to-text, puede usarse en prototipos que reciben imagen y texto y emiten una accion o respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB para los pesos (4,66B x 2 bytes) mas memoria para el contexto y el runtime.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5-6 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 3-4 GB.
- GPUs recomendadas: A100, H100 o L40S para produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits; en FP16 requiere al menos 12-16 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), Unsloth para inferencia optimizada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Tool calling |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hermes-Tool-Calling (este) | ~4,66B | no disponible | Apache 2.0 | si (image-text-to-text) | si (fine-tuning especifico) |
| Qwen/Qwen3.5-4B (base) | ~4,66B | no disponible | no disponible | si | no especificado |
| Qwen2.5-3B-Instruct | ~3,1B | 32K (tipico en la familia) | Apache 2.0 | no | parcial |
| Llama-3.2-3B-Instruct | ~3,2B | 128K | Llama 3.2 Community | si (variante vision) | via prompt |

Nota: los datos de los modelos comparables provienen de conocimiento general de sus familias y pueden no coincidir exactamente con las versiones publicadas; para el modelo base Qwen3.5-4B no se dispone de ficha detallada en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima: no documenta dataset, hiperparametros ni evaluacion, lo que dificulta reproducir o validar el ajuste.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tool calling con esquemas complejos.
- El fine-tuning puede haber degradado capacidades generales del modelo base (olvido catastrofico) al no documentarse la mezcla de datos.
- No se especifica la longitud de contexto soportada; conviene validarla antes de usarla en produccion.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones del modelo base Qwen3.5-4B por si imponen requisitos adicionales.
- Modelo con muy pocas descargas (81) y sin likes: no hay evidencia de comunidad ni de validacion externa.
- No apto para decisiones de alto riesgo sin evaluacion previa y sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/ertghiu256/qwen3.5-4b-hermes-tool-calling
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
