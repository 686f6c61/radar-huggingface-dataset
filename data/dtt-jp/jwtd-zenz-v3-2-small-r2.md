# dtt-jp/jwtd-zenz-v3.2-small-r2

## Resumen

`jwtd-zenz-v3.2-small-r2` es un modelo de conversión kana-kanji para motores de entrada (IME) en japonés, desarrollado por el usuario `dtt-jp` como ajuste fino del modelo base `Miwa-Keita/zenz-v3.2-small`. Su función es convertir lecturas fonéticas en kana a texto japonés con kanji correctos, una tarea central en cualquier teclado japonés moderno. El ajuste se realizó con un epoch adicional sobre el corpus JWTD v2 + v1 (1.664.115 líneas), un conjunto de errores de entrada extraídos de Wikipedia en japonés.

El modelo es de tamaño reducido (el archivo `model.safetensors` ocupa 172,5 MB y la versión cuantizada Q5_K_M baja a 70,4 MB), lo que lo hace apto para ejecutarse en CPU y en dispositivos de usuario final. Se distribuye en formato safetensors y en tres cuantizaciones GGUF (F16, Q8_0 y Q5_K_M), pensadas para su uso con `llama.cpp` y motores compatibles.

Su relevancia radica en que permite evaluar de forma reproducible el efecto de un ajuste fino específico sobre una tarea de IME, con métricas publicadas sobre AJIMEE-Bench (200 ítems) y comparativas frente al modelo base y a otras variantes de la familia zenz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (según etiqueta `gpt2` del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M (GGUF); pesos en safetensors |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`model.safetensors`) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Miwa-Keita/zenz-v3.2-small`, etiquetado como `gpt2` en el repositorio. No se proporcionan en la información disponible detalles sobre el número de capas, dimensión de ocultos, mecanismo de atención ni longitud de contexto.

El ajuste fino se realizó durante 1 epoch sobre el conjunto JWTD v2 + v1 (1.664.115 líneas), con una configuración de `batch size = 16 × 4 = 64` y `learning rate = 3e-5`, según las notas de entrenamiento del autor. El preprocesado se identifica como `01-prep-jwtd-v1-v2-cpu-v2`. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación. El autor advierte explícitamente de que el conjunto de entrenamiento incluye todos los splits de JWTD v2 + v1, incluido el rango de origen de AJIMEE-Bench, por lo que las métricas publicadas deben interpretarse como valores de referencia sobre datos vistos durante el entrenamiento.

## Capacidades

- Conversión kana-kanji para IME en japonés (tarea principal).
- Generación de texto en japonés en el contexto de corrección de entradas erróneas.
- Ejecución en CPU mediante `llama-server` de `llama.cpp`, con latencias del orden de 200-340 ms por consulta según cuantización.
- Compatibilidad con `transformers` y `llama.cpp` (los pesos se guardan con el nombre estándar `model.safetensors`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Motor de entrada japonés en escritorio: integrar el modelo en un IME para convertir lecturas en kana a kanji, aprovechando que las versiones Q8_0 (99,1 MB) y Q5_K_M (70,4 MB) caben en memoria y se ejecutan en CPU con latencias de ~200-300 ms.
- Autocompletado y corrección en aplicaciones de mensajería: usar el modelo para sugerir conversiones kana-kanji en campos de texto de apps japonesas, con la ventaja de que el ajuste sobre JWTD reduce el MinCER (3,41 % en Q8_0) frente al base (13,88 %).
- Evaluación de técnicas de ajuste fino para IME: el repositorio publica resultados comparativos frente al base y a otras variantes (r1, r2, xsmall) sobre AJIMEE-Bench, lo que permite reproducir el efecto del ajuste con JWTD.
- Despliegue en dispositivos con recursos limitados: la versión Q5_K_M (70,4 MB) es adecuada para entornos embebidos o móviles donde no hay GPU disponible.
- Investigación en corrección de errores de entrada: el modelo sirve como punto de partida para experimentos sobre datasets de errores tipográficos en japonés (JWTD), comparando estrategias de preprocesado y cuantización.
- Servicio de conversión por API en CPU: con `llama-server`, se puede exponer un endpoint HTTP para conversión kana-kanji en aplicaciones web, con un throughput estimado de ~4 consultas por segundo por hilo (255,7 ms de media en Q8_0).

## Benchmarks y rendimiento

Evaluación sobre `azooKey/AJIMEE-Bench` (`JWTD_v2/v1/evaluation_items.json`, 200 ítems), en Kaggle CPU (4 hilos, `llama-server`, `temperature=0.0`, sin restricciones de diccionario). El autor advierte de que los datos de evaluación están incluidos en el entrenamiento, por lo que los valores son de referencia.

| Modelo | Cuantización | Acc@1 | MinCER | Velocidad media | p50 | Tamaño |
|---|---:|---:|---:|---:|---:|---:|
| `zenz-v3.2-small` (base) | F16 | 85,00 % (170/200) | 2,43 % | 339,4 ms | 273,4 ms | 183,2 MB |
| `zenz-v3.2-small` (base) | Q8_0 | 84,50 % (169/200) | 13,88 % | 259,8 ms | 201,0 ms | 99,1 MB |
| `zenz-v3.2-small` (base) | Q5_K_M | 85,00 % (170/200) | 14,43 % | 326,8 ms | 261,9 ms | 70,4 MB |
| `jwtd-zenz-v3.2-small-r2` | F16 | 80,00 % (160/200) | 3,37 % | 336,3 ms | 265,7 ms | 183,2 MB |
| `jwtd-zenz-v3.2-small-r2` | Q8_0 | 80,00 % (160/200) | 3,41 % | 255,7 ms | 200,3 ms | 99,1 MB |
| `jwtd-zenz-v3.2-small-r2` | Q5_K_M | 78,00 % (156/200) | 3,72 % | 307,1 ms | 241,8 ms | 70,4 MB |

Resumen de la serie en Q8_0 GGUF:

| Modelo | Tipo | Acc@1 | MinCER | Velocidad media | Tamaño |
|---|---:|---:|---:|---:|---:|
| `zenz-v3.1-small` | Base | 87,00 % | 1,92 % | 257,4 ms | 99,1 MB |
| `jwtd-zenz-v3.1-small-r1` | r1 | 86,00 % | 1,15 % | 259,3 ms | 99,1 MB |
| `jwtd-zenz-v3.1-small-r2` | r2 | 84,00 % | 1,16 % | 255,2 ms | 99,1 MB |
| `zenz-v3.2-small` | Base | 84,50 % | 13,88 % | 259,8 ms | 99,1 MB |
| `jwtd-zenz-v3.2-small-r2` | r2 | 80,00 % | 3,41 % | 255,7 ms | 99,1 MB |
| `zenz-v3.1-xsmall` | Base | 70,00 % | 4,71 % | 78,9 ms | 27,7 MB |
| `jwtd-zenz-v3.1-xsmall-r2` | r2 | 74,50 % | 3,44 % | 76,7 ms | 27,7 MB |
| `zenz-v3.2-xsmall` | Base | 69,50 % | 10,21 % | 78,4 ms | 27,7 MB |
| `jwtd-zenz-v3.2-xsmall-r2` | r2 | 70,00 % | 5,18 % | 78,0 ms | 27,7 MB |
| `zenz-v3.5-xsmall` | Base | 74,50 % | 3,52 % | 47,0 ms | 55,7 MB |
| `jwtd-zenz-v3.5-xsmall-r2` | r2 | 73,00 % | 16,83 % | 48,4 ms | 55,7 MB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repo es de 0,6 GB y el archivo safetensors de 172,5 MB, por lo que la inferencia cabe en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el autor reporta mediciones en CPU (Kaggle, 4 hilos).
- Cabe en GPU de consumo: sí, dado el tamaño de los pesos (70-183 MB en GGUF), aunque no se han publicado pruebas específicas en RTX 4090, etc.
- Opciones de despliegue: `llama.cpp` / `llama-server` (usado en la evaluación), `transformers` (compatible con `model.safetensors`), y cualquier runtime que acepte GGUF.
- Latencia y throughput estimados (CPU, 4 hilos, `llama-server`, `temperature=0.0`): ~255,7 ms de media y ~200,3 ms de p50 en Q8_0; ~307,1 ms de media en Q5_K_M; ~336,3 ms de media en F16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acc@1 (Q8_0) | MinCER (Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jwtd-zenz-v3.2-small-r2` | no disponible | no disponible | 80,00 % | 3,41 % | CC BY-SA 4.0 | Hugging Face (safetensors + GGUF) |
| `zenz-v3.2-small` (base) | no disponible | no disponible | 84,50 % | 13,88 % | CC BY-SA 4.0 | Hugging Face |
| `jwtd-zenz-v3.1-small-r2` | no disponible | no disponible | 84,00 % | 1,16 % | CC BY-SA 4.0 (base) | Hugging Face |
| `zenz-v3.1-xsmall` (base) | no disponible | no disponible | 70,00 % | 4,71 % | CC BY-SA 4.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre Wikipedia en japonés, puede heredar los sesgos de ese corpus.
- Riesgo de alucinación: no se evalúa de forma específica; en tareas de conversión kana-kanji el riesgo se manifiesta como conversiones incorrectas más que como contenido inventado.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al japonés (`ja`); no se documenta soporte multilingüe ni longitud de contexto.
- Restricciones de licencia: CC BY-SA 4.0, lo que obliga a compartir obras derivadas bajo la misma licencia y a atribuir. El modelo base y el dataset JWTD también son CC BY-SA (4.0 y 3.0 respectivamente), por lo que las obligaciones de share-alike se acumulan.
- Caveat importante para producción: el conjunto de entrenamiento incluye los splits de evaluación de AJIMEE-Bench, por lo que las métricas publicadas no son una estimación limpia de generalización. Además, el modelo r2 obtiene un Acc@1 inferior al base (80,00 % frente a 84,50 % en Q8_0) aunque mejora notablemente el MinCER (3,41 % frente a 13,88 %), lo que indica un compromiso entre precisión exacta y distancia de edición.
- No se han publicado datos sobre el pipeline de inferencia, la tokenización específica del IME ni el comportamiento con entradas fuera de dominio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dtt-jp/jwtd-zenz-v3.2-small-r2
- Modelo base: https://huggingface.co/Miwa-Keita/zenz-v3.2-small
- Hub de la serie: https://huggingface.co/dtt-jp/jwtd-zenz
- Colección `jwtd-zenz-r2`: https://huggingface.co/collections/dtt-jp/jwtd-zenz-r2-6b29e1266ba5b0bd3692a1af
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Variantes relacionadas: https://huggingface.co/Miwa-Keita/zenz-v3.1-small , https://huggingface.co/Miwa-Keita/zenz-v3.1-xsmall , https://huggingface.co/Miwa-Keita/zenz-v3.2-xsmall , https://huggingface.co/Miwa-Keita/zenz-v3.5-xsmall
- Variantes ajustadas: https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-small-r1 , https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-small-r2 , https://huggingface.co/dtt-jp/jwtd-zenz-v3.1-xsmall-r2 , https://huggingface.co/dtt-jp/jwtd-zenz-v3.2-xsmall-r2 , https://huggingface.co/dtt-jp/jwtd-zenz-v3.5-xsmall-r2
