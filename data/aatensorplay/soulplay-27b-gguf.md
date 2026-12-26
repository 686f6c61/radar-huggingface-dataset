# AATensorPlay/SoulPlay-27B-GGUF

## Resumen

SoulPlay-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal conversacional SoulPlay-27B, publicado por AATensorPlay. Se trata de un modelo de 27.320.697.856 parametros (unos 27,3 mil millones), afinado a partir de Qwen/Qwen3.8-27B y entrenado con la plataforma TensorPlay Mega sobre GPUs domesticas MetaX C550. El repositorio incluye cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) generadas con imatrix, mas un proyector de vision en F16 (`mmproj-SoulPlay-27B-F16.gguf`) que habilita el modo multimodal.

El objetivo de esta publicacion es poner el modelo al alcance de flujos de inferencia local y autoalojada mediante llama.cpp y Ollama, sin necesidad de GPUs de centro de datos: la cuantizacion Q4_K_M ocupa 15,84 GiB y cabe en tarjetas de 24 GB de VRAM. El modelo esta orientado a conversacion bilingue chino-ingles, con configuracion recomendada de `num_ctx=8192`, `temperature=0.7`, `top_p=0.9` y `top_k=20`, y un perfil de esfuerzo de razonamiento configurable (`reasoning_effort`) incluido en el Modelfile de Ollama.

Su relevancia actual reside en dos factores: es una de las pocas publicaciones que documenta cuantizaciones GGUF con imatrix y soporte de vision para un modelo afinado sobre Qwen3.8, y el repositorio incluye checksums SHA-256 por archivo, lo que facilita la verificacion de integridad en despliegues de produccion. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B, tag `qwen3_5`; arquitectura exacta no detallada en la model card) |
| Parametros totales | 27.320.697.856 (~27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor de `num_ctx` recomendado por el autor; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF con imatrix); BF16 y W4A16 (`.mega`) en ediciones separadas |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivos `.gguf`); `mmproj-SoulPlay-27B-F16.gguf` en F16 para vision |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna, pero identifica el modelo como un afinado de Qwen/Qwen3.8-27B, etiquetado con `qwen3_5`, y lo describe como un modelo multimodal conversacional de 27B. El entrenamiento se realizo con la plataforma TensorPlay Mega sobre GPUs MetaX C550, un acelerador domestico chino. El repositorio distribuye cuantizaciones GGUF generadas con imatrix, lo que implica una calibracion especifica para preservar la calidad numerica en precisiones bajas, y un proyector de vision independiente en F16 que se acopla a cualquiera de las cuantizaciones de texto.

No se han publicado en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO o aprendizaje reforzado. Tampoco se detallan innovaciones tecnicas de inferencia como decodificacion especulativa o atencion lineal. El unico mecanismo documentado relacionado con el razonamiento es el parametro `reasoning_effort`, fijado a `medium` por defecto en el Modelfile incluido, que sugiere un modo de razonamiento extendido configurable del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Modo multimodal de vision: acepta imagenes locales emparejando cualquier cuantizacion con el proyector `mmproj-SoulPlay-27B-F16.gguf`.
- Razonamiento configurable mediante `reasoning_effort` (valor por defecto `medium`).
- Generacion de codigo y matematicas: no se documenta de forma explicita, pero es esperable por herencia de Qwen3.8; no disponible como capacidad confirmada en la model card.
- Soporte de tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponible.
- Compatibilidad con `endpoints_compatible` en Hugging Face, orientada a despliegue via API.

## Casos de uso

- Chat bilingue autoalojado chino-ingles: con `num_ctx=8192` y los ajustes recomendados (temperatura 0.7, top-p 0.9, top-k 20), el modelo sirve como asistente conversacional local para equipos que necesitan atender clientes o usuarios en ambos idiomas sin salida a APIs externas.
- Analisis de imagenes locales con privacidad estricta: emparejando la cuantizacion Q4_K_M o Q5_K_M con `mmproj-SoulPlay-27B-F16.gguf` en llama-server, se pueden describir o consultar capturas, documentos escaneados y fotos sin enviar datos fuera del entorno.
- Despliegue en estacion de trabajo con GPU de 24 GB: la cuantizacion Q4_K_M (15,84 GiB) deja margen para el proyector de vision (884,6 MiB) y la cache de contexto en tarjetas RTX 4090 o equivalentes, habilitando asistentes tecnicos locales.
- Contenedor Ollama para prototipado rapido: la publicacion incluye un Modelfile listo para usar con `ollama run hf.co/AATensorPlay/SoulPlay-27B-GGUF:Q4_K_M`, lo que permite levantar un endpoint compatible en minutos sin escribir configuracion.
- Despliegue en entornos con aceleracion china: el modelo fue entrenado sobre MetaX C550 y se etiqueta con `metax-c550`, por lo que encaja en infraestructuras con esa familia de aceleradores o con GPUs domesticas que requieran modelos verificados en ese stack.
- Generacion de texto en pipelines batch mediante llama.cpp: llama-server expone una API HTTP con contextos fijos de 8192 tokens, adecuada para procesos de resumen, reescritura o clasificacion de documentos en chino e ingles.
- Verificacion de integridad en produccion: los checksums SHA-256 publicados para los cinco archivos permiten automatizar la validacion de descargas y la reproducibilidad de despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (cifras del autor):
  - Q4_K_M: 15,84 GiB, recomendado 24 GB de VRAM o 32 GB de memoria unificada.
  - Q5_K_M: 18,29 GiB, recomendado 24 GB de VRAM o 32 GB de memoria unificada.
  - Q6_K: 20,89 GiB, recomendado 32 GB de VRAM o 48 GB de memoria unificada.
  - Q8_0: 27,05 GiB, recomendado 32-48 GB de VRAM o 64 GB de memoria unificada.
