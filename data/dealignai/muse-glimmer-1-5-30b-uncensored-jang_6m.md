# dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M es una cuantizacion de 6 bits del modelo multimodal Muse-Glimmer-1.5-30B-UNCENSORED-BF16, publicada por dealignai y orientada a inferencia en Apple Silicon mediante MLX y vmlx-swift. El modelo base es una variante sin censura ("uncensored") derivada de meta-models/Muse-Glimmer-1.5-30B, con pipeline image-text-to-text, es decir, entrada de imagen y texto y salida de texto.

La ficha tecnica del autor describe una cuantizacion JANG_6M con GPTQ de Hessian completo (acumulado en FP64) y calibracion sobre el modelo BF16 original, con un peso medio de 6,98 bits por parametro sobre los 29,78B parametros del modelo fuente. El paquete incluye ademas un drafter especulativo DFlash-2 pre-cuantizado en `dflash2/` (q4/g64) y una torre de vision cuantizada en 6 bits.

El interes practico de esta publicacion es doble: por un lado, permite ejecutar un modelo de ~30B con vision y razonamiento en equipos Apple con memoria unificada limitada (25,98 GB de pesos + 1,71 GB de drafter); por otro, documenta de forma inusualmente detallada la fidelidad de la cuantizacion frente al BF16 (KL media 0,0016, Top-1 98,84%). No se han publicado datos de benchmarks de calidad del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), detalles completos no disponibles |
| Parametros totales | 29,78B (segun el autor, sobre el modelo BF16 fuente); el recuento del hub esta sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (hay evaluacion en el dominio `longctx_gt2048`, sin cifra de contexto maxima) |
| Tipos de cuantizacion | JANG_6M: 6 bits afines (g64) con GPTQ de Hessian completo en proyecciones MLP; 8 bits afines (g64) en atencion, embeddings y `lm_head`; torre de vision en 6 bits; drafter DFlash-2 en q4/g64 |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (licencia "other") |
| Formato de pesos | safetensors (6 shards alineados a 4 KiB), libreria `mlx`; existe suite GGUF separada del mismo autor |

Datos adicionales de empaquetado: tamano del repo 27,7 GB; pesos del modelo 25,98 GB (24,20 GiB) y drafter 1,71 GB; 6,98 bits/peso de media (sin contar el drafter). El modelo base declarado es `dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16`.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones ocultas ni datos de entrenamiento: numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la estructura de la cuantizacion aplicada sobre el BF16:

- Atencion, embeddings y `lm_head` en 8 bits afines con grupo de 64.
- Las 52x3 proyecciones MLP en 6 bits afines (g64) con GPTQ calibrado con Hessians `X^T X` acumulados en FP64 directamente sobre el BF16.
- 303 lineales de la torre de vision, adaptador y proyeccion en 6 bits afines (g64), con GPTQ de Hessian completo en `vision_projection`; patch embedding, tabla de posiciones, normas y sesgos se mantienen en BF16 sin perdida.
- Normas RMSNorm centradas en cero conservadas sin desplazar en BF16 (el runtime aplica `+1` una vez al cargar).
- Drafter especulativo DFlash-2 pre-cuantizado en q4/g64, con codebooks de predecesor/sucesor de Markov en BF16 para kernels Metal fusionados.

La innovacion tecnica destacable es la decodificacion especulativa DFlash-2 integrada (con taps en las capas `[1, 13, 25, 37, 49]`) y el esquema de cuantizacion JANG con calibracion de Hessian completo. El autor reporta tambien un modo de razonamiento configurable con niveles `off`, `low`, `medium`, `high` y `xhigh`, y etiquetas think en el formato de conversacion.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`off` / `low` / `medium` / `high` / `xhigh`).
- Vision-lenguaje: pipeline image-text-to-text, con torre de vision cuantizada incluida.
- Codigo y tareas de terminal (dominios evaluados: `coding`, `terminal`, `agentic_atem`, `design_ui`).
- Soporte de tool calling / function calling (tag `tool-calling`).
- Soporte de agentes y razonamiento multi-paso (tag `agentic_atem` en la evaluacion de fidelidad).
- Multilingue en 9 idiomas: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido.
- Variante "uncensored": el autor indica que el modelo base ha sido modificado para reducir rechazos; no se detalla la metodologia.

## Casos de uso

- Asistente multimodal local en Mac: el modelo cabe en equipos Apple Silicon con memoria unificada de 32 GB o mas (25,98 GB de pesos + 1,71 GB de drafter) y se ejecuta con MLX, lo que permite procesar imagenes y texto sin enviar datos a la nube.
- Agentes de codigo en terminal: el modelo cubre los dominios `coding` y `terminal` con tool calling, por lo que puede integrarse en flujos de edicion de repositorio y ejecucion de comandos con verificacion multi-paso.
- Analisis de capturas y diseno de interfaz: el dominio `design_ui` evaluado sugiere uso en revision de mockups, extraccion de componentes y generacion de codigo de UI a partir de imagenes.
- Atencion al cliente multilingue: con 9 idiomas declarados y soporte conversacional, es adecuado para conversaciones multi-turno en espanol, ingles, frances, aleman, etc., aunque la longitud de contexto no esta documentada.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando entrada visual y razonamiento en modo `medium` o `high`.
- Razonamiento con presupuesto de computo controlado: los niveles `low` a `xhigh` permiten ajustar latencia y profundidad de razonamiento segun la tarea, util en pipelines por lotes.
- Generacion de codigo en produccion con decodificacion especulativa: el drafter DFlash-2 incluido acelera la generacion en Metal, adecuado para entornos interactivos en Apple Silicon.
- Investigacion sobre cuantizacion: la fidelidad documentada por dominio y por nivel de razonamiento permite usar este repo como referencia para estudiar el impacto de GPTQ de Hessian completo en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al BF16 en un conjunto disjunto de 22.438 tokens:

