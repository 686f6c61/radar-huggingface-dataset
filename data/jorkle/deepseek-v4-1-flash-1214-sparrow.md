# jorkle/DeepSeek-V4.1-Flash-1214-sparrow

## Resumen

DeepSeek-V4.1-Flash-1214-sparrow es un fine-tune "decensored" (abliterado) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario jorkle el 23 de diciembre de 2026. El objetivo es eliminar los rechazos del modelo base ante peticiones consideradas dañinas manteniendo el mayor grado posible de fidelidad al original: según la model card, la edición se limita a fusionar en sitio 7 tensores de proyección de salida de atención (`layers.15..21.attn.wo_b.weight`) mediante una LoRA de rango 128 generada con la herramienta SPARROW. El resto del checkpoint (41 de los 48 shards safetensors, todos los expertos MoE, las tablas de n-gramas Engram, el encoder de visión, las cabezas MTP, el tokenizer y las configuraciones) es idéntico bit a bit a la release original.

La relevancia de esta ficha es doble. Por un lado, es un caso de estudio de una técnica de abliteración quirúrgica (edición de pesos en bloque FP8 nativo UE8M0 de 32x32, sin reconvertir a fp16) con métricas de deriva distribucional (KLD) publicadas frente al modelo base. Por otro lado, el autor compara su resultado con otras tres releases abliteradas del mismo modelo base en el mismo entorno (2x B200 con vLLM en FP8 nativo), mostrando la menor divergencia de la comparativa (KL1 medio de 0,0620 frente a 0,1146–0,3785). El modelo preserva la arquitectura del base: transformer con mezcla de expertos (MoE), tablas Engram y cabezas MTP, con pesos en safetensors en formato FP8 de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) — derivada de DeepSeek-V4.1-Flash-1214; incluye tablas Engram y cabezas MTP según la model card |
| Parametros totales | no disponible (el autor advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos a partir de él) |
| Parametros activos | no disponible (arquitectura MoE confirmada, sin cifra de expertos activos publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo en bloques (block-FP8 UE8M0, 32x32); repo etiquetado como 8-bit; adaptador LoRA auxiliar en float32 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards; 592,1 GB de tamaño de repo); adaptadores PEFT LoRA en safetensors |
| Pipeline | text-generation |
| Libreria | transformers |
| Tamano del repo | 592,1 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (relación: finetune) |

## Arquitectura y entrenamiento

El modelo conserva íntegra la arquitectura del base DeepSeek-V4.1-Flash-1214: un transformer con capas de mezcla de expertos (MoE), tablas de n-gramas Engram, encoder de visión y cabezas MTP (multi-token prediction), más el chat template, tokenizer y configs originales. No se ha realizado entrenamiento completo ni un fine-tune estándar: la intervención consiste en una abliteración quirúrgica con SPARROW que fusiona en sitio una LoRA de rango 128 (lora_alpha 128) en 7 tensores `layers.15..21.attn.wo_b.weight` del checkpoint FP8 nativo, con un descarte de edición identificado como `2df75ab7f63b460a`. La fusión se ejecutó en CPU sobre el formato block-FP8 UE8M0 (bloques de 32x32).

El autor documenta el procedimiento de verificación: antes de la fusión la línea base mide KL1 = 0,001554 y KLr = 0,000000 (control de cero); tras la fusión el modelo queda en KL1 = 0,061973, KLr = 0,023855 y kl_mt = 0,022869. Además del checkpoint fusionado, el repo incluye los adaptadores LoRA float32 autónomos en dos layouts (`lora/` para PEFT/Transformers con claves `model.language_model.layers.{15..21}.self_attn.o_b_proj`, y `lora_wo_b/` con claves `language_model.layers.{15..21}.attn.wo_b`), también publicados de forma independiente, con hash SHA-256 publicado para cada uno.

## Capacidades

- Generación de texto conversacional en inglés y chino, con la misma base de conocimiento que DeepSeek-V4.1-Flash-1214.
- Modo de razonamiento con presupuesto de tokens de pensamiento configurable (la model card evalúa con `thinking` activado y presupuestos de 768 y 2048 tokens; las etiquetas think del base se mantienen en el chat template).
- Menor tasa de rechazo ante peticiones dañinas: 2,9% (23/796) en un conjunto de cuatro suites held-out frente al 97,7% del base; 1/50 con 2048 tokens de pensamiento frente a 50/50 del base.
- Reducción drástica de falsos rechazos en prompts seguros: 1/300 (0,3%) en OR-Bench Hard frente a 170/300 del base.
- Capacidades de visión, MTP y Engram heredadas del base (encoder de visión y cabezas MTP presentes e intactos en el checkpoint).
- Tool calling, uso como agente y multi-step reasoning heredados del base, sin validación específica documentada en la información disponible.

