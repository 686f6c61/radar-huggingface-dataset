# millrace-ai/qwen-it-run-doom

## Resumen

qwen-it-run-doom es un artefacto de investigación publicado por millrace-ai que demuestra un uso poco convencional de pesos de red neuronal: partes de una partida de DOOM se ejecutan dentro de los pesos de un modelo de lenguaje cuantizado. El modelo base es Prism Ternary Bonsai 2 4B, derivado de Qwen3.5-4B, y el autor lo ha modificado para que ciertos checkpoints ejecuten rutinas de juego y muestreen píxeles de fotogramas de 80x50, mientras un runner en CPU gestiona la geometría del mapa, la proyección y parte de la lógica de juego.

El resultado reportado es de 359 decisiones de juego aceptadas en dos partidas, cada una produciendo un fotograma que coincide píxel a píxel con una repetición independiente del motor DOOM (PrBoom+ con recursos de Freedoom). No se trata de un modelo de propósito general ni de un chatbot: es una pieza de investigación sobre representación de cómputo en pesos cuantizados, empaquetada como 21 archivos GGUF con formato ternario empaquetado de 2 bits (PQ2_0).

La relevancia es doble. Por un lado, explora los límites de la cuantización extrema (2 bits ternarios) como sustrato de cómputo, no solo de inferencia. Por otro, ofrece un fixture reproducible con manifiesto, hashes SHA-256 y un runtime concreto (Prism b12128 sobre llama.cpp) para verificar las afirmaciones. La licencia de los pesos modificados es Apache-2.0, aunque los recursos derivados de Freedoom conservan sus términos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (declara `qwen35`, 33 bloques) |
| Parametros totales | 4.205.751.296 (recuento del Hub, solo shard compartido); ~4,96 mil millones de elementos de tensor por worker ensamblado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 posiciones (contexto fijo del puente de feedback en el fixture) |
| Tipos de cuantizacion | PQ2_0 (ternario empaquetado de 2 bits, ~97,5% de los elementos), F32, Q4_0, I32; sin tensores F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos modificados); recursos Freedoom bajo sus términos upstream; cabeceras Prism bajo MIT |
| Formato de pesos | GGUF (21 archivos de gameplay + 1 companion compartido `language-shared.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Prism Ternary Bonsai 2 4B, una variante ternaria de Qwen3.5-4B con 33 bloques transformer. Sobre ese checkpoint ya cuantizado, millrace-ai ha modificado pesos concretos para codificar rutinas de gameplay seleccionadas: ticker de arranque, ticker de giro inicial y sampler indexado, entre otros. El formato dominante es PQ2_0, un empaquetado ternario de 2 bits que cubre aproximadamente el 97,5% de los elementos de tensor de cada worker ensamblado; el resto son F32, Q4_0 e I32.

No se documenta en la información disponible el proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se describe es el mecanismo de ejecución: un checkpoint de visión Bonsai sin modificar observa el último fotograma y elige un movimiento entre los controles ofrecidos por el runner de CPU; checkpoints modificados ejecutan rutinas de juego y muestrean píxeles para fotogramas de 80x50 a través de Prism estándar. El runner de CPU gestiona geometría, proyección, planificación de dibujado y parte de la lógica, predice cada paso y valida las salidas de los checkpoints contra esa predicción. La decodificación usa un puente de feedback con contexto fijo de 2.048 posiciones.

## Capacidades

- Ejecución de rutinas de gameplay de DOOM codificadas en pesos (tickers de arranque, giro y sampler indexado).
- Muestreo de píxeles para fotogramas de 80x50 verificados contra replay independiente.
- Selección de acciones de visión: el checkpoint de visión sin modificar elige entre 8 y 11 controles por decisión.
- Predicción y validación de estado de juego por parte del runner de CPU (estado tipado y RNG ordenado).
- Reproducción determinista de partidas mediante fixture con manifiesto y hashes SHA-256.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, multilingüismo ni matemáticas en la información disponible.

## Casos de uso

- Investigación sobre cuantización extrema: usar los pesos PQ2_0 como banco de pruebas para estudiar qué cómputo puede codificarse en representaciones ternarias de 2 bits y cómo se degrada la fidelidad.
- Verificación de reproducibilidad: el fixture con manifiesto, archivo `repro/e1m4-opening-l4-b12128.tar.gz` y SHA-256 permite auditar las afirmaciones del autor en un entorno Linux x86-64 con CUDA 12.8.
- Estudio de híbridos modelo-CPU: analizar el reparto de responsabilidades entre el runner de CPU (geometría, proyección) y los checkpoints (rutinas y píxeles) como patrón de diseño para sistemas neuro-simbólicos.
- Docencia en sistemas de emulación: ilustrar cómo se representa estado de juego y RNG en pesos y cómo se valida contra un motor de referencia como PrBoom+.
- Benchmarking de runtimes de cuantización: comparar Prism b12128 frente a otras implementaciones de llama.cpp sobre los mismos GGUF y medir latencia por decisión (hasta 171,11 segundos en la publicación más larga documentada).
- Reproducción de resultados académicos: ejecutar las rutas A y B del Colab en una NVIDIA L4 y contrastar los 1.241 tics simulados y los 4.000 píxeles indexados por publicación.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Decisiones aceptadas (dos rutas) | 359 |
| Tics simulados verificados | 1.241 (coincidencia total con PrBoom+) |
| Pixeles indexados por publicacion | 4.000 (coincidencia total) |
| Ruta A (Colab, L4) | tic 764 tras 224 decisiones de vision |
| Ruta B (Colab, L4) | tic 479 tras 135 decisiones; apertura y reverso de puerta; sectores 18 y 19 |
| Contexto maximo usado en una publicacion | 6.360 posiciones |
| Latencia maxima por decision | 171,11 segundos (desde inicio de decision hasta aceptacion del host) |
| Controles ofrecidos por decision | 8-11 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño combinado de un worker (primario de ~662 MB + companion de 1.135 MB, ~1,80 GB) sugiere que cabe holgadamente en GPUs de consumo, aunque el runtime añade el proyector de visión Q8_0 y el modelo de visión upstream por separado.
- GPU recomendadas: NVIDIA L4 es la plataforma verificada en el fixture; no se documentan otras.
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos, pero no está verificado en la información disponible.
- Opciones de despliegue: Prism b12128 sobre llama.cpp (revisión `d7b28968306207fd176e7ff10796ccb6be607865`), Linux x86-64 con CUDA 12.8. No se documenta vLLM, Ollama ni TGI.
- Latencia: hasta 171,11 segundos por decisión en el peor caso reportado; no se ofrece throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen-it-run-doom | 4,2B (recuento Hub) | 2.048 | GGUF PQ2_0 | Apache-2.0 | Ejecucion de gameplay en pesos |
| Prism Ternary Bonsai 2 4B | ~4B | no disponible | GGUF PQ2_0 | no disponible | Modelo ternario base de proposito general |
| Qwen3.5-4B | ~4B | no disponible | safetensors | no disponible | LLM denso de proposito general |

La comparación con modelos de la misma categoría (ejecución de juego en pesos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: no se documentan capacidades de texto, código, matemáticas ni tool calling.
- Las dos rutas terminaron antes de la intermisión; el juego libre completo de entrada a salida permanece sin verificar según el propio autor.
- El recuento de parámetros del Hub (~4,2 mil millones) describe solo el shard compartido; el worker ensamblado contiene ~4,96 mil millones de elementos de tensor.
- La etiqueta automática F16 del Hub es incorrecta según el autor; el release no contiene tensores F16.
- Reproducir la campaña extendida requiere herramientas de host y cintas de comandos fuera del fixture de apertura.
- Los recursos derivados de Freedoom, incluidos los codificados en modelos o paquetes de replay, conservan los términos upstream de Freedoom, no Apache-2.0.
- El arnés original del proyecto se suministra para ejecutar el fixture y no tiene licencia de código fuente separada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el dominio está acotado a la validación contra PrBoom+.
- Para un snapshot fijo debe descargarse desde una revisión de commit concreta; el manifiesto del fixture tiene SHA-256 `0ac5f63bb1a774da087016929065b01919db4c12b319ffed5a63e7ba78f583a9`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/qwen-it-run-doom
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Revisión fijada del base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf/tree/50ebba61be85e5be07e8083db468ace0fc1bac43
- Repositorio del proyecto: https://github.com/tim-osterhus/qwen-it-run-doom
- Runtime Prism (llama.cpp): https://github.com/PrismML-Eng/llama.cpp/tree/d7b28968306207fd176e7ff10796ccb6be607865
- Instrucciones de replay: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/README.md
- Manifiesto del fixture: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/manifest.json
- Archivo del fixture: https://huggingface.co/millrace-ai/qwen-it-run-doom/resolve/main/repro/e1m4-opening-l4-b12128.tar.gz
- Inventario de workers de ruta: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/repro/route-workers.json
- Atribución y cambios: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/CHANGES.md
- Aviso Bonsai: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/NOTICE.txt
- Licencia Freedoom: https://huggingface.co/millrace-ai/qwen-it-run-doom/blob/main/licenses/Freedoom-COPYING.adoc
- Resultados Colab: https://github.com/tim-osterhus/qwen-it-run-doom/blob/main/docs/e1m4-colab.md