| Metrica global (JANG_6M vs BF16) | Valor |
|---|---|
| Mean KL | 0,0016 |
| Median KL | 0,0001 |
| p95 KL | 0,0073 |
| Top-1 agreement | 98,84% |
| Mean delta NLL | +0,0014 |
| Min cosine similarity en taps DFlash-2 | 0,9990 |

Fidelidad por dominio:

| Dominio | Tokens | Mean KL | Top-1 | Delta NLL |
|---|---:|---:|---:|---:|
| `agentic_atem` | 1223 | 0,0006 | 99,43% | +0,0011 |
| `coding` | 7452 | 0,0016 | 98,64% | +0,0006 |
| `design_ui` | 1792 | 0,0025 | 98,33% | -0,0006 |
| `longctx_gt2048` | 474 | 0,0018 | 99,37% | +0,0008 |
| `multilingual` | 1792 | 0,0039 | 97,54% | +0,0097 |
| `reasoning` | 8061 | 0,0009 | 99,28% | +0,0008 |
| `terminal` | 1644 | 0,0018 | 98,91% | +0,0017 |

Comparativa entre perfiles JANG del mismo autor:

| Perfil | Shards | Drafter | bpw | Mean KL | Top-1 | Min tap cos |
|---|---:|---:|---:|---:|---:|---:|
| JANG_6M | 25,98 GB | 1,71 GB | 6,98 | 0,0016 | 98,84% | 0,9990 |
| JANG_4M | 20,80 GB | 1,71 GB | 5,59 | 0,0122 | 96,52% | 0,9928 |
| JANGH2 | 14,32 GB | 1,71 GB | 3,85 | 0,1850 | 86,83% | 0,9374 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 25,98 GB para los pesos mas 1,71 GB de drafter; en la practica se recomienda un minimo de 32 GB de memoria unificada en Apple Silicon para dejar margen a KV cache y activaciones.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M-series Pro/Max/Ultra). El repo esta orientado a MLX y vmlx-swift; no se documenta soporte para CUDA en esta variante.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas; no aplica a GPU NVIDIA de consumo con este formato.
- Opciones de despliegue: MLX y vmlx-swift para esta variante; el mismo autor publica una suite GGUF (`dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF`) para llama.cpp. No se documenta vLLM ni TGI.
- Latencia y throughput: no disponibles como cifras; la decodificacion especulativa DFlash-2 esta pensada para reducir la latencia en Metal.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base que permitan compararlo con alternativas de la misma categoria. La comparativa disponible es interna, entre perfiles de cuantizacion del mismo modelo:

| Perfil | Tamano pesos | bpw | Mean KL | Top-1 | Uso recomendado segun fidelidad |
|---|---:|---:|---:|---:|---|
| JANG_6M | 25,98 GB | 6,98 | 0,0016 | 98,84% | maxima fidelidad con 32 GB |
| JANG_4M | 20,80 GB | 5,59 | 0,0122 | 96,52% | equilibrio en 24 GB |
| JANGH2 | 14,32 GB | 3,85 | 0,1850 | 86,83% | equipos de 16 GB con perdida notable |

No hay informacion sobre modelos comparables de otros autores (parametros, contexto, rendimiento, licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks de calidad del modelo base publicados en la informacion disponible; las metricas del repo miden fidelidad de cuantizacion, no capacidad.
- La variante "uncensored" implica que el modelo base ha sido modificado para reducir rechazos; puede producir contenido inapropiado y requiere filtros propios en produccion.
- Licencia `dealignai-community-v0.3` (categoria "other"): hay que revisar el archivo LICENSE antes de uso comercial; el autor pide atribucion a DealignAI y enlace al repositorio al alojar, usar, cuantizar o derivar.
- El recuento de parametros del hub esta sin verificar y no debe usarse para inferir VRAM.
- La longitud de contexto no esta documentada; solo consta una evaluacion en `longctx_gt2048`.
- El idioma con peor fidelidad de cuantizacion es `multilingual` (Mean KL 0,0039, Top-1 97,54%), por lo que el rendimiento en idiomas distintos del ingles puede degradarse algo mas.
- El formato esta atado a MLX y Apple Silicon; para CUDA o servidores x86 hay que acudir a la suite GGUF del mismo autor.
- El modelo es una cuantizacion: no debe esperarse paridad exacta con el BF16, aunque la KL media reportada es baja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M
- Modelo base BF16: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Suite GGUF: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- Perfil JANG_4M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M
- Perfil JANGH2: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2
- Modelo fuente original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil en X: https://x.com/dealignai
