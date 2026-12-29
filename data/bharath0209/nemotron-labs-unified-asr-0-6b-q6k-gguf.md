# Bharath0209/nemotron-labs-unified-asr-0.6b-q6k-gguf

## Resumen

Este repositorio contiene una cuantización GGUF en Q6_K de `nvidia/nemotron-labs-unified-asr-0.6b`, un modelo de reconocimiento automático del habla (ASR) en streaming y sin conexión de NVIDIA. La cuantización la ha publicado el usuario Bharath0209, partiendo del fichero Q6_K de mudler y optimizando la huella de memoria de los tensores que mudler mantenía en F32: las 48 convoluciones pointwise del conformer, la salida conjunta, el kernel de prompt y la LSTM de predicción pasan a almacenarse en Q8_0, lo que reduce el tamaño del fichero un 42 % (de 939 MB a 549 MB) y el pico de memoria en GPU un 32 % (de 1.156 MiB a 786 MiB) con 30 clips de unos 10 segundos.

El modelo base tiene 626.741.008 parámetros (0,6B) y cubre 25 idiomas europeos, con soporte tanto de transcripción de audio completo como de modo streaming en dictado. Los resultados publicados indican que la cuantización agresiva de esos tensores apenas degrada la precisión: el WER medio en FLEURS (25 idiomas × 30 clips) pasa de 12,45 % a 12,35 % y ningún idioma empeora más de un punto.

Es relevante ahora porque demuestra que es posible ejecutar un ASR multilingüe de 0,6B en GPUs consumer de 8 GB o incluso en CPU con parakeet.cpp, manteniendo la precisión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (ASR) con convoluciones pointwise, salida conjunta, kernel de prompt y LSTM de predicción |
| Parametros totales | 626.741.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio; en modo dictado decodifica frases completas hasta 15 s) |
| Tipos de cuantizacion | Q6_K para el cuerpo principal, Q8_0 para las 48 convoluciones pointwise y para la salida conjunta, el kernel de prompt y la LSTM de predicción |
| Idiomas soportados | 25: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso, ucraniano |
| Licencia | OpenMDW-1.1 (heredada del modelo de NVIDIA) |
| Formato de pesos | GGUF (fichero `nemotron-labs-unified-asr-0.6b-q6_k-pwq8-decq8.gguf`, 549 MB) |

## Arquitectura y entrenamiento

El modelo base `nvidia/nemotron-labs-unified-asr-0.6b` es un ASR de tipo conformer de 0,6B parámetros, diseñado para funcionar en modo offline y en streaming con un único modelo. La arquitectura combina bloques de autoatención y convolucionales, e incluye 48 convoluciones pointwise, una salida conjunta, un kernel de prompt y una LSTM de predicción.

Esta ficha corresponde a una cuantización derivada del Q6_K de mudler. Mientras que el fichero original de mudler mantenía esas convoluciones pointwise en F32 (288 MiB), esta versión las almacena en Q8_0 y aplica el mismo tratamiento a la salida conjunta, el kernel de prompt y la LSTM de predicción. El resto de tensores es idéntico byte a byte al fichero fuente. No se ha reentrenado el modelo. Según NVIDIA, entre los datos de entrenamiento del modelo base figura AMI, lo que conviene tener en cuenta al interpretar las métricas sobre reuniones.

## Capacidades

- Reconocimiento automático del habla offline y en streaming (modo dictado con decodificación de frases completas hasta 15 s).
- Soporte multilingüe en 25 idiomas europeos con etiquetado explícito del idioma de salida (`--lang`).
- Transcripción de clips cortos y de grabaciones largas (se han evaluado grabaciones AMI y llamadas Earnings-22).
- Robustez frente a ruido: se han evaluado 6 condiciones de ruido sobre FLEURS en inglés.
- Despliegue mediante parakeet.cpp en CPU y CUDA.
- Funcionamiento con memoria reducida (786 MiB de pico en GPU para 30 clips de 10 s), apto para GPUs consumer.
- No se indican capacidades de traducción, resumen ni diálogo; el modelo es exclusivamente de transcripción.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el modo `--stream` permite consumir audio de forma continua y generar transcripciones con baja latencia (6,6 ms de cómputo por segundo de audio) en una GPU de 8 GB o incluso en CPU.
- Dictado multilingüe para aplicaciones de productividad: el modo dictado decodifica cada frase completa en la pausa (hasta 15 s), lo que encaja con entradas de voz en editores de texto o formularios en cualquiera de los 25 idiomas soportados.
- Subtitulado y accesibilidad en contenido audiovisual europeo: al cubrir 25 idiomas con un único modelo se evita mantener pipelines separados por idioma.
- Atención al cliente con grabaciones de llamadas: la evaluación sobre Earnings-22 y AMI muestra que el modelo procesa grabaciones largas con un WER medio del 21,31 %, adecuado para transcripción de archivo y análisis posterior.
- Despliegue en el borde (edge) o en dispositivos con pocos recursos: con 786 MiB de pico en GPU y soporte de CPU mediante parakeet.cpp, se puede integrar en equipos con 8 GB de VRAM o en servidores sin GPU.
- Pipelines de transcripción por lotes a gran escala: el tamaño de 549 MB y el bajo coste por segundo de audio permiten procesar horas de audio en hardware modesto con un servidor dedicado.
- Sistemas de búsqueda y archivado de audio: transcribir conferencias, podcasts o archivos históricos multilingües para indexación posterior, aprovechando el alcance de 25 idiomas sin cambiar de modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor el 28 de diciembre de 2026. Tamaño, memoria y velocidad medidos en una RTX A1000 (8 GB); precisión medida en una A100.

