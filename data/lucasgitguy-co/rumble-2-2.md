# Lucasgitguy-co/Rumble-2.2

## Resumen

Rumble-2.2 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Lucasgitguy-co, derivado de Reson8/Rumble-2-Flash mediante la fusión de un único LoRA multilingüe. El modelo se construye sobre la arquitectura Qwen3-ASR, que actúa como base de un proceso de destilación desde Cohere Transcribe 2.0, y cuenta con aproximadamente 508,6 millones de parámetros.

El objetivo principal de esta iteración es mejorar el rendimiento en galés y suajili, los dos idiomas sobre los que se entrenó específicamente el adaptador LoRA, mientras se mantiene el soporte para el resto de idiomas del modelo base. La model card advierte explícitamente de que la puerta de publicación (release gate) ha fallado: aunque Rumble-2.2 es la mejor variante medida para galés y para suajili en Common Voice, en el resto de idiomas el rendimiento es igual o ligeramente peor que el modelo base.

Su relevancia radica en que es un modelo compacto (508 millones de parámetros, ~1 GB en el repositorio) con licencia Apache 2.0, que se distribuye también en formatos GGUF, ONNX y OpenVINO, lo que facilita su despliegue en entornos con recursos limitados y su integración en pipelines de transcripción multilingüe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para ASR), destilada desde Cohere Transcribe 2.0 |
| Parámetros totales | 508.631.552 (~508,6 M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles de forma explícita en la model card; se ofrecen versiones GGUF, ONNX y OpenVINO |
| Idiomas soportados | 16 declarados: cy, sw, ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); además GGUF, ONNX y OpenVINO |

## Arquitectura y entrenamiento

Rumble-2.2 se obtiene a partir de Reson8/Rumble-2-Flash, un modelo de reconocimiento automático del habla basado en Qwen3-ASR, al que se le fusiona un único adaptador LoRA multilingüe. El adaptador se entrenó sobre galés y suajili (usando datos de FLEURS y Common Voice) y sobre discurso de YouTube en 13 idiomas etiquetado con Cohere Transcribe 2.0. No se especifica en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

La innovación técnica principal es la fusión del LoRA en un único modelo plano, sin necesidad de enrutamiento de adaptadores, lo que permite convertir los pesos a todos los runtimes habituales (GGUF, ONNX, OpenVINO) y simplifica el despliegue. La model card también documenta que los 13 idiomas destilados con Cohere terminaron igual o ligeramente peores que el modelo original, y que cuatro idiomas no entrenados empeoraron de forma medible.

## Capacidades

- Reconocimiento automático del habla en 16 idiomas declarados: galés, suajili, árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción de audio con decodificación greedy y especificación de idioma en la inferencia, según la metodología de evaluación documentada.
- Evaluación en métricas WER (word error rate) para la mayoría de idiomas y CER (character error rate) para japonés, coreano, chino y tailandés.
- Compatibilidad con la librería transformers (pipeline `automatic-speech-recognition`).
- Distribución en múltiples formatos de ejecución: safetensors, GGUF, ONNX y OpenVINO.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido. El modelo es estrictamente un sistema ASR.

## Casos de uso

- Transcripción de audio en galés y suajili: es el caso de uso principal y el único donde Rumble-2.2 supera a sus alternativas. Se usaría para transcribir grabaciones en estos idiomas con una mejora medible respecto a Rumble-2.1 (WER de 36,39 frente a 38,23 en FLEURS galés) y respecto al modelo base.
- Integración en aplicaciones de transcripción multilingüe en producción: al ser un modelo de 508 M de parámetros y ~1 GB en disco, puede desplegarse en servidores modestos o incluso en dispositivos con GPU de gama media, sirviendo como motor ASR único para los 16 idiomas declarados.
- Transcripción de contenido de YouTube en 13 idiomas: el LoRA se entrenó con discurso de YouTube etiquetado con Cohere Transcribe 2.0, por lo que el modelo está adaptado a ese dominio de audio.
- Evaluación comparativa de modelos ASR: la model card incluye tablas detalladas con intervalos de confianza (bootstrap pareado de 2.000 remuestreos) que permiten usar Rumble-2.2 como referencia en estudios de ablación de adaptadores LoRA multilingües.
- Despliegue en entornos con restricciones de memoria: las versiones GGUF, ONNX y OpenVINO permiten ejecutar el modelo en CPU, dispositivos embebidos o con cuantización reducida, algo relevante para aplicaciones de transcripción offline.
- Procesamiento de audio en tiempo real o cuasi real: con 508 M de parámetros y decodificación greedy, el modelo es adecuado para pipelines de transcripción de baja latencia donde no se requiere un modelo de mayor tamaño.

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden a WER (o CER en japonés, coreano, chino y tailandés) en el conjunto de test de FLEURS, con decodificación greedy, float16 y MPS. La model card advierte que la puerta de publicación ha fallado.

### Resultados FLEURS (WER/CER en %, menor es mejor)

