# markshugging/honey-tts

## Resumen

Honey TTS v1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario de Hugging Face markshugging, presentado como un fork experimental y destilado de Caramel-2 (de Cloudy Softwares Inc.), que a su vez se construye sobre VoxCPM2 de OpenBMB. El modelo está empaquetado en la librería MLX de Apple y optimizado específicamente para Apple Silicon, con el objetivo de reducir la latencia y el consumo de memoria de la inferencia TTS en equipos de consumo.

La propuesta técnica se centra en dos optimizaciones: reducir el número de pasos del decodificador de flujo (*flow decoder*) de 15 a 6 mediante destilación entrenada con las propias salidas de Caramel-2, y cuantizar los pesos del transformer a 8 bits junto con una decodificación del vocoder por bloques para ahorrar memoria. Según el autor, en un MacBook Air con chip M4 esto se traduce en una generación 2,6 veces más rápida (de 1,23 s a 0,47 s por segundo de audio) y un 63 % menos de memoria MLX pico (de 4,77 GB a 1,76 GB).

El modelo tiene 328 millones de parámetros, un tamaño de repositorio de 1,4 GB, licencia Apache 2.0 y soporte únicamente para inglés. Su relevancia radica en demostrar que es viable ejecutar TTS de calidad aceptable en portátiles Apple sin GPU dedicada, un nicho poco cubierto por los modelos TTS convencionales orientados a CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en transformer con decodificador de flujo (flow decoder) y vocoder; derivado de Caramel-2 / VoxCPM2 (no se detalla la arquitectura interna exacta) |
| Parametros totales | 327.998.528 (~328 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos del transformer cuantizados a 8 bits (int8); decodificacion del vocoder por bloques |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (conservar NOTICE y acreditar a Cloudy en redistribuciones) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

Honey TTS hereda la arquitectura de Caramel-2, que a su vez parte de VoxCPM2 de OpenBMB. Según la model card, el componente clave es un decodificador de flujo que en Caramel-2 ejecuta 15 pasos por cada 160 ms de audio generado. El autor destiló este decodificador para que funcione en 6 pasos, entrenándolo con las propias salidas de Caramel-2 en una única GPU RTX 3090. Adicionalmente, cuantizó los pesos del transformer a 8 bits y modificó el vocoder para decodificar el audio en bloques, lo que reduce el pico de memoria.

En cuanto a los datos de entrenamiento, el autor seleccionó y tokenizó prompts en inglés del subconjunto Emilia-YODAS de Amphion (listado como CC BY 4.0), accedido mediante un espejo CSV de Vyvo-Research cuya licencia no está especificada. No se indican el número total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO. El autor menciona haber colaborado con Claude Opus 5.5 y GPT-6.3 Astra en el código y la evaluación, sin detallar el proceso.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Control de voz, tono y semilla (*seed*), según se desprende de los ejemplos comparativos publicados.
- Generación de audio en formato WAV, con muestras de voz disponibles en el repositorio.
- Ejecución nativa en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo *thinking*.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- **Audiolibros y narración de contenido en macOS**: el modelo puede generar locuciones en inglés directamente en un MacBook sin GPU dedicada, gracias a su bajo consumo de memoria (1,76 GB pico) y a su latencia reducida (0,47 s por segundo de audio), lo que permite narrar textos largos en tiempo casi real.
- **Prototipado de asistentes de voz en local**: desarrolladores que quieran integrar TTS en aplicaciones de escritorio para Apple Silicon pueden usar Honey TTS como motor local sin depender de APIs en la nube, manteniendo los datos en el dispositivo.
- **Generación de avisos y notificaciones habladas**: en aplicaciones de productividad o accesibilidad, el modelo puede sintetizar mensajes cortos en inglés con baja latencia, adecuado para alertas en tiempo real.
- **Investigación en destilación de modelos TTS**: el repositorio incluye el código de entrenamiento y el benchmark, lo que lo convierte en una referencia práctica para experimentar con reducción de pasos en decodificadores de flujo.
- **Evaluación comparativa de TTS en hardware de consumo**: los ocho prompts de benchmark y las comparativas A/B con Caramel-2 permiten reproducir mediciones de latencia y memoria en equipos Apple, útil para equipos que evalúan motores TTS.
- **Generación de voces para vídeos y demos técnicas**: las muestras publicadas (single takes y best-of-four) muestran que el modelo produce audio inteligible en inglés, suficiente para prototipos y contenido interno.
- **Integración en pipelines de accesibilidad**: conversión de texto a voz para lectores de pantalla en inglés en entornos macOS, aprovechando la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, MOS, WER) en la información disponible. El autor sí publica mediciones propias de latencia y memoria en un MacBook Air con chip M4 (16 GB):

