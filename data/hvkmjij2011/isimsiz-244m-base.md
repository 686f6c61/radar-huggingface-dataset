# hvkmjij2011/isimsiz-244m-base

## Resumen

isimsiz-244m-base es un modelo de lenguaje GPT-2 de tipo decoder-only entrenado desde cero en turco por el usuario hvkmjij2011. Con 244,7 millones de parametros, 24 capas, dimension oculta de 864 y 12 cabezas de atencion, se ha preentrenado exclusivamente sobre un volcado de Wikipedia en turco (abril de 2026, en formato Markdown) y no ha recibido ajuste fino para seguimiento de instrucciones ni para conversacion: es un modelo base de continuacion de texto.

La relevancia de este modelo radica en su caracter de modelo base pequeno, reproducible y con licencia CC0-1.0, util como punto de partida para experimentos de ajuste fino en turco o como referencia de entrenamiento de bajo coste (dos NVIDIA T4 en Kaggle). Su tokenizador Unigram sin perdidas, con 32.000 entradas y fallback a bytes, garantiza que `decode(encode(x))` recupere el texto original tras normalizacion NFKC.

No obstante, conviene ser claro sobre su alcance: con 196,4 millones de tokens de entrenamiento (muy por debajo de la cantidad Chinchilla-optimal para este tamano), un unico dominio de datos y sin alineacion, el modelo produce turco fluido pero poco fiable en cuanto a hechos, y carece de capacidades de codigo, matematicas o conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only, transformer) |
| Parametros totales | 244.679.616 (244,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; compatible con cuantizacion estandar de transformers/GGUF no documentada) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (fp32, ~978 MB) |
| Capas / dimension oculta / cabezas | 24 / 864 / 12 |
| Vocabulario | 32.000 (Unigram, byte-fallback) |
| Ratio tokens/palabra | ~1,6 en turco |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica de solo decodificador, con 24 capas, dimension oculta de 864, 12 cabezas de atencion y una ventana de contexto de 2048 tokens. El tokenizador es un Unigram estilo SentencePiece/Llama con 31.744 piezas aprendidas mas 256 tokens de byte (`<0x00>` a `<0xFF>`), normalizacion NFKC, conversion CRLF a LF y prefijo dummy `▁` al inicio de cada texto. Los tokens especiales son `<s>`=0, `<pad>`=1, `</s>`=2, `<unk>`=3 y `<mask>`=4, y la semilla de entrenamiento del tokenizador es fija (los bytes UTF-8 de la palabra "isimsiz"), lo que hace reproducible el `tokenizer.json`. Cada documento se empaqueta como `<s> ... </s>`.

El entrenamiento se realizo en Kaggle con 2 NVIDIA T4 en modo DDP, precision mixta fp16 con GradScaler y gradient checkpointing, usando AdamW (beta 0,9/0,95, weight decay 0,1), gradiente clipping de 1,0 y una tasa de aprendizaje de 3e-4 con warmup del 3 % y decaimiento coseno hasta el 10 %. El batch global fue de 128 secuencias de 2048 tokens, es decir, 262.144 tokens por paso. Se planificaron 3 epocas (2.247 pasos) pero el entrenamiento se detuvo en el paso 1.900 (~2,5 epocas), publicando el checkpoint con menor perdida de validacion; la sesion se dividio en dos, reanudando desde un checkpoint en el paso 950.

Los datos provienen del dataset `hvkmjij2011/WikiPedia-TR-Nisan-2026-markdowned`: 509.394 documentos y 196,4 millones de tokens de entrenamiento (3,85 caracteres/token), con una division de validacion del 1,5 % a nivel de documento (7.757 documentos, 3,0 millones de tokens). No se aplico RLHF, DPO ni ninguna forma de alineacion; tampoco hay innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en turco por continuacion de prefijo (modelo base, sin formato de instrucciones).
- Produccion de texto con estructura Markdown cuando se le da un titulo o encabezado (`# Titulo`, `## Subtitulo`), ya que el corpus de entrenamiento esta en Markdown.
- Recuperacion exacta de texto mediante el tokenizador Unigram sin perdidas (espacios, saltos de linea y caracteres raros se preservan tras NFKC).
- Fallback a bytes para caracteres fuera del vocabulario, lo que evita practicamente la aparicion de `<unk>`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada al turco; no se ha entrenado en otros idiomas.
- No dispone de ajuste para chat ni de alineacion de seguridad.

