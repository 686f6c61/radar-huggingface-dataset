# mailroomdevelopers-del/LFM3-1.7B-Looped

## Resumen

LFM3-1.7B-Looped es una variante del modelo LiquidAI/LFM3-1.7B-Base, publicada por el usuario mailroomdevelopers-del (con referencias internas a "vaultpls" en la model card), en la que se ejecutan dos veces las capas 8 a 11 mediante una tecnica de bucle de profundidad sin entrenamiento. No se anaden parametros nuevos ni se realiza fine-tuning: se duplica un bloque de cuatro capas, se renumera el resto y se aplica un amortiguamiento de 0,5 en las post-normas para que cada pasada contribuya medio paso residual. El resultado es un transformer hibrido de 28 capas y 1.972.198.656 parametros reales (frente a los 1,73B del modelo base), que genera con una KV cache estandar y funciona en llama.cpp.

La relevancia de esta ficha no esta en el rendimiento bruto, sino en el metodo: demuestra que un bucle de profundidad amortiguado aplicado a un checkpoint ya entrenado mejora de forma medible tareas de razonamiento (por ejemplo, +8,4 puntos porcentuales en ARC-Easy 5-shot con n=1000 y p=2,4e-9) a costa de un 11% de velocidad de decodificacion y un 14% mas de tamano de fichero. Es un experimento reproducible y de interes para investigadores que estudian tecnicas de computo recurrente en inferencia.