| Metrica | Caramel-2 | Honey TTS v1 |
|---|---|---|
| Tiempo por segundo de audio | 1,23 s | 0,47 s |
| Memoria MLX pico | 4,77 GB | 1,76 GB |
| Mejora relativa | — | 2,6x mas rapido; 63 % menos memoria |

Estas cifras provienen de ocho prompts medidos con una sola toma por prompt tras cargar cada modelo, según el archivo `benchmark.json` del repositorio. No se reportan métricas de calidad subjetiva (MOS) ni de inteligibilidad (WER).

## Requisitos de hardware

- **VRAM/memoria estimada**: el autor reporta 1,76 GB de memoria MLX pico en inferencia con los pesos cuantizados a 8 bits; el repositorio ocupa 1,4 GB.
- **GPU recomendadas**: específicamente Apple Silicon (probado en M4 MacBook Air de 16 GB). No hay soporte documentado para CUDA ni ROCm.
- **Consumer GPU**: cabe holgadamente en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada; no está pensado para GPUs NVIDIA/AMD.
- **Opciones de despliegue**: librería MLX (requisito del modelo); el autor proporciona instrucciones para ejecutarlo en Mac en el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 0,47 s de cómputo por segundo de audio en M4 MacBook Air, según la medición del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honey TTS v1 | ~328 M | no disponible | 0,47 s/s audio; 1,76 GB pico (M4) | Apache 2.0 | Hugging Face, MLX |
| Caramel-2 | no disponible | no disponible | 1,23 s/s audio; 4,77 GB pico (M4) | no disponible en la informacion | Hugging Face (naklecha/caramel-2) |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | no disponible en la informacion | GitHub (OpenBMB/VoxCPM) |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de otros motores TTS (por ejemplo, Piper, Coqui o XTTS) en la información proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- **Solo inglés**: el modelo no soporta otros idiomas según los metadatos.
- **Calidad variable**: el propio autor reconoce que algunas tomas individuales suenan peor en la v1 y que en tres ejemplos difíciles fue necesario generar cuatro tomas y elegir la mejor automáticamente.
- **Riesgo de alucinación y artefactos**: no se documentan métricas de inteligibilidad ni de fidelidad al texto; en TTS, los errores de pronunciación o de prosodia son habituales y no están cuantificados aquí.
- **Dependencia de Apple Silicon**: al estar empaquetado en MLX, no es ejecutable directamente en CUDA ni en CPU genérica sin adaptación.
- **Licencia y atribución**: Apache 2.0 exige conservar el archivo NOTICE y acreditar a Cloudy en redistribuciones; el dataset Emilia-YODAS es CC BY 4.0, pero el espejo CSV usado no especifica licencia, lo que introduce una incertidumbre legal sobre los datos de entrenamiento.
- **Modelo experimental**: se describe como un fork experimental (v1) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- **Sesgos**: no se documentan sesgos demográficos, de acento ni de género en las voces generadas; al entrenarse con un subconjunto de Emilia-YODAS en inglés, es probable que herede los sesgos de ese corpus.
- **Contexto y longitud de entrada**: no se especifica la longitud máxima de texto por generación ni el comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markshugging/honey-tts
- Muestras de voz: https://huggingface.co/markshugging/honey-tts/tree/main/samples
- Repositorio de código y benchmark: https://github.com/markschroedr/honey-tts
- Benchmark JSON: https://github.com/markschroedr/honey-tts/blob/main/benchmark.json
- Código de entrenamiento: https://github.com/markschroedr/honey-tts/tree/main/training
- Modelo base Caramel-2: https://huggingface.co/naklecha/caramel-2
- Página de Caramel-2 (Cloudy): https://cloudy.so/caramel
- Repositorio VoxCPM2 (OpenBMB): https://github.com/OpenBMB/VoxCPM
- Dataset Emilia-YODAS: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Espejo CSV de Emilia-YODAS en inglés: https://huggingface.co/datasets/Vyvo-Research/emilia-yodas-en-csv
- Licencia Apache 2.0 del modelo: https://huggingface.co/markshugging/honey-tts/blob/main/LICENSE
- Archivo NOTICE: https://huggingface.co/markshugging/honey-tts/blob/main/NOTICE
