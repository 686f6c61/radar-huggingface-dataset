# junafinity/Looped-Qwen4-35B-A3B-Uncensored

## Resumen

Looped-Qwen4-35B-A3B-Uncensored es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por junafinity bajo la marca VeriSafe.Live. Parte del modelo abliterated OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen4-35B-A3B de Alibaba. Sobre esa base se aplica un adaptador de bucle de profundidad recurrente (recurrent-depth loop) entrenado con el pipeline original de sliderforthewin/Looped-Qwen4-35B-A3B, de modo que las capas 12 a 27 del transformer de 40 capas se ejecutan tres veces por token (T = 3).

El modelo resuelve un problema de investigacion: explorar si la profundidad recurrente aporta ganancias medibles de capacidad sobre un MoE ya entrenado. La respuesta del propio autor es negativa: en 16 pruebas preinscritas no se detecta ninguna diferencia estadisticamente significativa frente a la misma base sin bucle, y el coste es aproximadamente el doble de computo por token. Se presenta, por tanto, como un runtime funcional y un resultado nulo honesto, no como un modelo mas potente.

Los pesos completos (BF16) del modelo base abliterated se incluyen en el repositorio, junto con el adaptador de bucle como fichero separado que carga un plugin de vLLM. El modelo esta etiquetado solo para ingles y su licencia es mixta con aviso aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de profundidad recurrente (looped-transformer, recurrent-depth), 40 capas, capas 12-27 repetidas T=3 |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (la etiqueta indica A3B, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos completos en BF16; no se documentan cuantizaciones publicadas |
| Idiomas soportados | ingles (en) |
| Licencia | other / mixed-see-notice (ver NOTICE en el repositorio) |
| Formato de pesos | safetensors (BF16), pensado para vLLM con plugin |

## Arquitectura y entrenamiento

La base es un transformer MoE de 40 capas (Qwen4-35B-A3B). El adaptador de bucle hace que las capas 12 a 27 se ejecuten tres veces por token, incrementando la profundidad efectiva sin anadir parametros nuevos. El adaptador se entrena con el pipeline original de sliderforthewin/Looped-Qwen4-35B-A3B (codigo en jasontitus/loopedqwen), incluyendo su constructor de datos, entrenador, regla de checkpoint, plugin de servicio y scorecard, aplicado sin cambios sobre el modelo abliterated.

La edicion abliterated (eliminacion de rechazos) la realizo un tercero (OpenUncensored) y no fue medida bajo el bucle por el autor. No se documentan en la informacion disponible el numero de tokens de entrenamiento del adaptador, la composicion del dataset, ni si hubo RLHF/DPO. El autor indica explicitamente que la ganancia de capacidad del bucle no esta demostrada.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo thinking (evaluado con thinking on y off).
- Razonamiento matematico y cientifico (evaluado en AIME, GPQA Diamond, MMLU-Pro, Humanity's Last Exam).
- Generacion de codigo y resolucion de tareas de ingenieria de software (LiveCodeBench, SWE-bench Verified).
- Tool calling / function calling (evaluado en BFCL v4, single-turn y multi-turn).
- Razonamiento agéntico multi-paso y uso de terminal (Terminal-Bench 2.0, tau2-bench).
- Seguimiento de instrucciones (IFEval).
- Modelo sin censura (abliterated): no aplica rechazos por contenido.
- Capacidades multimodales, de audio o vision: no disponibles.

## Casos de uso

- Investigacion sobre profundidad recurrente: comparar el mismo modelo con y sin bucle (`LOOP=0`) para estudiar el efecto del computo extra en tareas de razonamiento, usando el scorecard y los graders del pipeline original.
- Evaluacion de tool calling en agentes: el modelo mantiene un BFCL v4 single-turn de 75,4, adecuado para prototipar agentes que invocan funciones en entornos controlados.
- Tareas agénticas de terminal y entornos simulados: util para experimentar con tau2-bench y Terminal-Bench, teniendo en cuenta que el bucle reduce el throughput y puede agotar limites de tiempo.
- Generacion de codigo en pipelines internos: con un 60,6 en LiveCodeBench v6 y 72,8 en SWE-bench Verified (subconjunto de 298 tareas), sirve para asistencia de codigo en entornos donde no se requiere la maxima precision.
- Trabajo sin restricciones de contenido: al ser abliterated, encaja en tareas de redaccion o analisis donde los rechazos del modelo base resultan un obstaculo, asumiendo la responsabilidad de uso.
- Despliegue con vLLM en infraestructura propia: el repositorio incluye los pesos completos y el plugin de servicio, lo que permite levantar el modelo con un solo download y comparar latencia con y sin bucle.

## Benchmarks y rendimiento

Porcentaje de acierto, thinking on, mismos items y graders en todas las columnas.

| Benchmark | Qwen4-35B-A3B vanilla | Uncensored sin bucle | Este modelo (T=3) |
|---|---:|---:|---:|
| MMLU-Pro (3.000) | 86,2 | 85,3 | 85,4 |
| GPQA Diamond (198 x 4) | 86,8 | 84,9 | 84,7 |
| Humanity's Last Exam, solo texto (400) | 24,0 | 23,0 | 24,0 |
| AIME 2024-26 (90 x 4) | 92,5 | 91,6 | 90,6 |
| LiveCodeBench v6 (175) | 70,9 | 58,9 | 60,6 |
| IFEval (541 x 3) | 82,3 | 80,2 | 79,7 |
| BFCL v4 single / multi-turn | 79,0 / 60,2 | 75,1 / 60,0 | 75,4 / 59,4 |
| SWE-bench Verified (298 tareas) | 68,8 | 70,5 | 72,8 |
| Terminal-Bench 2.0 (48) | 56,3 | 50,0 | 39,6 |
| tau2-bench (278) | 83,8 | 79,5 | 78,8 |
| Throughput decode, 64 streams, 1x H200 | n/a | 3.633 tok/s | 1.907 tok/s |

Ninguna diferencia entre este modelo y el uncensored sin bucle es estadisticamente detectable (16 pruebas pareadas preinscritas, p sin ajustar minimo = 0,091, todos los p ajustados por Holm = 1). La caida en Terminal-Bench se atribuye a tareas detenidas por el limite de tiempo, causado por la decodificacion mas lenta.

## Requisitos de hardware

- VRAM estimada: los pesos completos en BF16 suman ~56,8 mil millones de parametros, es decir, del orden de 113 GB solo en pesos; el repositorio ocupa 114,1 GB. Se necesita al menos una GPU de 140 GB o varias en paralelo para inferencia en BF16.
- GPU recomendadas: H200 (usada en la medicion de throughput), H100 80 GB en configuracion multi-GPU, A100 80 GB en paralelo.
- Consumer GPU: no cabe en GPU de consumo en BF16; no se documentan cuantizaciones que permitan ejecutarlo en RTX 4090 o similares.
- Despliegue: vLLM con el plugin de bucle; `LOOP=0 bash config/serve.sh` sirve los mismos pesos sin el plugin. No se documenta soporte para llama.cpp, Ollama o TGI.
- Throughput: 1.907 tok/s con 64 streams en 1x H200 con bucle, frente a 3.633 tok/s sin bucle (0,42-0,53 veces la velocidad). Latencia por token no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Uncensored | ~56,8 B | no disponible | other / mixta | Bucle T=3, sin ganancia medible, ~2x coste por token |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~56,8 B (base) | no disponible | no disponible | Misma base sin bucle; rinde igual o mejor en Terminal-Bench |
| Qwen/Qwen4-35B-A3B | ~56,8 B | no disponible | no disponible | Base vanilla; mejor en LiveCodeBench e IFEval |
| sliderforthewin/Looped-Qwen4-35B-A3B | ~56,8 B | no disponible | no disponible | Version con bucle sobre base no abliterated |

## Limitaciones y advertencias

- No se demuestra ganancia de capacidad: 0 de 16 pruebas preinscritas muestran diferencia detectable frente al modelo sin bucle.
- Coste computacional doble por token y throughput reducido a 0,42-0,53 veces el del modelo sin bucle.
- Terminal-Bench cae a 39,6 frente a 50,0 sin bucle, por tareas detenidas por limite de tiempo.
- Modelo abliterated: los rechazos se han eliminado por un tercero y no se midio el comportamiento de rechazo bajo el bucle; riesgo de contenido inapropiado o danino.
- Solo ingles; sin soporte multilingue documentado.
- Licencia mixta con aviso aparte (NOTICE); verificar condiciones antes de uso comercial.
- Repositorio marcado como privado y model card en estado de borrador; la decision de publicacion y la redaccion de la licencia estan abiertas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/junafinity/Looped-Qwen4-35B-A3B-Uncensored
- Aviso de licencia: https://huggingface.co/junafinity/Looped-Qwen4-35B-A3B-Uncensored/blob/main/NOTICE
- Modelo base abliterated: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pipeline de bucle original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Codigo del pipeline: https://github.com/jasontitus/loopedqwen
- Sitio del autor: https://verisafe.live
