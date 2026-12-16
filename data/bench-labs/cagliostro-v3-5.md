# bench-labs/cagliostro-v3.5

## Resumen

cagliostro-v3.5 es un modelo de lenguaje causal de 146 millones de parámetros desarrollado por bench-labs. Se trata de un checkpoint final de cagliostro-v3 al que se le aplicó una etapa adicional de entrenamiento corta (0,39B de tokens) que mezcla los datos de cooldown del propio v3 con texto instructivo y de libros de texto procedente de Cosmopedia. La arquitectura, el tokenizador y el resto de hiperparámetros se mantienen idénticos a los de v3, acumulando un total de 75,39B de tokens de entrenamiento.

El modelo está orientado a ser un language model base de tamaño reducido (sub-150M), compitiendo directamente con SmolLM2-135M y SmolLM-135M. Su relevancia radica en que, con menos de la mitad de tokens de entrenamiento que SmolLM2-135M (75,4B frente a 2T), consigue situarse ligeramente por delante en el índice de la Open SLM Leaderboard, lo que sugiere una receta de datos y post-entrenamiento particularmente eficiente. El modelo se distribuye bajo licencia Apache 2.0 y soporta únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal |
| Parametros totales | 146.352.000 (146M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32 en el repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

cagliostro-v3.5 es un transformer decoder-only de 146M de parámetros con la misma arquitectura y tokenizador que cagliostro-v3. El entrenamiento total asciende a 75,39B de tokens, de los cuales 75B corresponden a v3 y 0,39B a la etapa adicional de post-entrenamiento. Esta etapa partió del paso 762.939 de v3 (pesos y estado de AdamW) y ejecutó 4.000 pasos con 98.304 tokens por paso, learning rate con warmup de 200 pasos hasta 3e-4 seguido de decaimiento coseno hasta cero (una décima parte del peak de v3, que era 3e-3), y AdamW con weight decay de 0,01. El entrenamiento se realizó en una única RTX PRO 6000 Blackwell durante aproximadamente 41 minutos a 162.000 tokens por segundo.

La mezcla de datos de esta etapa combina el cooldown de v3 escalado al 55% (FineWeb-Edu deduplicado 20,35%, Cosmopedia v2 13,75%, FineMath 3+ 8,25%, OpenMathInstruct-2 7,15%, SmolTalk 2,75%, DCLM-Baseline 2,75%) con un 45% adicional de Cosmopedia v1: 30% tutoriales estilo WikiHow (174M tokens, vistos unas 0,7 veces) y 15% libros de texto de OpenStax, Khan Academy y Stanford (primeros 150M tokens). La selección del checkpoint se hizo mediante seis ejecuciones paralelas con distintas semillas y mezclas, exigiendo superar a SmolLM2-135M en dos semillas independientes. No se documenta el uso de RLHF ni DPO en esta etapa; la variante chat (cagliostro-v3.5-chat) se obtiene con una época de SFT sobre smol-smoltalk.

## Capacidades

- Generación de texto en inglés como modelo base (causal language model).
- Razonamiento aritmético y matemático, evaluado mediante ArithMark-3 (45,30) y ArithMark-4 (34,12).
- Comprensión de sentido común y conocimiento general, evaluado con HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Capacidad de seguir instrucciones y mantener turnos de conversación únicamente en la variante chat (cagliostro-v3.5-chat), que además respeta system prompts.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (tag `language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación y etiquetado de texto en inglés: el modelo puede utilizarse como backbone para tareas de clasificación zero-shot o few-shot en pipelines de procesamiento de documentos, aprovechando su tamaño reducido para despliegues con latencia baja.
- Generación de texto en dispositivos con recursos limitados: con 146M de parámetros en float32 (unos 0,6 GB de repo), cabe en GPUs consumer de gama baja y en CPUs modernas, lo que lo hace apto para aplicaciones de escritorio o edge.
- Evaluación comparativa de recetas de entrenamiento: su documentación detallada de mezclas de datos, hiperparámetros y curvas de pérdida lo convierte en un caso de estudio útil para investigadores que diseñan recetas de preentrenamiento eficientes en tokens.
- Prototipado rápido de aplicaciones de lenguaje natural: al cargarse con `transformers` y safetensors, permite iterar sobre prompts y tareas en entornos de desarrollo sin necesidad de infraestructura GPU dedicada.
- Investigación en alineación y SFT: la disponibilidad de la variante chat entrenada con smol-smoltalk facilita experimentos sobre seguimiento de instrucciones en modelos pequeños.
- Generación de texto educativo y de divulgación: el énfasis de su mezcla de datos en Cosmopedia (tutoriales WikiHow y libros de texto) lo hace adecuado para tareas de generación de contenido explicativo en inglés.
- Benchmarking de modelos sub-150M: sirve como referencia en la Open SLM Leaderboard para comparar arquitecturas y recetas de datos en la categoría de modelos pequeños.

## Benchmarks y rendimiento

Resultados zero-shot medidos con lm-evaluation-harness y el script ArithMark-3 de la leaderboard, sobre los pesos float32 del repositorio:

| Benchmark | Metrica | Resultado |
|---|---|---|
| HellaSwag | acc_norm | 43,41 |
| ARC-Easy | acc_norm | 53,75 |
| ARC-Challenge | acc_norm | 29,35 |
| PIQA | acc_norm | 68,06 |
| ArithMark-3 | acc_norm | 45,30 |
| Open SLM Index (en publicacion) | — | 27,49 |
| ArithMark-4 (leaderboard team) | acc_norm | 34,12 |
| Intelligence Index (actual) | — | 24,49 |

Comparativa publicada por el autor con otros modelos sub-150M:

| Modelo | Parametros | Tokens | Index en publicacion | Intelligence Index actual |
|---|---:|---:|---:|---:|
| cagliostro-v3.5 | 146M | 75,4B | 27,49 | 24,49 |
| SmolLM2-135M | 135M | 2T | 27,13 | 23,95 |
| cagliostro-v3 | 146M | 75B | 26,55 | 23,90 |
| SmolLM-135M | 135M | 600B | 25,74 | 23,18 |
| GPT-X2.5-135M | 135M | 75B | 25,17 | 22,37 |
| Haidass1.5-143M | 143M | 400B | 25,07 | 22,05 |

El autor advierte que, re-evaluado en el mismo harness, SmolLM2-135M obtiene 27,01 y cagliostro-v3.5 queda 0,48 por delante, pero el intervalo de confianza al 95% mediante bootstrap emparejado es [-0,82, +1,75], por lo que no se puede afirmar superioridad estadísticamente significativa sobre SmolLM2-135M en estos cinco benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 0,6 GB para los pesos (el repositorio ocupa 0,6 GB); en cuantizaciones de 8 bits o 4 bits el consumo bajaría a la mitad o un cuarto, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el propio entrenamiento se realizó en una RTX PRO 6000 Blackwell, pero la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU o CPU.
- Opciones de despliegue: compatible con `transformers` (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible para inferencia; el autor reporta 162.000 tokens por segundo durante el entrenamiento en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Index actual | Disponibilidad |
|---|---:|---|---|---:|---|
| cagliostro-v3.5 | 146M | no disponible | apache-2.0 | 24,49 | Hugging Face |
| SmolLM2-135M | 135M | no disponible | no disponible en la informacion | 23,95 | Hugging Face |
| SmolLM-135M | 135M | no disponible | no disponible en la informacion | 23,18 | Hugging Face |
| cagliostro-v3 | 146M | no disponible | apache-2.0 | 23,90 | Hugging Face |

Las cifras de Intelligence Index proceden de la Open SLM Leaderboard tal como las publica el autor. La comparativa con SmolLM2-135M debe interpretarse con cautela: la diferencia de 0,54 puntos en el índice actual no es estadísticamente significativa según el bootstrap reportado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre corpus web (FineWeb-Edu, DCLM-Baseline, Cosmopedia), es previsible que hereda sesgos de esos datasets, pero el autor no documenta análisis específicos.
- Riesgo de alucinación: no disponible; el autor no publica evaluaciones de factualidad ni de tasa de alucinación.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Limitaciones de idioma: el modelo solo soporta inglés (`language: en`); su uso en castellano u otros idiomas no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveat para producción: al ser un modelo base (no instruct), no está optimizado para seguir instrucciones ni para mantener conversaciones; para esos casos debe usarse la variante chat. La comparativa con SmolLM2-135M no alcanza significación estadística en los benchmarks evaluados.
- El modelo se entrenó con una única GPU y un presupuesto total de 75,4B de tokens, muy inferior al de la mayoría de modelos comparables; esto puede limitar su cobertura de conocimiento general frente a modelos entrenados con billones de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bench-labs/cagliostro-v3.5
- Variante chat: https://huggingface.co/bench-labs/cagliostro-v3.5-chat
- Modelo base anterior: https://huggingface.co/bench-labs/cagliostro-v3
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
