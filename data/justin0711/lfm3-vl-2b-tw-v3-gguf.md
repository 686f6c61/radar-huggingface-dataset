# justin0711/LFM3-VL-2B-TW-v3-GGUF

## Resumen

LFM3-VL-2B-TW-v3-GGUF es la version cuantizada en formato GGUF del modelo justin0711/LFM3-VL-2B-TW-v3-BF16, un ajuste fino orientado a chino tradicional (Taiwan) de un modelo vision-language de la familia LFM3 de 2B parametros. Lo publica el usuario justin0711 y esta pensado para su uso con llama.cpp mediante llama-server o llama-mtmd-cli, lo que permite ejecutar inferencia multimodal en hardware modesto.

El modelo resuelve el problema de disponer de un VLM ligero con soporte de chino tradicional y entrada de imagen en un unico paquete cuantizado de aproximadamente 1,1 GB (mas 379 MB del proyector visual), lo que lo hace desplegable en CPU o GPU de consumo. Su relevancia es practica: ofrece una via de inferencia local para tareas image-text-to-text en entornos donde no se dispone de GPU de datacenter.

El repositorio incluye dos ficheros: el modelo de lenguaje en Q4_K_M y el proyector visual en F16 sin cuantizar. La model card advierte explicitamente de que, con solo ~2B parametros y sin RAG ni herramientas, el modelo alucina en materia legal, geografica y de conocimiento local taiwanes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia LFM3-VL); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector visual) |
| Idiomas soportados | zh (chino tradicional, zh-TW), en |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Proyector visual | mmproj-LFM3-VL-2B-TW-F16.gguf (~379 MB) |
| Tamano del repo | 1,5 GB |
| Libreria | llama.cpp |
| Commit de conversion | e339c7d31 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo vision-language de la familia LFM3-VL con capacidad image-text-to-text. El proceso de conversion documentado en la model card es el siguiente: se convierte el modelo base BF16 a GGUF F16 con convert_hf_to_gguf.py, se exporta el proyector visual con la opcion --mmproj, se cuantiza el modelo de lenguaje a Q4_K_M con llama-quantize y se mantiene el proyector visual en F16 sin cuantizar. Todo el proceso se realizo con el commit e339c7d31 de llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el chat template oficial prellena etiquetas think y que las evaluaciones del modelo se realizaron con enable_thinking=False, lo que indica que el modelo base dispone de un modo de razonamiento con etiquetas think que en esta version se recomienda desactivar.

## Capacidades

- Generacion de texto conversacional en chino tradicional y en ingles.
- Entrada de imagen (image-text-to-text): descripcion de imagenes y respuesta a preguntas sobre contenido visual.
- Modo de razonamiento con etiquetas think, desactivable mediante chat-template-kwargs con enable_thinking en false.
- Soporte de plantilla de chat conversacional multi-turno.
- Compatibilidad con endpoints (tag endpoints_compatible) para integracion en servicios.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta soporte de audio.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede recibir una imagen y generar una descripcion textual; la model card indica que la descripcion basica es utilizable aunque con errores en los detalles. Adecuado para prototipos en CPU o GPU de consumo.
- Asistente conversacional en chino tradicional: mediante llama-server con la plantilla de chat, puede gestionar conversaciones multi-turno en zh-TW, util para demos y entornos de prueba.
- OCR asistido y extraccion de informacion visual: con el proyector visual en F16, puede responder preguntas sobre capturas o documentos, aunque los errores de detalle obligan a validacion humana.
- Prototipado de pipelines multimodales: al ser GGUF compatible con llama.cpp, sirve para validar integraciones image-text-to-text antes de migrar a modelos mayores.
- Despliegue en hardware sin GPU dedicada: el modelo de lenguaje Q4_K_M (~1,1 GB) y el proyector (~379 MB) permiten inferencia en CPU, util para entornos con recursos limitados.
- Evaluacion de modelos LFM3-VL ajustados a chino tradicional: sirve como referencia para comparar el comportamiento del ajuste TW-v3 frente a otras variantes.
- Educacion y experimentacion: al ser un modelo pequeno y de descarga ligera, es adecuado para aprender a montar servidores de inferencia con llama.cpp y entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de la version BF16 para los resultados de evaluacion completos, pero dichos datos no se incluyen en la informacion proporcionada. La unica evaluacion cualitativa mencionada es una prueba de humo sobre la presentacion de Taipei como capital, en la que la respuesta mostro errores facticos y repeticiones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para el modelo Q4_K_M y unos 379 MB adicionales para el proyector visual F16; en total en torno a 1,5 GB de pesos, mas el overhead de contexto y de la libreria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria efectiva para ejecucion holgada; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (por ejemplo, gamas con 6-8 GB o superiores) puede albergarlo.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli). No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Parametros de muestreo recomendados en la model card: temperatura 0.1, top-k 50, repeat-penalty 1.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni caracteristicas de modelos comparables de la misma categoria, por lo que no es posible establecer una comparacion con cifras verificables.

## Limitaciones y advertencias

- Con ~2B parametros y sin RAG ni herramientas, el modelo alucina en materia de legislacion taiwanesa, geografia y conocimiento local; no debe usarse como fuente de hechos ni de asesoramiento legal.
- En la prueba de humo documentada aparecieron errores facticos y repeticion de frases.
- La descripcion de imagenes es funcional pero contiene errores en los detalles.
- El modo de razonamiento (etiquetas think) viene prellenado por el chat template; la model card recomienda desactivarlo con enable_thinking en false para el uso evaluado.
- Idiomas limitados a chino tradicional e ingles; no se documenta soporte de castellano.
- Licencia LFM Open License v1.0: el uso y la distribucion comercial deben cumplir los terminos de dicha licencia, que no se detallan en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se dispone de datos sobre longitud de contexto, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justin0711/LFM3-VL-2B-TW-v3-GGUF
- Modelo base BF16: https://huggingface.co/justin0711/LFM3-VL-2B-TW-v3-BF16
- Licencia LFM Open License v1.0: https://huggingface.co/justin0711/LFM3-VL-2B-TW-v3-GGUF/blob/main/LICENSE
