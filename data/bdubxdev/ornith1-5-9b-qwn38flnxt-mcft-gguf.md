# bdubxdev/Ornith1.5-9b-Qwn38FlNxt-MCFT-GGUF

## Resumen

Ornith1.5-9b-Qwn38FlNxt-MCFT-GGUF es una distribucion en formato GGUF del modelo Ornith-1.5-9B, publicada por el usuario bdubxdev a partir del modelo original de ornith-ai. Se trata de un fine-tune denominado "MotorClaw FineTune" (MCFT) entrenado sobre el dataset Qwen3.8-Flash-Next-Distill, y posteriormente convertido a GGUF mediante Unsloth para su uso con llama.cpp. El modelo se presenta como vision-language y esta etiquetado con la familia qwen3_5, lo que sugiere una base derivada de la arquitectura Qwen.

El modelo cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y declara un contexto de 262.144 tokens, una ventana muy amplia para su tamano. El repositorio incluye cuantizaciones desde F16 hasta Q4_K_M, ademas de un proyector de vision separado en BF16, lo que permite despliegue multimodal con llama-mtmd-cli. Su relevancia practica radica en ofrecer una ventana de contexto grande en un modelo de ~9B ejecutable en GPUs de consumo de 8-16 GB.

La informacion publica disponible es escasa: no se detallan la licencia, los idiomas soportados ni resultados de benchmarks. La model card se limita a describir los ficheros de cuantizacion, el contexto y ejemplos de uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags); vision-language con proyector multimodal |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | F16, BF16 (mmproj), Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors para el modelo original) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de las etiquetas, que apuntan a la familia qwen3_5 y a un modelo vision-language con un proyector multimodal independiente (mmproj en BF16). El modelo es un fine-tune "MotorClaw" (MCFT) sobre el dataset Qwen3.8-Flash-Next-Distill, partiendo del modelo original Ornith-1.5-9B de ornith-ai. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal documentada es la conversion a GGUF mediante Unsloth y el soporte de ventana completa de 262.144 tokens "verificada" en tarjetas de 16 GB, ademas del soporte multimodal a traves de llama-mtmd-cli con el proyector BF16. No se aportan detalles sobre atencion lineal, decodificacion especulativa u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Capacidades de vision-language: procesamiento de imagenes mediante el proyector mmproj y llama-mtmd-cli.
- Ventana de contexto larga de 262.144 tokens para conversaciones y documentos extensos.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo plantillas Jinja (--jinja).
- Etiqueta "endpoints_compatible", que sugiere compatibilidad con endpoints de inferencia tipo API.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir informes, contratos o bases de codigo extensas en una sola pasada sin fragmentacion, lo que resulta util para resumen y extraccion de entidades.
- Asistente conversacional local: desplegado con llama.cpp en una GPU de consumo, permite mantener conversaciones multi-turno con memoria de contexto amplia sin depender de servicios en la nube.
- Procesamiento de imagenes con descripcion textual: mediante el proyector mmproj y llama-mtmd-cli, puede emplearse para captioning, respuesta a preguntas sobre imagenes o extraccion de informacion de capturas y documentos escaneados.
- Prototipado de pipelines de vision-lenguaje: al estar disponible en GGUF, facilita pruebas en entornos de desarrollo con recursos limitados antes de escalar a modelos mayores.
- Despliegue en hardware modesto: la cuantizacion Q4_K_M (5,8 GB) permite ejecutar el modelo en tarjetas de 8-12 GB, adecuado para estaciones de trabajo personales o portatiles con GPU.
- Integracion en herramientas de linea de comandos: el uso documentado con llama-cli y llama-mtmd-cli permite incorporarlo a scripts y flujos automatizados de procesamiento de texto e imagen.
- Evaluacion de fine-tunes especializados: al ser un MCFT sobre un dataset concreto, sirve como banco de pruebas para comparar el efecto del fine-tuning frente al modelo base Ornith-1.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19 GB en F16, ~9,5 GB en Q8_0, ~5,8 GB en Q4_K_M (mas el proyector mmproj en BF16 para uso multimodal).
- GPU recomendadas: A100 o H100 para F16 sin restricciones; RTX 4090 (24 GB) para F16 o Q8_0 con comodidad; RTX 4080/4070 Ti (16 GB) para Q8_0 o Q4_K_M con contexto completo segun el autor.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Q4_K_M y en 16 GB con Q8_0; el autor afirma que el contexto completo de 262.144 tokens carga y ejecuta en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), llama-cpp y, por la etiqueta "endpoints_compatible", servidores de inferencia compatibles con endpoints. No se documenta soporte explicito de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros y contexto declarados.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ornith1.5-9b-Qwn38FlNxt-MCFT (este) | ~9,2B | 262.144 | no disponible | GGUF |
| Ornith-1.5-9B (base) | ~9B (no confirmado) | no disponible | no disponible | safetensors (original) |
| Alternativas de ~9B de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se conocen con detalle alternativas comparables a partir de la informacion proporcionada; los datos de la familia Qwen base no se incluyen en la model card.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite el uso comercial; debe verificarse con el autor antes de usarlo en produccion.
- No se documentan los idiomas soportados; el rendimiento fuera del ingles o del chino (segun la base qwen3_5) es incierto.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan metricas de fiabilidad.
- Al ser un fine-tune comunitario sobre un dataset de destilacion, puede heredar sesgos o artefactos del dataset y del modelo base.
- La afirmacion de contexto completo en 16 GB procede del autor y no esta verificada de forma independiente; el consumo real de memoria dependera del backend y de la implementacion de atencion.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en la informacion disponible.
- El repositorio ocupa 69 GB, lo que requiere espacio en disco considerable para descargar todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bdubxdev/Ornith1.5-9b-Qwn38FlNxt-MCFT-GGUF
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de fine-tune: https://huggingface.co/datasets/Jackrong/Qwen3.8-Flash-Next-Distill
- Unsloth (conversion a GGUF): https://github.com/unslothai/unsloth
