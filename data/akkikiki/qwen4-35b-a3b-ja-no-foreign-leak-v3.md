# akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3

## Resumen

Qwen4-35B-A3B-ja-no-foreign-leak-v3 es una edición de pesos (weight edit) sin entrenamiento del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario akkikiki. El objetivo es corregir un defecto concreto del modelo base: cuando responde en japonés, tiende a colar caracteres y palabras en chino a mitad de frase. Según la model card, el 54,2% de las respuestas en japonés del modelo base contienen algún fragmento chino según un juez LLM, y el 38,9% incluyen caracteres Han que no existen en japonés (fuera de JIS X 0213).

La intervención modifica únicamente la capa de salida (`lm_head`) y una capa de atención tardía, sin fine-tuning ni cambios en el comportamiento en chino o inglés. El modelo se carga y ejecuta exactamente igual que el base, por lo que es un drop-in replacement. La revisión v3 reduce el chino residual al 9,2% (BF16) manteniendo la precisión factual en el 86,5%, y conserva intactas las respuestas en chino (100% en prompts chinos) y el inglés (cambio de NLL de +0,000).

El modelo conserva la arquitectura MoE y las capacidades multimodales del base (pipeline image-text-to-text), con licencia Apache 2.0 y pesos en safetensors. Su relevancia es práctica: ofrece una vía de bajo coste para desplegar Qwen4 en productos dirigidos al mercado japonés sin reentrenar ni degradar el multilingüismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda la de Qwen4-35B-A3B; familia qwen4_moe) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, dato real de safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal) y FP8 (repo separado: Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3) |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. Sobre esa base no se realiza ningún entrenamiento: la modificación es una edición directa de pesos (weight editing / steering) que afecta a la matriz de salida `lm_head` y a una capa de atención tardía. El propósito es desplazar la distribución de logits para penalizar tokens chinos que el modelo base emitía al generar japonés, sin tocar el resto de la red.

