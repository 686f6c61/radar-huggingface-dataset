# AllenReder/tiny-voca-chinese

## Resumen

tiny-voca-chinese es un modelo de síntesis de voz (text-to-speech) para mandarín desarrollado por AllenReder, destilado a partir de Qwen3-TTS-12Hz-1.7B-CustomVoice. Con solo 4.545.547 parámetros, su objetivo es ofrecer conversión de texto a voz en mandarín con una única voz femenina fija, ejecutándose en una sola hebra de CPU a velocidades de entre 60 y 200 veces el tiempo real, sin necesidad de GPU ni de vocoder neuronal.

El modelo resuelve el problema del coste computacional de los sistemas TTS neuronales de gran tamaño: en lugar de requerir aceleradores dedicados, permite síntesis de voz de calidad razonable en hardware modesto, lo que lo hace adecuado para entornos embebidos, servidores sin GPU o procesamiento por lotes de gran volumen. La salida es audio mono a 24 kHz.

La relevancia actual del modelo radica en su relación entre tamaño (18 MB en fp32) y velocidad de inferencia, junto con una licencia Apache-2.0 permisiva. No obstante, se trata de un modelo con un alcance muy acotado: una sola voz, un solo idioma y sin mediciones de naturalidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS destilado, sin vocoder neuronal) |
| Parametros totales | 4.545.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (pesos en `zh5m_female.pt`, 18 MB); safetensors para backend MLX |
| Idiomas soportados | chino (mandarín) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) y `.safetensors` (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un modelo TTS destilado de Qwen3-TTS-12Hz-1.7B-CustomVoice y de que no emplea vocoder neuronal. El modelo fue entrenado de forma conjunta con una segunda voz docente (19,1 horas adicionales), aunque el fichero publicado contiene únicamente la voz femenina.

Los datos de entrenamiento consisten en 20,5 horas de habla generada por Qwen3-TTS-12Hz-1.7B-CustomVoice con su voz predefinida Serena, leyendo transcripciones de AISHELL-3, frases de Wikipedia en chino y plantillas numéricas. El front end es de tipo basado en reglas, lo que explica que algunos caracteres polifónicos se lean incorrectamente. No se menciona el uso de RLHF ni DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en mandarín con una única voz femenina fija.
- Generación de audio mono a 24 kHz.
- Inferencia en CPU sin GPU ni vocoder neuronal, con un factor de tiempo real de 0,017 en AMD EPYC 9654 y 0,005 en Apple M5 Pro (una hebra).
- Ejecución en Apple Silicon mediante backend MLX (`--device mlx`).
- Interfaz de línea de comandos para convertir texto a fichero WAV.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de contenidos en servidores sin GPU: el modelo puede sintetizar artículos, noticias o documentación en mandarín a 60-200× tiempo real en una sola hebra de CPU, lo que permite procesar grandes volúmenes de texto sin acelerador.
- Sistemas embebidos y dispositivos de bajo consumo: con 18 MB de pesos en fp32 y sin vocoder, cabe en entornos con memoria y cómputo limitados donde un TTS de 1.700 millones de parámetros no sería viable.
- Procesamiento por lotes de audiolibros o avisos: la alta velocidad de inferencia permite generar horas de audio en minutos para pipelines offline.
- Pruebas y prototipado de aplicaciones de voz: al instalarse con `pip install git+https://github.com/AllenReder/tiny-voca-chinese` y descargar los pesos automáticamente, sirve para validar flujos TTS antes de invertir en modelos mayores.
- Generación de avisos y locuciones automatizadas: plantillas numéricas incluidas en el entrenamiento permiten leer cifras y datos en contextos como anuncios de transporte o información al usuario.
- Inferencia en Apple Silicon para desarrollo local: el backend MLX con safetensors permite ejecutar el modelo en portátiles con chip M5 Pro a 0,005 de factor de tiempo real.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Seed-TTS-eval test-zh CER | 2,00 % |
| Seed-TTS-eval test-hard CER | 7,63 % |
| CER de grabaciones humanas (referencia) | 1,25 % |
| CER del modelo docente (referencia) | 1,64 % |
| Factor de tiempo real, una hebra CPU (AMD EPYC 9654) | 0,017 |
| Factor de tiempo real, una hebra CPU (Apple M5 Pro) | 0,005 |
| Frecuencia de muestreo de salida | 24 kHz mono |

No se han publicado mediciones de naturalidad (MOS o UTMOS) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos ocupan 18 MB en fp32.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier GPU de consumo, aunque no es su objetivo; también en CPU de un solo núcleo.
- Opciones de despliegue: paquete Python propio (`pip install git+https://github.com/AllenReder/tiny-voca-chinese`), CLI `tiny-voca-chinese`, backend MLX en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,017 en AMD EPYC 9654 y 0,005 en Apple M5 Pro, es decir, entre 60 y 200 veces más rápido que el tiempo real en una sola hebra.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Vocoder | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-chinese | 4,5 M | Mandarín | No | Apache-2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-CustomVoice (docente) | 1.700 M | no disponible | no disponible | no disponible | no disponible |
| Alternativas TTS pequenas | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos TTS comparables en parámetros, contexto o rendimiento, por lo que la comparativa se limita al modelo docente citado en la model card.

## Limitaciones y advertencias

- No se ha medido la naturalidad del audio: no hay MOS ni UTMOS publicados.
- La voz suena más fina que la de un sistema con vocoder neuronal.
- Una sola voz y un solo idioma (mandarín); no hay selección de hablante ni multilingüismo.
- El front end basado en reglas lee mal algunos caracteres polifónicos.
- Los conjuntos de test se usaron también durante el desarrollo, por lo que las métricas pueden estar optimistamente sesgadas.
- La voz es sintética; la licencia prohíbe explícitamente su uso para suplantar a personas.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de atribución.
- No se documentan sesgos específicos más allá de las limitaciones de idioma y voz indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/AllenReder/tiny-voca-chinese
- Repositorio GitHub (código, estructura, resultados y scripts de entrenamiento): https://github.com/AllenReder/tiny-voca-chinese
