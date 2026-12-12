# aseryx-halo/qwen3.5-9b-medcalc

## Resumen

qwen3.5-9b-medcalc es un adaptador LoRA sobre Qwen/Qwen3.5-9B desarrollado por aseryx-halo para el track de post-entrenamiento `ft-hf` de la White Circle Halo Competition. Su proposito es leer una nota clinica en texto libre y calcular una puntuacion de riesgo o diagnostico concreta (CHA2DS2-VASc, Glasgow-Blatchford, criterios de Wells para TVP, entre otras), devolviendo una explicacion breve y la respuesta final en JSON. Cubre los 15 calculadores de riesgo y diagnostico de MedCalc-Bench Verified.

El modelo resuelve un problema practico de los LLM en dominios clinicos: la verbosidad. El Qwen3.5-9B base, con el modo de razonamiento desactivado, genera respuestas de unas 2.020 tokens de media en estas notas y agota el limite de 4.096 tokens en 107 de sus 450 respuestas sobre el conjunto de evaluacion fijado. El adaptador reduce la media a unos 850 tokens y la respuesta mas larga de sus 900 respuestas registradas queda en 2.533 tokens, sin truncamientos.

La relevancia actual esta en que demuestra que un ajuste fino ligero (LoRA de rango 16, 11,4 minutos en una NVIDIA B200) puede mejorar la precision en una tarea clinica especializada sin degradar las capacidades generales del modelo base, siempre que se incluyan datos de replay. La licencia es CC BY-SA 4.0 y el adaptador se distribuye en safetensors a traves de PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con adaptador LoRA sobre atencion completa y capas MLP |
| Parametros totales | 9B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de generacion en la evaluacion; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B con LoRA de rango 16, alpha 32 y dropout 0, sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las capas de atencion completa y sobre las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) de todas las capas. El entrenamiento se hizo con Halo 1.3.0 (commit `db5cca3f2f529557a50dc9c76d116469dfbbdb32`) mediante SFT: 2 epocas, learning rate 1e-4, schedule coseno, 10 pasos de warm-up, filas empaquetadas de hasta 8.192 tokens, batch 1 con 4 pasos de acumulacion y semilla 42.

Los datos son 3.590 filas del dataset `aseryx-halo/medcalc-explanations-replay`: 2.090 filas de entrenamiento de MedCalc-Bench Verified con la explicacion trabajada y la respuesta en JSON, mas 1.500 filas de replay con respuestas propias del modelo base (modo sin razonamiento) a prompts generales, de matematicas y de function calling. El entrenamiento se ejecuto en una NVIDIA B200 en Modal durante 685,5 segundos (304 pasos de optimizador), cubriendo 4,93 millones de tokens de respuesta sobre 9,83 millones procesados. Las filas de replay son criticas: sin ellas, el mismo conjunto MedCalc mantiene la puntuacion clinica pero reduce IFEval en 7,0 puntos, GPQA Diamond en 25,6 y BFCL en 11,3, porque el estilo de respuesta corta se traslada a otras tareas.

## Capacidades

- Calculo de puntuaciones clinicas de riesgo y diagnostico: cubre los 15 calculadores de MedCalc-Bench Verified, incluidos CHA2DS2-VASc, Glasgow-Blatchford y criterios de Wells para TVP.
- Extraccion de informacion desde notas clinicas en texto libre: interpreta el lenguaje natural de la nota del paciente para identificar los factores necesarios para cada calculador.
- Generacion de explicacion trabajada seguida de la respuesta final en JSON en una linea propia, con el formato `{"answer": <valor>}`.
- Respuestas concisas: media de unos 850 tokens frente a los 2.020 del base, sin truncamientos en 900 respuestas evaluadas.
- Modo sin razonamiento (thinking off): el adaptador esta disenado para operar con el razonamiento desactivado.
- Conservacion de capacidades generales: IFEval 79,67, GSM8K 85,33 y GPQA Diamond 59,26, dentro del margen permitido respecto al base.
- Soporte de function calling preservado mediante las filas de replay (BFCL sin degradacion significativa).
- Capacidades multilingues: no disponible.

## Casos de uso

- Calculo automatizado de scores clinicos en triaje: el modelo recibe la nota del paciente y el nombre del calculador y devuelve el valor en JSON, integrable en un sistema de historia clinica electronica para precalcular CHA2DS2-VASc o Glasgow-Blatchford antes de la revision medica.
- Extraccion estructurada para pipelines de datos clinicos: la salida JSON en linea propia permite parsear la respuesta de forma determinista y alimentar bases de datos o dashboards sin post-procesado complejo.
- Asistencia documental en investigacion clinica: dado un corpus de notas, el adaptador genera la puntuacion y una explicacion breve que sirve como borrador auditable para revision humana.
- Generacion de explicaciones para formacion medica: la respuesta incluye una explicacion trabajada del calculo, util para material docente sobre criterios de riesgo.
- Procesamiento por lotes con coste controlado: la reduccion de ~2.020 a ~850 tokens por respuesta abarata la inferencia a gran escala y evita los truncamientos que sufre el base en el 24 % de sus respuestas.
- Despliegue en entornos con presupuesto de contexto limitado: al no superar los 2.533 tokens en el peor caso, encaja en ventanas de 4.096 tokens sin perder la respuesta final.
- Integracion en agentes clinicos con tool calling: las filas de replay preservan BFCL, por lo que el adaptador puede combinarse con herramientas externas en flujos multi-paso.

