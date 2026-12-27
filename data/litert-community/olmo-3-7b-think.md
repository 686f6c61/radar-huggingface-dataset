# litert-community/Olmo-3-7B-Think

## Resumen
Olmo-3-7B-Think es un modelo de lenguaje denso de 7.298 millones de parámetros desarrollado por el Allen Institute for AI (Ai2), perteneciente a la familia Olmo 3 y diseñado para razonamiento con cadenas de pensamiento largas. Esta ficha corresponde a la conversión comunitaria de `litert-community` al formato `.litertlm` para el runtime LiteRT-LM de Google, orientada a ejecución en dispositivo (on-device) en Mac, PC con GPU y teléfonos Android de gama alta.

Las versiones publicadas son cuantizaciones int4 e int8 con contextos reducidos respecto al modelo original: 4.096 posiciones (y 2.048 en la variante para móvil), frente a las 65.536 del checkpoint de Ai2. Incluye tres artefactos principales (GPU int4 para ordenador, int4 e int8 para CPU) más una variante int4 con caché de 2.048 tokens para Galaxy S26.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 7B en hardware de consumo sin conexión a la nube, dentro del ecosistema de Google AI Edge, y porque el modelo base es completamente abierto (Apache 2.0) con el flujo de entrenamiento publicado en el artículo de Olmo 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención de ventana deslizante (24 capas) y atención completa (8 capas) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No disponible (modelo denso) |
| Longitud de contexto | 65.536 posiciones en el modelo original de Ai2; 4.096 en los archivos int4 e int8; 2.048 en el archivo int4_c2048 |
| Tipos de cuantizacion | int4 (GPU composite y estándar) e int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 32 capas, con 24 capas de atención de ventana deslizante (ventana de 4.096 posiciones) y 8 capas de atención completa colocadas cada cuarta capa. Las dimensiones son: tamaño oculto 4096, tamaño intermedio 11008, 32 cabezas de atención y 32 cabezas KV de 128 (atención multi-cabeza sin agrupación GQA). Emplea QK-norm sobre toda la anchura de proyección, bloque post-norm, RoPE con theta 500.000 y YaRN (factor 8 sobre 8.192 posiciones originales) aplicado en las capas de atención completa. El vocabulario tiene 100.278 tokens y las embeddings no están atadas.

Olmo 3, del que deriva el checkpoint, fue preentrenado sobre el dataset Dolma 3 y post-entrenado sobre las colecciones Dolci. El modelo base es `Olmo-3-1025-7B`, seguido de Think-SFT, Think-DPO y este checkpoint RLVR final. La fecha de corte de datos es diciembre de 2024. Toda la cadena de entrenamiento está documentada en el artículo de Olmo 3 (arXiv 2512.13961). En los archivos int8 e int4 de LiteRT-LM, cada capa mantiene una caché KV completa de longitud 4.096 posiciones, lo que determina el límite de contexto efectivo en la inferencia.

## Capacidades
- Generación de texto y razonamiento mediante cadenas de pensamiento extensas (el modelo piensa antes de responder, mediante etiquetas think).
- Razonamiento matemático y código, con especial énfasis en tareas que requieren razonamiento intermedio largo (AIME, MATH, HumanEval+, LiveCodeBench).
- Seguimiento de instrucciones (IFEval).
- Capacidades multilingües limitadas al inglés (dominio `en`).
- Sin soporte documentado de tool calling, function calling, visión, audio ni agentes en la información disponible.
- Ejecución local en dispositivo mediante LiteRT-LM, con backend CPU o GPU.

## Casos de uso
- Razonamiento matemático y de problemas de competición offline: permite resolver problemas tipo AIME o MATH directamente en un portátil con GPU, sin conexión a servicios externos.
- Generación y revisión de código en entornos aislados o sin nube: el modelo presenta buenos resultados en LiveCodeBench v3 y HumanEval+; puede usarse como asistente local de programación en equipos sin conexión.
- Asistente personal en escritorio con razonamiento paso a paso: los archivos GPU (4,30 GB) se ejecutan en Mac (M4 Max) y Windows (RTX 5080 Laptop) con LiteRT-LM 0.20.0 o superior, idóneos para aplicaciones de escritorio con privacidad estricta.
- Aplicación móvil de razonamiento en dispositivo: la variante `int4_c2048` (4,31 GB) está pensada para Galaxy S26 de 12 GB, con una caché limitada a 2.048 tokens; útil para asistentes offline de análisis de preguntas cortas.
- Inferencia en servidores sin GPU: la variante int4_gpu_composite ejecutada en backend CPU sobre un Ryzen 7 5800X con 4 hilos genera 8,7 tokens/s tras un prompt de 128 tokens y 4,9 tras uno de 3.000, suficiente para prototipos y procesamiento por lotes modestos.
- Educación y experimentación en PLN local: permite reproducir evaluaciones de modelos de razonamiento open source en hardware de consumo y comparar con otros modelos abiertos sin coste de API.