## Casos de uso

- Experimentacion academica con modelos base pequenos: sirve como punto de partida reproducible (tokenizador con semilla fija, dataset publico, hiperparametros documentados) para estudiar el efecto del tamano de datos o del numero de epocas en turco.
- Ajuste fino supervisado (SFT) para tareas turcas concretas: al ser un modelo base de 244 M con licencia CC0, se puede adaptar a clasificacion, resumen o generacion de titulos con presupuestos de computo muy bajos, por ejemplo en una unica GPU consumer.
- Generacion de borradores de texto enciclopedico en turco: dado un encabezado Markdown, el modelo continua con prosa de estilo Wikipedia; util como generador de borradores que un humano revisa y corrige.
- Pruebas de infraestructura de despliegue: su tamano (978 MB en fp32) permite validar pipelines de transformers, text-generation-inference o endpoints compatibles en entornos de desarrollo sin coste elevado.
- Investigacion sobre tokenizacion turca: el tokenizador Unigram con fallback a bytes y ratio de ~1,6 tokens/palabra es un objeto de estudio util para comparar eficiencia de tokenizacion en lenguas aglutinantes.
- Educacion y docencia: ejemplo completo y documentado de entrenamiento desde cero de un GPT-2 en dos T4, con curvas de perdida publicadas, adecuado para ensenar el ciclo completo de preentrenamiento.
- Generacion de texto de relleno o datos sinteticos de baja exigencia factual: por ejemplo, aumentar corpus de turco para tareas de formato o estilo donde no importa la veracidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB de pesos mas overhead de activaciones y cache KV; en fp16, unos 500 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se entreno en 2 NVIDIA T4 y se infiere sin problema en T4, A100, H100 o GPUs consumer.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama tras conversion a GGUF (no documentada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Notas |
|---|---|---|---|---|---|
| isimsiz-244m-base | 244,7 M | 2048 | Turco | CC0-1.0 | Base, solo Wikipedia TR, sin benchmarks publicados |
| GPT-2 small (OpenAI) | 124 M | 1024 | Ingles | MIT | Base multilingue limitado, referencia historica |
| GPT-2 medium (OpenAI) | 355 M | 1024 | Ingles | MIT | Base, mayor tamano, sin turco especifico |
| Modelos turcos tipo BERTurk / ConvBERTurk | ~110-140 M | 512 | Turco | varias | Encoders para comprension, no generacion |

La comparativa es aproximada: no hay benchmarks publicados de isimsiz-244m-base que permitan una comparacion cuantitativa con GPT-2 o con modelos turcos como BERTurk. La principal diferencia cualitativa es su especializacion en turco y su licencia CC0, frente a la licencia MIT de GPT-2 y las licencias variables de los modelos turcos de la comunidad.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: el propio autor advierte que fechas, nombres y definiciones tecnicas suelen ser inventados; no debe usarse en tareas que requieran veracidad.
- Entrenamiento insuficiente: 196,4 millones de tokens estan muy por debajo de la cantidad Chinchilla-optimal (~5.000 millones para 244 M de parametros), y los datos se repitieron unas 2,5 veces.
- Dominio unico: solo Wikipedia en turco; el modelo es debil en conversacion cotidiana, codigo, matematicas y eventos actuales.
- Sin alineacion: no hay ajuste de instrucciones, formato de chat ni salvaguardas de seguridad; puede generar contenido sesgado o inapropiado heredado de Wikipedia.
- Repeticiones: pueden aparecer bucles de texto; se mitigan con `repetition_penalty` y `top_k`.
- Contexto limitado a 2048 tokens y solo turco; no hay soporte multilingue.
- Licencia CC0-1.0: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre el modelo ni sobre los datos subyacentes.
- El modelo se detuvo antes de completar el plan de entrenamiento (paso 1.900 de 2.247) y se entreno en dos sesiones, lo que puede afectar a la estabilidad de la convergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hvkmjij2011/isimsiz-244m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/hvkmjij2011/WikiPedia-TR-Nisan-2026-markdowned
- Perfil del autor: https://huggingface.co/hvkmjij2011