## Benchmarks y rendimiento

Precision sobre notas reservadas de MedCalc-Bench Verified (10 por calculador; 120 de riesgo y 30 de diagnostico), 3 semillas de muestreo, 450 respuestas por modelo, thinking off, temperatura 1.0, top-p 0.95, top-k 20, presence penalty 1.5 y maximo 4.096 tokens nuevos:

| Modelo | Precision a 2.048 | Precision a 4.096 | Dispersion a 4.096 | Riesgo, 4.096 | Diagnostico, 4.096 | Respuestas cortadas |
|---|---|---|---|---|---|---|
| Qwen3.5-9B base | 43,1 | 48,7 | 4,7 | 41,9 | 75,6 | 107 de 450 |
| Este modelo | 51,3 | 53,8 | 1,3 | 49,2 | 72,2 | 0 de 450 |

Ganancia sobre el base (puntos porcentuales, intervalo bootstrap del 95 % sobre notas, test exacto de McNemar y test de signos por nota):

| Notas | Limite | Ganancia | Intervalo 95 % | p McNemar | p signos |
|---|---|---|---|---|---|
| Fijas 150 | 2.048 | 8,2 | 0,2 a 16,0 | 0,0076 | 0,28 |
| Fijas 150 | 4.096 | 5,1 | -3,1 a 13,3 | 0,12 | 0,76 |
| Nuevas 150 | 2.048 | 9,1 | 1,8 a 16,4 | 0,0021 | 0,013 |
| Nuevas 150 | 4.096 | 6,9 | -0,7 a 14,7 | 0,027 | 0,17 |
| Ambas 300 | 2.048 | 8,7 | 3,3 a 13,9 | <0,0001 | 0,0095 |
| Ambas 300 | 4.096 | 6,0 | 0,6 a 11,4 | 0,0066 | 0,21 |

En las notas nuevas el modelo obtiene 52,0 a 2.048 tokens y 56,2 a 4.096, frente a 42,9 y 49,3 del base. La ganancia se concentra en las puntuaciones de riesgo (7,6 puntos a 4.096 sobre las 300 notas, intervalo 1,1 a 13,9); las notas de diagnostico son demasiado pocas para mostrar diferencias.

Capacidades generales (thinking off, mismas condiciones de muestreo, 3 semillas, maximo 3.072 tokens nuevos; 1.024 en BFCL):

| Benchmark | Items | Base | Este modelo | Caida permitida |
|---|---|---|---|---|
| IFEval | 200 | 81,50 | 79,67 | 5,00 |
| GSM8K | 200 | 84,50 | 85,33 | 8,00 |
| GPQA Diamond | 198 | 60,61 | 59,26 | 3,02 |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen3.5-9B debe cargarse aparte con sus pesos completos.
- VRAM estimada para inferencia del base en BF16: aproximadamente 18 GB, mas overhead de activaciones y cache KV para contexto de 4.096 tokens.
- En cuantizacion de 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones para el base, no publicadas por el autor).
- GPU recomendadas: A100, H100 o B200 para despliegue en BF16 con concurrencia; RTX 4090 (24 GB) suficiente para BF16 en una sola GPU con contexto de 4.096.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 en BF16; en GPUs de 12-16 GB requiere cuantizacion.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador con el base; PEFT para carga directa del adaptador en transformers.
- Latencia y throughput: no disponibles; el entrenamiento consumio 685,5 s en una B200, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedCalc 4.096 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-9b-medcalc | 9B + LoRA | 4.096 en evaluacion | 53,8 | CC BY-SA 4.0 | Hugging Face (PEFT) |
| Qwen3.5-9B base | 9B | no disponible | 48,7 | no disponible en la informacion | Hugging Face |
| Qwen3.5-9B + receta sin replay | 9B + LoRA | 4.096 en evaluacion | similar en MedCalc, pero -7,0 IFEval, -25,6 GPQA, -11,3 BFCL | no disponible | no disponible |

No se dispone de datos de otros adaptadores medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: solo cubre los 15 calculadores de MedCalc-Bench Verified; no es un modelo clinico general.
- Ganancia no concluyente a 4.096 tokens en las notas fijas (p = 0,12) y en el test de signos por nota (p = 0,76); la mejora es solida principalmente a 2.048 tokens.
- Las notas de diagnostico no muestran mejora e incluso bajan (72,2 frente a 75,6 del base), aunque la muestra es demasiado pequena para concluir.
- Riesgo de alucinacion en la extraccion de factores clinicos de notas ambiguas: no hay validacion humana en el pipeline descrito.
- Sesgos conocidos: no disponibles; el autor no documenta evaluacion de sesgos demograficos.
- Idiomas soportados: no disponible; la evaluacion se hizo presumiblemente en ingles, sin confirmacion.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir derivados bajo la misma licencia y a atribuir; revisar compatibilidad con el modelo base.
- No apto como dispositivo medico: no se documenta validacion regulatoria ni uso clinico real; cualquier despliegue requiere supervision profesional.
- El adaptador depende del modo thinking off; su comportamiento con razonamiento activado no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aseryx-halo/qwen3.5-9b-medcalc
- Writeup: https://huggingface.co/spaces/aseryx-halo/qwen3.5-9b-medcalc-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/aseryx-halo/medcalc-explanations-replay
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Halo: https://github.com/whitecircle/halo
- Paper MedCalc-Bench (arXiv:2406.12036): https://arxiv.org/abs/2406.12036
- Paper de referencia (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
