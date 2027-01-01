# Librenox/Kotik-Mur-150M

## Resumen
Kotik Mur-150M es un modelo de lenguaje de 155,8 millones de parametros desarrollado por Librenox, entrenado desde cero sobre un corpus en ruso. Emplea la arquitectura Mur, un diseno hibrido que combina capas de atencion lineal GLA con capas de atencion completa GQA cada cuatro capas, e incorpora RMSNorm, RoPE con theta 1e6, QK-norm y SwiGLU. No es una derivacion de modelos existentes: tanto la arquitectura como los datos de entrenamiento son propios.

La ventana de contexto nominal es de 1024 tokens, ampliable mecanicamente hasta 131k mediante chunked prefill. El modelo se distribuye en formato propietario `.mur` (MurPack v1) con cuantizacion q8_0, lo que reduce el peso a 162 MB, y se ejecuta mediante el motor de inferencia Yingmao en CPU o GPU via Vulkan. Su relevancia actual radica en ser una alternativa ligera, orientada al idioma ruso y ejecutable en hardware modesto o movil (existe una aplicacion Android asociada), bajo una licencia propia con umbral de comercializacion gratuita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mur (hibrida GLA + GQA, atencion completa cada 4 capas), RMSNorm, RoPE theta 1e6, QK-norm, SwiGLU, n-gram PLE, MTP |
| Parametros totales | 155,8 millones |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (hasta 131k via chunked prefill) |
| Tipos de cuantizacion | q8_0 (bloque 32: int8 + escala f16) |
| Idiomas soportados | ruso |
| Licencia | Kotik Mur Model License K1 |
| Formato de pesos | `.mur` (MurPack v1) |

## Arquitectura y entrenamiento
El modelo utiliza la arquitectura Mur desarrollada por Librenox: un hibrido entre atencion lineal GLA (Gated Linear Attention) y atencion completa con GQA (Grouped Query Attention), aplicando atencion completa en una de cada cuatro capas. Complementa el diseno con RMSNorm, RoPE con theta 1e6, QK-norm, activaciones SwiGLU, embeddings posicionales n-gram PLE y MTP (multi-token prediction). El tokenizador es Mur-BPE con un vocabulario de 64k.

El entrenamiento se realizo desde cero sobre un corpus en ruso propio, documentado en `NOTICE.md` y `corpus_manifest.json`. Se aplico SFT con datos propios en su version v3; no se menciona el uso de RLHF o DPO. La model card no indica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. La version publicada el 1 de enero de 2027 corresponde a un SFT con fecha de corte de dicho dia.

## Capacidades
- Generacion de texto en ruso, con instructivo mediante formato ChatML (`<|im_start|>system ... <|im_end|>`).
- Mecanismo ligado a Wikipedia offline: el modelo puede emitir `<wiki>consulta</wiki>` para solicitar una articulo del corpus local y regenerar la respuesta con esa informacion.
- Soporte de decoding con ventana ampliable por chunked prefill mas alla de los 1024 tokens nativos.
- Prediccion multitoken (MTP) integrada en la arquitectura.
- Ejecucion en CPU y GPU (Vulkan) a traves del motor Yingmao, y en Android mediante Yingmao Mobile.
- API compatible con OpenAI (`/v1/chat/completions`) ofrecida por el servidor Yingmao.
- No hay evidencia de soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicitado en la informacion disponible.