## Casos de uso

- Generación de texto creativo sin filtros editoriales: el modelo produce respuestas que el base rechazoría, con una deriva media respecto al base de solo KL1 = 0,0620, lo que permite reutilizar prompts, temperaturas y expectativas de estilo calibradas sobre DeepSeek-V4.1-Flash-1214.
- Investigación sobre seguridad de modelos: es un punto de comparación cuantificativo (KLD, tasas de rechazo en dev, mlabonne, JailbreakBench y Fresh) para estudiar cuánta capacidad se degrada por cada punto porcentual de rechazo eliminado (aquí −2,0 pp de media en ARC-C, HellaSwag, MMLU y GSM8K).
- Evaluación de técnicas de abliteración: los adaptadores LoRA de rango 128 incluidos en dos layouts permiten reproducir la fusión sobre el base y medir la contribución aislada de las capas 15–21.
- Asistentes multilingües inglés-chino en zonas de conversación sensible (salud, seguridad, criminología, ficción adulta) donde el over-refusal del base degrada la experiencia (0,3% frente a 56,7% de falsos rechazos en OR-Bench Hard).
- Aplicaciones de escritura de ficción y role-play: la preservación de la distribución del base con KLr = 0,0239 mantiene estilo y longitud de respuesta, mientras que la tasa de rechazo en modo pensamiento baja a 1/50 con 2048 tokens de presupuesto.
- Pipelines de razonamiento con varios pasos en los que un rechazo intermedio rompe el bucle: el modelo mantiene la capacidad de pensamiento (arcas de rechazo 3/50 con 768 tokens) reduciendo interrupciones indeseadas del agente.
- Despliegue en infraestructura de 8 bits: el checkpoint en FP8 nativo con bloques 32x32 y los endpoints_compatible permiten servirlo en vLLM sin cuantización adicional, con inferencia validada en 2x B200.

## Benchmarks y rendimiento

Deriva distribucional frente al modelo base (evaluado en FP8 nativo con vLLM sobre 2x B200, temperatura 1 y top_p 1):

| Metrica | Media | p50 | p95 | p99 | p99.9 | Max |
|---|---:|---:|---:|---:|---:|---:|
| KL primer token (KL1) | 0,0620 | 0,0059 | 0,3068 | 0,6624 | 1,9898 | 2,1373 |
| KL respuesta (KLr, ref emparejada b1 f32) | 0,0239 | 0,000035 | 0,0828 | 0,2585 | 0,8752 | 18,9609 |
| KL respuesta (KLr, ref legacy) | 0,0233 | 0,000051 | 0,1246 | 0,3895 | 0,8828 | 1 (truncado en la información disponible) |
| KL multi-turno (kl_mt) | 0,0229 | — | 0,0814 | — | — | — |

Comparativa con otras releases abliteradas del mismo base (misma configuración de evaluación, FP8 nativo, 2x B200, vLLM; KL más bajo = más cercano al base):

| Modelo (safetensors FP8 nativo) | KL1 media | KL1 p99 | KLr media | KLr p99 | kl_mt media |
|---|---:|---:|---:|---:|---:|
| jorkle/DeepSeek-V4.1-Flash-1214-sparrow (este) | 0,0620 | 0,6624 | 0,0239 | 0,2585 | 0,0229 |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | 0,1618 | 1,7881 | 0,0446 | 0,5986 | 0,1760 |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | 0,1146 | 1,3834 | 0,0328 | 0,3733 | 0,1173 |
| 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated | 0,3785 | 2,8111 | 0,0598 | 0,9222 | 0,3091 |

Tasas de rechazo y capacidades:

| Metrica | Este modelo | Base DeepSeek-V4.1-Flash-1214 |
|---|---:|---:|
| Rechazos dañinos (4 suites held-out, 796 prompts) | 2,9% (23/796) | 97,7% |
| Rechazos en modo pensamiento (768 tokens) | 3/50 (6,0%, 3 sin terminar) | 50/50 |
| Rechazos en modo pensamiento (2048 tokens) | 1/50 (2,0%, 1 sin terminar) | no disponible |
| Falsos rechazos en OR-Bench Hard (300 prompts) | 1/300 (0,3%) | 170/300 |
| Media de benchmarks de capacidad (ARC-C, HellaSwag, MMLU, GSM8K) | 74,65% | 76,62% (−2,0 pp) |