Arquitectura hibrida shortconv/attention con 2048 dimensiones ocultas, 7680 en la FFN y atencion de ventana deslizante cada cuarta capa. El contexto nativo del modelo base no se especifica en la informacion disponible, aunque los ejemplos de despliegue usan `-c 131072` en llama.cpp. La licencia heredada es la LFM Open License v1.0, con uso comercial limitado por el umbral de ingresos de la seccion 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido shortconv/attention, 28 capas tras el bucle (24 en el base), 2048 hidden, 7680 FFN, atencion de ventana deslizante cada 4 capas |
| Parametros totales | 1.972.198.656 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de despliegue usan 131072 tokens |
| Tipos de cuantizacion | GGUF Q8_0 publicado (2,10 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (lfm1.0), heredada del modelo base |
| Formato de pesos | safetensors (transformers con `trust_remote_code`), GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base, un transformer hibrido de 24 capas que combina convoluciones cortas (shortconv) con atencion, con 2048 dimensiones ocultas, 7680 en la capa feed-forward y atencion de ventana deslizante en cada cuarta capa. La modificacion consiste en duplicar una vez las capas 8 a 11 (que pasan a ser las nuevas capas 12 a 15), multiplicar por 0,5 los tensores `post_attention_norm.weight` y `post_ffw_norm.weight` tanto en las originales como en las copias, y renumerar todas las capas posteriores, de modo que `block_count` pasa de 24 a 28.

El bucle implementa el punto fijo amortiguado h ← h + 0,5 · (G(h) − h) aplicado dos veces, donde G es el bloque de cuatro capas. El amortiguamiento se coloca en las post-normas porque estas se aplican a la salida de la rama antes de la suma residual, tanto en el codigo de HF como en `lfm3.cpp` de llama.cpp; escalar `o_proj` o `w2` en su lugar quedaria dividido por la RMSNorm siguiente. El autor verifica que la implementacion es exacta: max|Δlogit| = 0,0 frente a un wrapper de referencia en tiempo de ejecucion y factor 0,5 en cada tensor escalado del GGUF. No hay gradientes, ni parametros nuevos, ni datos de calibracion, ni fusion de pesos: es puramente una reconfiguracion en tiempo de inferencia. El metodo esta inspirado en el paper arXiv 2605.23872 sobre looping sin entrenamiento y sub-pasos amortiguados.

## Capacidades

- Generacion de texto autoregresiva en 16 idiomas (ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple, con mejoras medidas frente al base en ARC-Easy, ARC-Challenge, HellaSwag y WinoGrande.
- Modelado de lenguaje general con menor perplejidad que el base en wikitext (24,73 → 23,62 en HF; 18,29 → 17,87 en llama.cpp Q8).
- Plantilla de chat con traza de razonamiento (etiquetas think) que se emite en `reasoning_content`; se puede desactivar con `chat_template_kwargs: {"enable_thinking": false}`.
- Compatible con decodificacion especulativa mediante un drafter DSpark separado (vaultpls/LFM3-1.7B-DSpark-loop-taps, 344 MB GGUF, ~316M parametros, tamano de bloque 8).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- No es un modelo instruction-tuned; es un checkpoint base.

## Casos de uso

- Investigacion sobre computo recurrente en inferencia: el modelo sirve como banco de pruebas controlado para medir el efecto de bucles de profundidad amortiguados sobre un checkpoint fijo, con resultados pareados y significancia estadistica ya publicados.
- Evaluacion de tecnicas de decodificacion especulativa: el drafter DSpark asociado permite medir ganancias de throughput en distintos regimenes (prosa +45%, JSON +112%, aritmetica +95% en RTX 4070 con Q8_0 y contexto de 16k), util para estudiar el equilibrio entre aceptacion del drafter y coste agregado.
- Generacion de JSON estructurado en pipelines: el modo especulativo con DSpark alcanza +112% de velocidad en JSON y ~66% de aceptacion de borradores, lo que lo hace adecuado para servicios que emiten respuestas estructuradas de forma masiva.
- Despliegue en hardware de consumo: con 2,10 GB en Q8_0 y `-ngl 99`, cabe en GPUs consumer como la RTX 4070, lo que permite prototipar asistentes locales multilingues sin infraestructura dedicada.
- Tareas de razonamiento de sentido comun en multiples idiomas: al cubrir 16 idiomas y mejorar en WinoGrande y ARC, puede emplearse en clasificacion y respuesta a preguntas en entornos multilingues con requisitos de latencia moderados.
- Reproduccion de resultados y benchmarking reproducible: el autor documenta resultados negativos y positivos con tamanos de muestra y p-valores, de modo que el modelo es util como referencia para validar implementaciones de llama.cpp o de transformers con `trust_remote_code`.
- Base para experimentos de ajuste posterior: al ser un checkpoint base con licencia heredada, puede servir de punto de partida para fine-tuning propio antes de evaluar si el bucle aporta ventajas tras el ajuste.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo | Delta |
|---|---|---|---|
| ARC-Easy 5-shot (n=1000) | 60,8 | 69,2 | +8,4 pp, p=2,4e-9 |
| ARC-Challenge 5-shot (n=1000) | 30,0 | 34,1 | +4,1 pp |
| HellaSwag 0-shot (n=10042) | 53,6 | 54,3 | +0,7 pp, p=0,006 |
| WinoGrande 0-shot (n=1267) | 54,7 | 57,4 | +2,7 pp, p=0,014 |
| ARC-Easy 0-shot (n=2376) | 38,5 | 41,0 | +2,5 pp, p=0,0001 |
| ARC-Challenge 0-shot (n=1172) | 26,1 | 27,7 | +1,6 pp, p=0,073 |
| PIQA 0-shot (n=1838) | 60,3 | 60,6 | +0,3 pp (no significativo) |
| BoolQ 0-shot (n=3270) | 75,4 | 74,8 | −0,6 pp (no significativo) |
| wikitext PPL (HF) | 24,73 | 23,62 | −4,5% |
| wikitext PPL (llama.cpp Q8) | 18,29 | 17,87 | −2,3% |

Rendimiento en RTX 4070, Q8_0, `-ngl 99`, llama-bench aislado: pp512 18184 → 16699 t/s; tg128 160,31 → 142,55 t/s. Con el drafter DSpark en modo especulativo (Q8_0, un solo flujo, greedy, contexto de 16k, generaciones de 160 tokens, linea base ~183 t/s): prosa +45%, JSON estructurado +112% (+172% con n-max 6) y aritmetica +95%. Aceptacion del borrador ~34% en prosa y ~66% en JSON.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,10 GB para el fichero GGUF Q8_0; el modelo completo en bfloat16 ronda los 3,9 GB de pesos (1,97B parametros × 2 bytes), mas overhead de KV cache.
- GPU recomendadas: RTX 4070 (medida por el autor), asi como cualquier GPU consumer con al menos 4-6 GB de VRAM para Q8_0; A100 o H100 no son necesarias para este tamano, aunque pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM en Q8_0; en CPU pura tambien es viable por el reducido tamano.
- Opciones de despliegue: llama.cpp (requiere la arquitectura LFM3, master ≥ `1014775c8`, con `-fa on` y `--jinja` para la plantilla de chat) y transformers con `trust_remote_code=True` (carpeta `hf/` con `modeling_lfm3.py`, `configuration_lfm3.py` y `lfm3_conv.py`). vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: en RTX 4070, Q8_0, pp512 de 16699 t/s y tg128 de 142,55 t/s sin drafter; con DSpark en un solo flujo y contexto de 16k, la linea base ronda los 183 t/s y las ganancias llegan a +45% en prosa y +112% en JSON. Con `--parallel 8` y KV cache unificada, el drafter cuesta un ~26% de throughput agregado, por lo que se recomienda solo en un flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Looped | 1,97B | No disponible (ejemplos a 131072) | ARC-Easy 5-shot 69,2; HellaSwag 0-shot 54,3; wikitext PPL 23,62 (HF) | LFM Open License v1.0 | Hugging Face, GGUF Q8_0 |
| LiquidAI/LFM3-1.7B-Base | 1,73B | No disponible | ARC-Easy 5-shot 60,8; HellaSwag 0-shot 53,6; wikitext PPL 24,73 (HF) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base (Q8_0 en llama.cpp) | 1,73B | No disponible | wikitext PPL 18,29 | LFM Open License v1.0 | Hugging Face, GGUF |
| DSpark drafter (vaultpls/LFM3-1.7B-DSpark-loop-taps) | ~316M | No aplica (borrador) | Aceptacion ~34% prosa, ~66% JSON | Apache-2.0 | Hugging Face, GGUF 344 MB |

No se dispone de comparaciones con modelos de otros fabricantes del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: con la plantilla de chat emite una traza de razonamiento (etiquetas think) en `reasoning_content` y devuelve `content` vacio si `max_tokens` es demasiado bajo. Para texto plano conviene usar `/v1/completions` o desactivar el pensamiento con `chat_template_kwargs: {"enable_thinking": false}`.
- Las ganancias dependen de la configuracion: +8,4 pp en ARC-Easy a 5-shot frente a +2,5 pp a 0-shot. No se ejecutaron los ajustes canonicos de 25-shot en ARC ni 10-shot en HellaSwag, por lo que la comparabilidad con la literatura es limitada.
- El resultado corresponde a un unico modelo, una unica ventana de capas y una unica familia de arquitectura. Los bucles en capas tardias degradan el modelo; no se debe mover la ventana al ultimo cuarto sin volver a medir.
- Coste: ~11% mas lento en decodificacion y ~14% mas de tamano de fichero respecto al base.
- El drafter DSpark no es bit-identico en modo greedy respecto a la ejecucion sin drafter, por lo que debe desactivarse para benchmarking reproducible; ademas penaliza el throughput agregado en modo paralelo.
- No se aplico ningun ajuste de seguridad mas alla del que traiga el modelo base, por lo que persisten los sesgos y el riesgo de alucinacion del checkpoint original.
- Licencia LFM Open License v1.0: el uso comercial esta limitado por el umbral de ingresos de la seccion 5. Los ficheros modificados se listan en `NOTICE`. El autor declara no estar afiliado ni respaldado por Liquid AI.
- Idiomas: aunque se declaran 16, no se aportan evaluaciones por idioma; el rendimiento fuera del ingles no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mailroomdevelopers-del/LFM3-1.7B-Looped
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Drafter DSpark: https://huggingface.co/vaultpls/LFM3-1.7B-DSpark-loop-taps
- Paper de referencia del metodo (looping sin entrenamiento y sub-pasos amortiguados): arXiv 2605.23872
