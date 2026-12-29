# mmalicki/mc-online-ten-minute-tts

## Resumen

mc-online-ten-minute-tts es un experimento de reproducción publicado por el usuario mmalicki en Hugging Face, orientado a la síntesis de voz (text-to-speech) en polaco mediante entrenamiento online incremental. No se trata de un modelo listo para producción, sino de una simulación de flujo de entrenamiento continuo sobre MC Speech Kanade, un corpus derivado de MC Speech de Mateusz Czyżnikiewicz, en el que el modelo se adapta a medida que llegan nuevas locuciones hasta acumular 600 segundos de audio.

El modelo emplea una arquitectura ligera basada en BiParaGRU: un bloque de codificador y dos de decodificador, con 23.688 pesos entrenables, inicialización fonética y un 5 % de dropout de fonemas. La contribución principal es metodológica: compara seis estrategias de entrenamiento online (control offline, última locución, replay uniforme, replay adaptativo, pérdidas locales y especulación) y mide su efecto con reconocimiento automático TinyASR y métricas de precisión de duraciones.

Su relevancia radica en documentar cómo se comporta el ajuste incremental con presupuestos muy reducidos de datos y cómputo, un escenario habitual en sistemas de TTS personalizados. Todos los resultados son diagnósticos exploratorios de un único hablante y el autor advierte explícitamente de que no establecen superioridad sobre el entrenamiento offline. El repositorio no incluye pesos publicados (0,0 GB) y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BiParaGRU con un codificador y dos bloques de decodificador, inicialización fonética y head suplementaria solo en entrenamiento |
| Parámetros totales | 23.688 pesos entrenables (según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el condicionamiento es por locución y secuencia de fonemas MFA |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Polaco (pl) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt); el repositorio no contiene pesos (0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador y dos decodificadores BiParaGRU con 23.688 pesos entrenables, inicialización fonética y un 5 % de dropout de fonemas. La supervisión de entrada no es texto en bruto sino fonemas y tiempos precalculados con MFA (Montreal Forced Aligner), junto con objetivos del profesor FSQ y pre-FSQ. La síntesis predice duraciones a partir de la secuencia de fonemas MFA, un vector de condicionamiento g1 fijo, FiLM full128 y el vocoder FARGAN. El head suplementario del método E se usa solo durante el entrenamiento.

El entrenamiento simula la disponibilidad de audio tras completar cada locución, con tres flujos de datos que parten de conjuntos aleatorios previos (semillas 73–75) y se amplían hasta justo por debajo de 600 segundos, sin usar transcripciones de desarrollo o comparación. El presupuesto es de round(segundos × 5/6) actualizaciones con batch de 16, asignadas de forma acumulativa por audio transcurrido, y el estado de Adam se conserva entre puntos de control. Se comparan los métodos A (control offline), B (última locución), C (replay uniforme), D (replay adaptativo por rareza fonética y error reciente), E (pérdidas locales con cortes de gradiente), G (microbatches) y una sonda especulativa F frente a su instantánea P. La planificación OneCycle de 1.000 pasos se detiene en 500 actualizaciones. No hay micrófono en directo, ruido de etiquetado ASR ni latencia de navegador en la simulación.

## Capacidades

- Síntesis de voz en polaco a partir de texto convertido previamente a fonemas MFA.
- Predicción de duraciones fonéticas y generación de audio con vocoder FARGAN.
- Evaluación acústica mediante reconocimiento automático TinyASR y error medio absoluto pre-FSQ.
- Ajuste incremental online con reanudación del estado del optimizador entre puntos de control.
- Reproducción completa mediante scripts proporcionados (onprep.py, online.py, micro.py, onstats.py).
- Soporte de predicción en CPU a partir de una secuencia MFA mediante onsay.py.
- No incluye tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Investigación sobre aprendizaje continuo en TTS: el repositorio permite reproducir el flujo online con semillas fijas y comparar los métodos A–G bajo presupuestos crecientes de 15 a 600 segundos.
- Personalización de voz con datos mínimos: el modelo parte de inicialización fonética y ajusta los pesos con presupuestos de segundos, útil para estudiar cuánta locución necesita un hablante nuevo.
- Evaluación de estrategias de replay: los manifiestos y scripts permiten medir cómo afecta la mezcla de ejemplos recientes y uniformes al CER con TinyASR.
- Estudio de decodificación especulativa en entrenamiento: la sonda F frente a P compara actualizaciones provisionales con etiquetas parciales desechables frente a la actualización estable.
- Prototipado de TTS para polaco en entornos con recursos limitados: el modelo de 23.688 parámetros puede ejecutarse en CPU para predicción de duraciones.
- Validación metodológica de simulaciones de streaming: el diseño con puntos de control a 15, 30, 60, 120, 300 y 600 segundos sirve como referencia para diseñar experimentos similares.

## Benchmarks y rendimiento

El autor publica CER medio (incluye espacios y cuenta los reconocimientos vacíos como eliminaciones) sobre tres semillas. Las dos primeras columnas usan las mismas 32 frases; la tercera usa 48 frases adicionales.

| Método | 5 min | 10 min | 10 min adicional |
|---|---:|---:|---:|
| A offline | 30,2 % | 19,1 % | 16,2 % |
| B solo última | 57,2 % | 37,8 % | 45,8 % |
| C replay uniforme | 30,3 % | 14,7 % | 18,1 % |
| D replay adaptativo | 31,2 % | 17,3 % | 17,8 % |
| E pérdidas locales | 42,8 % | 28,4 % | 25,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de TTS en la información disponible. El propio autor señala que A, C y D son próximos dentro de la incertidumbre y que los resultados no demuestran superioridad sobre el entrenamiento offline.

## Requisitos de hardware

- Inferencia en CPU: el modelo tiene 23.688 pesos entrenables y ofrece predicción de duraciones en CPU mediante onsay.py.
- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos que permitan medirla.
- GPU recomendadas: no disponibles; el entrenamiento reproduce los scripts con PyTorch 2.8 y CUDA, sin especificar modelo de GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: scripts propios (online.py, onsay.py, onlisten.py, forklisten.py); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la simulación excluye explícitamente la latencia de navegador y micrófono en directo.

## Comparativa con modelos similares

No disponible: la información proporcionada no describe modelos comparables de TTS en polaco de igual tamaño ni cifras de terceros.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mc-online-ten-minute-tts | 23.688 pesos entrenables | No aplica | CER 14,7 % (10 min, método C) | No disponible | Sin pesos en el repo |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados son diagnósticos exploratorios de un único hablante; el autor indica que no establecen superioridad sobre el entrenamiento offline.
- El CER puede verse inflado por el reconocedor TinyASR y por la inclusión de espacios y eliminaciones.
- La simulación no incluye micrófono en directo, ruido de etiquetado ASR ni latencia de navegador, por lo que no refleja un sistema en producción.
- Las características de Kanade almacenadas en caché pueden contener información de contexto completo, lo que introduce una fuga potencial en la sonda F.
- El repositorio no contiene pesos (0,0 GB), por lo que no es directamente desplegable sin reproducir el entrenamiento.
- La licencia no está declarada: el uso comercial queda sin aclarar y conviene consultar con el autor antes de cualquier explotación.
- Soporte exclusivo de polaco y de entrada fonética precalculada con MFA; no acepta texto en bruto ni otros idiomas.
- La evaluación se basa en un conjunto de 32 frases repetido en experimentos anteriores, lo que puede introducir sesgo de selección.
- El método G se añadió después de los resultados iniciales, y la comparativa F frente a P solo es válida entre esas dos variantes.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/mc-online-ten-minute-tts
- Dataset MC Speech Kanade: https://huggingface.co/datasets/mmalicki/mc-speech-kanade
- Dataset MC Speech original: https://huggingface.co/datasets/czyzi0/the-mc-speech-dataset
- Estudio de regularización de cinco minutos: https://huggingface.co/mmalicki/mc-five-minute-regularization
- Revisión del dataset Kanade: 941963acca2797bc092933d7cb0cefaa1451fa5d
