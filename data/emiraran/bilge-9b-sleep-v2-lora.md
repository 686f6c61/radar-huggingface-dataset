# emiraran/bilge-9b-sleep-v2-lora

## Resumen

Bilge-9B-Sleep-v2 es un adaptador LoRA de posentrenamiento sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario emiraran y orientado a mejorar el razonamiento en turco y la precision en tareas de eleccion multiple. No es un modelo independiente: el repositorio contiene unicamente los pesos del adaptador PEFT (~189 MB) y la configuracion del tokenizador, por lo que requiere cargar primero el modelo base de 9.000 millones de parametros.

El adaptador se entrena en 4 bits (QLoRA, r=16, alpha=32) y combina generacion autogenerada de soluciones matematicas en 5-shot ("dreaming") con un objetivo contrastivo de margen por longitud para preguntas de eleccion multiple. Segun la model card, mejora simultaneamente las cuatro tareas oficiales de los benchmarks turcos de TUBITAK BILGEM: ARC-Challenge-TR, Hellaswag-TR, PIQA-TR y GSM8K-TR, con una media de 4 tareas de 63,70 frente a 59,29 del modelo base oficial.

Su relevancia actual reside en que demuestra que un ajuste LoRA ligero, auditable en cuanto a fuga de datos y ejecutado en una unica GPU de 24 GB (NVIDIA L4), puede superar al checkpoint oficial en tareas especificas de razonamiento en un idioma de bajos recursos como el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base tipo transformer; la model card etiqueta al base como Qwen3 (9B). No se detalla la arquitectura interna del base |
| Parametros totales | No disponible para el adaptador; el modelo base Bilge-9B-base tiene ~9.000 millones de parametros segun su nombre |
| Parametros activos | No aplica (no es MoE; no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4; el adaptador se puede usar en bfloat16 o 4-bit NF4 sobre el base |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base BILGEM-AI/Bilge-9B-base |

Otros datos del repositorio: 51 descargas, 0 likes, tamano del repo 0,2 GB, creado el 15 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Pipeline declarado: no disponible.

## Arquitectura y entrenamiento

El adaptador es un LoRA classic de rango r=16 y alpha=32 aplicado sobre BILGEM-AI/Bilge-9B-base mediante PEFT. El entrenamiento se realizo en una sola epoca con 7.540 ejemplos totales, batch efectivo de 32, 235 pasos de optimizador, LR coseno de 2,5e-5 con 8% de warmup, en una GPU NVIDIA L4 de 24 GB con cuantizacion 4-bit NF4. La composicion del dataset fue: 3.043 elementos de matematicas (GSM8K-TR), 4.201 ejemplos limpios de malhajar/arc-tr (train y validacion) y 296 ejemplos de PIQA-TR sobremuestreados 2x. Hellaswag-TR no tiene split de entrenamiento y no se uso en el entrenamiento.

El proceso se dividio en dos fases. La parte A ("dreaming") consistio en que el propio modelo base resolviera 1.050 de 1.500 prompts de entrenamiento de GSM8K-TR en 5-shot con K=4, generando 1.815 soluciones verificadas emparejadas con 1.228 soluciones de referencia consideradas dificiles (5 o mas pasos). La parte B combino cross-entropy solo sobre la completacion para matematicas y una perdida contrastiva de margen de eleccion normalizada por longitud para los items de eleccion multiple, de modo que las respuestas correctas superen a las incorrectas. Se aplico un guard de cero fuga deduplicando frente a los splits de evaluacion mediante filtrado exacto de IDs (1.172 IDs de test de ARC-Challenge-TR, 0 solapamientos tras el filtro) y comprobaciones de hash exacto y de 8-gramas (descartando 14 filas de GSM8K, 8 de ARC y 2 de PIQA).

## Capacidades

- Generacion de texto y razonamiento multi-paso en turco.
- Resolucion de problemas matematicos de tipo GSM8K en turco (exact match estricto de 56,86 sobre 1.319 preguntas).
- Respuesta a preguntas de eleccion multiple con normalizacion por longitud (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR).
- Posentrenamiento ligero y portable: se puede fusionar con el modelo base (merge_and_unload) o mantener como adaptador PEFT.
- Compatible con el ecosistema transformers/PEFT estandar.
- No tiene capacidades de vision, audio ni tool calling documentadas en la informacion disponible.
- No se documenta modo "thinking" con etiquetas think en la model card.

## Casos de uso

- Evaluacion academica turca: el adaptador sirve como referencia reproducible para comparar mejoras de razonamiento en turco sobre el base oficial, gracias a la auditoria de cero fuga y a los scripts publicos en GitHub.
- Sistemas de tutoria o educacion en turco: puede generar soluciones paso a paso de problemas de matematicas de nivel escolar (GSM8K-TR) usando generacion completa con el modelo fusionado.
- Clasificacion y seleccion de respuestas de eleccion multiple: util en pipelines de evaluacion donde se puntuan candidatos por probabilidad normalizada por longitud, como preguntas de sentido comun (ARC-TR, Hellaswag-TR) o fisica cotidiana (PIQA-TR).
- Fine-tuning y experimentacion en idiomas de bajos recursos: sirve como receta de QLoRA en 4 bits sobre una GPU de 24 GB para investigadores que quieran replicar el metodo con otros idiomas o datasets.
- Integracion en asistentes conversacionales en turco: al fusionar el adaptador con el base y usar los parametros de generacion recomendados (repetition_penalty=1.1, top_p=0.9, temperature=0.7), se obtienen respuestas en turco sin bucles observados en la prueba de 6 prompts.
- Investigacion sobre tecnicas de posentrenamiento: el trabajo documenta el trade-off entre decodificacion greedy y sampling y una ablacion de lora_alpha (0,65 frente a 1,0), lo que lo hace util como caso de estudio metodologico.

## Benchmarks y rendimiento

Evaluados con lm-evaluation-harness (dtype=bfloat16, add_bos_token=True, repetition_penalty=1.0, top_p=1.0) bajo ajustes identicos:

| Benchmark | Metrica | Bilge-9B-base oficial | Baseline limpio | Bilge-9B-Sleep-v2 | Delta vs oficial | Delta vs baseline |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Challenge-TR | acc_norm | 54,35 | 46,25 | 56,23 | +1,88 | +9,98 |
| Hellaswag-TR | acc_norm | 58,40 | 65,77 | 67,44 | +9,04 | +1,67 |
| PIQA-TR | acc_norm | 72,91 | 72,20 | 74,27 | +1,36 | +2,07 |
| GSM8K-TR | exact_match (strict) | 51,48 | 58,00 | 56,86 (flex: 57,01) | +5,38 | -1,14 |
| Media 4 tareas | - | 59,29 | 60,55 | 63,70 | +4,41 | +3,15 |

Nota de transparencia de la model card: en GSM8K-TR, Sleep-v2 supera el score oficial (51,48) en +5,38 puntos (750/1.319 strict exact match), pero queda 1,14 puntos por debajo del baseline limpio reproducido (58,00 = 765/1.319).

Ablacion de escala del adaptador (lora_alpha):

| Escala (lora_alpha) | ARC-Challenge-TR | Hellaswag-TR | PIQA-TR | GSM8K-TR (strict/flex) | Media 4 tareas |
|---|---:|---:|---:|---:|---:|
| 0,65 (20,8) | 52,82 | 66,60 | 73,39 | 57,92 / 58,00 | 62,68 |
| 1,00 (32,0, publicado) | 56,23 | 67,44 | 74,27 | 56,86 / 57,01 | 63,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA, los requisitos vienen del modelo base de ~9B. En bfloat16 se estiman aproximadamente 18 GB de VRAM; en 4-bit NF4, unos 6-8 GB. No se proporcionan cifras oficiales.
- GPU recomendadas: NVIDIA L4 (24 GB) fue usada para el entrenamiento QLoRA; Tesla T4 (16 GB) aparecen mencionada en la prueba de decodificacion con 4-bit NF4. Una A100 o H100 permitirian inferencia en bfloat16 sin problemas.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit (p. ej. tarjetas de 12-24 GB). No se especifica lista exacta de GPUs de consumo validas.
- Opciones de despliegue: transformers con PEFT (carga del adaptador y merge_and_unload) es la via documentada. No se da soporte explicito a vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. La model card solo menciona pruebas de decodificacion con max_new_tokens=180 en Tesla T4, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Sleep-v2 (adaptador) | ~189 MB (LoRA sobre base 9B) | No disponible | Media 4 tareas TR: 63,70 | No disponible | Hugging Face, 51 descargas |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | Media 4 tareas TR: 59,29 | No disponible | Hugging Face (base oficial) |
| Bilge-9B-base azul reproducido (clean baseline) | ~9B | No disponible | Media 4 tareas TR: 60,55 | No disponible | Reproduccion del autor |

No se dispone de otros modelos comparables con el mismo nivel de detalle en la informacion proporcionada; no se indican alternativas turcas de razonamiento comparables.

## Limitaciones y advertencias

- Es un adaptador: no funciona sin cargar el modelo base BILGEM-AI/Bilge-9B-base y la licencia del base no esta indicada, por lo que el uso comercial del adaptador queda sujeto a la del modelo base.
- Licencia del adaptador: no disponible. Antes de uso comercial debe verificarse en el repo oficial.
- Sesgos: no se documentan evaluaciones de sesgos; el dataset se limita a benchmarks turcos (GSM8K-TR, ARC-TR, PIQA-TR).
- Alucinacion: como cualquier LLM de 9B, puede sobre todo en matematicas de multiples pasos; el rendimiento en GSM8K-TR es 56,86 (por debajo del baseline limpio de 58,00).
- Decodificacion: la model card advierte que con parametros greedy (repetition_penalty=1.0, top_p=1.0, do_sample=False) se observo 1 bucle infinito en 6 prompts y un 16,5% medio de 4-gramas repetidos; recomienda usar la configuracion por defecto del base (repetition_penalty=1.1, top_p=0.9, temp=0.7).
- Cobertura de idioma: solo turco (tr). No se documenta soporte multilingue.
- Evaluacion limitada a cuatro tareas de eleccion multiple/matematicas; no hay datos de otras tareas (codigo, generacion abierta, tool calling).
- Hellaswag-TR no participo en el entrenamiento, pero el adaptador se evaluo sobre el, con mejora de +1,67 frente al baseline.

## Enlaces

- Hugging Face: https://huggingface.co/emiraran/bilge-9b-sleep-v2-lora
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Codigo de entrenamiento, evaluacion y diagnosticos (GitHub): https://github.com/EmirMuhammetARAN/bilge-9b-sleep-v2
- Datasets citados: BILGEM-AI/GSM8K-TR, malhajar/arc-tr, BILGEM-AI/PIQA-TR (en Hugging Face, sin URL directa en la informacion disponible)
