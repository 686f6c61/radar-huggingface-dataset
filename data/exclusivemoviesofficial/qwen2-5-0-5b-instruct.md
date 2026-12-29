# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct

## Resumen

`ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct` es una republicacion de los pesos del modelo instructivo Qwen2.5-0.5B de Alibaba Cloud (Qwen Team), publicada por EXCLUSIVE MOVIES LTD. El repositorio contiene los ficheros de `Qwen/Qwen2.5-0.5B-Instruct` en la revision `7ae557604adf67be50417f59c2c2f167def9a775`, identicos byte a byte segun el propio autor (8 ficheros cotejados por SHA-256), salvo la model card anadida.

El modelo es un transformer causal de 0,49 mil millones de parametros (0,36B sin contar embeddings) disenado para generacion de texto conversacional. Su relevancia practica radica en que es ejecutable en hardware muy modesto —incluso CPU— con una ventana de contexto de 32.768 tokens y hasta 8.192 tokens de generacion, lo que lo hace util como modelo base para prototipado rapido, tareas de clasificacion o generacion constrained y despliegue en el borde.

Al tratarse de una copia sin modificaciones, cualquier evaluacion o uso debe referirse al repositorio original de Qwen; la model card republicada conserva literalmente las afirmaciones de los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con RoPE, SwiGLU, RMSNorm, sesgo QKV en atencion y embeddings atados |
| Parametros totales | 494.032.768 (0,49B); 0,36B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens; generacion hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato safetensors en el repo; cuantizaciones GGUF/AWQ no publicadas por este repositorio) |
| Idiomas soportados | Ficha del repositorio: "en". La model card original de Qwen2.5 declara soporte para mas de 29 idiomas (entre ellos chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes y arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,0 GB) |
| Capas | 24 |
| Cabezas de atencion | 14 para Q y 2 para KV (GQA) |
| Libreria | Transformers (requiere `transformers>=4.37.0` para evitar `KeyError: 'qwen2'`) |
| Pipeline | text-generation |
| Descargas / likes | 341 descargas / 0 likes (a fecha de la ficha) |

## Arquitectura y entrenamiento

Arquitectura de transformer causal denso con 24 capas, atencion con query-key-value bias y grouped-query attention (14 cabezas de consulta y 2 de clave-valor), posiciones codificadas mediante RoPE, activacion SwiGLU y normalizacion RMSNorm, con embeddings de palabras atados a la capa de salida. El modelo base tiene 0,49B de parametros totales y 0,36B sin contar los embeddings.

Segun la model card original, el desarrollo cubre las fases de preentrenamiento y post-entrenamiento (instruction tuning). Los datos concretos de entrenamiento —numero de tokens, composicion del dataset, uso de RLHF o DPO— no se detallan en la informacion disponible. La familia Qwen2.5 se presenta como una mejora sobre Qwen2 en conocimiento, codigo, matematicas, seguimiento de instrucciones, generacion de textos largos y salidas estructuradas como JSON, gracias a modelos expertos especializados en dominios concretos.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento, codigo y matematicas, segun la model card de la familia Qwen2.5.
- Seguimiento de instrucciones y robustez frente a diversidad de system prompts.
- Generacion de textos largos (hasta 8.192 tokens) y comprension de datos estructurados como tablas.
- Generacion de salidas estructuradas, en particular JSON.
- Soporte multilingue declarado por los autores originales (mas de 29 idiomas), aunque la ficha del repositorio solo etiqueta "en".
- No se documenta tool calling, function calling, modo thinking ni vision en la informacion proporcionada.

## Casos de uso

- Prototipado y evaluacion de pipelines de generacion de texto en local: cabe en cualquier GPU de consumo o en CPU, por lo que sirve para validar prompts y plantillas de chat antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion con salida JSON: el modelo fue entrenado para generar salidas estructuradas, lo que permite clasificar tickets, extraer entidades o etiquetas en lotes.
- Asistente conversacional ligero en aplicaciones de borde: para resumenes de chat, respuestas cortas y reescritura con ventana de 32.768 tokens.
- Generacion de documentacion tecnica y resumenes de texto: con hasta 8.192 tokens de salida puede producir textos extensos aunque con calidad limitada por el tamano.
- Filtrado y preprocesado en canalizaciones de datos: puntuar o reescribir grandes volumenes de texto en CPU sin coste de inferencia en la nube.
- Bot de soporte con rol definido: la model card destaca mejoras en seguimiento de system prompts y role-play para chatbots.
- Educacion y demos: modelo pequeno y de licencia Apache 2.0 util para talleres, practicas con `transformers` y despliegues en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite a la entrada de blog de Qwen2.5 y a la documentacion de Qwen para cifras detalladas de evaluacion y velocidad, pero no incluye numeros en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 1 GB para pesos (0,49B parametros) mas margen para cache KV; el repo ocupa 1,0 GB.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas (GTX 1650, RTX 3060, RTX 4090) y tambien en Apple Silicon y en CPU con `llama.cpp`.
- Con cuantizaciones de 4 bits (si se generan a partir de los safetensors) el modelo puede bajar de 500 MB, aunque este repositorio no publica variantes GGUF cuantizadas.
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta presente en el repo), vLLM, llama.cpp y Ollama si se convierte; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput no disponibles en la informacion proporcionada; los autores remiten a la tabla de velocidad de la documentacion de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (republicado) | 0,49B | 32.768 | Apache 2.0 | Repo de tercero, 341 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 0,49B | 32.768 | Apache 2.0 | Repo oficial de Qwen |
| NeMo/Meta Llama 3.2 1B Instruct | 1,24B | 128.000 | Licencia Llama 3.2 | Repo oficial de Meta |
| SmolLM2-360M-Instruct | 0,36B | 8.000 | Apache 2.0 | Repo de HuggingFaceTB |

El modelo de este repositorio es funcionalmente identico al Qwen2.5-0.5B-Instruct original; la unica diferencia es el mantenedor y la model card. Para comparar rendimiento numerico seria necesario consultar el blog de Qwen, no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una copia republicada: no ha sido entrenada, ajustada ni evaluada por el mantenedor. Cualquier problema de calidad debe reportarse al repositorio original de Qwen.
- Riesgo de alucinacion alto por el tamano (0,49B); no se recomienda para tareas factuales sin verificacion.
- La ficha del repositorio solo declara ingles; aunque los autores originales afirman soporte multilingue, la calidad en espanol puede ser inferior y no esta garantizada.
- Licencia Apache 2.0: uso comercial permitido con atribucion y aviso de licencia; conviene conservar la model card original y la informacion de trazabilidad.
- No se documentan capacidades de tool calling ni agentes; no usarlo en flujos que requieran function calling sin validacion previa.
- Revisar la fecha de la revision: el modelo fue publicado en diciembre de 2026 con actualizacion el 25 de diciembre de 2026 y solo 341 descargas, por lo que el mantenimiento futuro es incierto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Fichero de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
