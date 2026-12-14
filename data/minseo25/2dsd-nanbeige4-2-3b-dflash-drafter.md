# minseo25/2dsd-nanbeige4.2-3b-dflash-drafter

## Resumen

El modelo `2dsd-nanbeige4.2-3b-dflash-drafter`, publicado por el usuario `minseo25`, es un *drafter* (modelo borrador) de decodificación especulativa diseñado para acelerar la inferencia de `Nanbeige/Nanbeige4.2-3B`, un modelo base de tipo *looped language model* (modelo de lenguaje con bucles iterativos). Forma parte del proyecto 2DSD (*Two-Dimensional Speculative Decoding for Looped Language Models*), desarrollado por el laboratorio SqueezeAILab, y su función es proponer bloques de tokens candidatos que el modelo objetivo verifica, manteniendo exactamente la distribución de salida del modelo base.

El drafter cuenta con 1.273.271.552 parámetros totales según los metadatos del Hub, aunque su arquitectura interna es mucho más ligera: cinco capas Transformer con el ancho oculto del modelo objetivo (3072) y un tamaño de bloque k = 16. Un único drafter sirve para todos los niveles de bucle r = 1, ..., R (con R = 2), lo que reduce el coste de mantener borradores específicos por iteración.

Su relevancia actual radica en que la decodificación especulativa es una de las técnicas más eficaces para reducir la latencia de generación sin degradar la calidad, y este modelo demuestra que puede aplicarse también a arquitecturas con bucles iterativos. El autor reporta una aceleración media de 2,47× en throughput de decodificación sobre el modelo base en una H100 NVL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter de decodificación especulativa), 5 capas, ancho oculto 3072, block size k = 16 |
| Parametros totales | 1.273.271.552 (1,27 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de cinco capas que comparte el ancho oculto del modelo objetivo (3072) y emplea las embeddings y la LM head congeladas de `Nanbeige/Nanbeige4.2-3B`, además de una *mask embedding* aprendida. Para cada nivel de bucle r, el contexto de entrada combina características del bucle R (el último) de los tokens ya confirmados con características del bucle r de los tokens en curso, extraídas de cinco capas del modelo objetivo (índices 0-based 1, 6, 10, 14 y 19 de 22). Un único drafter atiende todos los niveles de bucle r = 1, ..., R, con R = 2.

El entrenamiento se realizó sobre *rollouts* de 13.000 prompts durante seis épocas, con tamaño de bloque 16 y profundidades de entrenamiento r ∈ {1, 2} muestreadas de forma uniforme. La verificación se realiza con el último bucle, de modo que 2DSD conserva las salidas greedy y la distribución de muestreo del modelo objetivo. La decodificación es greedy por defecto; con `--temperature 0.6 --top-p 0.95` se activa el muestreo.

## Capacidades

- Generación de texto acelerada mediante decodificación especulativa sobre `Nanbeige/Nanbeige4.2-3B`.
- Propuesta de bloques de tokens candidatos (k = 16) que el modelo objetivo verifica en paralelo.
- Soporte de múltiples niveles de bucle (r = 1, ..., R con R = 2) con un único drafter.
- Preservación de las salidas greedy y de la distribución de muestreo del modelo objetivo.
- Compatibilidad con tareas de razonamiento matemático, generación de código y preguntas de conocimiento evaluadas en el paper (GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond, OlympiadBench).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Servicio de inferencia de baja latencia: desplegar el drafter junto a `Nanbeige/Nanbeige4.2-3B` para reducir el tiempo por token en producción, aprovechando la aceleración media de 2,47× reportada en H100 NVL.
- Razonamiento matemático interactivo: el drafter acelera tareas como GSM8K y MATH-500 (2,50× y 2,78× respectivamente), útil en asistentes educativos o tutores que resuelven problemas paso a paso.
- Generación de código en pipelines de desarrollo: con aceleraciones de 2,75× en HumanEval+ y 2,40× en MBPP+, es adecuado para autocompletado o generación de tests en entornos de CI/CD donde la latencia importa.
- Evaluación de modelos con bucles iterativos: investigadores que estudian *looped language models* pueden usar este drafter como referencia para medir el impacto de la decodificación especulativa en arquitecturas no estándar.
- Despliegue en entornos con GPU de gama alta: el modelo está pensado para servirse con el repositorio 2DSD sobre GPUs como la H100 NVL, donde el throughput medido alcanza 378,2 tok/s de media.
- Experimentación académica: el código y el paper están disponibles en SqueezeAILab/2DSD, lo que permite reproducir los resultados y adaptar el drafter a otros modelos objetivo.
- Comparación de estrategias de decodificación: sirve como base para comparar decodificación especulativa frente a autoregresiva en tareas de razonamiento y código.

## Benchmarks y rendimiento

Throughput de decodificación en tokens de salida por segundo (aceleración frente a autoregresivo), con respuestas repetitivas filtradas. Media geométrica sobre siete tareas, concurrencia 1, decodificación greedy, R = 2, H100 NVL.

| Tarea | Autoregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 158,1 | 394,9 (2,50×) |
| MATH-500 | 156,3 | 434,8 (2,78×) |
| HumanEval+ | 159,5 | 439,4 (2,75×) |
| MBPP+ | 159,7 | 383,6 (2,40×) |
| AIME24/25 | 146,8 | 375,7 (2,56×) |
| GPQA-Diamond | 148,6 | 292,3 (1,97×) |
| OlympiadBench | 145,4 | 348,2 (2,39×) |
| Media | 153,4 | 378,2 (2,47×) |

El autoregresivo corresponde al modelo base en vLLM; 2DSD usa r₁ = 1. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, etc.) del drafter en la información disponible, ya que su función es acelerar sin alterar las salidas del modelo objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,5 GB en safetensors y el drafter tiene 1,27 mil millones de parámetros, por lo que en fp16 rondaría unos 2,5 GB adicionales al modelo objetivo.
- GPU recomendadas: H100 NVL es la GPU usada en las mediciones del autor; no se documentan otras.
- Cabe en GPU consumer: no disponible; no se especifica compatibilidad con RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: repositorio `SqueezeAILab/2DSD` (script `scripts/generate.py`); el modelo base se sirve en vLLM para la línea base autoregresiva. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 378,2 tok/s de media en H100 NVL con concurrencia 1 y decodificación greedy (ver tabla de benchmarks).

