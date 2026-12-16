# MarkusMarrei/slovo-4b-lora

## Resumen

Slovo-4B (LoRA) es un adaptador PEFT de bajo rango (132 MB) desarrollado por MarkusMarrei que se monta sobre el modelo base Qwen/Qwen3-4B para especializarlo en 46 lenguas indígenas y regionales de la Federación Rusa, además de ruso e inglés. El problema que aborda es la baja cobertura de estas lenguas en los modelos fundacionales: el adaptador mejora de forma medible la fidelidad ortográfica en cirílico extendido y la calidad de traducción en pares no vistos durante el entrenamiento.

El adaptador se entrenó con rango r=16, alpha=32 y dropout 0,05 sobre todos los módulos lineales de atención y feed-forward, con 33.030.144 parámetros entrenables (0,8145 % del total). Al ser un adaptador LoRA, no contiene los pesos completos: requiere cargar Qwen3-4B y aplicar el delta, o bien usar las variantes ya fusionadas (FP16 o GGUF) publicadas por el mismo autor.

Su relevancia actual radica en que demuestra que un ajuste LoRA de coste reducido (2.125 pasos, una época sobre 36.000 filas, longitud máxima 512) puede multiplicar por dos la fidelidad en alfabetos cirílicos extendidos y elevar el chrF++ de 11,86 a 34,66 en un conjunto de evaluación no visto, lo que lo hace útil para proyectos de preservación lingüística y para desarrolladores que necesitan generar texto en lenguas de bajos recursos sin entrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con adaptador LoRA PEFT acoplado |
| Parametros totales | No disponible para el adaptador (33.030.144 parámetros entrenables, 0,8145 % del total del modelo base); el modelo base Qwen3-4B tiene 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó MAX_LENGTH=512) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el autor publica variantes GGUF del modelo fusionado, incluida Q4_K_M usada en la evaluación |
| Idiomas soportados | 46 lenguas: ru, tt, ba, cv, sah, ce, inh, av, lez, dar, lbe, tab, kum, krc, nog, kbd, ady, abq, os, tyv, bxr, xal, alt, kjh, chm, myv, mdf, udm, kpv, koi, krl, vep, yrk, eve, evn, gld, ckl, kpy, itl, en (más ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); el modelo fusionado se ofrece en FP16 safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B, un transformer causal de 4.000 millones de parámetros. La configuración LoRA usa r=16, lora_alpha=32, lora_dropout=0,05 y task_type CAUSAL_LM, con módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, todas las capas lineales de atención y del bloque feed-forward. Esto da 33.030.144 parámetros entrenables, un 0,8145 % del total del modelo base.

El entrenamiento consistió en 2.125 pasos, equivalentes a una época sobre 36.000 filas muestreadas con MAX_LENGTH=512. La pérdida convergió de 5,50 a 0,0446. No se detalla en la información disponible la composición exacta del dataset, el uso de RLHF o DPO, ni técnicas adicionales como decodificación especulativa o atención lineal. La model card incluye una plantilla de chat con mensaje de sistema en ruso ("Ты — полезный языковой ассистент «Слово»") y recomienda temperature=0,3 y repetition_penalty=1,1 para la generación.

## Capacidades

- Generación de texto conversacional en ruso, inglés y 44 lenguas indígenas y regionales de la Federación Rusa (tártaro, bashkir, chuvasio, sajá/yakut, checheno, ingusetio, avar, lezguino, darguin, lak, tabasaran, kumyko, karachái-balkar, nogayo, cabardino, adigué, abaza, osetio, tuvano, buriato, calmuco, altái, jakasio, mari, mordvino, udmurto, komi, carelio, vepsio, nenets, evenk, even, nanái, chukchi, koryak, itelmen, entre otras).
- Traducción y generación en pares de lenguas de bajos recursos, con mejora medida en chrF++, spBLEU y BLEU internacional.
- Fidelidad ortográfica en cirílico extendido: caracteres específicos de alfabetos no eslavos (por ejemplo, letras adicionales del tártaro, bashkir, chuvasio, sajá, etc.).
- Conversación multi-turno mediante plantilla de chat de Qwen3.
- Capacidades heredadas del modelo base Qwen3-4B: razonamiento, generación de código, matemáticas y tool calling, aunque el adaptador está orientado a texto multilingüe.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas del adaptador.

## Casos de uso