## Benchmarks y rendimiento
Resultados publicados por Ai2 para Olmo-3-7B-Think en su configuración de referencia (no en las cuantizaciones LiteRT):

| Benchmark | Resultado |
|---|---|
| MATH | 95.1 |
| AIME 2024 | 71.6 |
| AIME 2025 | 64.6 |
| BBH | 86.6 |
| HumanEval+ | 89.9 |
| LiveCodeBench v3 | 75.2 |
| IFEval | 88.2 |
| MMLU | 77.8 |
| GPQA | 46.2 |

Rendimiento medido de los archivos LiteRT-LM: 34,8 tok/s de decodificación en GPU con el int4 sobre Mac Studio M4 Max (litert-lm 0.18.0); 7,0 tok/s en Galaxy S26 con la variante `int4_c2048`; en CPU Linux (Ryzen 7 5800X, 4 hilos), el archivo GPU decodifica 8,7 tok/s con prompt de 128 tokens y 4,9 tok/s con prompt de 3.000 tokens. Con LiteRT-LM 0.21.0 en Mac, el archivo GPU lee prompts de 1.024 tokens 1,19 veces más rápido que el int4 y escribe 2,34 veces más rápido. Configuración recomendada por Ai2: temperatura 0,6, top_p 0,95 y max_tokens 32.768.

## Requisitos de hardware
- VRAM/memoria del archivo GPU (int4_gpu_composite, 4,30 GB): hasta 9,0 GB de memoria en Linux con caché activada; no usar `--cache no`, que la eleva a 33,8 GB.
- Archivo int8 (7,43 GB): primer arranque con 11,8 GB en Linux; hasta 50,5 GB en Mac con `--cache no`.
- Archivo int4 (4,31 GB): 31,1 GB con `--cache no` en Mac; uso mixto en GPU/CPU.
- GPU probadas: Mac con M4 Max (Mac Studio y MacBook), GeForce RTX 5080 Laptop GPU, Galaxy S26 de 12 GB (con archivo `int4_c2048`).
- Cabe en GPU de consumo con al menos ~9 GB de VRAM para el archivo GPU y en móviles de 12 GB para el archivo c2048.
- Plataformas de despliegue: LiteRT-LM 0.18.0 a 0.21.0 (recomendado 0.20.0+ para el archivo GPU). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia/throughput conocidos: 34,8 tok/s en Mac GPU (int4), 7,0 tok/s en Galaxy S26, 4,9-8,7 tok/s en CPU de escritorio.

## Comparativa con modelos similares
No se han publicado datos comparativos con otros modelos en la información disponible. Las alternativas equivalentes dentro de la familia serían `Olmo-3-7B-Instruct` (variante de instrucciones) y `Olmo-3-7B-Think` en su versión original de Ai2 en safetensors; sin embargo, no hay en la información disponible tablas comparativas entre ellas ni con modelos de otros autores como Qwen 2.5 7B o Llama 3.1 8B.

## Limitaciones y advertencias
- Contexto reducido en las cuantizaciones LiteRT: 4.096 tokens en int4/int8 y 2.048 en `int4_c2048`, frente a los 65.536 del modelo original; además, el texto de sistema, el prompt, el pensamiento y la respuesta deben caber juntos en el total.
- El modelo razona siempre antes de responder: en ocho preguntas de una línea, el pensamiento ocupó entre 200 y más de 2.000 tokens, lo que aumenta latencia y consumo de contexto.
- Puede alucinar idiomas distintos del inglés y tiene menos calidad fuera del inglés; el modelo solo está entrenado en inglés.
- Restricción de licencia: Apache 2.0 (uso comercial permitido), pero la conversión de litert-community depende de las licencias de LiteRT-LM y del modelo base.
- Problemática conocida: con LiteRT-LM 0.19.x, el archivo int4 copiaba incorrectamente números largos en prompts de más de 2.048 tokens.
- En el archivo GPU se imprimen unas 880 líneas `ERROR:` al arrancar (`allow_blockwise was not true`) aunque funciona correctamente.
- El archivo GPU requiere LiteRT-LM 0.20.0 o posterior; versiones anteriores no han sido probadas.
- La variante `int4_c2048` no se ha probado en un teléfono con la versión actual; el resultado de la versión anterior (16-10-2026) no garantiza el comportamiento actual.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/Olmo-3-7B-Think
- Archivo GPU: https://huggingface.co/litert-community/Olmo-3-7B-Think/blob/main/Olmo-3-7B-Think_int4_gpu_composite_v0200.litertlm
- Archivo para Galaxy S26: https://huggingface.co/litert-community/Olmo-3-7B-Think/blob/main/Olmo-3-7B-Think_int4_c2048.litertlm
- Archivo int8 para CPU: https://huggingface.co/litert-community/Olmo-3-7B-Think/blob/main/Olmo-3-7B-Think_int8.litertlm
- Modelo base (Ai2): https://huggingface.co/allenai/Olmo-3-7B-Think
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de conversión: https://github.com/john-rocky/hf-to-litertlm
- Artículo de Olmo 3: arXiv 2512.13961
