# dtt-jp/jwtd-zenz-v3.2-xsmall-r2

## Resumen

`jwtd-zenz-v3.2-xsmall-r2` es un ajuste fino (fine-tuning) del modelo base `Miwa-Keita/zenz-v3.2-xsmall`, desarrollado por el usuario `dtt-jp`, orientado a la conversión de kana a kanji para motores de entrada de texto (IME) en japonés. El modelo parte de la arquitectura GPT-2 de zenz y se ha entrenado durante una época adicional sobre el conjunto de datos JWTD v2 + v1 (1.664.115 líneas de errores de entrada en Wikipedia japonesa), dando lugar a la revisión `r2`.

El problema que resuelve es la corrección y conversión precisa de texto japonés introducido por IME, mejorando la tasa de acierto y reduciendo el error de caracteres (CER) frente al modelo base. Su relevancia radica en que es un modelo extremadamente compacto (el archivo Q8_0 GGUF ocupa 27,7 MB y el F16 50,1 MB), lo que permite ejecutarlo en CPU con latencias de decenas de milisegundos, algo crítico para la respuesta en tiempo real de un IME.

La arquitectura es GPT-2 (según las etiquetas del repositorio), el contexto y el número de parámetros no están disponibles en la información proporcionada, y la licencia es CC BY-SA 4.0. El modelo se distribuye en formato safetensors y en tres cuantizaciones GGUF (F16, Q8_0 y Q5_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M (GGUF); safetensors sin cuantizar |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (model.safetensors, 42,9 MB) y GGUF (F16 50,1 MB, Q8_0 27,7 MB, Q5_K_M 20,0 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-2 del base `Miwa-Keita/zenz-v3.2-xsmall`, un modelo de la familia zenz diseñado específicamente para conversión kana-kanji en IME. El ajuste fino se realizó sobre el conjunto JWTD v2 + v1 (1.664.115 líneas) durante una época, con un tamaño de lote de 128 y una tasa de aprendizaje de 5e-5, según las notas de entrenamiento de la model card.

Una advertencia importante del autor: los datos de entrenamiento incluyen todas las particiones de JWTD v2 + v1, que abarcan el rango de datos original de AJIMEE-Bench, por lo que las puntuaciones reportadas son valores de referencia sobre datos ya vistos durante el entrenamiento y no una evaluación estrictamente fuera de muestra. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Conversión kana-kanji para motores de entrada de texto (IME) en japonés.
- Corrección de errores de entrada en texto japonés (JWTD).
- Generación de texto en japonés en el dominio específico de la conversión de entrada.
- Ejecución eficiente en CPU con latencias de decenas de milisegundos (medido con `llama-server` en Kaggle CPU de 4 hilos).
- Compatible con `transformers` y `llama.cpp` (según la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Integración en IME de escritorio o móvil: el modelo convierte la secuencia de kana introducida por el usuario en kanji candidatos; su tamaño (27,7 MB en Q8_0) y latencia (78,0 ms de media, 60,8 ms de mediana en CPU de 4 hilos) lo hacen viable para la respuesta interactiva de un IME.
- Corrección de errores de entrada en japonés: dado que se entrenó sobre JWTD, puede usarse para detectar y corregir errores tipográficos o de conversión en texto japonés antes de enviarlo.
- Despliegue en dispositivos con recursos limitados: al caber en 20-50 MB, puede ejecutarse en Raspberry Pi, móviles o entornos sin GPU mediante `llama.cpp`.
- Evaluación y comparación de cuantizaciones: el repositorio incluye tres cuantizaciones GGUF con métricas de rendimiento, útil para elegir el equilibrio entre precisión y tamaño en producción.
- Investigación en conversión kana-kanji: sirve como punto de partida para experimentos de ajuste fino sobre JWTD u otros corpus de errores de entrada japoneses.
- Servicio de servidor ligero con `llama-server`: puede levantarse como endpoint compatible con la API de llama.cpp para pruebas de integración en pipelines de procesamiento de texto japonés.

## Benchmarks y rendimiento

Evaluación sobre `azooKey/AJIMEE-Bench` (200 preguntas, `JWTD_v2/v1/evaluation_items.json`), medida en Kaggle CPU (4 hilos, `llama-server`, `temperature=0.0`, sin restricciones de diccionario). Advertencia: los datos de entrenamiento incluyen el rango de datos original de AJIMEE-Bench, por lo que los resultados son valores de referencia sobre datos vistos.

| Modelo | Cuantización | Acc@1 | MinCER | Velocidad media | p50 velocidad | Tamaño |
|---|---|---:|---:|---:|---:|---:|
| zenz-v3.2-xsmall (base) | F16 | 70,00 % (140/200) | 15,76 % | 101,4 ms | 78,9 ms | 50,1 MB |
| zenz-v3.2-xsmall (base) | Q8_0 | 69,50 % (139/200) | 10,21 % | 78,4 ms | 63,1 ms | 27,7 MB |
| zenz-v3.2-xsmall (base) | Q5_K_M | 68,50 % (137/200) | 15,19 % | 93,2 ms | 75,0 ms | 20,0 MB |
| jwtd-zenz-v3.2-xsmall-r2 | F16 | 70,00 % (140/200) | 7,39 % | 100,5 ms | 75,7 ms | 50,1 MB |
| jwtd-zenz-v3.2-xsmall-r2 | Q8_0 | 70,00 % (140/200) | 5,18 % | 78,0 ms | 60,8 ms | 27,7 MB |
| jwtd-zenz-v3.2-xsmall-r2 | Q5_K_M | 70,00 % (140/200) | 6,82 % | 92,2 ms | 72,1 ms | 20,0 MB |

Resumen de la serie (Q8_0 GGUF, incluyendo r1):

| Modelo | Tipo | Acc@1 | MinCER | Velocidad media | p50 velocidad | Tamaño |
|---|---|---:|---:|---:|---:|---:|
| zenz-v3.1-small | Base | 87,00 % (174/200) | 1,92 % | 257,4 ms | 203,6 ms | 99,1 MB |
| jwtd-zenz-v3.1-small-r1 | r1 | 86,00 % (172/200) | 1,15 % | 259,3 ms | 208,9 ms | 99,1 MB |
| jwtd-zenz-v3.1-small-r2 | r2 | 84,00 % (168/200) | 1,16 % | 255,2 ms | 203,2 ms | 99,1 MB |
| zenz-v3.2-small | Base | 84,50 % (169/200) | 13,88 % | 259,8 ms | 201,0 ms | 99,1 MB |
| jwtd-zenz-v3.2-small-r2 | r2 | 80,00 % (160/200) | 3,41 % | 255,7 ms | 200,3 ms | 99,1 MB |
| zenz-v3.1-xsmall | Base | 70,00 % (140/200) | 4,71 % | 78,9 ms | 61,8 ms | 27,7 MB |
| jwtd-zenz-v3.1-xsmall-r2 | r2 | 74,50 % (149/200) | 3,44 % | 76,7 ms | 60,9 ms | 27,7 MB |
| zenz-v3.2-xsmall | Base | 69,50 % (139/200) | 10,21 % | 78,4 ms | 63,1 ms | 27,7 MB |
| jwtd-zenz-v3.2-xsmall-r2 | r2 | 70,00 % (140/200) | 5,18 % | 78,0 ms | 60,8 ms | 27,7 MB |
| zenz-v3.5-xsmall | Base | 74,50 % (149/200) | 3,52 % | 47,0 ms | 37,0 ms | 55,7 MB |
| jwtd-zenz-v3.5-xsmall-r2 | r2 | 73,00 % (146/200) | 16,83 % | 48,4 ms | 38,7 ms | 55,7 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo está pensado para ejecución en CPU; el tamaño de los pesos es de 20-50 MB según cuantización).
- GPU recomendadas: no disponible; no se especifican requisitos de GPU. El modelo cabe en cualquier GPU consumer, pero no se documentan pruebas en GPU.
- Cabe en GPU consumer: sí, por tamaño (20-50 MB), aunque la evaluación publicada se realizó en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`), `transformers` (safetensors). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: en Kaggle CPU de 4 hilos con `llama-server`, Q8_0 alcanza 78,0 ms de media y 60,8 ms de mediana; F16, 100,5 ms de media y 75,7 ms de mediana; Q5_K_M, 92,2 ms de media y 72,1 ms de mediana. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Acc@1 (Q8_0) | MinCER (Q8_0) | Velocidad media | Tamaño | Licencia |
|---|---|---:|---:|---:|---:|---|
| jwtd-zenz-v3.2-xsmall-r2 | r2 | 70,00 % | 5,18 % | 78,0 ms | 27,7 MB | CC BY-SA 4.0 |
| zenz-v3.2-xsmall | Base | 69,50 % | 10,21 % | 78,4 ms | 27,7 MB | CC BY-SA 4.0 |
| jwtd-zenz-v3.1-xsmall-r2 | r2 | 74,50 % | 3,44 % | 76,7 ms | 27,7 MB | CC BY-SA 4.0 |
| zenz-v3.5-xsmall | Base | 74,50 % | 3,52 % | 47,0 ms | 55,7 MB | no disponible |
| jwtd-zenz-v3.2-small-r2 | r2 | 80,00 % | 3,41 % | 255,7 ms | 99,1 MB | no disponible |

La comparativa se limita a la familia zenz, ya que no se dispone de información sobre modelos alternativos de conversión kana-kanji. Dentro de la familia, `jwtd-zenz-v3.1-xsmall-r2` y `zenz-v3.5-xsmall` obtienen mejor Acc@1 y menor MinCER que este modelo, aunque con distinto tamaño y velocidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; el modelo está especializado en conversión de entrada, no en generación abierta.
- Limitación de idioma: solo japonés (ja).
- Limitación de contexto: no disponible.
- Restricción de licencia: CC BY-SA 4.0, lo que implica obligación de compartir bajo la misma licencia las obras derivadas y de atribuir; debe revisarse antes de uso comercial.
- Caveat importante: los datos de entrenamiento incluyen el rango de datos original de AJIMEE-Bench, por lo que las métricas publicadas son valores de referencia sobre datos vistos y no una evaluación fuera de muestra.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad.
- El modelo es un ajuste fino de `Miwa-Keita/zenz-v3.2-xsmall` y hereda las limitaciones de este base, no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dtt-jp/jwtd-zenz-v3.2-xsmall-r2
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall
- Hub de la serie jwtd-zenz: https://huggingface.co/dtt-jp/jwtd-zenz
- Colección jwtd-zenz-r2: https://huggingface.co/collections/dtt-jp/jwtd-zenz-r2-6b29e1266ba5b0bd3692a1af
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
