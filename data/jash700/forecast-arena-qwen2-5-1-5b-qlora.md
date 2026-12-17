# Jash700/forecast-arena-qwen2.5-1.5b-qlora

## Resumen

`Jash700/forecast-arena-qwen2.5-1.5b-qlora` es un adaptador LoRA entrenado con QLoRA (base cuantizada en 4 bits NF4) sobre `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario Jash700 dentro del proyecto Forecast Arena. No es un modelo generativo de propósito general: es un evaluador especializado que responde con un único token (YES o NO) a preguntas de pronóstico sobre el precio de la electricidad alemana del día siguiente. La probabilidad se obtiene de la diferencia de logits entre ambos tokens, transformada mediante un mapa de Platt calibrado sobre el conjunto de validación.

El interés técnico del proyecto es metodológico: sirve como comparación controlada entre el ajuste fino eficiente en parámetros de un LLM pequeño y modelos clásicos de predicción (una tasa base y un modelo de machine learning). El adaptador mejora de forma estadísticamente significativa al modelo base en Brier score, pero queda por detrás del modelo de machine learning en todos los splits de test, lo que convierte al artefacto en una pieza de investigación reproducible más que en una herramienta lista para producción.

El repositorio ocupa 0,1 GB, no tiene descargas ni likes en el momento de la consulta, y la model card advierte explícitamente de que se trata de un proyecto de investigación y no de asesoramiento de ningún tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (base Qwen2.5-1.5B: ~1.540 millones; el adaptador LoRA r16 es una fracción) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base en 4-bit NF4 con doble cuantizacion (bitsandbytes); adaptador en safetensors |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA: la base Qwen2.5-1.5B-Instruct se carga en 4 bits NF4 con doble cuantizacion y se insertan adaptadores LoRA de rango 16. La pérdida se calcula únicamente sobre el token de respuesta (YES o NO), de modo que el modelo aprende a emitir una decisión binaria en la posición del asistente. El entrenamiento se realizó sobre 2.000 filas del dataset `Jash700/forecast-arena-sft`, con particiones ordenadas por día de lote (train antes que validación antes que test), lo que evita fugas temporales. Se ejecutó en una Tesla T4 durante 5.922,8 segundos, con una pérdida que bajó de 1,5893 a 0,6918.

La inferencia no usa la generación libre: se extrae el margen `logit(YES) - logit(NO)` en la posición de respuesta (IDs 14004 y 8996) y se mapea a probabilidad con `p = sigmoid(2.605708652161696 * margin + 0.5474124423307355)`, recortada a [0,01, 0,99]. Ese mapa de Platt se ajustó sobre 552 filas de validación del runtime concreto (base 4-bit más adaptador) y la model card advierte de que no es válido para otro runtime. El commit de código asociado es `3f9aa00a5839613229918f58fe62d3739869a9d8`.

## Capacidades

- Clasificación binaria YES/NO sobre preguntas de pronóstico eléctrico del día siguiente, con salida probabilística calibrada.
- Extracción de margen de logits para obtener una probabilidad continua en lugar de una respuesta textual.
- Calibración mediante mapa de Platt ajustado en validación (ECE de 0,0687 en el conjunto test_all).
- Evaluación reproducible: el repositorio incluye `eval/scores_qlora_1_5b.jsonl` con el margen y la probabilidad de cada fila de validación y test.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés según la model card.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación comparativa de métodos de ajuste: el adaptador sirve para reproducir la comparación entre QLoRA sobre un LLM pequeño y modelos clásicos (tasa base y ML) en una tarea de pronóstico binario, usando los ficheros de evaluación incluidos.
- Auditoría de calibración: los ficheros `eval/scores_qlora_1_5b.jsonl` permiten verificar el ECE y el Brier score de una nueva ejecución frente a los registros publicados.
- Docencia y experimentación con PEFT: el repositorio es un ejemplo compacto (0,1 GB) de QLoRA con pérdida restringida al token de respuesta y evaluación por Brier score.
- Línea base para experimentos de pronóstico energético: puede usarse como punto de partida para comparar adaptadores de mayor rango o bases de mayor tamaño en la misma tarea.
- Validación de pipelines de cuantización: permite comprobar cómo varía la calibración al cambiar el runtime (la model card insiste en que el mapa de Platt depende del runtime 4-bit).
- Reproducción de resultados: el commit de código y los SHA-256 de cada fichero permiten reconstruir exactamente el experimento `lab-qlora-r1`.

## Benchmarks y rendimiento

Resultados de test publicados en `evals/results/lab-qlora-r1.json` (Brier score y log score; menor es mejor):

| Brazo | Split | Preguntas | Brier | Log score | ECE |
|---|---|---|---|---|---|
| `qlora_1_5b` | test_oct | 186 | 0,24 | 0,6729 | 0,0902 |
| `base_1_5b` | test_oct | 186 | 0,249 | 0,6912 | 0,0817 |
| `base_rate` | test_oct | 186 | 0,2255 | 0,6406 | 0,0851 |
| `ml` | test_oct | 186 | 0,1814 | 0,5219 | 0,1177 |
| `qlora_1_5b` | test_nov | 90 | 0,233 | 0,6586 | 0,1175 |
| `base_1_5b` | test_nov | 90 | 0,2477 | 0,6886 | 0,0491 |
| `base_rate` | test_nov | 90 | 0,203 | 0,588 | 0,0564 |
| `ml` | test_nov | 90 | 0,1352 | 0,4376 | 0,1741 |
| `qlora_1_5b` | test_all | 276 | 0,2378 | 0,6683 | 0,0687 |
| `base_1_5b` | test_all | 276 | 0,2486 | 0,6904 | 0,0585 |
| `base_rate` | test_all | 276 | 0,2182 | 0,6235 | 0,0591 |
| `ml` | test_all | 276 | 0,1663 | 0,4944 | 0,0673 |

Diferencias de Brier con intervalos bootstrap por bloques de día:

| Comparacion | Split | Dias | Diferencia | Intervalo 95% | Lectura |
|---|---|---|---|---|---|
| `qlora_1_5b` menos `base_1_5b` | test_oct | 31 | -0,0090 | [-0,0148, -0,0028] | soportado: mejor |
| `qlora_1_5b` menos `base_rate` | test_oct | 31 | 0,0145 | [0,0021, 0,0262] | soportado: peor |
| `qlora_1_5b` menos `ml` | test_oct | 31 | 0,0586 | [0,0121, 0,1001] | soportado: peor |
| `qlora_1_5b` menos `base_1_5b` | test_nov | 15 | -0,0147 | [-0,0221, -0,0079] | soportado: mejor |
| `qlora_1_5b` menos `base_rate` | test_nov | 15 | 0,0301 | [-0,0039, 0,0603] | sin diferencia soportada |
| `qlora_1_5b` menos `ml` | test_nov | 15 | 0,0979 | [0,0244, 0,1469] | soportado: peor |
| `qlora_1_5b` menos `base_1_5b` | test_all | 46 | -0,0109 | [-0,0154, -0,0062] | soportado: mejor |
| `qlora_1_5b` menos `base_rate` | test_all | 46 | 0,0196 | [0,0069, 0,0332] | soportado: peor |
| `qlora_1_5b` menos `ml` | test_all | 46 | 0,0714 | [0,0354, 0,1061] | soportado: peor |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,1 GB; junto con la base de 1.5B en 4-bit NF4 el conjunto cabe holgadamente en menos de 2 GB de VRAM (el entrenamiento se hizo en una Tesla T4).
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para inferencia en 4 bits; Tesla T4 fue la GPU usada en entrenamiento.
- Cabe en GPU de consumo: si, en cualquier RTX con 4 GB o más (por ejemplo RTX 3050, 3060, 4060) usando 4-bit NF4.
- Opciones de despliegue: el código de la model card usa `transformers` + `bitsandbytes` + `peft` (carga de base en 4-bit NF4 con doble cuantizacion y `PeftModel.from_pretrained`). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento consumió 5.922,8 segundos en Tesla T4 para 2.000 filas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qlora_1_5b` (este adaptador) | Base 1.5B + LoRA r16 | No disponible | Brier 0,2378 en test_all | Apache 2.0 | Hugging Face (0 descargas) |
| `base_1_5b` (Qwen2.5-1.5B-Instruct sin adaptar) | 1.5B | No disponible | Brier 0,2486 en test_all | Apache 2.0 | Hugging Face |
| `base_rate` (tasa base del proyecto) | No aplica | No aplica | Brier 0,2182 en test_all | No disponible | Interno del proyecto |
| `ml` (modelo de machine learning del proyecto) | No disponible | No aplica | Brier 0,1663 en test_all | No disponible | Interno del proyecto |

