# FelixMartinez/gemma-4-E4B-it-q4f16_1-MLC

## Resumen

gemma-4-E4B-it-q4f16_1-MLC es una compilación del modelo google/gemma-4-E4B-it preparada para ejecución en navegador mediante MLC-LLM y WebGPU. No se trata de un modelo nuevo, sino de una conversión de pesos y compilación de la biblioteca nativa (WASM) que permite inferencia local en el cliente sin servidor, usando la API @mlc-ai/web-llm. El autor de la conversión es FelixMartinez, y el destino declarado es el editor web Hipparchia (concretamente su función Coach).

El modelo base es Gemma 4 E4B en su variante instruida (it), desarrollado por Google. La cuantización aplicada es q4f16_1, es decir, pesos en 4 bits con activaciones y acumulación en float16, lo que reduce el tamaño del repositorio a 4,5 GB. La ventana de contexto en esta compilación está fijada en 8192 tokens, con sliding_window_size desactivado, prefill_chunk_size de 512 y max_batch_size de 1.

La relevancia de esta ficha es doble: por un lado, documenta una ruta de despliegue poco habitual (inferencia en navegador vía WebGPU) y, por otro, permite evaluar si esta build concreta es adecuada para producción en cliente. La licencia declarada es Apache-2.0, heredada del checkpoint upstream, aunque conviene verificar las condiciones reales del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B-it); no se detalla la variante exacta en la informacion disponible |
| Parametros totales | no disponible (el sufijo E4B sugiere una variante eficiente, pero no se confirma el numero exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (sliding_window_size: -1, prefill_chunk_size: 512, max_batch_size: 1) |
| Tipos de cuantizacion | q4f16_1 (pesos 4 bits, activaciones float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Compilacion MLC-LLM para WebGPU (biblioteca gemma-4-E4B-it-q4f16_1_cs512-webgpu.wasm); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su identificador google/gemma-4-E4B-it. No se detalla si se trata de un transformer denso, de una mezcla de expertos (MoE) o de una variante hibrida, ni se confirman el numero de capas, cabezas de atencion o dimensiones ocultas. Tampoco se aportan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones mas alla de la etiqueta "it" del checkpoint.

La innovacion tecnica documentada en esta ficha es la propia cadena de compilacion: MLC-LLM con Apache TVM fijado en el commit e345029cedf0be76a087fcad9c89a97bed4f7204, MLC LLM en 44fd06d04f22c87820e205b0f2b2e5e6a1f6ca85 y Emscripten 4.0.23. El resultado es una biblioteca WASM que se ejecuta sobre WebGPU con soporte de shader-f16, usando @mlc-ai/web-llm 0.2.89 y @mlc-ai/web-runtime 0.28.0-dev2. La plantilla de conversacion es gemma4_instruction.

## Capacidades

- Generacion de texto conversacional en formato instruido, segun la plantilla gemma4_instruction.
- Ejecucion local en navegador mediante WebGPU, sin necesidad de servidor de inferencia.
- Procesamiento de contextos de hasta 8192 tokens, adecuado para conversaciones multi-turno moderadas.
- Prefill por bloques de 512 tokens, lo que permite gestionar prompts largos de forma incremental.
- Capacidad multilingue: no confirmada en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Edicion asistida en navegador: integracion en el editor Hipparchia Coach para sugerencias de texto en tiempo real, aprovechando que el modelo se ejecuta en el cliente y no requiere enviar contenido a un servidor.
- Herramientas de escritura con privacidad estricta: al ejecutarse via WebGPU en el navegador, los datos del usuario no salen del dispositivo, lo que encaja en sectores con requisitos de confidencialidad.
- Demos y prototipos de producto: permite validar experiencias conversacionales sin desplegar infraestructura de GPU, usando @mlc-ai/web-llm 0.2.89 como dependencia.
- Asistentes embebidos en aplicaciones web: con max_batch_size de 1 y contexto de 8192 tokens, es adecuado para un usuario por sesion en tareas de redaccion, resumen o reescritura.
- Educacion y formacion: despliegue de tutores conversacionales en entornos con conectividad limitada o sin backend propio, siempre que el navegador del alumno soporte WebGPU con shader-f16.
- Evaluacion de modelos en el borde: util para investigadores que quieran medir latencia y calidad de un modelo de 4 bits en hardware de cliente antes de comprometerse con una arquitectura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 4,5 GB, por lo que se requiere un navegador con suficiente memoria de GPU para cargar los pesos cuantizados y el contexto de 8192 tokens.
- GPU recomendadas: no disponible; el requisito funcional es compatibilidad con WebGPU y soporte de shader-f16.
- Compatibilidad con GPU de consumo: no confirmada; depende del navegador y del driver WebGPU del sistema.
- Opciones de despliegue: @mlc-ai/web-llm 0.2.89 sobre @mlc-ai/web-runtime 0.28.0-dev2, con la biblioteca gemma-4-E4B-it-q4f16_1_cs512-webgpu.wasm. No se documentan rutas vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La ventana de contexto esta fijada en 8192 tokens y el sliding window esta desactivado, lo que limita conversaciones muy largas.
- max_batch_size es 1: no es adecuado para servir a multiples usuarios concurrentes desde una sola instancia.
- La ejecucion depende de WebGPU y shader-f16; navegadores o equipos sin soporte no podran cargar el modelo.
- No se confirman los idiomas soportados; el comportamiento multilingue debe validarse empiricamente.
- No hay datos publicados sobre sesgos, tasa de alucinacion o calidad en tareas especificas.
- La licencia Apache-2.0 se declara heredada del checkpoint upstream, pero conviene revisar los terminos reales de google/gemma-4-E4B-it antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-10; se trata de una build reciente y sin validacion comunitaria.
- Al ser una compilacion MLC-LLM, las actualizaciones del runtime o del modelo base pueden requerir recompilar la biblioteca WASM.

## Enlaces

- Hugging Face: https://huggingface.co/FelixMartinez/gemma-4-E4B-it-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio MLC-LLM: no disponible en la informacion proporcionada
- Documentacion de @mlc-ai/web-llm: no disponible en la informacion proporcionada
- Referencia WEBLLM_MODELS.md de Hipparchia: no disponible como enlace directo en la informacion proporcionada
