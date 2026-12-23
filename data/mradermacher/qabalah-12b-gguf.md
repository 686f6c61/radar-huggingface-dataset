# mradermacher/Qabalah-12B-GGUF

## Resumen

Qabalah-12B-GGUF es la version cuantizada en formato GGUF del modelo The-Company/Qabalah-12B, un modelo de lenguaje de 12.247.782.400 parametros (~12,25 B) orientado a generacion de texto conversacional en ingles. La cuantizacion ha sido realizada por mradermacher, un autor habitual en el ecosistema de cuantizacion GGUF, y esta pensada para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.).

El modelo base esta etiquetado con los tags `unsloth`, `mistral` y `trl`, lo que indica que fue entrenado o ajustado con las herramientas de Unsloth sobre una arquitectura de la familia Mistral y con TRL para el ajuste fino. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el unico idioma declarado es el ingles.

Su relevancia practica radica en que ofrece una via sencilla de desplegar un modelo de 12 B en GPUs de consumo (desde 8 GB de VRAM con cuantizaciones Q4) sin necesidad de infraestructura de servidor, manteniendo la compatibilidad con el ecosistema GGUF y con endpoints compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral, segun tags del repo) |
| Parametros totales | 12.247.782.400 (~12,25 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo derivado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags del repositorio, que apuntan a una arquitectura de la familia Mistral (transformer decoder-only con atencion por ventanas deslizantes y atencion completa combinadas, habitual en esta familia). El modelo base fue entrenado o ajustado con Unsloth y TRL, segun las etiquetas del Hub, lo que sugiere un pipeline de ajuste fino supervisado y posiblemente preferencias, aunque no se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica principal de este repositorio no reside en el modelo base, sino en la cuantizacion: mradermacher proporciona cuantizaciones estaticas en GGUF con distintos niveles de compresion (desde Q2_K de 4,9 GB hasta Q8_0 de 13,1 GB). El autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion, por lo que las versiones IQ solo incluyen IQ4_XS. La cuantizacion Q4_K_M (7,6 GB) y Q4_K_S (7,2 GB) estan marcadas como "fast, recommended", mientras que Q6_K (10,2 GB) se etiqueta como "very good quality" y Q8_0 (13,1 GB) como "fast, best quality".

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat (tag `conversational`).
- Razonamiento y respuesta a instrucciones, derivado del ajuste fino del modelo base.
- Compatibilidad con text-generation-inference y con endpoints compatibles con la API de OpenAI (tag `endpoints_compatible`).
- Ejecucion local mediante llama.cpp y derivados gracias al formato GGUF.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Tool calling, function calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con la cuantizacion Q4_K_M (7,6 GB) el modelo cabe en una GPU de 8-12 GB y permite mantener conversaciones multi-turno en ingles sin depender de la nube.
- Prototipado rapido de aplicaciones de chat: al ser compatible con endpoints tipo OpenAI, se puede integrar en frameworks como LangChain o LlamaIndex apuntando a un servidor local (llama.cpp server, Ollama) sin cambiar el codigo de la aplicacion.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen de la maquina, lo que lo hace adecuado para procesar documentos internos en ingles.
- Educacion e investigacion: util para experimentar con modelos de ~12 B en laboratorios con presupuesto limitado de GPU, comparando cuantizaciones (Q2 a Q8) y midiendo el impacto en calidad.
- Despliegue en dispositivos de borde: la cuantizacion Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM/VRAM, aunque con perdida de calidad.
- Evaluacion de pipelines de cuantizacion: investigadores que estudian el efecto de la cuantizacion en modelos Mistral de 12 B pueden usar este repo como referencia con 11 niveles de cuantizacion disponibles.
- Integracion en herramientas de escritorio: al ser GGUF, se puede cargar en LM Studio, Jan o GPT4All para uso personal como asistente de escritura en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad para las distintas cuantizaciones; solo se enlaza un grafico externo de ikawrakow sobre perplejidad de tipos de cuantizacion de baja calidad, sin valores concretos para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): entre 4,9 GB (Q2_K) y 13,1 GB (Q8_0). Con overhead de KV cache y runtime, anadir aproximadamente 1-2 GB segun longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 12 GB para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q6_K/Q8_0 con contexto largo; A100/H100 solo si se necesita alto throughput concurrente.
- Cabe en GPU de consumo: si, en GPUs de 8 GB con Q3_K_M o Q4_K_S (con contexto corto), y en GPUs de 12 GB o mas con Q4_K_M, Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (el modelo base), vLLM (modelo base en safetensors), servidores compatibles con OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qabalah-12B-GGUF | ~12,25 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones Q2-Q8, solo ingles |
| Mistral-Nemo-12B | ~12 B | 128 K | Apache 2.0 | safetensors, GGUF | Multilingue, contexto largo |
| Gemma-2-9B | ~9 B | 8 K | Gemma Terms | safetensors, GGUF | Licencia restrictiva |
| Llama-3.1-8B | ~8 B | 128 K | Llama 3.1 Community | safetensors, GGUF | Multilingue, tool calling |

La comparativa se basa en caracteristicas publicas conocidas de modelos de tamano similar; no se dispone de datos de rendimiento de Qabalah-12B para comparar calidad. Frente a Mistral-Nemo-12B, Qabalah-12B ofrece menor contexto declarado (no disponible) y solo ingles, pero comparte licencia Apache 2.0. Frente a Gemma-2-9B, la licencia Apache 2.0 es mas permisiva para uso comercial. Frente a Llama-3.1-8B, Qabalah-12B tiene mas parametros pero no declara soporte multilingue ni tool calling.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se garantiza calidad en castellano u otros idiomas.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el propio autor marca Q3_K_M como "lower quality".
- No hay cuantizaciones imatrix/ponderadas disponibles, lo que limita la calidad maxima alcanzable en tamanos pequenos.
- Riesgo de alucinacion inherente a modelos de 12 B sin datos de benchmarks publicados que permitan calibrar su fiabilidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo ajustado sobre datos en ingles, es probable que herede sesgos del corpus de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base The-Company/Qabalah-12B.
- El repo ocupa 84,7 GB en total por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- El modelo tiene muy pocas descargas (63) y 0 likes, lo que sugiere poca validacion comunitaria; usar con cautela en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qabalah-12B-GGUF
- Modelo base: https://huggingface.co/The-Company/Qabalah-12B
- Pagina de descargas del autor: https://hf.tst.eu/model#Qabalah-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