| Idioma | Clips | Entrenado | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 | Diferencia 2.2 vs referencia (IC 95%) |
|---|---:|---|---:|---:|---:|---|
| Galés | 1021 | Sí | 44,09 | 38,23 | 36,39 | -2,71 a -0,91 vs 2.1 |
| Suajili | 487 | Sí | 65,84 | 26,63 | 28,39 | +0,77 a +2,75 vs 2.1 |
| Árabe | 300 | Sí | 18,68 | n/a | 20,42 | +0,93 a +2,59 vs base |
| Alemán | 300 | Sí | 5,22 | n/a | 5,57 | -0,03 a +0,73 vs base |
| Griego | 300 | Sí | 11,28 | n/a | 12,78 | +0,79 a +2,20 vs base |
| Inglés | 300 | No | 5,51 | n/a | 5,07 | -1,12 a +0,06 vs base |
| Español | 300 | Sí | 4,29 | n/a | 4,37 | -0,30 a +0,44 vs base |
| Francés | 300 | Sí | 6,39 | n/a | 6,42 | -0,36 a +0,41 vs base |
| Italiano | 300 | Sí | 3,44 | n/a | 3,76 | -0,06 a +0,68 vs base |
| Japonés (CER) | 300 | Sí | 7,81 | n/a | 8,35 | +0,01 a +1,06 vs base |
| Coreano (CER) | 300 | Sí | 6,21 | n/a | 6,61 | +0,16 a +0,67 vs base |
| Neerlandés | 300 | Sí | 7,89 | n/a | 7,93 | -0,51 a +0,62 vs base |
| Polaco | 300 | Sí | 7,55 | n/a | 8,32 | +0,19 a +1,37 vs base |
| Portugués | 300 | Sí | 5,18 | n/a | 5,23 | -0,27 a +0,37 vs base |
| Vietnamita | 300 | Sí | 6,97 | n/a | 7,32 | -0,04 a +0,76 vs base |
| Chino (CER) | 300 | Sí | 9,04 | n/a | 9,25 | -0,26 a +0,75 vs base |
| Ruso | 300 | No | 7,46 | n/a | 7,69 | -0,20 a +0,70 vs base |
| Hindi | 300 | No | 13,47 | n/a | 15,24 | +1,15 a +2,42 vs base |
| Turco | 300 | No | 7,40 | n/a | 8,25 | +0,29 a +1,36 vs base |
| Sueco | 300 | No | 11,37 | n/a | 12,32 | +0,20 a +1,67 vs base |
| Indonesio | 300 | No | 6,17 | n/a | 6,86 | +0,21 a +1,18 vs base |
| Tailandés (CER, re-puntuado) | 300 | No | 8,81 | n/a | 9,31 | -0,05 a +1,13 vs base |

### Resultados Common Voice 17 test (WER en %)

| Idioma | Clips | Rumble-2-Flash | Rumble-2.1 | Rumble-2.2 |
|---|---:|---:|---:|---:|
| Galés | 500 | 47,30 | 56,03 | 38,34 |
| Suajili | 500 | 77,72 | 47,46 | 42,56 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona en la model card. Con 508,6 M de parámetros, en float16 el modelo ocupa aproximadamente 1 GB de pesos; en cuantizaciones de 4 bits bajaría a unos 250-300 MB, aunque estos valores son estimaciones y no están confirmados por el autor.
- GPU recomendadas: no especificadas. La evaluación se realizó en un Mac con MPS y float16, lo que indica que el modelo funciona en hardware de Apple Silicon.
- Compatibilidad con GPU de consumo: por tamaño (~1 GB en float16), es plausible que quepa en GPUs de consumo como RTX 3060, RTX 4090 o similares, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), GGUF, ONNX y OpenVINO, según los repositorios enlazados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formatos | Rendimiento relativo |
|---|---|---|---|---|---|
| Rumble-2.2 | ~508,6 M | 16 | Apache 2.0 | safetensors, GGUF, ONNX, OpenVINO | Mejor en galés y suajili (Common Voice); igual o peor en el resto |
| Rumble-2.1 | No disponible | No disponible | No disponible | No disponible | Mejor en suajili FLEURS (26,63 vs 28,39); peor en galés |
| Rumble-2-Flash | No disponible | No disponible | No disponible | No disponible | Base; peor en galés y suajili, mejor o igual en el resto |

La model card recomienda usar Rumble-2.2 para galés, Rumble-2.1 para suajili en FLEURS y Rumble-2-Flash para cualquier otro idioma. No se dispone de comparativas con modelos ASR externos (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- La puerta de publicación (release gate) ha fallado según el propio autor: el modelo no cumple los criterios de calidad establecidos.
- En 13 idiomas destilados con Cohere, el rendimiento es igual o ligeramente peor que el modelo base.
- Cuatro idiomas no entrenados (ruso, hindi, turco, sueco, indonesio y tailandés, según la tabla) empeoraron de forma medible; en hindi la degradación es de +1,15 a +2,42 puntos de WER.
- En suajili sobre FLEURS, Rumble-2.2 es peor que Rumble-2.1 (28,39 frente a 26,63).
- Los resultados se obtuvieron con decodificación greedy y float16 en MPS; los números pueden variar en CUDA BF16 (la model card señala diferencias de ~0,5 puntos en galés entre MPS y CUDA).
- El modelo es exclusivamente ASR: no soporta generación de texto, razonamiento, tool calling ni agentes.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo ASR la principal fuente de error es la transcripción incorrecta (WER elevado en idiomas de bajos recursos como galés y suajili).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Reson8/Rumble-2-Flash puede tener condiciones adicionales no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-GGUF
- Versión ONNX: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Versión OpenVINO: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Versión anterior: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Versión posterior: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
