# meetara-lab/meetara-gemma4-e4b-it-gguf

## Resumen

meeTARA Gemma 4 E4B IT (GGUF) es una distribucion cuantizada en formato GGUF del modelo google/gemma-4-E4B-it, publicada por meetara-lab. El objetivo es facilitar la inferencia local y offline de un modelo instruction-tuned con capacidades de vision-lenguaje, pensado para asistentes personales centrados en privacidad, apoyo conversacional y orientacion practica.

El repositorio incluye dos artefactos principales: los pesos de texto cuantizados en Q4_K_M (4,97 GiB) y un proyector vision-lenguaje separado (0,92 GiB) que se carga junto al modelo de texto para flujos multimodales. Los metadatos del Hub indican 7.518.069.290 parametros de pesos completos y un tamano total de repositorio de 17,0 GB.

Su relevancia actual radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware de consumo mediante llama.cpp, Ollama o llama-cpp-python, con licencia Apache 2.0 y soporte de plantilla de chat incrustada. El autor advierte que la cuantizacion puede alterar la calidad de salida y que no se han documentado checksums ni comandos de conversion exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de la familia Gemma 4) |
| Parametros totales | 7.518.069.290 (metadatos del Hub, pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de llama-cpp-python usa n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M (texto) y proyector VL en GGUF; no se enumeran otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base google/gemma-4-E4B-it, instruido y con soporte multimodal vision-lenguaje. La model card no detalla la arquitectura interna del transformador, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta el metodo de cuantizacion exacto mas alla de la etiqueta Q4_K_M.

La innovacion principal de esta distribucion es el empaquetado en dos archivos GGUF: un modelo de texto cuantizado y un proyector vision-lenguaje independiente que debe emparejarse por variante (E4B texto con proyector E4B VL). La model card indica que la plantilla de chat esta incrustada en el GGUF y que se recomienda usar versiones recientes de Ollama, llama.cpp y llama-cpp-python con soporte para la arquitectura y la plantilla.

## Capacidades

- Generacion de texto conversacional con instrucciones en ingles.
- Seguimiento de instrucciones generales y calidad conversacional segun el autor.
- Comprension contextual en conversaciones multiturno para soporte al usuario.
- Estilo de comunicacion adaptativo: claro, conciso y practico.
- Flujos multimodales opcionales de imagen y texto al cargar el proyector VL junto al modelo de texto.
- Orientacion practica y respuestas orientadas a la accion.
- Guia mas segura para temas sensibles (segun la model card).
- Ejecucion local y offline mediante llama.cpp, Ollama y llama-cpp-python.
- Soporte de plantilla de chat Jinja incrustada en llama-server con la opcion --jinja.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Asistente personal local: el modelo puede ejecutarse offline con Ollama o llama.cpp para tareas de planificacion diaria, recordatorios y orientacion general, manteniendo los datos en el dispositivo.
- Conversaciones de apoyo emocional no clinico: la model card lo orienta a conversaciones de apoyo emocional con respuestas empaticas y practicas, con escalado a profesionales en situaciones de riesgo.
- Soporte multiturno para usuarios: su comprension contextual permite mantener hilos de conversacion con seguimiento de instrucciones previas, adecuado para bots de ayuda en escritorio.
- Flujos multimodales basicos: combinando el modelo de texto con el proyector VL se pueden procesar imagenes y texto para tareas como describir capturas o interpretar documentos escaneados.
- Integracion en aplicaciones de escritorio o moviles: el formato GGUF y el soporte de llama-cpp-python permiten incrustar el modelo en aplicaciones Python sin depender de la nube.
- Prototipado de asistentes con privacidad: equipos que necesitan validar flujos conversacionales antes de desplegar en produccion pueden usar el Q4_K_M por su equilibrio entre tamano (4,97 GiB) y velocidad.
- Servidor local compatible con API: llama-server con --jinja expone una API HTTP que puede integrarse en pipelines internos o herramientas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima: no medida por el autor. El archivo de texto Q4_K_M ocupa 4,97 GiB y el proyector VL 0,92 GiB; el consumo real depende del runtime, la longitud de contexto y el offload a GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del archivo, cabe en GPUs de consumo con al menos 6-8 GB de VRAM para el modelo de texto en Q4_K_M.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o mas de VRAM para texto; para multimodal hay que sumar el proyector VL (0,92 GiB).
- Opciones de despliegue: Ollama (`ollama run hf.co/meetara-lab/meetara-gemma4-e4b-it-gguf:Q4_K_M`), llama.cpp (`llama-server -hf ... --jinja`), llama-cpp-python (`Llama(model_path=..., n_ctx=4096)`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| meeTARA Gemma 4 E4B IT GGUF | 7.518.069.290 (pesos completos) | No disponible | Apache 2.0 | GGUF | Cuantizacion Q4_K_M + proyector VL |
| google/gemma-4-E4B-it | No disponible | No disponible | Apache 2.0 (segun la model card del derivado) | No disponible | Modelo base upstream |
| meeTARA MedGemma 2 E4B IT GGUF | No disponible | No disponible | No disponible | GGUF | Variante del mismo autor orientada a medicina |
| meeTARA EmbeddingGemma 2 GGUF | No disponible | No disponible | No disponible | GGUF | Modelo de embeddings del mismo autor, no comparable en generacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos del Hub; no se declara soporte multilingue.
- La cuantizacion Q4_K_M puede degradar la calidad de salida respecto al modelo base.
- El autor advierte que las respuestas pueden ser inexactas y no deben sustituir consejo profesional medico, legal, financiero o de emergencia.
- No se documentan checksums, comandos de conversion ni revision fuente exacta; hay que verificar la reproducibilidad antes de usar en produccion.
- La longitud de contexto no esta especificada; el ejemplo usa 4096 tokens, por lo que contextos mayores requieren validacion propia.
- El soporte de la plantilla de chat incrustada depende de la version del runtime; versiones antiguas de Ollama, llama.cpp o llama-cpp-python pueden no procesarla.
- Para multimodal es obligatorio emparejar el modelo de texto E4B con el proyector VL E4B; mezclar variantes puede fallar.
- Riesgo de sesgos y alucinaciones no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los terminos del modelo base google/gemma-4-E4B-it.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Busqueda de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- meeTARA Space: https://huggingface.co/spaces/meetara-lab/meetara