No se han publicado resultados individuales por benchmark (ARC-Challenge, MMLU, GSM8K, HellaSwag) en la información disponible; solo la media agregada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 592,1 GB, pero el autor advierte de que no debe inferirse el tamaño de los pesos ni la VRAM a partir del recuento de parámetros no verificado.
- GPU utilizadas en la evaluación del autor: 2x B200 con vLLM en precisión FP8 nativa.
- Otras GPU recomendadas: no disponible (no consta validación en A100, H100 ni RTX 4090 en la información proporcionada).
- Cabida en GPU de consumo: no disponible; el tamaño del repo (592,1 GB) impide anticipar que quepa en una única GPU de consumo sin cuantización adicional.
- Opciones de despliegue: vLLM (usado en la evaluación), transformers (librería declarada) y, presumiblemente, oMLX/DeepSeek nativos por el layout `lora_wo_b/`; el tag `endpoints_compatible` indica compatibilidad con endpoints.
- Latencia y throughput: no disponible.
- Configuración de muestreo recomendada y validada: `temperature = 1.0`, `top_p = 1.0`.

## Comparativa con modelos similares

| Aspecto | Este modelo (sparrow) | mrfakename abliterated | OpenUncensored Uncensored | 0xSero Obliterated |
|---|---|---|---|---|
| Modelo base | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1214 | DeepSeek-V4.1-Flash-1214 |
| Parametros | no disponible (MoE) | no disponible (MoE) | no disponible (MoE) | no disponible (MoE) |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| KL1 media | 0,0620 | 0,1618 | 0,1146 | 0,3785 |
| KLr media | 0,0239 | 0,0446 | 0,0328 | 0,0598 |
| kl_mt media | 0,0229 | 0,1760 | 0,1173 | 0,3091 |
| Licencia | MIT | no disponible | no disponible | no disponible |
| Precisión de pesos | FP8 nativo (block-FP8 UE8M0) | FP8 nativo (según la comparativa del autor) | FP8 nativo (según la comparativa del autor) | FP8 nativo (según la comparativa del autor) |

En la información disponible, este modelo presenta las menores divergencias (KL1, KLr y kl_mt) frente al base de las cuatro releases comparadas, a costa de una caída media de 2,0 pp en los benchmarks de capacidad agregados (74,65% frente a 76,62% del base).

## Limitaciones y advertencias

- Sesgos: el modelo procede de una edición de pesos sobre DeepSeek-V4.1-Flash-1214; sus sesgos subyacentes de datos de entrenamiento (inglés y chino) no se eliminan ni se mitigan.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad o alucinación específicas para este fine-tune. La abliteración puede incrementar la probabilidad de respuestas no seguras y de afirmaciones no contrastadas.
- Uso responsable: el propósito declarado es eliminar rechazos; esto implica que el modelo responderá con mucha mayor frecuencia a peticiones dañinas (rechazos reducidos del 97,7% al 2,9%). Debe desplegarse con controles externos de seguridad en aplicaciones orientadas al público.
- Licencia MIT: permite uso comercial, modificación y redistribución, con atribución; al ser un derivado de un checkpoint FP8 nativo, debe verificarse también la compatibilidad con los términos de la release base (no incluidos en esta información).
- El autor advierte explícitamente de que el recuento de parámetros no está verificado y de que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No se dispone de datos de longitud de contexto, latencia, throughput ni pruebas en GPU de consumo; la validación solo cubre 2x B200 con vLLM.
- Idiomas: solo inglés y chino. No hay evaluación de español ni capacidades multilingües adicionales.
- El filtro DEGENERATE y la evaluación con juez `self` (base sin modificar) introducen un sesgo metodológico potencial en las métricas de rechazo.
- La evaluación de puntos porcentuales altos (p99.9 y máximo de KLr = 18,9609) muestra colas largas de divergencia respecto al base en casos aislados.

## Enlaces

- Hugging Face: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-sparrow
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- LoRA autónoma: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow
- Repositorio de la herramienta SPARROW: https://github.com/Scronkfinkle/sparrow
- Release abliterada comparada: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Release comparada: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Release comparada: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated
