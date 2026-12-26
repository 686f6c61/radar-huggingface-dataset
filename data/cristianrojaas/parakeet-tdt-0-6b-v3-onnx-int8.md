# CristianRojaas/parakeet-tdt-0.6b-v3-onnx-int8

## Resumen

`CristianRojaas/parakeet-tdt-0.6b-v3-onnx-int8` es una versión cuantizada a INT8 del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3, distribuida en formato ONNX para ejecución en CPU. Se trata de una obra derivada de la exportación ONNX de `istupakov/parakeet-tdt-0.6b-v3-onnx`, que a su vez parte del modelo original de NVIDIA (`nvidia/parakeet-tdt-0.6b-v3`). El modelo no se ha reentrenado: los cambios afectan a la cuantización, a la forma de calcularla y a la entrada de idioma del codificador.

El problema principal que resuelve es la corrupción de resultados en procesadores x86-64 con AVX2 o AVX-512 pero sin VNNI. En esos entornos, la exportación INT8 de partida guarda los pesos como enteros con signo y las sumas intermedias de ONNX Runtime se desbordan, produciendo transcripciones sin sentido. Esta versión almacena los pesos como UINT8 con punto cero 128, formato que evita el desbordamiento. Además, añade una entrada `language` al codificador para forzar el idioma de salida y corregir un fallo conocido del modelo original, que con ruido de sala o audios largos puede transcribir en inglés grabaciones en español.

Con 0,6B parámetros y un peso de repositorio de 1,3 GB, el modelo está orientado a transcripción de español e inglés en equipos sin GPU, con un coste de cómputo de CPU razonable y una licencia completamente permisiva (CC-BY 4.0). Su caso de uso declarado es el proyecto [AI-Voice-InterConnector](https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector), aunque puede emplearse en cualquier pipeline de ASR en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con decodificador TDT (Token-and-Duration Transducer), basado en NVIDIA Parakeet TDT 0.6B v3; codificador de 24 capas; exportado a ONNX |
| Parametros totales | 0,6B (según la denominación del modelo base en NVIDIA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de segmentos; se recomienda reiniciar el decodificador tras 2 s sin texto; las pruebas usan tramos de 28 s) |
| Tipos de cuantizacion | INT8/UINT8 (pesos UINT8 con punto cero 128 en multiplicaciones de matrices y en la red recurrente del decodificador; 48 convoluciones puntuales calculadas como multiplicaciones INT8 por canal) |
| Idiomas soportados | Español (código 0) e inglés (código 1); el modelo original reconoce 25 idiomas, pero esta versión solo admite es/en |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (librería `onnx`), cuantización INT8/UINT8 |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada del Parakeet TDT 0.6B v3 de NVIDIA, con una arquitectura encoder-decoder basada en transductor TDT (Token-and-Duration Transducer). El codificador consta de 24 capas numeradas desde 0. Las modificaciones introducidas en esta obra derivada son: (1) conversión de los pesos INT8 de las multiplicaciones de matrices y de la red recurrente del decodificador a UINT8 con punto cero 128, que representan los mismos valores; (2) cálculo de las 48 convoluciones puntuales del codificador como multiplicaciones INT8 por canal en lugar de descomprimir sus pesos en cada ejecución; (3) recorte de la salida del extractor de características (`nemo128.onnx`) a la longitud útil; y (4) adición de una tercera entrada `language` (`int64`, forma `[1]`) al codificador, con valor 0 para español y 1 para inglés.

La entrada de idioma actúa mediante una estrategia de ajuste en capas tardías. El análisis del autor muestra que hasta la capa 19 español e inglés se distinguen bien, y que el idioma en que se escribirá se decide en las capas 20 a 23. Una copia de las capas 19 y 20 calcula hacia dónde iría cada tramo sin ayuda; si la media de 10 s se aleja del idioma indicado, se suma a la salida de las capas 18, 19 y 20 un desplazamiento fijo equivalente a la mitad de la distancia media entre ambos idiomas. Si no se aleja, el resultado es idéntico al que se obtendría sin la entrada. Este mecanismo añade un 6,6 % de tiempo de cálculo.

No se ha reentrenado el modelo. Los datos de entrenamiento originales del Parakeet TDT 0.6B v3 no están detallados en la información disponible. El autor indica que el modelo base no se reentrenó y que el repositorio es una obra derivada que modifica la cuantización, la forma de calcularla y la entrada de idioma. La medición del idioma se realizó con 63 frases paralelas de FLEURS (CC-BY 4.0).

