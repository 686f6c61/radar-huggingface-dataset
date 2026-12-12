# 17slever17/translate-plamo-3-sub-0.8b

## Resumen

Translate PLaMo 3 Sub 0.8B es un ajuste fino (fine-tuning) del modelo PLaMo 3 Translate 0.8B de Preferred Networks, especializado en traduccion de subtitulos, retransmisiones en directo y habla conversacional. El autor del ajuste es el usuario de Hugging Face 17slever17. Resuelve un problema concreto: los modelos de traduccion genericos tienden a producir un registro demasiado formal o literal en dialogos hablados, mientras que este modelo se ha entrenado con subtitulos conversacionales para generar frases mas naturales en ese dominio.

El modelo mantiene la cobertura de 53 idiomas del modelo base y anade la posibilidad de aportar contexto conversacional: segmentos previos de origen y traduccion, genero del hablante y estilo. Con 890 millones de parametros, esta disenado para inferencia de baja latencia tanto en GPU como en CPU, lo que lo hace atractivo para pipelines de subtitulado en tiempo real.

Es relevante ahora porque combina un tamano muy contenido con un rendimiento competitivo en metricas de traduccion automatica frente a alternativas de mayor tamano como Gemma 4 E2B, y porque ofrece una velocidad de generacion notablemente superior en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3), requiere `trust_remote_code` |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (573 MB); bfloat16 en Transformers |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | plamo-community-license |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia PLaMo 3, con 890 millones de parametros y pesos en bfloat16. Hereda del modelo base PLaMo 3 Translate 0.8B la arquitectura y el formato de prompt nativo PFML3, basado en etiquetas especiales del tokenizador (`<|plamo:tag|>`, `<|plamo:msg|>`, `<|plamo:key|>`, `<|plamo:val|>`) para estructurar el dataset, el contexto, el idioma de origen y destino, y los segmentos de entrada y salida.

El ajuste fino combina datos de subtitulos conversacionales con datos de traduccion general. Segun la model card, la mejora global de calidad es modesta, pero el cambio cualitativo mas notable es la mejor adaptacion al estilo conversacional y a la formulacion natural de subtitulos. El entrenamiento se centro en ingles, ruso, espanol, aleman y japones, aunque se anadieron datos multilingues adicionales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion de texto entre 53 idiomas, con foco en subtitulos y dialogo hablado.
- Traduccion consciente del contexto: acepta segmentos previos de origen y traduccion como mensajes alternos usuario/asistente.
- Parametrizacion de estilo y hablante mediante el campo de contexto (por ejemplo, `gender: female` y `style: friendly`).
- Formato de prompt nativo PFML3, compatible con Transformers y con llama.cpp.
- Generacion determinista con decodificacion greedy, adecuada para subtitulado reproducible.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Subtitulado en tiempo real de retransmisiones: el modelo traduce segmentos sucesivos aportando los subtitulos anteriores como contexto, lo que permite mantener coherencia terminologica y de estilo a lo largo de una emision. Su velocidad (867,7 tokens/s en RTX 5070 Ti) lo hace viable para flujos en directo.
- Localizacion de series y peliculas: se pueden pasar los segmentos previos y el genero del personaje para obtener un registro coherente por personaje, reduciendo la revision manual frente a traduccion generica.
- Traduccion de conversaciones de chat o soporte: al aceptar contexto conversacional, mantiene el tono informal o formal segun se indique en el campo `style`.
- Despliegue en CPU para procesamiento por lotes: con la version GGUF Q4_K_M (573 MB) y 58,5 tokens/s en un Ryzen 5 5600, es adecuado para traducir catalogos de subtitulos en servidores sin GPU.
- Prototipado rapido de pipelines de traduccion: la integracion con `llama-server` y Transformers permite levantar un servicio HTTP de traduccion con pocas lineas de codigo.
- Traduccion multilingue de contenido generado por usuarios: la cobertura de 53 idiomas permite un unico modelo para moderacion, comentarios o descripciones en multiples lenguas.

