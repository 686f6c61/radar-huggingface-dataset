# dtt-jp/jwtd-zenz-v3.1-small-r2

## Resumen

`jwtd-zenz-v3.1-small-r2` es un ajuste fino del modelo `Miwa-Keita/zenz-v3.1-small`, un modelo de arquitectura GPT-2 orientado a la conversión kana-kanji para motores de entrada (IME) en japonés. Lo publica el usuario `dtt-jp` y su propósito es especializar el modelo base en la corrección y conversión de entradas erróneas de teclado en japonés, un problema típico de los IME modernos basados en modelos de lenguaje.

El ajuste se realizó durante una época sobre el dataset JWTD (Japanese Wikipedia Typo Dataset) v2 + v1, con 1.664.115 líneas, usando un batch efectivo de 64 y una tasa de aprendizaje de 3e-5. El resultado es un modelo pequeño (repo de 0,6 GB, pesos safetensors de 172,5 MB) que se distribuye también en GGUF cuantizado (F16, Q8_0, Q5_K_M) para su uso en `llama.cpp`.

Su relevancia radica en que demuestra que un modelo de menos de 200 MB puede mejorar métricas de conversión kana-kanji en un entorno de CPU, con latencias de alrededor de 250 ms por consulta en un servidor `llama-server` de 4 hilos, lo que lo hace viable para integración en IME de escritorio y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M (GGUF) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-2 del modelo base `Miwa-Keita/zenz-v3.1-small`, un transformer decoder-only de la familia zenz orientada a conversión kana-kanji para IME. No se dispone de información detallada sobre el número de capas, dimensión de embeddings ni número de parámetros exactos en la información proporcionada.

El ajuste fino se realizó durante 1 época sobre el dataset JWTD v2 + v1 (1.664.115 líneas), con batch size 16x4 = 64 y learning rate 3e-5. El autor advierte explícitamente que el conjunto de entrenamiento incluye todos los splits de JWTD v2 + v1, incluyendo el rango de datos original de AJIMEE-Bench, por lo que las puntuaciones publicadas son valores de referencia sobre datos vistos durante el entrenamiento y no una evaluación limpia de generalización.

## Capacidades

- Conversión kana-kanji para motores de entrada (IME) en japonés.
- Corrección de errores de entrada de teclado en japonés (JWTD).
- Generación de texto condicionada a contexto de conversión (modelo tipo GPT-2).
- Compatibilidad con `llama.cpp` y `llama-server` mediante GGUF.
- Compatibilidad con `transformers` mediante `model.safetensors`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Integración en IME de escritorio en japonés: el modelo recibe la secuencia de kana introducida y devuelve la conversión a kanji candidata, con latencias de ~255 ms (Q8_0) en CPU de 4 hilos, adecuadas para un IME interactivo.
- Corrección de erratas en entradas de teclado: al estar ajustado sobre JWTD, reduce el MinCER (1,16% en Q8_0 frente al 1,92% del base), lo que mejora la corrección de errores tipográficos en japonés.
- IME en dispositivos de recursos limitados: la versión Q5_K_M ocupa 70,4 MB y mantiene 83% de Acc@1, apta para móviles o entornos embebidos.
- Evaluación de pipelines de conversión kana-kanji: sirve como referencia reproducible frente a AJIMEE-Bench (200 ítems) usando `llama-server` con `temperature=0.0` y sin restricciones de diccionario.
- Servicio local de conversión en CPU: al ejecutarse con `llama.cpp` en CPU sin GPU, es viable en portátiles y servidores sin acelerador.
- Experimentación con ajuste fino sobre JWTD: el repositorio incluye los artefactos de entrenamiento y evaluación (`benchmark_results_all.json`, gráficas), útil como base para reproducir o extender el ajuste.

## Benchmarks y rendimiento

Evaluación sobre `azooKey/AJIMEE-Bench` (`JWTD_v2/v1/evaluation_items.json`, 200 preguntas), en Kaggle CPU con 4 hilos, `llama-server`, `temperature=0.0` y sin restricciones de diccionario. El autor advierte que estos datos forman parte del conjunto de entrenamiento, por lo que son valores de referencia.

| Modelo | Cuantización | Acc@1 | MinCER | Velocidad media | p50 | Tamaño |
|---|---|---:|---:|---:|---:|---:|
| `zenz-v3.1-small` | F16 | 86,50% (173/200) | 2,02% | 363,7 ms | 282,2 ms | 183,2 MB |
| `zenz-v3.1-small` | Q8_0 | 87,00% (174/200) | 1,92% | 257,4 ms | 203,6 ms | 99,1 MB |
| `zenz-v3.1-small` | Q5_K_M | 86,00% (172/200) | 1,95% | 308,1 ms | 241,1 ms | 70,4 MB |
| `jwtd-zenz-v3.1-small-r2` | F16 | 84,00% (168/200) | 1,16% | 340,2 ms | 267,6 ms | 183,2 MB |
| `jwtd-zenz-v3.1-small-r2` | Q8_0 | 84,00% (168/200) | 1,16% | 255,2 ms | 203,2 ms | 99,1 MB |
| `jwtd-zenz-v3.1-small-r2` | Q5_K_M | 83,00% (166/200) | 1,25% | 308,3 ms | 244,6 ms | 70,4 MB |