## Comparativa con modelos similares

No se dispone de información sobre otros drafters de decodificación especulativa comparables en la documentación proporcionada. La única referencia directa es el modelo objetivo `Nanbeige/Nanbeige4.2-3B`, del que este drafter deriva y con el que se compara en la tabla de throughput (153,4 tok/s autoregresivo frente a 378,2 tok/s con 2DSD).

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 2dsd-nanbeige4.2-3b-dflash-drafter | 1,27 mil millones | No disponible | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.2-3B (objetivo) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros drafters comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El drafter está entrenado específicamente para `Nanbeige/Nanbeige4.2-3B`; no es un modelo de propósito general y no debe usarse de forma independiente.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación: no aplica de forma directa, ya que las salidas se verifican contra el modelo objetivo y se preserva su distribución; aun así, el modelo base puede alucinar.
- Limitaciones de contexto e idioma: no disponibles; no se especifican ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0, la misma que `Nanbeige/Nanbeige4.2-3B`, del que deriva; incluye una copia de la LM head del objetivo.
- Requiere el repositorio 2DSD para su uso; no se documenta integración con frameworks de inferencia estándar como vLLM, llama.cpp u Ollama.
- El rendimiento medido se limita a H100 NVL con concurrencia 1 y decodificación greedy; no se reportan resultados con mayor concurrencia ni en otras GPUs.
- El modelo se creó en noviembre de 2026 y se actualizó en diciembre de 2026; la información disponible es limitada (142 descargas, 1 like).

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-dflash-drafter
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio de código: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
