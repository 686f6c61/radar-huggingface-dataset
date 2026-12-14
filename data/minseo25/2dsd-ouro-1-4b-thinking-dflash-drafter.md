# minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter

## Resumen

El modelo `minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter` es un *drafter* (modelo borrador) para decodificación especulativa bidimensional (2DSD) concebido para acelerar la inferencia del modelo objetivo `ByteDance/Ouro-1.4B-Thinking`, un transformer con bucles iterativos de razonamiento. Lo desarrolla el autor de Hugging Face `minseo25` en el marco del proyecto de investigación SqueezeAILab (2DSD), y se publica bajo licencia Apache 2.0.

El problema que resuelve es la latencia de los modelos con bucles (*looped language models*): en lugar de generar token a token de forma autorregresiva, el drafter propone bloques de 16 tokens que el modelo objetivo verifica en paralelo, aprovechando que 2DSD verifica con el último bucle y preserva así la distribución de muestreo del objetivo. Con 378,5 millones de parámetros en pesos, cinco capas Transformer de anchura 2048 y reutilización de los embeddings y la LM head congelados del objetivo, el drafter reporta una aceleración media de 5,73× en throughput de decodificación sobre siete tareas de razonamiento y código en una H100 NVL.

Su relevancia actual radica en que demuestra que la decodificación especulativa se puede extender a arquitecturas con profundidad de cómputo variable (bucles), un patrón emergente en modelos de razonamiento, manteniendo las salidas greedy y la distribución de muestreo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de 5 capas con anchura oculta 2048 (DFlash), block size k = 16; sirve a todos los bucles r = 1..4 del objetivo |
| Parametros totales | 378.561.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del objetivo Ouro-1.4B-Thinking; no se especifica en la información) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,8 GB) |
| Modelo base | ByteDance/Ouro-1.4B-Thinking |
| Tipo de tarea | Decodificación especulativa (drafter), no generación autónoma |
| Entradas de contexto | Features de 5 capas del objetivo por bucle (índices 0-based 1, 6, 11, 16 y 21 de 24) |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas con la misma anchura oculta que el objetivo (2048) y un tamaño de bloque k = 16. Un único drafter sirve para todos los niveles de bucle r = 1, ..., R (con R = 4). Para cada bucle, el contexto de entrada combina las features del bucle R de los tokens ya confirmados con las features del bucle r de los tokens en vuelo, extraídas de cinco capas del objetivo (índices 1, 6, 11, 16 y 21 de las 24 capas). El drafter reutiliza los embeddings y la LM head congelados del modelo objetivo, mientras que el *mask embedding* se aprende.

El entrenamiento se realizó sobre rollouts de 13.000 prompts durante seis épocas con block size 16, muestreando las profundidades de entrenamiento r ∈ {1, 2, 3, 4} con probabilidades (0,5, 0,125, 0,125, 0,25). La decodificación es greedy por defecto; con `--temperature 0.6 --top-p 0.95` se muestrea. Como 2DSD verifica con el último bucle, el drafter conserva las salidas greedy y la distribución de muestreo del objetivo. No se documenta en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Aceleración de la decodificación del objetivo `ByteDance/Ouro-1.4B-Thinking` mediante propuesta de bloques de 16 tokens y verificación paralela.
- Soporte de profundidades de bucle r = 1, 2, 3 y 4 con un único modelo borrador.
- Preservación de las salidas greedy y de la distribución de muestreo del objetivo (verificación con el último bucle).
- Decodificación greedy por defecto y muestreo configurable (`--temperature 0.6 --top-p 0.95`).
- No es un modelo de generación autónomo: requiere el objetivo y el repositorio 2DSD para funcionar.
- Capacidades multilingües: no disponibles (no documentadas).
- Tool calling, agentes, visión o audio: no disponibles (no documentadas).

## Casos de uso