- Preservación y documentación lingüística: generar textos, proverbios y explicaciones en lenguas indígenas a partir de un prompt en ruso o inglés, aprovechando que el adaptador eleva el chrF++ de 11,86 a 34,66 en pares no vistos.
- Traducción asistida de materiales educativos: traducir contenidos escolares o administrativos del ruso a lenguas regionales (tártaro, bashkir, chuvasio, sajá) con una calidad superior a la del modelo base, según la ablación publicada.
- Atención al ciudadano multilingüe: desplegar un asistente conversacional que responda en la lengua regional del usuario y en ruso, usando la plantilla de chat de Qwen3 y el adaptador cargado sobre el modelo base.
- Generación de contenido cultural: crear relatos, canciones o descripciones de festividades en buriato, tuvano, calmuco u otras lenguas, con control de temperatura baja (0,3) para reducir derivas ortográficas.
- Investigación en NLP de bajos recursos: usar el adaptador como punto de partida para fine-tuning adicional por lengua, ya que el repositorio está pensado para inspeccionar los deltas de bajo rango y continuar el ajuste.
- Evaluación comparativa de adaptadores: montar y desmontar el LoRA dinámicamente para medir el efecto del ajuste frente al modelo base en un mismo pipeline, útil en estudios de ablación reproducibles.
- Normalización ortográfica: corregir texto en cirílico extendido generado por otros sistemas, aprovechando la mejora del 40 % al 80 % en fidelidad de caracteres cirílicos extendidos reportada por el autor.

## Benchmarks y rendimiento

Evaluación del adaptador fusionado en Q4_K_M frente al modelo base sin LoRA, sobre pares de traducción indígenas estrictamente no vistos (n=54, 0 % de solapamiento con entrenamiento):

| Configuración | chrF++ | spBLEU | BLEU (intl) | Fidelidad cirílico extendido | Win rate en no vistos |
|---|---|---|---|---|---|
| Base Qwen/Qwen3-4B (sin LoRA) | 11,86 | 1,24 | 0,51 | 40,0 % | — |
| Slovo-4B (base + LoRA) | 34,66 (+22,8) | 23,57 (+22,3) | 23,39 | 80,0 % (2x) | 29/33 (87,9 %) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade solo 132 MB en disco y 33 millones de parámetros entrenables; el grueso del consumo viene del modelo base Qwen3-4B. En FP16, el modelo fusionado ronda los 8 GB de pesos; en cuantización Q4_K_M, aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo y batched serving; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090/4080 (16-24 GB) para FP16 o cuantizado.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando GGUF Q4_K_M (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 2070); en 6 GB puede requerir cuantizaciones más agresivas no listadas en la información disponible.
- Opciones de despliegue: transformers + peft (carga del adaptador), llama.cpp, Ollama y LM Studio con la variante GGUF del modelo fusionado; vLLM y TGI no están documentados en la información disponible para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque multilingüe | Disponibilidad |
|---|---|---|---|---|---|
| Slovo-4B (LoRA sobre Qwen3-4B) | 4B base + 33M adaptador | No disponible | Apache 2.0 | 46 lenguas de Rusia + ru + en | HF: adaptador, fusionado FP16 y GGUF |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Apache 2.0 | Multilingüe general, sin especialización en lenguas indígenas | HF oficial |
| Otros modelos de 3-4B orientados a lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada; la comparación principal disponible es la ablación del propio adaptador frente a su modelo base, donde Slovo-4B mejora chrF++ en +22,8 puntos y duplica la fidelidad en cirílico extendido.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar Qwen/Qwen3-4B y aplicar el LoRA, o usar las variantes fusionadas del mismo autor.
- La evaluación se realizó sobre un conjunto pequeño (n=54 pares no vistos), por lo que las métricas tienen alta varianza y pueden no generalizar a todas las 46 lenguas por igual.
- El entrenamiento usó MAX_LENGTH=512; no hay datos publicados sobre el comportamiento con contextos más largos ni sobre la longitud de contexto efectiva tras el ajuste.
- Riesgo de alucinación y de mezcla de lenguas: al compartir pesos con un modelo base multilingüe, el adaptador puede derivar hacia ruso o inglés en lenguas con muy pocos datos.
- Las 46 lenguas tienen niveles de recursos muy desiguales; es previsible un rendimiento inferior en las lenguas con menos presencia en el dataset de entrenamiento (no se detalla la distribución por lengua).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-4B y de los datasets utilizados, no detallados en la información disponible.
- No se documentan sesgos específicos ni evaluaciones de seguridad; en producción conviene añadir filtros y revisión humana, especialmente en contenidos culturales o administrativos.
- El autor recomienda temperature=0,3 y repetition_penalty=1,1; valores más altos pueden degradar la fidelidad ortográfica en cirílico extendido.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/MarkusMarrei/slovo-4b-lora
- Modelo fusionado FP16: https://huggingface.co/MarkusMarrei/slovo-4b
- Variante GGUF: https://huggingface.co/MarkusMarrei/slovo-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/MarkusMarrei/slovo-llm
- DOI en Zenodo: https://doi.org/10.5281/zenodo.25148374
- ORCID del autor: https://orcid.org/0009-0008-8098-2652
- Librería PEFT: https://github.com/huggingface/peft
