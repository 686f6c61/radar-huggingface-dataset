# mradermacher/Qwen3.5-0.8B-Japanese-SFT-v3-GGUF

## Resumen

Qwen3.5-0.8B-Japanese-SFT-v3-GGUF es la version cuantizada en formato GGUF del modelo Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3, un ajuste fino completo (full fine-tune) del modelo base Qwen3.5 de 0,8B de parametros, especializado en japones mediante auto-destilacion (self-distillation) y model soup. Lo publica mradermacher, un conocido creador de cuantizaciones GGUF de la comunidad, a partir del checkpoint original de Takenoko12345678. El modelo resuelve el problema de disponer de un modelo pequeno, ligero y con licencia Apache 2.0 que mantenga capacidades de razonamiento y conversacion en japones e ingles sin requerir hardware de gama alta.

Con 752.393.024 parametros reales (aproximadamente 0,75B), el modelo esta pensado para inferencia en CPU y GPU de consumo. La ficha tecnica del autor lo etiqueta con las categorias japanese, qwen3_5, reasoning, self-distillation, model-soup y full-finetune, lo que indica que el ajuste combino datos de razonamiento (GSM8K, JCommonsenseQA, CommonsenseQA) con un proceso de destilacion propia sobre el modelo base. El repositorio GGUF ocupa 7,5 GB e incluye 12 cuantizaciones distintas, desde Q2_K (0,5 GB) hasta f16 (1,6 GB).

La relevancia actual de esta ficha radica en que ofrece una via practica para desplegar un modelo japones de razonamiento en entornos con recursos limitados, con licencia permisiva y compatibilidad con endpoints. No obstante, la informacion publicada es escasa: no hay benchmarks, no se detalla la longitud de contexto y la model card del cuantizador es generica, por lo que muchos datos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), no disponible el detalle exacto |
| Parametros totales | 752.393.024 (aprox. 0,75B) |
| Parametros activos | no disponible (no es MoE segun los tags) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original en safetensors |
| Tamano del repo | 7,5 GB |
| Libreria | transformers |
| Modelo base | Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3 |
| Fecha de creacion | 2026-11-29 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del Qwen3.5 de 0,8B, una arquitectura transformer decoder-only de la familia Qwen. Los tags del autor indican que el entrenamiento combino tres tecnicas: full-finetune (ajuste de todos los pesos), self-distillation (el modelo se entrena sobre sus propias salidas o las de un profesor de mayor tamano) y model-soup (promediado de pesos de varios checkpoints para mejorar la robustez). Los datasets declarados son Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v2.5-Data, openai/gsm8k, sbintuitions/JCommonsenseQA y tau/commonsense_qa, lo que sugiere un enfasis en razonamiento matematico y sentido comun en japones e ingles.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas propias mas alla de las del modelo base Qwen3.5. La cuantizacion la realiza mradermacher con cuantizaciones estaticas (no ponderadas ni imatrix), segun indica la propia model card.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento de sentido comun, reforzado por los datasets JCommonsenseQA y CommonsenseQA.
- Razonamiento matematico basico, con entrenamiento sobre GSM8K.
- Capacidades de razonamiento declaradas por el tag "reasoning" del autor.
- Conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion (el modelo base Qwen3.5 podria incluirlo, pero no se confirma).

## Casos de uso

- Asistente conversacional en japones para atencion al cliente: el modelo puede gestionar dialogos multi-turno en japones con un consumo de recursos minimo, adecuado para desplegar en servidores modestos o incluso en CPU.
- Clasificacion y respuesta a preguntas de sentido comun: gracias al entrenamiento sobre JCommonsenseQA y CommonsenseQA, puede usarse para tareas de QA y verificacion de afirmaciones en japones.
- Tutoria educativa de matematicas basicas: el entrenamiento sobre GSM8K permite resolver problemas aritmeticos sencillos y explicar el razonamiento paso a paso en japones o ingles.
- Prototipado rapido de aplicaciones NLP: al ser un modelo de 0,75B con licencia Apache 2.0, es ideal para pruebas de concepto y experimentacion sin coste de licencia.
- Generacion de texto y resumenes en japones: util para redactar borradores, resumir documentos breves o generar contenido en entornos con presupuesto de computo limitado.
- Despliegue en dispositivos de borde (edge): las cuantizaciones Q4_K_S y Q4_K_M (0,6 GB) permiten ejecutar el modelo en portatiles, Raspberry Pi de gama alta o moviles con llama.cpp.
- Filtrado y preprocesado de datos en pipelines: puede emplearse como modelo auxiliar para etiquetar, clasificar o filtrar texto en japones antes de pasarlo a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q2_K, 0,6 GB en Q4_K_S/Q4_K_M, 0,7 GB en Q5/Q6, 0,9 GB en Q8_0 y 1,6 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo es tan pequeno que la GPU queda infrautilizada.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y vLLM/TGI para el modelo original en safetensors.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Japanese-SFT-v3-GGUF | 0,75B | no disponible | Apache 2.0 | GGUF | Especializado en japones, razonamiento |
| Qwen3.5-0.8B base | 0,8B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base sin ajuste japones |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingue, no especializado en japones |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | safetensors, GGUF | Mayor tamano, licencia mas restrictiva |

La comparacion con Llama 3.2 1B y Gemma 2 2B es orientativa: no se dispone de benchmarks del modelo japones para comparar rendimiento real. El modelo de Takenoko destaca por su licencia Apache 2.0 totalmente permisiva y su especializacion en japones, frente a las licencias con condiciones de Llama y Gemma.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datasets de sentido comun y GSM8K, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: alto en un modelo de 0,75B, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide garantizar conversaciones largas.
- Limitaciones de idioma: solo japones e ingles; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero el modelo base Qwen3.5 debe verificarse por si impone condiciones adicionales.
- Caveat para produccion: las cuantizaciones son estaticas (no imatrix), por lo que las de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente el rendimiento; se recomienda Q4_K_M o superior.
- El modelo es muy pequeno (0,75B), por lo que no es adecuado para tareas que requieran conocimiento amplio o razonamiento profundo.
- No hay informacion sobre el proceso de alineacion (RLHF/DPO), lo que puede afectar a la calidad de las respuestas conversacionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-0.8B-Japanese-SFT-v3-GGUF
- Modelo base: https://huggingface.co/Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.5-0.8B-Japanese-SFT-v3-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/Takenoko12345678/Qwen3.5-0.8B-Japanese-SFT-v2.5-Data
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset JCommonsenseQA: https://huggingface.co/datasets/sbintuitions/JCommonsenseQA
- Dataset CommonsenseQA: https://huggingface.co/datasets/tau/commonsense_qa
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