- Servicio de razonamiento matemático de baja latencia: el drafter acelera el objetivo Ouro-1.4B-Thinking en tareas como GSM8K o MATH-500, donde el informe reporta 566,3 y 612,8 tok/s frente a 127,0 y 120,0 tok/s autorregresivos, útil para asistentes interactivos que resuelven problemas paso a paso.
- Generación de código en pipelines de CI/CD: en HumanEval+ y MBPP+ se reportan 661,9 y 1182,9 tok/s (5,29× y 9,72×), lo que permite autocompletar y generar tests dentro de flujos automatizados con menor coste de GPU.
- Evaluación de modelos de razonamiento a gran escala: al mantener la distribución de muestreo del objetivo, sirve para lanzar benchmarks como AIME24/25, GPQA-Diamond u OlympiadBench con 5–6× más throughput sin cambiar los resultados estadísticos.
- Despliegue en GPUs de gama alta con concurrencia 1: el informe mide 662,0 tok/s de media geométrica en H100 NVL con decodificación greedy y R = 4, adecuado para entornos de investigación con una única petición activa.
- Prototipado de decodificación especulativa para modelos con bucles: el repositorio 2DSD permite comparar este drafter DFlash con el más reciente DFlash-2 mediante el flag `--drafter-type`, útil para estudiar el compromiso entre coste del borrador y aceleración.
- Investigación sobre arquitecturas de profundidad variable: al servir a los cuatro bucles con un solo modelo, facilita experimentos sobre cómo la profundidad de cómputo afecta a la calidad de las propuestas y a la tasa de aceptación.
- Integración en cuadernos de razonamiento con muestreo: con `--temperature 0.6 --top-p 0.95` se pueden generar múltiples trayectorias de solución manteniendo la distribución del objetivo, útil para *self-consistency* en problemas matemáticos.

## Benchmarks y rendimiento

Throughput de decodificación en tokens de salida por segundo (y speedup frente a autorregresivo), con respuestas repetitivas filtradas. Media geométrica sobre siete tareas, concurrencia 1, decodificación greedy, R = 4, H100 NVL. El modo autorregresivo es el modelo base en vLLM; 2DSD usa r1 = 1 y r2 = 2.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 127,0 | 566,3 | 4,46× |
| MATH-500 | 120,0 | 612,8 | 5,11× |
| HumanEval+ | 125,1 | 661,9 | 5,29× |
| MBPP+ | 121,7 | 1182,9 | 9,72× |
| AIME24/25 | 99,2 | 591,8 | 5,97× |
| GPQA-Diamond | 110,3 | 554,5 | 5,03× |
| OlympiadBench | 108,0 | 625,2 | 5,79× |
| Media | 115,5 | 662,0 | 5,73× |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, etc.) del drafter en la información disponible; los datos anteriores miden únicamente throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,8 GB en safetensors, a lo que hay que sumar la memoria del objetivo Ouro-1.4B-Thinking y las features de cinco capas por bucle.
- GPU recomendadas: el informe usa H100 NVL para las mediciones de throughput; no se documentan otras GPU.
- Cabe en GPU de consumo: no disponible (no se documenta; depende del objetivo y de la implementación del repositorio 2DSD).
- Opciones de despliegue: repositorio `SqueezeAILab/2DSD` con `python scripts/generate.py --model ouro-1.4b-thinking --target original --drafter-type dflash`; el modo autorregresivo de referencia usa vLLM. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 662,0 tok/s de media geométrica en H100 NVL con concurrencia 1, greedy y R = 4 (rango de 554,5 a 1182,9 tok/s según la tarea).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2dsd-ouro-1.4b-thinking-dflash-drafter | 378,5 M | no disponible | 662,0 tok/s medios (5,73× sobre autorregresivo, H100 NVL) | Apache 2.0 | Hugging Face (108 descargas, 0 likes) |
| 2dsd-ouro-1.4b-thinking-dflash2-drafter | no disponible | no disponible | no disponible | no disponible | Hugging Face (enlace en la model card) |
| ByteDance/Ouro-1.4B-Thinking (objetivo) | no disponible en la información | no disponible | 115,5 tok/s autorregresivos en vLLM (H100 NVL) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona junto al objetivo `ByteDance/Ouro-1.4B-Thinking` y al código de 2DSD; no puede usarse como generador independiente.
- Sesgos conocidos: no disponibles; al derivar del objetivo, hereda los sesgos de Ouro-1.4B-Thinking, que no se documentan en la información.
- Riesgo de alucinación: el drafter propone tokens que el objetivo verifica, por lo que la calidad final depende del objetivo; no se documentan tasas de aceptación ni de rechazo.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; los datos de entrenamiento son 13.000 prompts sin composición detallada.
- Restricciones de licencia: Apache 2.0, coherente con el modelo base; se incluye una copia de la LM head del objetivo, por lo que las obligaciones de atribución del objetivo aplican.
- Caveat de producción: las mediciones son con concurrencia 1 y decodificación greedy en H100 NVL; el rendimiento con lotes grandes, otras GPU o muestreo no está documentado.
- El proyecto es de investigación (SqueezeAILab), con 108 descargas y 0 likes en el Hub; no hay garantía de mantenimiento ni de soporte.
- El nombre del modelo incluye "dflash" y la model card remite a un drafter más reciente (DFlash-2) para el mismo objetivo; conviene verificar cuál usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Drafter DFlash-2: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter
- Repositorio de código: https://github.com/SqueezeAILab/2DSD
- Paper (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