## Limitaciones y advertencias

- Proyecto de investigación: la model card indica explícitamente que no constituye asesoramiento de ningún tipo.
- El mapa de Platt está ajustado al runtime concreto (base 4-bit NF4 más adaptador) y no es válido para otro runtime; cambiar la cuantización o el hardware invalida la calibración.
- El modelo queda por detrás del modelo de machine learning y de la tasa base en Brier score en todos los splits de test, con diferencias estadísticamente soportadas.
- Solo responde YES o NO sobre preguntas de pronóstico eléctrico alemán; no es un modelo de propósito general.
- Idioma limitado al inglés según la model card.
- Riesgo de sobreajuste al conjunto de preguntas replayed del proyecto; las particiones son pequeñas (276 preguntas en test_all, 46 días).
- Licencia Apache 2.0: permite uso comercial, pero el artefacto no está pensado para producción.
- Sin descargas ni likes en el momento de la consulta; el proyecto depende de un único autor.
- Las predicciones se publican antes de conocer la respuesta y nunca se editan; la rama `ledger` del repositorio git es la fuente de verdad.

## Enlaces

- Hugging Face: https://huggingface.co/Jash700/forecast-arena-qwen2.5-1.5b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Jash700/forecast-arena-sft
- Lab card: https://github.com/JASHD12/forecast-arena/blob/main/docs/lab/qlora-r1.md
- Fichero de resultados: https://github.com/JASHD12/forecast-arena/blob/main/evals/results/lab-qlora-r1.json