No hay datos públicos sobre el volumen o composición del dataset de preentrenamiento del base, ni sobre si hubo RLHF o DPO. La innovación técnica de esta ficha es precisamente el método training-free: permite corregir un sesgo de idioma con un coste de cómputo mínimo y sin los riesgos de un SFT (el baseline LoRA SFT citado en la model card sufre bucles degenerativos en el 15% de las respuestas y deja bloques think sin cerrar en la mitad de los casos). La edición v3 añade además una segunda capa de atención para reducir el chino escrito con caracteres compartidos (por ejemplo, 的 usado como の).

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think), con esfuerzo de razonamiento configurable (los benchmarks usan "thinking effort low").
- Entrada multimodal imagen-texto (pipeline image-text-to-text), heredada del base.
- Comprension y generacion en japones, chino e ingles.
- Respuestas en chino correctas y preservadas: 100% de prompts chinos respondidos en chino en la revision v3 (BF16).
- Traduccion al chino, citas, nombres y cadenas de codigo en chino mantenidos correctamente en el 75,9% de los casos (frente al 65,7% del base).
- Capacidad de seguir instrucciones de idioma cruzadas: prompts en ingles con la instruccion "answer in Japanese" generan respuestas en japones con solo un 19,1% de contaminacion china (frente al 68,4% del base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modo thinking permite cadenas de razonamiento.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno en japones sin insertar terminos chinos, lo que evita respuestas incoherentes para usuarios nipones y reduce la necesidad de post-procesado o filtros.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes y fichas de producto donde la mezcla de kanji simplificados chinos resultaba inaceptable para revision humana.
- Localizacion de productos para el mercado japones: traduccion de documentacion y UI desde ingles o chino al japones, aprovechando que el modelo conserva la precision en chino cuando la tarea lo requiere (citas, nombres propios, cadenas de codigo).
- Asistentes multimodales: al heredar la entrada imagen-texto, puede describir imagenes o extraer texto de capturas y responder en japones limpio, util en apps de accesibilidad o soporte tecnico.
- Procesamiento de documentacion tecnica mixta ja/zh/en: equipos que trabajan con material en los tres idiomas pueden usar un unico modelo sin cambiar de checkpoint por idioma.
- Investigacion sobre edicion de pesos y steering: sirve como caso de estudio reproducible de correccion de sesgos de idioma sin fine-tuning, con metricas detalladas de NLL y tasas de contaminacion.
- Despliegue en infraestructura existente de Qwen4: al cargarse igual que el base, se puede sustituir el checkpoint en pipelines ya montados (transformers, endpoints compatibles) sin cambios de codigo.

## Benchmarks y rendimiento

Resultados del harness del autor: temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, thinking effort low, semillas 7 y 8. Comparativa BF16 del base frente a v3:

| Metrica | Qwen4-35B-A3B (BF16) | v3 (BF16) |
|---|---|---|
| Respuestas en japones con algun chino (juez LLM), 100 preguntas x 2 | 54,2% | 9,2% |
| Respuestas con caracteres chinos no JIS | 38,9% | 1,1% |
| Solo chino con caracteres compartidos (sin caracteres no JIS) | 16,8% | 8,1% |
| Precision factual en las 100 preguntas | 88,0% | 86,5% |
| Prompts chinos respondidos en chino | 97,5% / 99,4% | 100,0% / 100,0% |
| Chino intencionado correcto (54 prompts x 2) | 65,7% | 75,9% |
| Cambio de NLL en ingles vs modelo sin editar | — | +0,000 |
| Cambio de NLL en japones vs modelo sin editar | — | +0,021 |
| Etiqueta think cerrada / termina en 1.024 tokens / degenerado | 93,5% / 86,0% / 1,5% | 92,5% / 85,5% / 1,0% |

En prompts held-out (no usados para construir la edicion), v3 BF16 baja la contaminacion china al 11,6% en entidades japonesas nuevas, 21,6% en tareas generales y 19,1% en prompts en ingles con instruccion de responder en japones (frente a 44,2%, 76,8% y 68,4% del base). En FP8, v3 alcanza 11,5% y 22,9% en los dos primeros conjuntos. El baseline LoRA SFT logra menor contaminacion (2,0%) pero con una caida brutal de precision factual (39,5%) y un 15% de respuestas degeneradas.

## Requisitos de hardware

- VRAM estimada: en BF16, ~113,7 GB de pesos (tamano del repo), lo que exige al menos 2 GPU de 80 GB o una configuracion multi-GPU; en FP8, aproximadamente la mitad (~57 GB), cabe en una H100 80 GB o A100 80 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, o varias RTX 4090 (24 GB) en tensor parallelism para BF16.
- Consumer GPU: no cabe en una sola GPU de consumo en BF16 ni FP8; requeriria cuantizacion adicional (no publicada en la informacion disponible) o reparto multi-GPU.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion, aunque al ser un checkpoint transformers estandar deberian ser adaptables.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Contaminacion china en japones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~56,8B | no disponible | 54,2% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-ja-no-foreign-leak-v3 | ~56,8B | no disponible | 9,2% | Apache 2.0 | Hugging Face |
| Variante LoRA SFT solo japones (citada en la model card) | ~56,8B | no disponible | 2,0% | no disponible | publica segun el autor |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3 | ~56,8B | no disponible | 9,9% | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo base porque la informacion proporcionada no incluye otros modelos de la misma categoria con los que contrastar.

## Limitaciones y advertencias

- La edicion no elimina por completo la contaminacion: queda un 9,2% de respuestas con algun chino (BF16) y un 21,6% en tareas generales held-out, por lo que en produccion conviene mantener validacion o filtros.
- El NLL en japones sube ligeramente (+0,021) respecto al base, lo que puede traducirse en una fluidez marginalmente menor en japones limpio.
- La contaminacion con palabras en otros idiomas (ingles 46,0% en preguntas japonesas) sigue siendo alta y no es el objetivo de esta edicion.
- El baseline SFT consigue menos chino residual pero con graves problemas de degeneracion y perdida de precision; el enfoque training-free es un compromiso, no una solucion perfecta.
- Los benchmarks usan un unico juez LLM (DeepSeek V4.1 Flash 1017) y un harness concreto; los resultados pueden no replicarse con otras temperaturas, longitudes o sistemas de evaluacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en dominios no evaluados.
- El modelo solo declara soporte de ja, zh y en; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una edicion de pesos sobre el base, hereda los sesgos y limitaciones del modelo original.
- La revision v3 modifica una capa de atencion adicional; no se detalla el impacto en tareas multimodales (vision), que no aparecen en los benchmarks.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
