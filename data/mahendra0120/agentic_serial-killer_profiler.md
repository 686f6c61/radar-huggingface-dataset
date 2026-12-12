# mahendra0120/Agentic_Serial-killer_Profiler

## Resumen

Agentic_Serial-killer_Profiler es un pipeline agéntico multimodal publicado por el usuario mahendra0120 que convierte fotografías de una escena (hasta 15 imágenes por caso) en un informe forense estructurado y, a partir de él, en un perfil conductual de cinco secciones. No es un modelo único entrenado desde cero, sino un sistema de dos agentes construidos sobre Qwen3-VL-8B-Thinking: un agente forense que consume únicamente las imágenes y un agente perfilador que trata el informe forense como evidencia. Ambos agentes se comunican mediante el protocolo A2A (Agent-to-Agent) y se orquestan desde una interfaz Gradio.

El repositorio de Hugging Face (19,2 GB) empaqueta los pesos necesarios para ejecutar el sistema en local, incluyendo una variante abliterated del modelo base (Kizzington/Qwen3-VL-8B-Thinking-heretic, unos 17,5 GB en bfloat16 repartidos en 4 shards), un adaptador LoRA de rango 8 entrenado con SFT para el rol forense y un modelo de embeddings de 1024 dimensiones (Octen-Embedding-0.6B) que alimenta una capa RAG sobre resúmenes educativos de tipos de lesión. La persistencia se resuelve con PostgreSQL, que guarda checkpoints de cada paso para reanudar ejecuciones interrumpidas.

Es relevante ahora como ejemplo práctico de orquestación multiagente con modelos de visión-lenguaje de 8B parámetros en hardware de consumo o semi-profesional, y como caso de estudio de los riesgos de aplicar modelos generativos a dominios de alto impacto (criminalística). El autor lo etiqueta explícitamente como prototipo de investigación y educación, no apto para uso forense real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multiagente sobre transformer denso con vision-lenguaje (Qwen3-VL-8B-Thinking); dos agentes A2A + capa RAG con FAISS |
| Parametros totales | 8B por agente (dos instancias del mismo modelo base); adaptador LoRA r=8 para el agente forense |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 nativo; carga en 4 bits soportada mediante configuracion (el README menciona "4-bit loading") |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, ~17,5 GB en bf16 para el modelo base) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo fundacional: parte de Qwen3-VL-8B-Thinking, un transformer denso multimodal de 8B parámetros con capacidad de razonamiento visual, y le superpone dos componentes. El agente perfilador usa directamente la variante Kizzington/Qwen3-VL-8B-Thinking-heretic, una versión "abliterated" (sin rechazos de contenido) del base. El agente forense añade un adaptador LoRA de rango 8 entrenado con SFT (supervised fine-tuning) sobre ese mismo base, que se fusiona en tiempo de carga; el adaptador se publica por separado como mahendra0120/Forensic-Agent-4.0-2026-09-08_14.31.12. No se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica está en la orquestación, no en el modelo: comunicación A2A entre agentes (puertos 8002 y 8011), un servidor MCP para el visor de imágenes en las páginas de referencia avanzadas, checkpoints en PostgreSQL con identificador de caso derivado de SHA-256(imágenes + contexto)[:12], y una capa RAG que activa ficheros de `ASP/forensic_knowledge/` mediante una función de disparo por palabras clave y recupera con FAISS + embeddings Octen de 1024 dimensiones ejecutados en CPU. El pipeline ejecuta el agente forense y, en paralelo, el paso RAG y el agente perfilador.

## Capacidades

- Generación de informes forenses a partir de hasta 15 imágenes por caso, cubriendo cada tipo de lesión listado.
- Perfilado conductual en cinco secciones: Crime Scene Report, Victimology, Organization Level, Offender Typology, Rationale & Confidence.
- Comprensión de imagen y texto (pipeline image-text-to-text) con razonamiento en modo thinking (etiquetas think del modelo base Qwen3-VL).
- Recuperación aumentada (RAG) sobre una base de conocimiento local de tipos de lesión, con resúmenes educativos generados por el agente forense.
- Comunicación agente a agente mediante el protocolo A2A y exposición de herramientas vía MCP (servidor de visor de imágenes).
- Ejecución reanudable: cada paso se persiste en PostgreSQL y las ejecuciones interrumpidas se retoman desde el último checkpoint.
- Integración con pydantic-ai para la definición de agentes y herramientas.
- Interfaz Gradio para carga de imágenes, contexto opcional y descarga del informe final (`pipeline_result.md`).
- Capacidad de ejecución totalmente local y en modo offline del Hub una vez cacheados los modelos.

## Casos de uso