## Capacidades

- Reconocimiento automático del habla (ASR) en español e inglés.
- Transcripción de audio en CPU sin necesidad de GPU, incluso en procesadores x86-64 con AVX2 o AVX-512 sin VNNI.
- Selección explícita del idioma de salida mediante la entrada `language` del codificador.
- Capacidad de procesar tramos largos de audio (las pruebas emplean tramos de 28 s), con la recomendación de reiniciar el decodificador tras 2 s sin texto para evitar omisiones de frases.
- Funcionamiento en entornos ARM64 y Apple Silicon (Apple M4 Pro) además de x86-64.
- Especialización en grabaciones de lecturas largas y audios con ruido de sala (evaluado con ruido a unos 24 dB por debajo de la voz).
- No incluye capacidades de visión, audio generation, tool calling ni generación de texto: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de voz en local en equipos sin GPU: el modelo puede integrarse en aplicaciones de escritorio o servidores con CPU x86-64 (AVX2/AVX-512 sin VNNI) o ARM64, donde la exportación INT8 de partida devolvía texto corrupto; en esos entornos la tasa de palabras erróneas pasa del 100 % a aproximadamente el 3-5 %.
- Asistentes de voz para español e inglés en la misma aplicación: gracias a la entrada `language` se evita que el modelo mezcle idiomas o transcriba en inglés una grabación en español cuando hay ruido de sala, un fallo documentado del modelo original.
- Transcripción de reuniones y llamadas: los tramos de audio largos (evaluados en tramos de 28 s) y la mejora en ruido (4,87 % de palabras erróneas frente al 9,87 % de la exportación anterior y el 25,99 % de la revisión sin entrada de idioma) resultan adecuados para grabaciones de salas con ruido moderado.
- Pipelines de subtitulado y generación de actas en servidores sin GPU: el modelo se ejecuta con ONNX Runtime (probado con la versión 1.28.0) en un AMD Ryzen 7 5825U, lo que permite desplegar subtitulado en infraestructura de bajo coste.
- Procesamiento de lecturas en voz alta y audiolibros: las pruebas sobre Multilingual LibriSpeech en español con 20 lectores y tramos de 28 s muestran un 4,11 % de palabras erróneas sin ruido y un 4,87 % con ruido de sala, útil para transcripción de contenido narrado.
- Dictado y entrada de voz en aplicaciones de escritorio: el tamaño de 0,6B y el formato ONNX permiten integrar el modelo en aplicaciones ligeras de dictado en español o inglés sin depender de servicios en la nube.
- Sistemas de accesibilidad y transcripción en tiempo real en hardware modesto: al funcional en ARM64 (Linux) y Apple M4 Pro (macOS), encaja en estaciones de trabajo o dispositivos con ARM y en entornos donde no hay GPU disponible.

## Benchmarks y rendimiento

El autor publica resultados de tasa de palabras erróneas (WER) con ONNX Runtime 1.28.0 en un AMD Ryzen 7 5825U (AVX2 sin VNNI). La columna "INT8 de 2025" corresponde a una exportación anterior del mismo repositorio (revisión `30888a17aa193ffcca9f8c9348bc03cee370bcc5`).

| Conjunto | Palabras | INT8 de 2025 | Este modelo |
|---|---:|---:|---:|
| FLEURS `es_419`, 600 grabaciones de test | 15.501 | 3,70 % | 2,96 % |
| FLEURS `en_us`, 75 grabaciones de dev | 1.605 | 7,41 % | 5,42 % |
| EdAcc, 120 fragmentos de hablantes de español en inglés | 2.053 | 18,85 % | 15,05 % |

Lecturas largas en español de Multilingual LibriSpeech, partición test, 40 tramos de 28 s de 20 lectores:

| Conjunto | INT8 de 2025 | Sin idioma | Este modelo |
|---|---:|---:|---:|
| Con ruido | 9,87 % | 25,99 % | 4,87 % |
| Con ruido, tramos con texto en inglés | 1 de 40 | 10 de 40 | 0 de 40 |
| Sin ruido | 5,24 % | 4,87 % | 4,11 % |

En grabaciones cortas no hay cambios apreciables respecto a la revisión `d9c9243e`: 0,00 puntos en 600 frases de FLEURS en español, −0,10 en 300 fragmentos de lecturas y +0,06 en 235 frases de FLEURS en inglés.

Comparativa por procesador con 48 grabaciones de FLEURS (24 por idioma), sobre la revisión `d9c9243e`:

