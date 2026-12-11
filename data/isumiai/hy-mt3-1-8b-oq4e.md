# IsumiAI/Hy-MT3-1.8B-oQ4e

## Resumen

Hy-MT3-1.8B-oQ4e es una cuantizacion mixta de precision en formato MLX del modelo de traduccion Hy-MT3-1.8B desarrollado por Tencent. La publica IsumiAI como un checkpoint derivado orientado a inferencia en Apple Silicon, manteniendo intactos el tokenizer, la plantilla de chat, los ajustes de generacion y la licencia del release original. El modelo base es un transformer denso de 1.791.080.448 parametros (aproximadamente 1,8 mil millones) especializado en traduccion automatica multilingue.

El problema que resuelve es doble: por un lado, ofrece traduccion entre un conjunto muy amplio de idiomas (mas de 90 codigos ISO declarados, incluyendo lenguas de bajos recursos como cebuano, waray, gaélico escoces, cingales, jemer o tibetano); por otro, esta version cuantizada reduce el peso de los ficheros de 3.582.202.056 bytes en BF16 a 1.074.881.672 bytes, un 70,0 % menos, lo que permite ejecutar el modelo en equipos Apple con memoria unificada sin GPU dedicada.

Es relevante ahora porque demuestra que la cuantizacion mixta con calibracion por activaciones (preset oQ4e, grupo de tamano 64) puede aplicarse a modelos de traduccion especializados y mantener una calidad util, aunque el propio autor documenta degradaciones puntuales frente al BF16 original. La arquitectura declarada en los tags de Hugging Face es `hunyuan_v1_dense`, lo que vincula el modelo a la familia Hunyuan de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `hunyuan_v1_dense`) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX mixta de 4 bits (preset oQ4e, grupo de tamano 64) |
| Idiomas soportados | Mas de 90 codigos: zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, y lenguas de bajos recursos como ceb, war, km, my, bo, ug, sd, ckb, gd, yi, entre otras |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag `hunyuan_v1_dense`, que indica un transformer denso de la familia Hunyuan. El checkpoint cuantizado conserva la configuracion del modelo original salvo los parametros de cuantizacion por capa, que se recogen en `config.json`. La conversion se realizo con oMLX 0.8.6rc1 sobre un Apple M5 Ultra, con calibracion de activaciones de 128 muestras de 512 tokens cada una; el informe de cobertura de calibracion esta en `oq_imatrix_report.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO. El modelo esta especializado en traduccion mediante instrucciones en lenguaje natural con plantilla de chat, y el autor indica que los ajustes de generacion se copiaron del release original de Tencent. La innovacion tecnica destacable de esta version es la cuantizacion mixta con calibracion por activaciones, que asigna precision por capa en lugar de aplicar un 4 bits uniforme.

## Capacidades

- Traduccion automatica multilingue entre mas de 90 idiomas, incluyendo pares con lenguas de bajos recursos.
- Traduccion guiada por instrucciones: el prompt puede especificar el idioma destino y restricciones de formato ("solo el resultado, sin explicaciones").
- Generacion de texto corto y controlado mediante `max_tokens` y decodificacion greedy.
- Soporte de plantilla de chat conversacional (`apply_chat_template`) heredada del modelo original.
- Capacidad multilingue amplia verificada en los ejemplos de la model card: chino a ingles, ingles a chino y ingles a japones.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo acepta instrucciones con restricciones de salida ("solo la traduccion"), lo que permite integrarlo en pipelines que necesitan texto limpio sin explicaciones adicionales.
- Localizacion de interfaces y cadenas cortas: con decodificacion greedy y `max_tokens` acotado, encaja en flujos de traduccion de etiquetas, menus y mensajes de UI donde la latencia importa.
- Traduccion en dispositivos Apple sin GPU dedicada: al pesar 1,1 GB en formato MLX, se ejecuta en Macs con memoria unificada mediante MLX-LM, util para herramientas de escritorio o notebooks de investigacion.
- Procesamiento de contenido multilingue de redes sociales: la cobertura de mas de 90 idiomas permite normalizar textos en lenguas minoritarias (cebuano, waray, jemer, tibetano) que muchos modelos comerciales no cubren.
- Traduccion asistida en atencion al cliente: se puede desplegar como servicio interno para pre-traducir tickets antes de la revision humana, dado su tamano reducido y licencia permisiva.
- Investigacion en traduccion de bajos recursos: la licencia Apache 2.0 y el formato MLX facilitan experimentos reproducibles en entornos academicos con hardware de Apple.
- Generacion de subtitulos o transcripciones traducidas: para segmentos cortos de texto, el modelo produce salidas concisas adecuadas para post-procesado en herramientas de subtitulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye tres pruebas de humo locales con decodificacion greedy sobre MLX-LM 0.32.3.dev8:

| Entrada | Salida del modelo cuantizado |
|---|---|
| 会议改到星期五下午三点。 | The meeting has been changed to Friday at 3 p.m. |
| The train leaves at 8:15 tomorrow morning. | 火车明天上午8点15分离行。 |
| Please close the window before you leave. | 出かける前に窓を閉めてください。 |

El propio autor senala que en el ejemplo ingles-chino el modelo conserva la hora de salida pero produce el verbo poco natural "离行", mientras que el modelo BF16 usaba "离开". Esto indica una degradacion cualitativa medible frente al original.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,1 GB para los pesos cuantizados, mas overhead de activaciones y KV cache (no cuantificado en esta ficha).
- Hardware objetivo: Apple Silicon con MLX-LM; el autor realizo la conversion en un M5 Ultra.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior, dado el tamano reducido del checkpoint.
- No esta pensado para GPUs NVIDIA: el formato es MLX y la libreria declarada es `mlx`, no compatible directamente con CUDA.
- Opciones de despliegue: MLX-LM (version probada 0.32.3.dev8). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-oQ4e (este) | 1,79 B | No disponible | MLX safetensors 4 bits | Apache 2.0 | Cuantizacion para Apple Silicon, mas de 90 idiomas |
| tencent/Hy-MT3-1.8B (base) | 1,79 B | No disponible | BF16 safetensors | Apache 2.0 | Modelo original, mayor calidad, mayor peso (3,58 GB) |
| Otros modelos de traduccion de ~2 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificables en la informacion proporcionada |

La comparacion directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; solo se puede contrastar con el checkpoint BF16 del que deriva.

## Limitaciones y advertencias

- Degradacion de calidad frente al BF16: el autor documenta al menos un caso de traduccion menos natural ("离行" en lugar de "离开"), por lo que no se recomienda como sustituto exacto del original en produccion sensible.
- Riesgo de alucinacion y de traducciones literales: al ser un modelo pequeno especializado, puede producir calcos o verbos poco naturales en frases ambiguas.
- Cobertura desigual por idioma: aunque se declaran mas de 90 idiomas, no hay evidencia publica del rendimiento por par de idiomas; las lenguas de bajos recursos probablemente tengan menor calidad.
- Longitud de contexto no documentada: se desconoce la ventana maxima, lo que limita su uso en documentos largos sin validacion previa.
- Restriccion de plataforma: el formato MLX solo se ejecuta en Apple Silicon con MLX-LM; no es portable a CUDA sin reconversion.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de copyright de Tencent (© 2026) debe conservarse segun los terminos de la licencia.
- Sin garantias de soporte: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta mantenimiento activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsumiAI/Hy-MT3-1.8B-oQ4e
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revision del checkpoint original usada en la conversion: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Licencia del repositorio: https://huggingface.co/IsumiAI/Hy-MT3-1.8B-oQ4e/blob/main/LICENSE.txt