## Casos de uso
- Asistente en ruso para entornos con recursos limitados: al pesar 162 MB en q8 y ejecutarse en CPU via Yingmao, puede desplegarse en equipos sin GPU dedicada para tareas de generacion de texto conversacional en ruso.
- Aplicaciones moviles offline: la integracion con Yingmao Mobile permite usar el modelo en Android sin conexion, sirviendo como asistente de redaccion o respuesta a consultas generales.
- Respuesta basada en corpus local: el mecanismo `<wiki>...</wiki>` permite enganchar el modelo a una Wikipedia offline para ampliar el conocimiento de un modelo de 150M sin reentrenarlo.
- Prototipado en investigacion de arquitecturas hibridas: el codigo de Mur esta publicado, de modo que investigadores pueden reproducir o variar el diseno GLA + GQA con un modelo pequeno entrenado de cero.
- Generacion de texto en edge computing: su tamano reducido y su cuantizacion q8 lo hacen adecuado para dispositivos de borde (Raspberry Pi o similares) con API compatible OpenAI para integrar en servicios locales.
- Clasificacion o resumen de documentos en ruso con pipelines de chunking: usando chunked prefill puede procesar documentos largos divididos en bloques, con calidad limitada por el tamano del modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en q8_0 (.mur): aproximadamente 162 MB de pesos mas overhead de KV cache y activaciones; cabe holgadamente en cualquier GPU consumer.
- CPU: ejecucion viable con el motor Yingmao (`--threads 4` como ejemplo en la model card), por lo que modelos como CPU de escritorio o incluso Raspberry Pi son candidatos razonables para q8.
- GPU: no se especifica un minimo; al estar soportado via Vulkan en Yingmao, funciona en GPUs integradas y dedicadas (RTX, AMD, Intel con Vulkan). No se cita soporte de A100/H100 favorecido ni requisito de CUDA.
- Despliegue: motor Yingmao en modo servidor con API OpenAI-compatible; no hay datos de soporte en vLLM, llama.cpp ni TGI, al ser un formato `.mur` propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de informacion de modelos comparables en la informacion proporcionada. Como referencia estructural, el tamano (155,8M) lo situa en la categoria de modelos pequenos tipo GPT-2 pequeño o Pythia-160M, pero no hay datos que permitan comparar rendimiento, y los idiomas y arquitecturas difieren (Pythia y GPT-2 son en ingles y transformer puro; Kotik Mur es en ruso y con atencion hibrida).

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmark |
|---|---|---|---|---|---|
| Kotik Mur-150M | 155,8M | 1024 (131k chunked) | Kotik Mur K1 | .mur | no disponible |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Tamano pequeno (155,8M parametros): la calidad de generacion y el conocimiento factual seran limitados; se espera alucinacion frecuente en preguntas factuales complejas.
- Contexto nominal de solo 1024 tokens; la extension via chunked prefill no equivale a un contexto entrenado, por lo que el rendimiento en ventanas largas no esta garantizado.
- Unico idioma: ruso. No hay soporte declarado de castellano ni otros idiomas.
- Licencia restrictiva: Kotik Mur Model License K1, basada en la estructura de Apache 2.0 pero no equivalente. Uso comercial gratuito solo hasta 500 000 RUB/mes de ingresos; por encima aplica una escala del 1/2/3/4 % (minimo 5 000 RUB/mes), con obligacion de marcado "basado en Kotik Mur" y copyleft de condiciones para derivados. No es MIT ni Apache 2.0, puede requerir revision legal antes de produccion.
- Formato de pesos propietario `.mur` (MurPack v1) y motor Yingmao propio: no hay soporte en el ecosistema mainstream (llama.cpp, vLLM, TGI), lo que puede complicar la integracion en infraestructuras existentes.
- Tokenizador y token especiales propios (Mur-BPE 64k): la interoperabilidad con herramientas desarrolladas para otros tokenizadores no esta garantizada.
- Modelo muy reciente (publicado el 1 de enero de 2027) con 0 descargas y 0 likes: no existe evidencia de la comunidad sobre su comportamiento en produccion.
- Ausencia de benchmarks: no hay manera de verificar sus capacidades frente a alternativas.
- Sesgos no documentados: la model card no menciona analisis de sesgos; al estar entrenado en un corpus ruso propio, reflejara sesgos presentes en ese corpus.
- Desarrollado con participacion de un asistente de IA (indicado en la model card): conviene revisar el codigo y los datos por si hubiera contaminacion o errores.

## Enlaces
- Hugging Face: https://huggingface.co/Librenox/Kotik-Mur-150M
- Repositorio de arquitectura y codigo: https://github.com/Librenox/Kotik-Mur
- Motor de inferencia Yingmao: https://github.com/Librenox/Yingmao
- Aplicacion Android Yingmao Mobile: https://github.com/Librenox/Yingmao-Mobile
- Canal de Telegram: https://t.me/Librenox
- Licencia: https://github.com/Librenox/Kotik-Mur/blob/main/LICENSE-MODELS.md
