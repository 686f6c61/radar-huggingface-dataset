# mradermacher/abaya-commands-qwen3-1.7b-GGUF

## Resumen

`mradermacher/abaya-commands-qwen3-1.7b-GGUF` es la version cuantizada en formato GGUF del modelo `AlmarCode/abaya-commands-qwen3-1.7b`, un ajuste fino mediante LoRA sobre Qwen3-1.7B orientado a la conversion de comandos en arabe (incluyendo variantes dialectales) a JSON estructurado y a function calling en el dominio del comercio electronico. El modelo base es Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros desarrollado por Alibaba Qwen.

La relevancia de esta publicacion radica en que mradermacher ofrece cuantizaciones estaticas listas para usar en llama.cpp y entornos compatibles con GGUF, con tamanos que van desde 0,9 GB (Q2_K) hasta 3,5 GB (f16), lo que permite desplegar un modelo especializado en arabe en hardware de consumo. El modelo esta etiquetado con licencia Apache 2.0 y soporta unicamente el idioma arabe.

No se dispone de informacion detallada sobre el dataset de entrenamiento, la longitud de contexto efectiva tras el ajuste fino ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con ajuste fino LoRA |
| Parametros totales | 1.700 millones (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only con atencion estandar. Sobre esta base, AlmarCode aplico un ajuste fino mediante LoRA (Low-Rank Adaptation) utilizando el dataset `AlmarCode/abaya-commands`, orientado a tareas de text-to-json y function calling en arabe para comercio electronico. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

mradermacher ha generado cuantizaciones estaticas (sin imatrix ni weighted quants, segun indica la model card) a partir de los pesos convertidos desde el formato Hugging Face. Las cuantizaciones IQ (como IQ4_XS) suelen ofrecer mejor relacion calidad/tamano que las cuantizaciones K equivalentes en tamano, segun la propia documentacion del cuantizador.

## Capacidades

- Generacion de texto en arabe, con enfasis en variantes dialectales.
- Conversion de comandos en lenguaje natural a JSON estructurado (text-to-json).
- Function calling y tool calling en el dominio del comercio electronico.
- Razonamiento conversacional multi-turno (etiqueta `conversational`).
- Capacidad de seguir instrucciones estructuradas para producir salidas parseables.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistentes de compra conversacionales en arabe: el modelo traduce peticiones del usuario (por ejemplo, "quiero una abaya negra talla M") a JSON con campos estructurados que el backend de la tienda puede procesar directamente.
- Integracion de function calling en APIs de e-commerce: el modelo selecciona la funcion adecuada (buscar producto, consultar stock, crear pedido) y genera los argumentos en JSON valido.
- Normalizacion de comandos dialectales: al estar entrenado sobre dialectos arabes, permite interpretar variantes regionales de un mismo comando y mapearlas a una representacion canonica.
- Chatbots de atencion al cliente en arabe: el modelo mantiene conversaciones multi-turno y puede derivar a acciones estructuradas cuando detecta intenciones transaccionales.
- Extraccion de intenciones para pipelines de automatizacion: el JSON generado puede alimentar sistemas de gestion de pedidos o CRM sin postprocesado complejo.
- Despliegue en dispositivos con recursos limitados: gracias a las cuantizaciones Q4_K_M (1,2 GB) o Q3_K_M (1,0 GB), el modelo puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama.
- Prototipado rapido de agentes de comercio electronico: al ser un modelo de 1,7B con licencia Apache 2.0, es adecuado para pruebas de concepto y desarrollo local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB con Q3_K_M, 1,2 GB con Q4_K_M, 1,5 GB con Q6_K y 1,9 GB con Q8_0 (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para Q8_0 con contexto amplio.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. No se indica compatibilidad directa con vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abaya-commands-qwen3-1.7b-GGUF | 1,7B | No disponible | Arabe, text-to-json, function calling | Apache 2.0 | GGUF en HF |
| Qwen3-1.7B (base) | 1,7B | No disponible | Proposito general multilingue | Apache 2.0 | HF (safetensors, GGUF) |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible | Proposito general, multilingue | Apache 2.0 | HF (safetensors, GGUF) |
| Jais-1.3B / Jais-family | 1,3B | No disponible | Arabe-ingles | Apache 2.0 (segun version) | HF |

La comparativa se basa en caracteristicas generales conocidas de los modelos citados; no se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo entre ellos.

## Limitaciones y advertencias

- El ajuste fino esta especializado en arabe y comercio electronico; su rendimiento fuera de ese dominio sera inferior al del modelo base Qwen3-1.7B.
- Al ser un modelo de 1,7B, la capacidad de razonamiento complejo y el conocimiento factual son limitados en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en la generacion de JSON: puede producir campos o valores inventados si el esquema no esta bien especificado en el prompt.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de forma notable; se recomienda Q4_K_M o superior para uso en produccion.
- No se documenta la longitud de contexto efectiva tras el ajuste fino; el modelo base Qwen3 soporta contextos amplios, pero el ajuste LoRA podria no haber sido entrenado para contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No hay resultados de benchmarks publicados que validen la calidad del ajuste fino.
- El modelo no soporta otros idiomas distintos del arabe de forma fiable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/abaya-commands-qwen3-1.7b-GGUF
- Modelo base (adaptador): https://huggingface.co/AlmarCode/abaya-commands-qwen3-1.7b
- Dataset: https://huggingface.co/datasets/AlmarCode/abaya-commands
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#abaya-commands-qwen3-1.7b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
