# ai-girlfriend-guides/virtual-intimacy-ai

## Resumen

El repositorio `ai-girlfriend-guides/virtual-intimacy-ai` no contiene un modelo de inteligencia artificial en el sentido tecnico del termino. Se trata de una model card publicada en Hugging Face que funciona como pagina de afiliacion y comparativa de servicios comerciales de contenido para adultos (aplicaciones de compania conversacional, salas de webcam en realidad virtual y juguetes interactivos). El autor, `ai-girlfriend-guides`, no publica pesos, configuracion ni artefactos de inferencia.

La ficha no describe arquitectura, parametros, contexto ni datos de entrenamiento. El contenido es una guia promocional en ingles con enlaces de afiliado a plataformas de pago (ourdream.ai, Secrets AI, Candy AI, Stripchat, Chaturbate), con precios indicados en dolares y advertencias de mayoria de edad. Por tanto, no es evaluable como modelo para desarrollo, investigacion ni despliegue en produccion.

Esta ficha se redacta para dejar constancia de la naturaleza del repositorio y evitar que se confunda con un modelo descargable. Todos los campos tecnicos se marcan como no disponibles porque la informacion proporcionada no los contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun etiqueta de idioma del repositorio) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No disponible. La model card no describe ninguna arquitectura de red neuronal, ni datos de entrenamiento, ni proceso de alineacion (RLHF, DPO u otro). El contenido es texto promocional en Markdown con tablas comparativas de servicios de terceros y enlaces de afiliado.

No se documenta ningun artefacto de inferencia: no hay ficheros safetensors, GGUF, ONNX ni scripts de carga. El repositorio, segun los metadatos, solo incluye la propia model card y etiquetas de tipo `guide` y `comparison`.

## Capacidades

- Ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision, ya que no existe un modelo subyacente.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No hay capacidades multilingues mas alla de la etiqueta `en` del repositorio.
- El contenido es una guia comercial en ingles con enlaces de afiliado a plataformas de contenido para adultos.

## Casos de uso

- Ninguno de caracter tecnico. El repositorio no es utilizable como modelo en pipelines de desarrollo, investigacion ni produccion.
- Auditoria de repositorios: puede servir como ejemplo de repositorio de Hugging Face que no contiene un modelo, util para filtrar contenido promocional en busquedas automatizadas.
- Estudio de practicas de afiliacion: permite analizar como se estructuran model cards con fines de marketing y enlaces de afiliado en plataformas de modelos.
- Documentacion de moderacion de contenido: util como referencia para politicas que separan repositorios de modelos de paginas promocionales.
- Formacion sobre riesgos de cadena de suministro: ilustra el caso de un identificador con apariencia de modelo que no ofrece artefactos descargables.
- No se recomienda su uso para ninguna tarea de procesamiento de lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: no hay pesos que cargar ni inferencia que ejecutar.
- No requiere VRAM ni GPU.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no existir artefactos de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque el repositorio no contiene un modelo. Las alternativas que menciona la propia model card (ourdream.ai, Secrets AI, Candy AI) son servicios comerciales de pago, no modelos open source descargables, y no se dispone de especificaciones tecnicas verificables de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no se puede descargar, cargar ni ejecutar.
- Contenido para adultos (18+) con enlaces de afiliado y divulgacion comercial explicita en la propia model card.
- Sin licencia declarada, lo que impide determinar condiciones de uso comercial o redistribucion.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto porque no hay modelo que evaluar.
- Riesgo de confusion: el identificador y las etiquetas pueden hacer que herramientas de descubrimiento lo clasifiquen erroneamente como modelo.
- No apto para entornos de produccion, investigacion tecnica ni evaluacion comparativa de capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ai-girlfriend-guides/virtual-intimacy-ai
- Pagina de referencia citada en la model card (agregador de comparativas): https://nsfw-ai-chat-bot.pages.dev/
- No se han encontrado papers, blogs tecnicos, repositorios de codigo ni demos asociados en la informacion proporcionada.
