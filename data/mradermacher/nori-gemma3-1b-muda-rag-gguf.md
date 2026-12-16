# mradermacher/Nori-Gemma3-1B-Muda-RAG-GGUF

## Resumen

Nori-Gemma3-1B-Muda-RAG-GGUF es la version cuantizada en formato GGUF del modelo Nori-Gemma3-1B-Muda-RAG, un ajuste fino sobre Gemma 3 de 1.000 millones de parametros desarrollado bajo el proyecto "experimento-nori" por el usuario shebxyd, y cuantizado por mradermacher. El modelo esta disenado especificamente para tareas de generacion aumentada por recuperacion (RAG), tool calling con salida JSON y procesamiento de documentos en formatos ofimaticos (APA7, DOCX, PPTX, XLSX), con soporte para espanol e ingles.

La relevancia de esta ficha radica en que ofrece una via de despliegue local muy ligera: al estar cuantizado en GGUF con tamanos desde 0,8 GB hasta 2,1 GB, puede ejecutarse en hardware de consumo modesto y en entornos con restricciones de memoria. El modelo se apoya en la arquitectura Gemma 3 de Google y en tecnicas como LoRA hot-swap y LiteRT-LM, orientadas a escenarios de inferencia en dispositivo.

No se dispone de informacion publica sobre el pipeline, los datos de entrenamiento ni resultados de benchmarks del modelo base o de sus cuantizaciones en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3, segun tags del repositorio) |
| Parametros totales | 999.885.952 (aproximadamente 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | es, en |
| Licencia | gemma |
| Formato de pesos | GGUF (transformers, safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 3 de 1B parametros de Google, segun los tags del repositorio (gemma, gemma3). La model card no detalla la arquitectura interna ni los datos de entrenamiento del ajuste fino; unicamente indica que se trata de un experimento del proyecto "experimento-nori" con soporte para LiteRT-LM, LoRA hot-swap, RAG, tool calling, JSON, APA7, DOCX, PPTX y XLSX. El tag "modelo-mudo" sugiere un comportamiento orientado a respuestas controladas o restringidas, aunque no se especifica su mecanismo en la informacion disponible.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La cuantizacion GGUF la realiza mradermacher mediante conversion desde el modelo base en transformers (convert_type: hf), con cuantizaciones estaticas y sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en espanol e ingles.
- Soporte de RAG (generacion aumentada por recuperacion), segun los tags del modelo.
- Tool calling y function calling con salida en formato JSON.
- Procesamiento de documentos en formatos APA7, DOCX, PPTX y XLSX (segun tags).
- Capacidades de conversacion multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de LoRA hot-swap y LiteRT-LM (segun tags del repositorio).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en espanol e ingles y emitir respuestas estructuradas en JSON, lo que facilita integrarlo en backends que requieran extraccion de intenciones o datos del usuario. Su tamano reducido permite desplegarlo en servidores modestos.
- Generacion de codigo en pipelines de CI/CD: al soportar tool calling y salida JSON, puede integrarse como componente de agentes que invocan funciones o APIs, aunque su tamano de 1B limita la complejidad del codigo generado.
- Asistentes RAG sobre documentacion corporativa: el modelo esta etiquetado para RAG, por lo que puede usarse como generador final en pipelines de recuperacion de documentos, combinando fragmentos recuperados con preguntas del usuario.
- Procesamiento de documentos ofimaticos: los tags APA7, DOCX, PPTX y XLSX indican soporte para tareas de extraccion o generacion de contenido en estos formatos, util en automatizacion de informes y presentaciones.
- Despliegue en dispositivo (edge): gracias a LiteRT-LM y a las cuantizaciones GGUF desde 0,8 GB, puede ejecutarse en moviles, portatiles o dispositivos embebidos con memoria limitada.
- Agentes multi-paso ligeros: con tool calling y JSON, puede actuar como planificador o ejecutor de acciones en flujos de automatizacion con recursos restringidos.
- Prototipado rapido en local: las cuantizaciones Q4_K_S y Q4_K_M (0,9 GB) permiten probar el modelo en cualquier portatil con Ollama o llama.cpp sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,0 GB con cuantizaciones Q2_K a Q5_K_M; 1,1-1,2 GB con Q6_K y Q8_0; 2,1 GB con f16.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nori-Gemma3-1B-Muda-RAG-GGUF | ~1B | no disponible | gemma | GGUF | Ajuste fino para RAG y tool calling, es/en |
| Gemma 3 1B (base) | ~1B | no disponible | gemma | safetensors, GGUF | Modelo original de Google |
| Llama 3.2 1B | ~1,2B | no disponible | Llama | GGUF, safetensors | Alternativa ligera multilingue |
| Qwen2.5 1.5B | ~1,5B | no disponible | Apache 2.0 | GGUF, safetensors | Alternativa con licencia permisiva |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 3, hereda los sesgos del modelo base de Google.
- Riesgo de alucinacion: no cuantificado; en modelos de 1B el riesgo es mayor que en modelos de mayor tamano, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; solo se garantiza soporte para espanol e ingles.
- Restricciones de licencia: licencia "gemma", que impone condiciones de uso comercial y redistribucion definidas por Google; es necesario revisar los terminos de la Gemma License antes de uso en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la publicacion, lo que indica que no ha sido validado por la comunidad; las cuantizaciones ponderadas/imatrix no estan disponibles; el tag "modelo-mudo" sugiere un comportamiento restringido que conviene verificar antes de desplegar.
- La model card no documenta el pipeline de inferencia recomendado ni el formato exacto de prompts para tool calling.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Nori-Gemma3-1B-Muda-RAG-GGUF
- Modelo base: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG
- Pagina de vista general de cuantizaciones: https://hf.tst.eu/model#Nori-Gemma3-1B-Muda-RAG-GGUF
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
