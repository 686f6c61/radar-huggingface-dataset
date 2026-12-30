# 0xA50C1A1/Ametrine-8B-NVFP4

## Resumen
Ametrine-8B-NVFP4 es la version cuantizada en NVFP4 de Ametrine-8B, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por 0xA50C1A1. La cuantizacion se ha generado con la herramienta llm-compressor y se distribuye en formato compressed-tensors para su uso con vLLM. El modelo base esta etiquetado como "uncensored" y orientado a conversacion y roleplay, aunque no se documentan en la ficha los datos de entrenamiento ni el proceso de afinado.

Se trata, por tanto, de un derivado optimizado para despliegue en hardware de consumo: el autor indica que la version NVFP4 cabe en una unica RTX 5060 Ti de 16 GB con una longitud de contexto de 64k tokens. Es relevante para desarrolladores que quieran ejecutar un modelo de ~8B con capacidades de vision y contexto largo en GPUs consumer de gama media, usando vLLM con cache KV en fp8.

El repositorio ocupa 7,2 GB y la licencia es Apache 2.0. No hay descargas ni likes al momento de la consulta, lo que sugiere un lanzamiento reciente o poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (transformer multimodal de tipo imagen-texto-a-texto, segun el tag de arquitectura) |
| Parametros totales | ~8B (por el nombre del modelo base; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64k, segun la indicacion de despliegue del autor) |
| Tipos de cuantizacion | NVFP4 (8-bit en el metadato del repo, compressed-tensors); conversion a GGUF via llama.cpp |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); GGUF obtenible mediante conversion |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base 0xA50C1A1/Ametrine-8B, identificada en los metadatos como mistral3 y con pipeline image-text-to-text, es decir, un transformer con capacidades multimodales que procesa imagenes y texto. La cuantizacion NVFP4 se ha realizado con llm-compressor sobre el modelo base, generando ficheros en formato compressed-tensors compatibles con vLLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card se limita a describir el proceso de cuantizacion y los comandos de despliegue.

## Capacidades
- Generacion de texto conversacional y roleplay, segun las etiquetas del repositorio.
- Entrada multimodal imagen-texto: acepta imagenes junto con texto (pipeline image-text-to-text).
- Conversaciones multi-turno con contexto largo de hasta 64k tokens.
- Uso con vLLM mediante cuantizacion compressed-tensors y cache KV en fp8.
- Conversion a GGUF con el script convert_hf_to_gguf.py de llama.cpp.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Razonamiento, matematicas y generacion de codigo especializados: no disponible en la informacion proporcionada.
- Idiomas distintos del ingles: no disponible.

## Casos de uso
- Roleplay y personajes interactivos: el modelo esta explicitamente etiquetado para roleplay y conversacion, y sus 64k tokens de contexto permiten mantener la personalidad y el historial de una sesion larga sin perder coherencia.
- Despliegue local en GPU de consumo: al caber en una RTX 5060 Ti de 16 GB, permite ejecutar un modelo multimodal de ~8B con contexto de 64k en un equipo personal, util para prototipado y pruebas sin coste de nube.
- Asistentes conversacionales sin filtros editoriales: la etiqueta "uncensored" lo hace adecuado para experimentacion con estilos de respuesta menos restrictivos, siempre que se cumpla la licencia Apache 2.0.
- Analisis de imagenes con texto asociado: al aceptar entradas imagen-texto, puede describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en flujos sencillos.
- Generacion de narrativa y ficcion extensa: la ventana de 64k permite procesar capitulos completos o guiones largos y mantener el hilo argumental en una sola llamada.
- Integracion en pipelines de vLLM: el autor proporciona el comando exacto de servicio, lo que facilita montar un endpoint interno compatible con la API de OpenAI para aplicaciones de chat internas.
- Conversion a GGUF para entornos sin GPU: el script incluido en la model card permite generar un GGUF que puede ejecutarse con llama.cpp u Ollama en CPU o GPU de menor capacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor indica que la version NVFP4 cabe en una RTX 5060 Ti de 16 GB con contexto de 64k tokens y cache KV en fp8.
- GPU recomendada: RTX 5060 Ti 16 GB (referencia del autor). No se documentan otras GPUs.
- Adecuado para GPU consumer: si, segun la indicacion del autor, en una unica RTX 5060 Ti de 16 GB.
- Opciones de despliegue: vLLM (comando proporcionado por el autor con --quantization compressed-tensors y --kv-cache-dtype fp8), y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ametrine-8B-NVFP4 | ~8B | 64k | NVFP4 / GGUF | apache-2.0 | Hugging Face, vLLM |
| Ametrine-8B (base) | ~8B | no disponible | safetensors sin cuantizar | apache-2.0 | Hugging Face |
| Otros modelos multimodales de ~8B (p. ej. variantes Mistral3) | ~8B | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a su propio modelo base sin cuantizar, del que hereda arquitectura y licencia pero con menor requisito de VRAM. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias
- Solo admite ingles; no hay soporte documentado para castellano ni otros idiomas.
- La etiqueta "uncensored" implica que el modelo puede generar contenido sensible o inapropiado; en produccion requiere filtros y politicas de uso adicionales.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones publicados.
- La cuantizacion NVFP4 puede introducir degradaciones de calidad respecto al modelo base; no se documenta el impacto en tareas concretas.
- El recuento de parametros de ~8B proviene del nombre del modelo y no esta verificado; no debe usarse para estimar VRAM fuera de la indicacion del autor.
- El despliegue con vLLM requiere una version que soporte compressed-tensors y NVFP4; la compatibilidad con versiones antiguas no esta garantizada.
- El repositorio no tiene descargas ni likes; es un lanzamiento reciente sin validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces
- Hugging Face: https://huggingface.co/0xA50C1A1/Ametrine-8B-NVFP4
- Modelo base: https://huggingface.co/0xA50C1A1/Ametrine-8B
- Herramienta de cuantizacion citada: llm-compressor (no se proporciona enlace directo)
- Script de conversion a GGUF: llama.cpp/convert_hf_to_gguf.py (no se proporciona enlace directo)