Resumen de la serie (Q8_0 GGUF):

| Modelo | Tipo | Acc@1 | MinCER | Velocidad media | p50 | Tamaño |
|---|---|---:|---:|---:|---:|---:|
| `zenz-v3.1-small` | Base | 87,00% (174/200) | 1,92% | 257,4 ms | 203,6 ms | 99,1 MB |
| `jwtd-zenz-v3.1-small-r1` | r1 | 86,00% (172/200) | 1,15% | 259,3 ms | 208,9 ms | 99,1 MB |
| `jwtd-zenz-v3.1-small-r2` | r2 | 84,00% (168/200) | 1,16% | 255,2 ms | 203,2 ms | 99,1 MB |
| `zenz-v3.2-small` | Base | 84,50% (169/200) | 13,88% | 259,8 ms | 201,0 ms | 99,1 MB |
| `jwtd-zenz-v3.2-small-r2` | r2 | 80,00% (160/200) | 3,41% | 255,7 ms | 200,3 ms | 99,1 MB |
| `zenz-v3.1-xsmall` | Base | 70,00% (140/200) | 4,71% | 78,9 ms | 61,8 ms | 27,7 MB |
| `jwtd-zenz-v3.1-xsmall-r2` | r2 | 74,50% (149/200) | 3,44% | 76,7 ms | 60,9 ms | 27,7 MB |
| `zenz-v3.2-xsmall` | Base | 69,50% (139/200) | 10,21% | 78,4 ms | 63,1 ms | 27,7 MB |
| `jwtd-zenz-v3.2-xsmall-r2` | r2 | 70,00% (140/200) | 5,18% | 78,0 ms | 60,8 ms | 27,7 MB |
| `zenz-v3.5-xsmall` | Base | 74,50% (149/200) | 3,52% | 47,0 ms | 37,0 ms | 55,7 MB |
| `jwtd-zenz-v3.5-xsmall-r2` | r2 | 73,00% (146/200) | 16,83% | 48,4 ms | 38,7 ms | 55,7 MB |

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo está pensado para inferencia en CPU. Los pesos GGUF ocupan 70,4 MB (Q5_K_M), 99,1 MB (Q8_0) y 183,2 MB (F16).
- GPU recomendadas: no se especifican; cualquier GPU con al menos ~1 GB de VRAM puede alojar el modelo, pero el uso documentado es en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU sin acelerador.
- Opciones de despliegue: `llama.cpp` / `llama-server` (documentado), `transformers` con `model.safetensors`.
- Latencia y throughput: en Kaggle CPU (4 hilos, `llama-server`, `temperature=0.0`) con Q8_0, velocidad media de 255,2 ms y p50 de 203,2 ms por consulta. Con F16, 340,2 ms de media y 267,6 ms de p50. Con Q5_K_M, 308,3 ms de media y 244,6 ms de p50.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Acc@1 (Q8_0) | MinCER (Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `jwtd-zenz-v3.1-small-r2` | Ajuste JWTD | no disponible | no disponible | 84,00% | 1,16% | CC BY-SA 4.0 | Hugging Face |
| `Miwa-Keita/zenz-v3.1-small` | Base | no disponible | no disponible | 87,00% | 1,92% | CC BY-SA 4.0 | Hugging Face |
| `jwtd-zenz-v3.1-small-r1` | Ajuste JWTD | no disponible | no disponible | 86,00% | 1,15% | CC BY-SA 4.0 | Hugging Face |
| `Miwa-Keita/zenz-v3.2-small` | Base | no disponible | no disponible | 84,50% | 13,88% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste al conjunto de evaluación: el entrenamiento incluye todos los splits de JWTD v2 + v1, que solapan con AJIMEE-Bench; las métricas publicadas son valores de referencia sobre datos vistos y no una medida limpia de generalización.
- Caída de Acc@1 respecto al base: 84,00% frente al 87,00% del `zenz-v3.1-small` en Q8_0, aunque con MinCER considerablemente menor (1,16% frente a 1,92%).
- Idioma único: solo japonés; no se documenta soporte multilingüe.
- Contexto: no se documenta la longitud máxima de contexto; el uso previsto es de secuencias cortas de conversión kana-kanji.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir derivados bajo la misma licencia; hay que revisar compatibilidad para uso comercial propietario.
- Restricciones heredadas: el dataset JWTD está bajo CC BY-SA 3.0 y AJIMEE-Bench bajo CC BY-SA 3.0 (`utils.py` CC0 1.0), lo que condiciona la redistribución de derivados.
- Riesgo de alucinación: no se han publicado análisis específicos; al ser un modelo orientado a conversión kana-kanji, la generación libre de texto no es su caso de uso previsto.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-small-r2
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
- Hub del proyecto: https://huggingface.co/dtt-jp/jwtd-zenz
- Colección `jwtd-zenz-r2`: https://huggingface.co/collections/dtt-jp/jwtd-zenz-r2-6b29e1266ba5b0bd3692a1af
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Modelo `jwtd-zenz-v3.1-small-r1`: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-small-r1
