# mradermacher/Qwen2.5-1.5B-abliterated-mobile-GGUF

## Resumen

Qwen2.5-1.5B-abliterated-mobile-GGUF es una distribucion de cuantizaciones estaticas en formato GGUF del modelo savealamb/Qwen2.5-1.5B-abliterated-mobile, publicada por mradermacher. El modelo subyacente deriva de Qwen2.5-1.5B, el transformer denso de 1.543.714.304 parametros desarrollado por Alibaba Qwen, que ha sido modificado mediante la tecnica de "abliteration" (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir las negativas del modelo ante ciertas peticiones. El sufijo "mobile" en el nombre del modelo base indica una variante orientada a despliegue ligero.

La relevancia de esta ficha es practica: mradermacher ofrece el modelo en once cuantizaciones distintas, desde Q2_K (0,8 GB) hasta f16 (3,2 GB), lo que permite ejecutar un modelo conversacional de 1,5B parametros en hardware muy modesto, incluidos telefonos de gama alta y mini-PC sin GPU dedicada. El repositorio ocupa 14,2 GB en total porque incluye todas las variantes.

Se trata de un modelo pequeno, multilingue limitado a ingles y chino, con licencia Apache 2.0, pensado para experimentacion con modelos "desbloqueados" y para prototipado rapido en entornos con recursos restringidos. No es un modelo para produccion critica: la abliteration degrada capacidades y elimina las salvaguardas de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Qwen2.5-1.5B original soporta 32.768 tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 14,2 GB (todas las cuantizaciones) |
| Cuantizacion mas pequena | Q2_K, 0,8 GB |
| Cuantizacion mas grande | f16, 3,2 GB |
| Variantes con imatrix | disponibles en repositorio separado (i1-GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen2.5, con 1,5 mil millones de parametros y arquitectura decoder-only con atencion causal estandar. Sobre el checkpoint original de Qwen2.5-1.5B se aplico abliteration, una tecnica que identifica la direccion de activacion asociada al rechazo de peticiones y la proyecta fuera de los pesos, de modo que el modelo deja de negarse a responder ante determinados contenidos. El resultado es savealamb/Qwen2.5-1.5B-abliterated-mobile, que a su vez ha sido cuantizado por mradermacher.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO especificas para esta variante. La model card de mradermacher es puramente tecnica sobre el proceso de cuantizacion: indica quantize_version 2, convert_type hf y que se generaron cuantizaciones estaticas (no imatrix) con llama.cpp. Las cuantizaciones ponderadas con imatrix estan en un repositorio aparte (i1-GGUF). No se documentan innovaciones como decodificacion especulativa ni atencion lineal en esta variante.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1,5B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Aritmetica basica y problemas matematicos de pocos pasos.
- Respuestas sin las negativas tipicas del modelo original gracias a la abliteration (comportamiento "desbloqueado").
- Ejecucion en CPU y en dispositivos moviles mediante llama.cpp y bindings compatibles con GGUF.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Prototipado de chatbots locales en portatiles sin GPU: con la cuantizacion Q4_K_M (1,1 GB) el modelo cabe en RAM y se ejecuta con llama.cpp a velocidades interactivas en CPU moderna, suficiente para validar flujos conversacionales antes de escalar a modelos mayores.
- Aplicaciones moviles offline: la cuantizacion Q2_K (0,8 GB) o Q3_K_S (0,9 GB) permite integrar un asistente de texto en una app Android o iOS mediante llama.cpp o MLC, sin conexion a red.
- Generacion de texto en dispositivos embebidos o mini-PC: con Q4_K_S (1,0 GB) se puede desplegar en una Raspberry Pi 5 con 8 GB de RAM para tareas de resumen o clasificacion de texto en local.
- Experimentacion con modelos abliterated: investigadores que estudian el efecto de la eliminacion de la direccion de rechazo pueden comparar esta variante con el Qwen2.5-1.5B original usando la misma infraestructura de cuantizacion.
- Filtrado y etiquetado de texto en pipelines de bajo coste: el modelo puede clasificar o reformatear lotes de documentos en ingles o chino en entornos donde no se quiere enviar datos a la nube.
- Educacion y demos: al ser Apache 2.0 y caber en cualquier equipo, sirve para talleres sobre cuantizacion GGUF, despliegue local de LLM y evaluacion de trade-offs entre calidad y tamano (comparando Q2_K frente a Q8_0 en la misma maquina).
- Generacion de texto creativo sin restricciones tematicas en entornos controlados, con la advertencia de que la calidad es limitada por el tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de mradermacher no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de perplexidad para esta variante. Tampoco se proporcionan datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K ~0,8 GB; Q3_K_M ~0,9 GB; IQ4_XS ~1,0 GB; Q4_K_M ~1,1 GB; Q5_K_M ~1,2 GB; Q6_K ~1,4 GB; Q8_0 ~1,7 GB; f16 ~3,2 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB); tambien en iGPU y en CPU pura.
- Despliegue recomendado: llama.cpp, Ollama (importando el GGUF), LM Studio, o servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no son la via natural para GGUF, aunque vLLM tiene soporte experimental de algunos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, un modelo de 1,5B en Q4_K_M sobre CPU moderna suele generar decenas de tokens por segundo, pero no se aportan mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-abliterated-mobile (esta ficha) | 1,54B | no disponible | en, zh | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (original) | 1,54B | 32.768 tokens (segun Qwen) | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens (segun Meta) | multilingue | Llama 3.2 Community License | safetensors, GGUF |
| Gemma 2 2B IT | 2,6B | 8.192 tokens (segun Google) | multilingue | Gemma Terms of Use | safetensors, GGUF |

La comparativa se limita a datos publicos de los modelos originales; no se dispone de benchmarks de esta variante abliterated que permitan comparar rendimiento real. Frente al Qwen2.5-1.5B-Instruct original, esta variante pierde las salvaguardas de seguridad y probablemente algo de calidad general, a cambio de eliminar las negativas. Frente a Llama 3.2 1B, el contexto declarado del original Qwen2.5 es menor (32K frente a 128K), aunque no se confirma para esta variante.

## Limitaciones y advertencias

- La abliteration elimina o reduce las salvaguardas de seguridad del modelo original: puede generar contenido que el Qwen2.5-1.5B estandar rechazaria. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo elevado de alucinacion: con 1,5B parametros, la fidelidad factica es limitada y empeora en cuantizaciones bajas (Q2_K, Q3_K_S).
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano.
- No se confirma la longitud de contexto efectiva de esta variante; asumir la del original puede ser arriesgado.
- Las cuantizaciones Q2_K y Q3_K_M son de calidad notablemente inferior; la propia model card marca Q3_K_M como "lower quality".
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo abliterated conlleva responsabilidad legal y reputacional sobre el contenido generado.
- El modelo no incluye tool calling ni capacidades de agente documentadas; no disenar pipelines que dependan de ello.
- El repositorio incluye todas las cuantizaciones (14,2 GB); descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-1.5B-abliterated-mobile-GGUF
- Modelo base: https://huggingface.co/savealamb/Qwen2.5-1.5B-abliterated-mobile
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen2.5-1.5B-abliterated-mobile-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-1.5B-abliterated-mobile-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
