# markshugging/honey-tts

## Resumen

Honey TTS 1.1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por `markshugging` como un fork experimental y destilado de Caramel-2 (de Cloudy Softwares Inc., que a su vez se basa en VoxCPM2 de OpenBMB). El modelo está optimizado para Apple Silicon mediante la librería MLX y pesos cuantizados a 8 bits, con el objetivo de reducir el coste computacional y la memoria necesaria para generar audio en equipos de consumo.

La innovación principal reside en la destilación del decodificador de flujo (flow decoder) de 15 pasos a 6 pasos, la cuantización de los pesos del transformer a 8 bits y la decodificación del vocoder por fragmentos. Según el autor, en un MacBook Air M4 esto se traduce en una generación 6,8 veces más rápida que Caramel-2 (39,0 s frente a 265,3 s para 16 prompts) con un 63 % menos de memoria MLX pico (1,76 GB frente a 4,82 GB).

El modelo tiene 327.998.528 parámetros, un tamaño de repositorio de 1,4 GB y licencia Apache 2.0. Su relevancia actual radica en que demuestra que es posible ejecutar TTS de calidad en hardware Apple Silicon con recursos muy limitados, abriendo la puerta a aplicaciones locales de voz sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador de flujo (flow decoder) y vocoder; basada en VoxCPM2 vía Caramel-2 |
| Parametros totales | 327.998.528 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (pesos del transformer cuantizados); cuantizacion adicional no especificada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería MLX) |

## Arquitectura y entrenamiento

Honey TTS hereda la arquitectura de Caramel-2, que a su vez se construye sobre VoxCPM2 de OpenBMB. Se trata de un modelo de texto a voz compuesto por un transformer, un decodificador de flujo para la generación de características acústicas y un vocoder para la síntesis final de la onda de audio. El autor aplicó tres modificaciones técnicas clave: destilación del decodificador de flujo de 15 pasos a 6 pasos (realizada en una RTX 3090), cuantización de los pesos del transformer a 8 bits y decodificación del vocoder por fragmentos (chunked decoding).

En la versión 1.1 se añadió una técnica de condicionamiento por prefijo: el modelo recibe una grabación de su propia voz diciendo "You know what?" y continúa con el texto del usuario, de modo que solo se escucha la continuación. Esto reduce los fallos que ocurrían en el primer segundo de audio. Los pesos no cambiaron entre v1.0 y v1.1; solo se actualizó el código. Para el entrenamiento y la evaluación se seleccionaron y tokenizaron prompts en inglés del subconjunto Emilia-YODAS de Amphion (CC BY 4.0), accedido mediante un mirror CSV de Vyvo-Research cuya licencia no está especificada. El autor indica que trabajó con Claude Opus 5.5 y GPT-6.3 Astra en el código y la evaluación. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de voz (text-to-speech) en inglés a partir de texto.
- Control de voz, tono y semilla de inicio (seed), según los ejemplos de benchmark del autor.
- Generación de una sola toma (one take) por defecto, frente a las cuatro tomas de Caramel-2.
- Condicionamiento por prefijo de audio propio para reducir fallos en el primer segundo.
- Ejecución local en Apple Silicon mediante MLX.
- No se documentan capacidades de clonación de voz, multilingüismo, tool calling ni agentes.

## Casos de uso

- Síntesis de voz local en Mac: el modelo está diseñado para ejecutarse en Apple Silicon con MLX, por lo que es adecuado para aplicaciones de escritorio que necesiten generar audio sin conexión a la nube y con un consumo de memoria pico de 1,76 GB.
- Lectura de artículos y documentos: con 327 M de parámetros y generación rápida (39 s para 16 prompts en un M4 Air), permite convertir texto largo en audio en tiempo razonable para lectores de pantalla o podcasts locales.
- Asistentes de voz en el borde (edge): al caber en un portátil de 16 GB, puede integrarse en asistentes personales que respondan con voz sin depender de APIs externas.
- Prototipado de interfaces conversacionales: investigadores pueden generar muestras de audio rápidamente para evaluar diseños de diálogo o sistemas de interacción por voz.
- Generación de avisos y notificaciones habladas: su baja latencia y huella de memoria lo hacen apto para sistemas que emiten mensajes de voz cortos en aplicaciones locales.
- Evaluación comparativa de TTS destilados: sirve como referencia reproducible (con benchmark y pares de audio publicados) para estudiar el impacto de la destilación y la cuantización en calidad de voz.
- Integración en pipelines de audio en macOS: mediante la librería MLX y el código publicado en GitHub, puede incorporarse a flujos de generación de contenido que requieran voz en inglés.