- Proyector de vision: `mmproj-SoulPlay-27B-F16.gguf` ocupa 884,6 MiB adicionales y se empareja con cualquier cuantizacion.
- Cabe en GPU de consumo: si, Q4_K_M y Q5_K_M encajan en tarjetas de 24 GB como la RTX 4090 o la RTX 3090; Q6_K requiere 32 GB (RTX 5090 o memoria unificada de 48 GB); Q8_0 requiere 32-48 GB.
- GPUs recomendadas por el autor: no se especifican modelos concretos; el entrenamiento se realizo sobre MetaX C550.
- Opciones de despliegue: llama.cpp (`llama-server`) y Ollama; el repositorio incluye un Modelfile para Ollama. No se mencionan vLLM ni TGI para esta publicacion GGUF.
- Latencia y throughput: no disponibles. El autor recomienda `num_ctx=8192` como valor por defecto, por debajo de lo que suelen permitir modelos de esta familia, lo que sugiere que el rendimiento en contextos largos no esta validado.

## Comparativa con modelos similares

| Aspecto | SoulPlay-27B-GGUF | Qwen/Qwen3.8-27B (modelo base) | SoulPlay-27B BF16 | SoulPlay-27B-W4A16 |
|---|---|---|---|---|
| Parametros | ~27,3 mil millones | ~27B (no disponible con precision) | ~27,3 mil millones | ~27,3 mil millones |
| Contexto | 8192 recomendado | no disponible | no disponible | no disponible |
| Formato | GGUF Q4_K_M-Q8_0 | BF16 | BF16 | W4A16 (`.mega`) |
| Tamano en disco | 15,84-27,05 GiB | 51,75 GiB | 51,75 GiB | 18,12 GiB |
| Vision | Si (mmproj F16) | no disponible | Si (edicion original) | no disponible |
| Licencia | Apache-2.0 | no disponible en la informacion | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Hugging Face y ModelScope | Hugging Face | Hugging Face y ModelScope | Hugging Face y ModelScope |

Alternativas de la misma categoria (modelos conversacionales multilingues de ~27B con cuantizaciones GGUF) no se han identificado en la informacion proporcionada; los unicos puntos de comparacion disponibles son las ediciones del propio SoulPlay-27B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado sobre Qwen3.8 con datos bilingues chino-ingles, es esperable un sesgo hacia esas dos culturas e idiomas.
- Riesgo de alucinacion: el modelo incluye un modo de razonamiento (`reasoning_effort`) pero no se han publicado evaluaciones de factualidad ni tasas de alucinacion.
- Cobertura de idiomas: solo chino e ingles estan listados; el castellano y otros idiomas no estan soportados oficialmente, lo que puede degradar la calidad.
- Contexto: el valor recomendado es de 8192 tokens; no se documenta el maximo nativo ni el comportamiento de la atencion por encima de esa cifra, por lo que no conviene asumir ventanas mayores.
- Cuantizaciones: las cifras de VRAM recomendadas tienen en cuenta solo los pesos; la cache KV y el proyector de vision anaden consumo, por lo que en tarjetas de 24 GB con Q5_K_M el margen es ajustado.
- Conservadurismo de la publicacion: el repositorio tiene 5 descargas y 1 like en el momento de la consulta, lo que indica validacion comunitaria practicamente nula.
- Licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se han identificado restricciones adicionales del autor.
- No se documenta soporte de tool calling, function calling ni modo agente, por lo que no es recomendable para orquestaciones que dependan de esas capacidades sin validacion previa.
- Vision: la model card solo detalla el emparejamiento con el proyector en llama-server via `--mmproj`; el soporte en Ollama no se detalla, aunque el tag `multimodal` aparece en el repositorio.
- Entorno de inferencia: la etiqueta `metax-c550` sugiere un stack de entrenamiento no NVIDIA; si el despliegue se hace en GPUs NVIDIA, el rendimiento real no esta documentado y debe medirse.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/AATensorPlay/SoulPlay-27B-GGUF
- Modelo base SoulPlay-27B (HF): https://huggingface.co/AATensorPlay/SoulPlay-27B
- Edicion W4A16 (HF): https://huggingface.co/AATensorPlay/SoulPlay-27B-W4A16
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Espejo en ModelScope (GGUF): https://modelscope.cn/models/TensorPlay/SoulPlay-27B-GGUF
- Espejo en ModelScope (BF16): https://modelscope.cn/models/TensorPlay/SoulPlay-27B
- Espejo en ModelScope (W4A16): https://modelscope.cn/models/TensorPlay/SoulPlay-27B-W4A16
- Plataforma TensorPlay Mega: https://www.tensorplay.cn/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