- Docencia en ciencias forenses: el pipeline sirve para que estudiantes comparen un informe generado automáticamente con el análisis de un instructor, usando el RAG de tipos de lesión como material de apoyo.
- Investigación en orquestación multiagente: permite estudiar patrones A2A, checkpoints en PostgreSQL y recuperación RAG con modelos de 8B en hardware modesto, sin depender de APIs externas.
- Evaluación de seguridad de modelos abliterated: al usar una variante sin rechazos, es un banco de pruebas para medir cómo responde un VLM a peticiones de contenido sensible en un dominio de alto riesgo.
- Prototipado de asistentes de análisis de imágenes con razonamiento visual: el patrón (agente de extracción + agente de síntesis + RAG) se traslada a otros dominios como inspección de daños, triaje de imágenes médicas educativas o análisis de documentación técnica.
- Demostración de pipelines reanudables en producción: el uso de SHA-256 como identificador de caso y los backups cada 5 minutos en PostgreSQL ilustran cómo tolerar reinicios de pod en despliegues cloud (RunPod).
- Benchmarking de VLM de 8B en tareas de descripción estructurada: el pipeline genera informes con secciones fijas, lo que facilita la evaluación comparativa frente a otros modelos de visión-lenguaje.
- Integración con MCP: sirve como ejemplo de servidor MCP para visualización de imágenes dentro de un flujo agéntico, reutilizable en otras aplicaciones que necesiten que un agente "vea" ficheros locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dos GPUs recomendadas: cada modelo de 8B ocupa unos 17,5 GB en bfloat16, por lo que una sola GPU con ambos necesita aproximadamente 35 GB antes de activaciones.
- Con una GPU menor, activar carga en 4 bits (opción de configuración documentada); no se especifica la VRAM resultante.
- GPU recomendadas: no se listan modelos concretos; el objetivo declarado es RunPod con GPU NVIDIA y driver actualizado. Por los requisitos de VRAM, encajan A100 40/80 GB, H100, L40S o dos RTX 4090 (24 GB cada una) en paralelo.
- En consumer GPU: una RTX 4090 de 24 GB no basta para ambos modelos en bf16; sí cabría un solo agente en 4 bits o en bf16 con offloading no documentado.
- Almacenamiento: unos 20 GB para pesos más el entorno Python y el volumen de PostgreSQL.
- Despliegue: servidores de agente propios sobre pydantic-ai (puertos 8002 y 8011), interfaz Gradio en 7860, PostgreSQL para checkpoints, FAISS para el índice RAG, `uv` como gestor de dependencias. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Agentic_Serial-killer_Profiler | 8B por agente (dos instancias) | No disponible | Imagen + texto | Apache 2.0 | Pipeline multiagente con RAG, A2A y MCP; prototipo educativo |
| Qwen/Qwen3-VL-8B-Thinking | 8B | No disponible en la informacion | Imagen + texto | No disponible en la informacion | Modelo base original, sin abliterar ni adaptar |
| Kizzington/Qwen3-VL-8B-Thinking-heretic | 8B | No disponible en la informacion | Imagen + texto | No disponible en la informacion | Variante abliterated usada como agente perfilador |
| Octen/Octen-Embedding-0.6B | 0,6B | No disponible | Texto (embeddings) | No disponible en la informacion | Modelo de embeddings de 1024 dimensiones para el RAG |

## Limitaciones y advertencias

- El propio autor advierte que es un prototipo de investigación y educación: las salidas pueden ser erróneas y nunca deben tratarse como hallazgos forenses, evidencia ni base para acusar a nadie.
- Riesgo alto de alucinación en un dominio donde los errores tienen consecuencias legales y éticas; el informe se genera a partir de imágenes sin validación pericial.
- El modelo base es una variante abliterated, lo que elimina mecanismos de rechazo y aumenta la probabilidad de contenido dañino o no filtrado.
- El perfilado conductual (victimología, tipología del agresor) reproduce marcos criminológicos controvertidos y puede perpetuar sesgos sobre grupos demográficos.
- Idiomas: solo inglés documentado; no hay soporte declarado de castellano.
- Longitud de contexto no documentada, lo que impide planificar casos con muchas imágenes o informes largos.
- Licencia Apache 2.0 permite uso comercial, pero el disclaimer del autor y la naturaleza del dominio desaconsejan cualquier despliegue productivo sin supervisión humana y revisión legal.
- Dependencias frágiles: Python 3.13, `uv`, PostgreSQL y rutas fijas a `/workspace` en los scripts de arranque, pensados para RunPod.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mahendra0120/Agentic_Serial-killer_Profiler
- Repositorio GitHub: https://github.com/mahendra0120/Agentic_Serial-killer_Profiler
- Adaptador forense (LoRA): https://huggingface.co/mahendra0120/Forensic-Agent-4.0-2026-09-08_14.31.12
- Modelo base abliterated: https://huggingface.co/Kizzington/Qwen3-VL-8B-Thinking-heretic
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Modelo de embeddings: https://huggingface.co/Octen/Octen-Embedding-0.6B
- Gestor de paquetes uv: https://docs.astral.sh/uv/