## Benchmarks y rendimiento

El autor publica un benchmark comparativo frente a Caramel-2 en un MacBook Air M4 (16 GB) con 16 prompts:

| Metrica | Honey TTS 1.1 | Caramel-2 |
|---|---|---|
| Tiempo total (16 prompts) | 39,0 s | 265,3 s |
| Memoria MLX pico | 1,76 GB | 4,82 GB |
| Audio generado | 67,6 s | 71,0 s |
| Tomas por prompt | 1 | 4 (selecciona una) |
| Velocidad relativa | 6,8× más rápido | — |
| Diferencia por segundo de audio | 6,5× | — |

En la versión 1.0, con una toma cada uno, el autor reporta 2,6× de rendimiento de audio. No se han publicado resultados de benchmarks estándar (MOS, WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,76 GB de memoria MLX pico en el benchmark del autor (cuantización de 8 bits).
- GPU recomendadas: Apple Silicon (M4 MacBook Air de 16 GB en el benchmark). El entrenamiento de la destilación se realizó en una RTX 3090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA en inferencia (la librería es MLX).
- Opciones de despliegue: MLX (librería principal); el código de ejecución está en el repositorio de GitHub del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,0 s para 16 prompts (67,6 s de audio) en un M4 MacBook Air, tras un calentamiento previo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honey TTS 1.1 | 327.998.528 | No disponible | 39,0 s / 16 prompts; 1,76 GB pico | Apache 2.0 | Hugging Face (MLX) |
| Caramel-2 | No disponible | No disponible | 265,3 s / 16 prompts; 4,82 GB pico | No disponible en la información | Hugging Face |
| VoxCPM2 | No disponible | No disponible | No disponible | No disponible en la información | GitHub (OpenBMB) |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El autor reconoce pérdida de calidad frente a Caramel-2 y que una sola toma puede salir mal.
- El modelo está orientado a Apple Silicon (MLX); no se documenta soporte para otras plataformas de inferencia.
- La licencia Apache 2.0 exige mantener el archivo NOTICE y dar crédito a Cloudy al redistribuir.
- El dataset de entrenamiento proviene de Emilia-YODAS (CC BY 4.0) a través de un mirror CSV cuya licencia no está especificada, lo que introduce una incertidumbre legal sobre los datos.
- Es un fork experimental con solo 80 descargas y 1 like; no hay garantías de mantenimiento ni de robustez en producción.
- No se dispone de información sobre sesgos, tasas de alucinación (en TTS, artefactos o pronunciación incorrecta) ni límites de longitud de texto.

## Enlaces

- Hugging Face: https://huggingface.co/markshugging/honey-tts
- Repositorio GitHub: https://github.com/markschroedr/honey-tts
- Benchmark v1.1: https://github.com/markschroedr/honey-tts/blob/v1.1.0/benchmark-v1.1.json
- Benchmark v1.0: https://github.com/markschroedr/honey-tts/blob/v1.1.0/benchmark.json
- Código de entrenamiento: https://github.com/markschroedr/honey-tts/tree/v1.1.0/training
- Modelo base Caramel-2: https://huggingface.co/naklecha/caramel-2
- Cloudy / Caramel: https://cloudy.so/caramel
- VoxCPM2 (OpenBMB): https://github.com/OpenBMB/VoxCPM
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Mirror CSV Emilia-YODAS: https://huggingface.co/datasets/Vyvo-Research/emilia-yodas-en-csv
- Licencia: https://huggingface.co/markshugging/honey-tts/blob/main/LICENSE
- NOTICE: https://huggingface.co/markshugging/honey-tts/blob/main/NOTICE
