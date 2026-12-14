# aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF es una coleccion de cuatro builds GGUF cuantizados del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por el usuario aimlapi y construido por el equipo Atomic Chat. El modelo base es una arquitectura MoE multimodal (pipeline image-text-to-text) desarrollada por DeepSeek, y esta version la redistribuye cuantizada para su uso con llama.cpp mediante los layouts GSQ-RCO de ISTA-DASLab.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran escala en entornos locales o autoalojados: los builds van desde 222,88 GB (IQ2_XXS con tabla Engram Q3_K) hasta 303,70 GB (Q2_K-Fast con Engram IQ4_NL), cada uno repartido en siete shards. La relevancia actual radica en que permite inferencia de un modelo de la familia DeepSeek V4.1 con cuantizacion agresiva manteniendo una concordancia con el modelo de referencia del 85,2% al 89,6% en top-1 de texto y del 90,1% al 93,4% en codigo.

La licencia declarada es MIT y el unico idioma listado es ingles. El modelo incluye soporte de entrada de imagen mediante un proyector de vision BF16 opcional de 972 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, transformer; 120 tensores de expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K-Fast; tablas Engram en Q3_K, Q2_K e IQ4_NL |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build); proyector de vision BF16 en GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 120 tensores de expertos enrutados. En esta version cuantizada, los expertos provienen de los pesos MXFP4 originales y se cuantizaron con `llama-quantize` usando una matriz de importancia de 1214 ventanas de 4096 tokens (456 ventanas en total), con datos de calibracion para cada experto. Las tablas de embedding usan redondeo estandar y los pesos del router se mantienen en F32.

La asignacion de bits parte de las asignaciones RCO por tensor de ISTA-DASLab. Cada build incluye su propia tabla Engram. El reparto de bits por peso varia entre builds: el backbone va de 2,006 a 2,799 bits por peso y el total de 2,382 a 3,246 bits por peso. La cuantizacion de expertos se realizo a partir de pesos MXFP4, lo que condiciona la fidelidad respecto al modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo chat (plantilla Jinja incluida).
- Entrada multimodal de imagen y texto mediante el proyector de vision BF16 opcional (972 MB); los prompts solo de texto funcionan sin el.
- Concordancia con el modelo de referencia medida en top-1 de siguiente token: 85,2%-89,6% en texto multilingue y 90,1%-93,4% en codigo.
- Inferencia con llama.cpp y llama-server, con soporte de `--jinja` para plantillas de chat.
- Soporte de offload completo a GPU (`-ngl 99`) y flash attention (`-fa on`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE multimodal de gran escala: desplegar el build IQ2_XXS (222,88 GB) en un nodo con 8 x A100 80 GB usando llama-server, adecuado cuando el espacio en disco es limitado y se acepta una concordancia del 85,2% en texto.
- Generacion de codigo autoalojada: el build IQ2_XS con Engram IQ4_NL alcanza un 93,4% de concordancia top-1 en codigo, lo que lo hace apto para asistentes de programacion en entornos con requisitos de privacidad.
- Procesamiento de documentos con imagen: usando el proyector de vision BF16 se pueden enviar imagenes junto con texto para tareas de descripcion o extraccion, aunque la entrada de imagen se probo en un build distinto (AD-MXFP4).
- Evaluacion comparativa de cuantizaciones: los cuatro builds permiten medir el compromiso entre tamano en disco (222,88 a 303,70 GB) y fidelidad al modelo de referencia para elegir el punto de operacion.
- Servicio de chat en ingles con contexto de 8192 tokens: la configuracion de ejemplo de llama-server con `-c 8192 -np 1` sirve para atender peticiones de chat en un servidor local.
- Integracion via API gestionada: para casos sin infraestructura propia, el autor ofrece acceso al modelo a traves de AI/ML API, incluida una variante sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de concordancia top-1 con el modelo de referencia:

| Build | Engram | Tamano | Backbone bits/peso | Total bits/peso | Texto top-1 | Codigo top-1 |
|---|---|---:|---:|---:|---:|---:|
| IQ2_XXS | Q3_K | 222,88 GB | 2,006 | 2,382 | 85,153% | 90,063% |
| IQ2_XS | Q2_K | 246,09 GB | 2,632 | 2,630 | 88,536% | 91,300% |
| IQ2_XS | IQ4_NL | 292,17 GB | 2,632 | 3,123 | 88,980% | 93,372% |
| Q2_K-Fast | IQ4_NL | 303,70 GB | 2,799 | 3,246 | 89,611% | 93,344% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano en disco de los builds (222,88 a 303,70 GB) da una referencia del peso de los parametros, y el uso de memoria depende de la longitud de contexto y del offload.
- GPU recomendadas: el equipo autor probo generacion de texto en 8 x A100 80 GB con llama.cpp (commit a1029209).
- No cabe en GPU de consumo: incluso el build mas pequeno supera los 220 GB.
- Opciones de despliegue: llama.cpp / llama-server con CUDA (`-ngl 99 -fa on -c 8192 -np 1 --jinja`), y descarga via `hf download` con verificacion SHA-256.
- Latencia y throughput: no disponibles; la model card indica que la velocidad de decodificacion no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT (segun este repo) | Hugging Face (deepseek-ai) | Pesos originales sin cuantizar |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Hugging Face (aimlapi) | Variante sin censura de la generacion 1017 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas de misma categoria |

## Limitaciones y advertencias

- Solo ingles declarado como idioma soportado; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva (hasta 2,006 bits/peso en el backbone) puede degradar la fidelidad respecto al modelo original.
- Los pesos son los originales de DeepSeek "con las negativas habituales" (refusals); para una version sin censura hay que recurrir a otra variante del autor.
- La entrada de imagen se probo en un build distinto (AD-MXFP4); las pruebas de los builds GSQ-RCO cubrieron solo texto.
- Cada build requiere descargar los siete shards completos; el espacio en disco minimo es de 222,88 GB.
- La velocidad de decodificacion no se midio; "Fast" en Q2_K-Fast describe la receta de cuantizacion, no el rendimiento.
- La licencia MIT se declara en este repositorio; conviene verificar la licencia del modelo base antes de uso comercial.
- No hay informacion sobre sesgos, longitud de contexto maxima ni parametros activos del MoE.

## Enlaces

- Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del cuantizador: https://huggingface.co/AtomicChat
- Asignaciones RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GS
- Variante sin censura (GGUF): https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- API gestionada: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Documentacion de AI/ML API: https://docs.aimlapi.com
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
- Discord del autor: https://discord.gg/pnv9K7D3Dg
- Perfil en X: https://x.com/aimlapi
- Ejemplos de peticion: ./examples.md
- Plantilla de chat: ./chat_template.jinja
- Checksums SHA-256: ./SHA256SUMS
- Asignacion de tensores: ./tensor-allocation