## Benchmarks y rendimiento

Evaluacion sobre 573 ejemplos de subtitulos reservados con decodificacion greedy:

| Modelo | chrF++ ↑ | BERTScore ↑ | COMET-DA ↑ | COMETKiwi ↑ | MetricX-24 Ref ↓ | MetricX-24 QE ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Translate PLaMo 3 Sub 0.8B | 43,9376 | **0,839780** | **0,790166** | 0,743799 | **3,5782** | **2,9569** |
| PLaMo 3 Translate 0.8B | 43,8223 | 0,835905 | 0,784057 | **0,744521** | 3,7963 | 3,0578 |
| Gemma 4 E2B | **45,0172** | 0,836204 | 0,782135 | 0,732084 | 3,8652 | 3,3755 |

MetricX-24 Ref por idioma destino:

| Modelo | Ruso ↓ | Ingles ↓ | Japones ↓ | Espanol ↓ | Aleman ↓ |
|---|---:|---:|---:|---:|---:|
| Translate PLaMo 3 Sub 0.8B | 4,509 | 3,887 | **2,006** | 3,758 | **2,168** |
| PLaMo 3 Translate 0.8B | 4,858 | 3,884 | 2,012 | 4,157 | 2,386 |
| Gemma 4 E2B | **4,108** | **3,270** | 3,522 | **3,646** | 2,948 |

Velocidad de generacion (peticion unica, sin batching):

| Modelo | RTX 5070 Ti (tokens/s) ↑ | Ryzen 5 5600 (tokens/s) ↑ |
|---|---:|---:|
| Translate PLaMo 3 Sub 0.8B | **867,7** | **58,5** |
| Gemma 4 E2B | ~244,6 | ~17,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en bfloat16; alrededor de 0,6-0,8 GB con GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo se ha medido en una RTX 5070 Ti. Tambien funciona en A100, H100 y RTX 4090 sin problema por tamano.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y baja con al menos 4 GB de VRAM.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), llama.cpp mediante `llama-server` con el GGUF Q4_K_M; Ollama y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: 867,7 tokens/s en RTX 5070 Ti y 58,5 tokens/s en CPU Ryzen 5 5600, en peticiones individuales sin batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MetricX-24 Ref ↓ | Licencia | Formatos |
|---|---|---|---|---|---|
| Translate PLaMo 3 Sub 0.8B | 0,89 B | no disponible | 3,5782 | plamo-community-license | safetensors, GGUF |
| PLaMo 3 Translate 0.8B | 0,8 B | no disponible | 3,7963 | plamo-community-license | safetensors |
| Gemma 4 E2B | no disponible | no disponible | 3,8652 | no disponible | no disponible |

Frente al modelo base, el ajuste mejora BERTScore, COMET-DA, MetricX-24 Ref y MetricX-24 QE, con un ligero retroceso en chrF++ y COMETKiwi. Frente a Gemma 4 E2B, este modelo es claramente mejor en MetricX-24 Ref global (3,58 frente a 3,87) y en japones y aleman, mientras que Gemma 4 E2B obtiene mejor chrF++ y MetricX-24 Ref en ruso, ingles y espanol. La ventaja de velocidad es muy amplia: 867,7 frente a 244,6 tokens/s en RTX 5070 Ti.

## Limitaciones y advertencias

- La mejora de calidad global respecto al modelo base es modesta; el beneficio principal es estilistico en dominios conversacionales.
- El ajuste se centro en ingles, ruso, espanol, aleman y japones; el rendimiento en el resto de los 53 idiomas puede ser inferior.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de robustez.
- La licencia plamo-community-license no es una licencia de codigo abierto estandar; es necesario revisar sus terminos antes de un uso comercial.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar codigo del repositorio del modelo.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse que las tiene.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de pipelines con historiales largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b
- Version GGUF: https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Licencia plamo-community-license: https://plamo.preferredai.jp/info/plamo-community-license-en
