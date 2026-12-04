# ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit

## Resumen

Qwen4-35B-A3B-MLX-Serve-8bit es un empaquetado cuantizado a 8 bits del modelo Qwen/Qwen4-35B-A3B, preparado por el desarrollador ddalcu para su uso con la librería mlx-serve sobre hardware Apple Silicon. El modelo base es un transformer MoE disperso de 35B parámetros (55.964.571.376 parámetros reales en los safetensors) con 3B parámetros activos por token, desarrollado por el equipo Qwen. Esta versión concreta aplica cuantización afín de 8 bits con grupo de 64 a todos los pesos, manteniendo routers y torre de visión en bf16, lo que permite cargar el modelo en un Mac de 64 GB de memoria unificada.

La relevancia de este pack radica en que es la cuantización de mayor precisión disponible para Qwen4-35B-A3B dentro del ecosistema MLX, con un coste de carga de aproximadamente 41,2 GB y una descarga de 56 GB. Frente al release BF16 original (74,9 GB de carga), reduce el requisito de memoria a la mitad sin sacrificar la torre de visión ni los routers, y mantiene compatibilidad de layout con los packs de 3, 4 y 6 bits de mlx-community.

El modelo incorpora innovaciones arquitectónicas poco habituales: hyper-connections con residual de 4 flujos, una tabla de embeddings de n-gramas (Engram) indexada por bigramas y trigramas hasheados de los token ids, y Qwen Sparse Attention (QSA), que a partir de 2.048 tokens hace que cada capa de atención lea solo los bloques seleccionados por un indexador, manteniendo el coste de atención casi plano con la longitud de contexto. Soporta entrada de imagen y vídeo, contexto de 1M tokens y modo thinking activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hyper-connections (residual de 4 flujos), n-gram embedding (Engram) y Qwen Sparse Attention (QSA); 40 capas, 256 expertos, 8 activos |
| Parametros totales | 55.964.571.376 (35B nominales) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8-bit afín, group size 64; routers y torre de visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-serve |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos y 8 activos por token, construido sobre un tronco Gated DeltaNet. Sobre esa base se añaden tres elementos diferenciales. Primero, hyper-connections: el residual tiene 4 flujos de ancho y cada bloque lee una mezcla aprendida de los flujos y escribe de vuelta mediante compuertas por flujo. Segundo, el n-gram embedding o Engram: una segunda tabla de embeddings indexada por bigramas y trigramas hasheados de los token ids, inyectada antes de la capa 1; es una consulta pura sin cómputo, y en este pack ocupa 20 GB. Tercero, Qwen Sparse Attention (QSA): a partir de 2.048 tokens, cada capa de atención lee únicamente los bloques que un pequeño indexador selecciona para cada query, de modo que el coste de atención se mantiene casi plano con el contexto, aunque el KV cache se conserva completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO en la documentación proporcionada. La conversión a MLX se realizó desde el release BF16 con el soporte de Qwen4 de mlx-lm (PR #2141) sobre MLX 0.32.5, usando `mlx_lm.convert` con `--q-bits 8 --q-group-size 64`. Todos los nombres, dtypes y formas de tensor coinciden con el pack de visión de 6 bits de mlx-community salvo el ancho de bits. El pack no incluye cabeza MTP (multi-token prediction), por lo que no permite decodificación especulativa nativa; para ello habría que usar un pack oQ*e-mtp.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (desactivable con `"enable_thinking": false` o `"reasoning_effort": "none"`).
- Entrada de imagen y vídeo a través de una torre de visión de estilo Qwen3-VL en bf16.
- Tool calling / function calling en formato XML de Qwen, con parseo y validación de esquema por parte de mlx-serve.
- Razonamiento multi-paso y uso como agente (el ejemplo medido usa el agente de codificación pi).
- Generación de código, incluyendo construcción de aplicaciones web (ejemplo de sitio three.js de una página).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo de hasta 1M tokens con atención dispersa.
- Concurrencia: las peticiones de texto se decodifican en batch y el prefix cache evita re-prefijar turnos de seguimiento.

## Casos de uso

- Agente de codificación en local sobre Mac: el pack se integra con agentes como pi para construir aplicaciones web completas, con decodificación de 118 a 127 tok/s y prefill de 2.994 tok/s en el primer turno de 2k tokens medidos en un M5 Ultra.
- Asistencia sobre documentación extensa: con 1M tokens de contexto y QSA que mantiene el coste de atención casi plano, se pueden procesar manuales, bases de código o expedientes completos en una sola ventana sin trocear.
- Análisis de imágenes y vídeo: la torre de visión en bf16 permite tareas de image-text-to-text, como descripción de capturas, extracción de datos de documentos escaneados o resumen de clips.
- Automatización con tool calling: el formato XML de Qwen y la validación de esquema de mlx-serve permiten encadenar llamadas a APIs y funciones en pipelines de agentes.
- Prototipado e investigación en local sin GPU dedicada: al cargar en un Mac de 64 GB, sirve para experimentar con MoE, atención dispersa y n-gram embeddings sin infraestructura de centro de datos.
- Razonamiento con thinking mode para tareas de matemáticas y lógica: el modo thinking por defecto permite cadenas de razonamiento largas, desactivable cuando se prioriza latencia.
- Servicio multi-turno con concurrencia: el batch decoding y el prefix cache lo hacen apto para atender varias conversaciones con contexto compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos medidos son de serving en un M5 Ultra con mlx-serve compilado desde la rama Qwen4, construyendo un sitio three.js de una página con el agente pi:

| Metrica | Valor |
|---|---|
| Decode | 118 a 127 tok/s (contexto de 2k a 8k tokens) |
| Prefill | 2.994 tok/s en el primer turno de 2k tokens |
| Memoria GPU tras la carga | 34,8 GB |
| Pico de memoria GPU a 8k tokens | 36,0 GB |
| Memoria libre requerida para cargar | 41,2 GB |
| Descarga | 56 GB (incluye tabla Engram de 20 GB) |

## Requisitos de hardware

- Memoria libre para cargar: 41,2 GB (pesos, warmup y KV cache base). La comprobación previa de mlx-serve exige ese margen.
- Mac mínimo: 64 GB de memoria unificada (el working set de GPU es aproximadamente el 75 % de la RAM).
- Alternativas por memoria: pack de 4 bits de mlx-community con 22,8 GB de carga en un Mac de 32 GB; pack de 6 bits con 32,0 GB en un Mac de 48 GB; BF16 original con 74,9 GB en un Mac de 128 GB.
- KV cache: aproximadamente 3,6 GB por cada 64k tokens; `--kv-quant 8` lo reduce a la mitad.
- Tabla Engram: 20 GB en este pack; mlx-serve la mapea en memoria y lee las filas necesarias en CPU, por lo que no cuenta para la carga. Con RAM suficiente permanece en page cache; sin ella se lee del SSD, lo que ralentiza el prefill de prompts largos en frío unas 3 veces.
- Despliegue: mlx-serve (`mlx-serve --model ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit --serve`). El soporte de Qwen4 llega en la release posterior a 26.11.4.
- No cabe en GPU de consumo tipo RTX 4090 por el formato MLX y el requisito de memoria unificada; está orientado exclusivamente a Apple Silicon.
- Decodificación especulativa: no disponible en este pack por ausencia de cabeza MTP; usar un pack oQ*e-mtp para ello.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria de carga | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit | 55,96B totales, 3B activos | 1M | 8-bit afín group 64 | 41,2 GB | Apache 2.0 | MLX (Apple Silicon) |
| mlx-community/Qwen4-35B-A3B-6bit | 55,96B totales, 3B activos | 1M | 6-bit | 32,0 GB | Apache 2.0 | MLX |
| mlx-community/Qwen4-35B-A3B-4bit | 55,96B totales, 3B activos | 1M | 4-bit | 22,8 GB | Apache 2.0 | MLX |
| Qwen/Qwen4-35B-A3B (BF16) | 55,96B totales, 3B activos | 1M | BF16 | 74,9 GB | Apache 2.0 | Multiplataforma |

Los packs de mlx-community y este comparten layout y tokenizer, difiriendo solo en el ancho de bits. Los packs oQ4e-mtp y oQ6e-mtp añaden cabeza MTP para decodificación especulativa. No se dispone de datos de rendimiento comparativo entre cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks de calidad ni evaluaciones de sesgo; no es posible cuantificar su comportamiento frente a otros modelos.
- Riesgo de alucinación inherente a los modelos generativos; el modo thinking activado por defecto puede alargar las respuestas y aumentar el coste de latencia si no se desactiva.
- Idiomas soportados no documentados en la información disponible; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- El pack está atado al ecosistema MLX y a Apple Silicon; no es desplegable en vLLM, TGI, llama.cpp ni Ollama en su formato actual.
- Requiere una release de mlx-serve posterior a 26.11.4 para el soporte de Qwen4; versiones anteriores no cargarán el modelo.
- Sin cabeza MTP, no hay decodificación especulativa; el throughput de decode queda limitado al modo estándar.
- La tabla Engram de 20 GB penaliza el prefill en frío si no hay RAM suficiente para mantenerla en page cache (hasta 3 veces más lento).
- El KV cache completo se conserva aunque la atención sea dispersa, por lo que contextos muy largos consumen memoria proporcional (3,6 GB por 64k tokens).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de las dependencias de mlx-serve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddalcu/Qwen4-35B-A3B-MLX-Serve-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de 4 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Pack oQ4e-mtp de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pack de 6 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- Pack oQ6e-mtp de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Descarga de MLXServe: https://mlxserve.com
- Código fuente de mlx-serve: https://github.com/ddalcu/mlx-serve
- PR de soporte Qwen4 en mlx-lm: PR #2141 (referenciado en la model card)