| Procesador | Exportación de partida, es / en | Este modelo, es / en |
|---|---:|---:|
| AMD Ryzen 7 5825U (AVX2), Windows | 100,00 % / 98,47 % | 3,16 % / 4,96 % |
| Intel Xeon Platinum 8223CL (AVX-512 sin VNNI), Linux | 100,00 % / 98,47 % | 3,16 % / 4,96 % |
| Intel Xeon, familia 6 modelo 85 revisión 7, Windows | 3,32 % / 5,53 % | 3,16 % / 4,96 % |
| ARM64, Linux | 3,49 % / 4,58 % | 3,82 % / 5,34 % |
| Apple M4 Pro, macOS | 3,32 % / 4,96 % | 3,65 % / 5,15 % |

No se han publicado resultados de benchmarks estándar comparativos (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son las únicas métricas publicadas por el autor.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado y probado para ejecución en CPU con ONNX Runtime (probado con la versión 1.28.0).
- Procesadores validados: AMD Ryzen 7 5825U (AVX2 sin VNNI), Intel Xeon Platinum 8223CL (AVX-512 sin VNNI, Linux), Intel Xeon familia 6 modelo 85 revisión 7 (Windows), ARM64 (Linux) y Apple M4 Pro (macOS).
- VRAM: no aplica; el modelo se ejecuta en CPU. El tamaño del repositorio es de 1,3 GB.
- GPU: no se indican GPUs recomendadas ni se documenta ejecución en CUDA en la información disponible.
- Opciones de despliegue: ONNX Runtime (probado en 1.28.0). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponible. El autor indica que la entrada de idioma añade un 6,6 % de tiempo de cálculo, pero no publica cifras absolutas de latencia o throughput. La medición se hizo sobre un AMD Ryzen 7 5825U (AVX2 sin VNNI).

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| CristianRojaas/parakeet-tdt-0.6b-v3-onnx-int8 | 0,6B | es, en | ONNX INT8/UINT8 | CC-BY 4.0 | Versión corregida para CPU sin VNNI; entrada de idioma |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6B | es, en | ONNX INT8 | No disponible en la información | Exportación de partida; falla en x86 sin VNNI (100 % WER) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | 25 idiomas | PyTorch | No disponible en la información | Modelo original de NVIDIA; puede mezclar idiomas con ruido |

La tabla se limita a las tres variantes documentadas en la información disponible. No hay datos sobre otros modelos ASR comparables de la misma categoría.

## Limitaciones y advertencias

- Solo soporta español e inglés: la entrada `language` no admite otros idiomas, aunque el modelo original reconoce 25.
- Si se indica un idioma distinto al hablado en el audio, el texto puede salir mezclado.
- El decodificador debe reiniciarse (estados a cero y token en blanco) tras 2 s sin texto; si arrastra el estado de una pausa, el modelo puede omitir frases enteras.
- No se ha reentrenado el modelo: los sesgos y limitaciones del modelo base NVIDIA Parakeet TDT 0.6B v3 se mantienen.
- Riesgo de alucinación/errores: la tasa de palabras erróneas oscila entre aproximadamente el 3 % y el 15 % según el conjunto (por ejemplo, 15,05 % en EdAcc para hablantes de español en inglés); el modelo puede cometer errores en acentos o habla no nativa.
- Distribución sin uso documentado: el modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una obra derivada de un autor independiente, no un modelo oficial de NVIDIA.
- Licencia CC-BY 4.0: permite uso comercial con atribución; es la misma licencia que el modelo original.
- Compatibilidad limitada: en ARM64 y Apple M4 Pro el WER es ligeramente superior (3,82 % / 5,34 % y 3,65 % / 5,15 %) que en x86 con AVX2 sin VNNI en la comparativa de 48 grabaciones.
- No se proporcionan datos sobre rendimiento en GPU, latencia absoluta ni throughput.

## Enlaces

- [CristianRojaas/parakeet-tdt-0.6b-v3-onnx-int8](https://huggingface.co/CristianRojaas/parakeet-tdt-0.6b-v3-onnx-int8)
- [nvidia/parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- [istupakov/parakeet-tdt-0.6b-v3-onnx](https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx)
- [AI-Voice-InterConnector (GitHub)](https://github.com/CristianRojas-SoftwareEngineer/AI-Voice-InterConnector)
- [Documentación de cuantización de ONNX Runtime](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html)
- [FLEURS (Google)](https://huggingface.co/datasets/google/fleurs)
- [Multilingual LibriSpeech](https://www.openslr.org/94/)
- [Licencia CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)