| Metrica | mudler `q8_0` | Este fichero (Q6_K + Q8_0 selectivo) |
|---|---:|---:|
| Tamano del fichero | 939 MB | **549 MB (−42 %)** |
| Pico de memoria en GPU (30 clips de ~10 s) | 1.156 MiB | **786 MiB (−32 %)** |
| Computo por segundo de audio | 7,1 ms | **6,6 ms (−7 %)** |
| WER FLEURS (25 idiomas × 30 clips, clip completo) | 12,45 % | 12,35 % |
| WER FLEURS en modo dictado | 12,92 % | 13,01 % |
| WER dictado con ruido (FLEURS en, 6 condiciones) | 14,73 % | 14,78 % |
| WER grabaciones largas (AMI ES2004a–d + Earnings-22) | 21,32 % | 21,31 % |

Nota del autor: ningún idioma empeora más de un punto porcentual respecto a `q8_0`. La evaluación de grabaciones largas incluye datos AMI que NVIDIA lista como parte del entrenamiento del modelo base, por lo que esa comparación mide la degradación por cuantización, no el rendimiento en reuniones nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 786 MiB de pico en GPU para lotes de 30 clips de ~10 segundos (medido en RTX A1000 de 8 GB); el peso del fichero en disco es de 549 MB.
- GPU recomendadas: cualquier GPU CUDA con 8 GB de VRAM; se ha probado en NVIDIA RTX A1000 y A100 para métricas.
- Compatibilidad con GPUs consumer: sí, cabe holgadamente en tarjetas de 8 GB (por ejemplo, RTX 3060, RTX 4060) y previsiblemente en GPUs de menor VRAM.
- Opciones de despliegue: parakeet.cpp, con soporte CUDA o CPU; se probó con el commit `2eac2e7` en CPU y una build CUDA basada en él. Requiere una versión de parakeet.cpp con soporte del modelo unificado (compilada a partir del 30 de octubre de 2026 o posterior). No se indica soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: coste de cómputo de 6,6 ms por segundo de audio (con CUDA), un 7 % inferior al `q8_0` de mudler; no se indican cifras de throughput en tiempo real.
- Ejemplo de uso:

```sh
parakeet-cli transcribe --model nemotron-labs-unified-asr-0.6b-q6_k-pwq8-decq8.gguf --input audio.wav --lang en-US
parakeet-cli transcribe --model nemotron-labs-unified-asr-0.6b-q6_k-pwq8-decq8.gguf --input audio.wav --lang en-US --stream
```

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Cuantizacion / tamano | Licencia | Memoria pico GPU |
|---|---|---|---|---|---|
| Este fichero (Q6_K + Q8_0 selectivo) | 0,6B | 25 | GGUF, 549 MB | OpenMDW-1.1 | 786 MiB |
| mudler `q8_0` (parakeet-cpp-gguf) | 0,6B | 25 (modelo base) | GGUF Q8_0, 939 MB | OpenMDW-1.1 (heredada) | 1.156 MiB |
| nvidia/nemotron-labs-unified-asr-0.6b | 0,6B | 25 | Pesos originales (formato no especificado en la informacion) | OpenMDW-1.1 | No disponible |

La comparación directa se limita a las tres variantes del mismo modelo base. No se dispone de datos de otros modelos ASR de 0,6B en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en transcripción: como cualquier ASR, no se indican mecanismos de mitigación; en modo dictado el WER es ligeramente superior (13,01 % frente a 12,35 % en clip completo).
- Rendimiento en grabaciones largas: el WER medio es del 21,31 %, sensiblemente más alto que en clips cortos; además, parte de la evaluación usa datos AMI presentes en el entrenamiento del modelo base, por lo que la cifra puede no reflejar el rendimiento en reuniones nuevas.
- Cobertura lingüística: 25 idiomas europeos; no incluye idiomas fuera de ese ámbito. No se proporcionan WER por idioma individual.
- Sesgos: no disponible información específica sobre sesgos del modelo.
- Restricciones de licencia: OpenMDW-1.1, heredada de NVIDIA. Conviene revisar el `LICENSE` y el `NOTICE` del repositorio antes de uso comercial.
- Derivado no oficial: este fichero no está respaldado por NVIDIA ni por los autores de parakeet.cpp.
- Requisito de versión: necesita una build de parakeet.cpp posterior al 30 de octubre de 2026; las versiones anteriores no cargarán el modelo unificado.
- Soporte de herramientas limitado: no se mencionan integraciones con vLLM, llama.cpp ni Ollama; el único runtime indicado es parakeet.cpp.
- Repositorio recién creado (0 descargas, 0 likes en el momento de la consulta): sin validación comunitaria aún.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Bharath0209/nemotron-labs-unified-asr-0.6b-q6k-gguf
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Conversión Q6_K de mudler (origen del fichero): https://huggingface.co/mudler/parakeet-cpp-gguf
- Runtime parakeet.cpp: https://github.com/mudler/parakeet.cpp
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
