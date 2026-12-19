# emiraran/bilge-9b-sleep-v2-lora

## Resumen

Bilge-9B-Sleep-v2 es un adaptador LoRA de posentrenamiento (QLoRA de 4 bits, `r=16, alpha=32`) publicado por el usuario emiraran sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parametros de la familia Qwen3 orientado al turco. El adaptador se ha entrenado especificamente para mejorar el razonamiento y la precision en preguntas de opcion multiple en turco sobre los cuatro benchmarks oficiales de TUBITAK BILGEM (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR y GSM8K-TR), sin fuga de datos entre entrenamiento y evaluacion.

El repositorio contiene unicamente los pesos del adaptador PEFT y la configuracion del tokenizador (aproximadamente 189 MB, 0,2 GB de tamano total), no los pesos del modelo base, que debe descargarse por separado. El adaptador logra una media de 63,70 puntos en las cuatro tareas, frente a los 59,29 del modelo base oficial, lo que supone una mejora de 4,41 puntos, y supera simultaneamente las cuatro puntuaciones oficiales del base.

Su relevancia radica en que documenta un metodo de entrenamiento con auditoria de cero fuga (deduplicacion por ID de test, hash exacto normalizado y solapamiento de 8-gramas) y en que demuestra que un adaptador ligero entrenado en una unica GPU L4 de 24 GB puede mejorar de forma medible el rendimiento en razonamiento en un idioma de recursos medios como el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only de la familia Qwen3 (modelo base BILGEM-AI/Bilge-9B-base) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 9B (9.000 millones) segun su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; inferencia en bfloat16 segun el ejemplo de uso; otras cuantizaciones no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Configuracion LoRA | r=16, alpha=32, scale=1.0 en la version publicada |
| Tamano del repositorio | 0,2 GB (adaptador ~189 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre BILGEM-AI/Bilge-9B-base, un modelo de 9B de la familia Qwen3, mediante LoRA con rango 16 y alpha 32. El entrenamiento se realizo en una sola GPU NVIDIA L4 de 24 GB en precision 4-bit NF4, durante 1 epoca, con 7.540 ejemplos totales, tamano de batch efectivo 32, 235 pasos de optimizador, tasa de aprendizaje coseno de 2,5e-5 y un 8 % de warmup.

El proceso se dividio en dos partes. La parte A ("Dreaming") consistio en muestreo 5-shot (K=4) con el modelo base sin adaptar sobre 1.500 prompts de entrenamiento de BILGEM-AI/GSM8K-TR, de los que resolvio 1.050 (70,0 %), generando 1.815 soluciones verificadas que se emparejaron con 1.228 items dificiles no resueltos (de 5 o mas pasos), para un total de 3.043 items de matematicas. La parte B combino entrenamiento de matematicas con perdida de entropia cruzada solo en la completacion y un ranking contrastivo de opcion multiple con margen normalizado por longitud sobre 4.201 ejemplos limpios de malhajar/arc-tr (train/val) y 296 ejemplos de BILGEM-AI/PIQA-TR con sobremuestreo 2x.

La auditoria de cero fuga filtro los ejemplos de entrenamiento contra las cuatro particiones de evaluacion reservadas mediante filtrado exacto por ID de test (1.172 IDs de test de ARC-Challenge-TR, con 0 solapamiento tras el filtrado), comprobaciones de hash exacto normalizado y solapamiento de 8-gramas (se descartaron 14 filas de GSM8K, 8 de ARC y 2 de PIQA).

## Capacidades

- Razonamiento en turco: mejora la precision en tareas de razonamiento de sentido comun y eleccion multiple (ARC-Challenge-TR, Hellaswag-TR, PIQA-TR).
- Razonamiento matematico multi-paso: entrenado sobre GSM8K-TR con soluciones generadas por el propio modelo base y verificadas.
- Generacion de texto y respuesta a preguntas en turco como idioma principal.
- Evaluacion de opciones multiples mediante ranking contrastivo con margen normalizado por longitud.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de pensamiento explicito.
- No se documenta soporte multilingue mas alla del turco.

## Casos de uso

- Evaluacion academica de razonamiento en turco: el adaptador sirve para reproducir y superar las puntuaciones oficiales de los cuatro benchmarks de TUBITAK BILGEM, util como referencia en investigacion sobre modelos en idiomas de recursos medios.
- Sistemas de respuesta a preguntas de opcion multiple en turco: en examenes, cuestionarios o plataformas educativas, el modelo puede seleccionar la opcion correcta con mayor precision que el base (por ejemplo, +9,04 puntos en Hellaswag-TR y +1,88 en ARC-Challenge-TR).
- Tutoria matematica en turco: para problemas aritmeticos de varios pasos, el adaptador alcanza 56,86 de exact match estricto en GSM8K-TR (57,01 en modo flexible), frente a 51,48 del base oficial, lo que lo hace adecuado para asistencia en resolucion de problemas escolares.
- Investigacion sobre posentrenamiento eficiente: el metodo documentado (QLoRA 4-bit en una L4 de 24 GB, con auditoria de cero fuga) sirve como receta reproducible para adaptar modelos de 9B a un idioma concreto con recursos limitados.
- Clasificacion y ranking de respuestas candidatas: la perdida contrastiva de margen normalizado por longitud permite usar el adaptador para puntuar y ordenar opciones en tareas de seleccion multiple en produccion.
- Base para ajustes posteriores especificos de dominio: al ser un adaptador PEFT ligero (~189 MB), se puede combinar con el base en pipelines de investigacion o experimentar con escalado de `lora_alpha` en el momento de la fusion (se documenta `scale=0.65` frente a `scale=1.0`).

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` (`dtype=bfloat16`, `add_bos_token=True`, `repetition_penalty=1.0`, `top_p=1.0`) bajo ajustes identicos:

| Benchmark | Metrica | Bilge-9B-base oficial | Baseline limpio (fase 1) | Bilge-9B-Sleep-v2 | Delta vs oficial | Delta vs baseline |
|---|---|---:|---:|---:|---:|---:|
| ARC-Challenge-TR | acc_norm | 54,35 | 46,25 | 56,23 | +1,88 | +9,98 |
| Hellaswag-TR | acc_norm | 58,40 | 65,77 | 67,44 | +9,04 | +1,67 |
| PIQA-TR | acc_norm | 72,91 | 72,20 | 74,27 | +1,36 | +2,07 |
| GSM8K-TR | exact_match (estricto) | 51,48 | 58,00 | 56,86 (flex: 57,01) | +5,38 | -1,14 |
| Media de 4 tareas | - | 59,29 | 60,56 | 63,70 | +4,41 | +3,14 |

Ablacion de escalado del adaptador en el momento de la fusion:

| Escala (`lora_alpha`) | ARC-Challenge-TR | Hellaswag-TR | PIQA-TR | GSM8K-TR (estricto / flex) | Media 4 tareas |
|---|---:|---:|---:|---:|---:|
| 0,65 (20,8) | 52,82 | 66,60 | 73,39 | 57,92 / 58,00 | 62,68 |
| 1,00 (32,0, publicada) | 56,23 | 67,44 | 74,27 | 56,86 / 57,01 | 63,70 |

Nota de transparencia del autor: en GSM8K-TR el adaptador supera al base oficial en +5,38 puntos (750/1319 en exact match estricto) y recupera la regresion de un SFT mixto anterior (55,50), aunque queda 1,14 puntos por debajo del baseline limpio reproducido (58,00 = 765/1319).

## Requisitos de hardware

- El adaptador pesa aproximadamente 189 MB (0,2 GB) y requiere cargar el modelo base de 9B para la inferencia.
- VRAM estimada para el modelo base en bfloat16: alrededor de 18-20 GB (9B parametros a 2 bytes por parametro mas overhead), no confirmado en la informacion disponible.
- El entrenamiento se realizo en una sola GPU NVIDIA L4 de 24 GB en QLoRA 4-bit NF4, lo que indica que el ajuste es viable en GPU de 24 GB.
- No se documentan GPU recomendadas especificas ni pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: el ejemplo de uso emplea `transformers` con `PeftModel` y `merge_and_unload()`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 4 tareas (benchmarks BILGEM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Sleep-v2 (adaptador LoRA) | 9B (base) + adaptador | No disponible | 63,70 | No disponible | Hugging Face (adaptador) |
| Bilge-9B-base oficial | 9B | No disponible | 59,29 | No disponible | Hugging Face |
| Baseline limpio (fase 1 del autor) | 9B | No disponible | 60,56 | No disponible | No disponible como artefacto separado |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo cubre turco (tr); no se documenta rendimiento en otros idiomas.
- El repositorio no incluye los pesos del modelo base: es obligatorio descargar BILGEM-AI/Bilge-9B-base por separado.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- En GSM8K-TR el adaptador queda 1,14 puntos por debajo del baseline limpio reproducido por el propio autor (56,86 frente a 58,00), aunque supera al base oficial.
- La mejora en ARC-Challenge-TR respecto al base oficial es modesta (+1,88 puntos) y parte de un baseline limpio bajo (46,25).
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo no incluye mecanismos de verificacion documentados.
- Sesgos conocidos: no disponibles.
- Longitud de contexto y comportamiento en conversaciones multi-turno no documentados.
- El adaptador esta pensado para tareas de razonamiento y opcion multiple; no se documentan capacidades de agentes, tool calling ni vision.
- El entrenamiento se hizo con un unico conjunto de datos y una sola epoca; no se documenta validacion cruzada ni evaluacion fuera de los cuatro benchmarks citados.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/emiraran/bilge-9b-sleep-v2-lora
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset ARC-TR: https://huggingface.co/datasets/malhajar/arc-tr
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
