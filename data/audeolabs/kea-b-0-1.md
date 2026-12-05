# audeolabs/kea-b-0.1

## Resumen

Kea-B 0.1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por Audeo Labs, presentado como una versión fuertemente cuantizada de NVIDIA Parakeet-TDT-0.6B-v2. La propuesta central es radical: casi todos los pesos se almacenan como un único bit (+1 o −1, con una escala por fila) y el decodificador en enteros de 8 bits, lo que reduce el modelo original de 2.472 MB a tan solo 91,24 MB. Es, por tanto, un ejercicio de compresión extrema orientado a despliegue en entornos con recursos muy limitados.

El modelo parte de la arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer) de Parakeet, y se obtiene mediante entrenamiento consciente de cuantización (QAT) y destilación de conocimiento desde un profesor de precisión completa. La relevancia actual reside en que demuestra que es posible mantener una precisión cercana al modelo original (6,77 % de WER medio frente a 6,44 %) con una huella de menos de 100 MB, lo que habilita ASR de calidad en dispositivos edge, navegadores o GPUs de gama muy baja.

La versión 0.1 mejora a su predecesora Kea-B 0.0 tanto en tamano (105,3 MB → 91,24 MB) como en precisión (7,05 % → 6,77 % de WER medio), y supera también al modelo de 2 bits Kea-T (6,84 %) con aproximadamente la mitad de tamano. El modelo está publicado bajo licencia CC-BY-4.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), derivada de NVIDIA Parakeet-TDT-0.6B-v2 |
| Parametros totales | No disponible (el modelo base Parakeet-TDT-0.6B-v2 tiene 0,6B; el tamano del repo es 0,2 GB y el modelo cuantizado pesa 91,24 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos binarios de 1 bit (+1/−1 con una escala por fila) y decodificador en INT8; entrenado para kernels INT8 × 1-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible de forma explicita (libreria NeMo; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento

Kea-B 0.1 se construye sobre NVIDIA Parakeet-TDT-0.6B-v2, un modelo ASR que combina un encoder FastConformer con un decodificador TDT. La innovación de Audeo Labs consiste en llevar la cuantización al extremo: prácticamente todos los pesos del encoder se almacenan como un solo bit con una escala por fila, mientras que el decodificador se guarda en enteros de 8 bits. El resultado es un modelo de 91,24 MB frente a los 2.472 MB del original.

El entrenamiento emplea entrenamiento consciente de cuantización (QAT) y destilación de conocimiento. Respecto a la versión 0.0, la 0.1 mejora las etiquetas de entrenamiento: en lugar de usar la salida del propio modelo original, se destila desde un Parakeet de precisión completa afinado con transcripciones de IBM Granite Speech. Además, durante el entrenamiento las activaciones pasan por el mismo redondeo INT8 que usan los kernels de GPU de Audeo Labs, de modo que la precisión se mantiene estable al ejecutar con dichos kernels. Los datos de entrenamiento incluyen espnet/yodas-granary, MLCommons/peoples_speech, openslr/librispeech_asr, facebook/voxpopuli y edinburghcstr/ami.

## Capacidades

- Reconocimiento automático del habla en inglés (speech-to-text).
- Transcripción de audio con decodificación greedy.
- Inferencia eficiente gracias a kernels INT8 × 1-bit específicos.
- Ejecución en entornos con memoria muy reducida (menos de 100 MB de pesos).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al inglés.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Transcripción en dispositivos edge: con solo 91,24 MB de pesos, el modelo puede ejecutarse en dispositivos con memoria limitada (móviles, Raspberry Pi, navegadores) para dictado y subtitulado local sin conexión.
- Subtitulado en tiempo real de reuniones: el WER de 9,89 % en AMI lo hace adecuado para transcribir audio de reuniones y generar actas automáticas.
- Anonimización y análisis de llamadas de atención al cliente: transcripción de grabaciones telefónicas para extracción de entidades y control de calidad, con un WER de 11,35 % en Common Voice.
- Indexación y búsqueda de contenido audiovisual: transcripción masiva de podcasts, vídeos y archivos de audio para hacerlos buscables, aprovechando el bajo coste de almacenamiento del modelo.
- Asistentes de voz embebidos: integración en aplicaciones de escritorio o móviles que requieran privacidad, procesando el audio localmente sin enviar datos a la nube.
- Transcripción de discursos y charlas técnicas: el WER de 10,29 % en GigaSpeech y 3,67 % en SPGISpeech lo hacen útil para contenido formal y presentaciones.
- Pipelines de accesibilidad: generación automática de subtítulos para vídeos educativos o institucionales en inglés, con despliegue en CPU/GPU de gama baja.
- Prototipado e investigación en ASR de bajo consumo: base para experimentar con cuantización extrema y destilación en entornos académicos.

## Benchmarks y rendimiento

Resultados de WER (%) con decodificación greedy, menor es mejor (datos declarados por el autor, no verificados):

| Modelo | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media de 7 | Common Voice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original (cifras de NVIDIA) | 1,69 | 3,19 | 11,16 | 11,15 | 9,74 | 2,17 | 5,95 | 6,44 | n/a |
| Kea-T | 2,05 | 4,20 | 10,42 | 11,72 | 10,35 | 2,94 | 6,19 | 6,84 | 12,56 |
| Kea-B 0.0 | 2,20 | 4,56 | 10,65 | 12,17 | 10,46 | 3,01 | 6,30 | 7,05 | 13,42 |
| **Kea-B 0.1** | **2,07** | **4,32** | **9,89** | **10,86** | **10,29** | **3,67** | **6,29** | **6,77** | **11,35** |

En los kernels INT8 × 1-bit de GPU de Audeo Labs, la media se mantiene en 6,77 % y ningún conjunto se desvía más de 0,05 puntos. El modelo ha entrenado con audio de Common Voice (con hablantes y frases de test eliminados), por lo que su puntuación en ese conjunto no es comparable con las demás.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan 91,24 MB, por lo que cabe holgadamente en cualquier GPU consumer, incluso en iGPU y CPUs.
- GPU recomendadas: no se especifican requisitos mínimos; los kernels INT8 × 1-bit de Audeo Labs están pensados para GPU (repositorio kea-kernels). Funciona en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en dispositivos integrados.
- Opciones de despliegue: librería NeMo; kernels propios INT8 × 1-bit de Audeo Labs. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | WER medio (7 test sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kea-B 0.1 | 91,24 MB (1 bit + INT8) | No disponible | 6,77 % | CC-BY-4.0 | Hugging Face (audeolabs/kea-b-0.1) |
| Kea-T | ~2 bits, mayor tamano | No disponible | 6,84 % | No disponible | Hugging Face (audeolabs/kea-t) |
| Kea-B 0.0 | 105,3 MB | No disponible | 7,05 % | No disponible | Hugging Face (audeolabs/kea-b) |
| NVIDIA Parakeet-TDT-0.6B-v2 | 0,6B / 2.472 MB | No disponible | 6,44 % | No disponible | Hugging Face (nvidia/parakeet-tdt-0.6b-v2) |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El WER degrada notablemente en audio con ruido o acentos no nativos (Common Voice 11,35 %, Earnings-22 10,86 %).
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La puntuación en Common Voice no es comparable con otros modelos porque el modelo entrenó con audio de ese conjunto (aunque se eliminaron hablantes y frases de test).
- La cuantización extrema a 1 bit puede producir degradaciones no documentadas en dominios alejados de los datos de entrenamiento.
- Riesgo de alucinación y errores en nombres propios, cifras y términos técnicos, habitual en modelos ASR.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base de NVIDIA.
- El rendimiento óptimo depende de los kernels INT8 × 1-bit propios; sin ellos, la precisión puede variar.
- No se documentan sesgos específicos, pero al entrenar con datasets mayoritariamente de inglés estadounidense puede presentar sesgos de acento y dialecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audeolabs/kea-b-0.1
- Modelo base: https://huggingface.co/audeolabs/kea-b
- Kea-B 0.0: https://huggingface.co/audeolabs/kea-b
- Kea-T: https://huggingface.co/audeolabs/kea-t
- NVIDIA Parakeet-TDT-0.6B-v2: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Kernels INT8 × 1-bit: https://github.com/audeolabs/kea-kernels
- Web de Audeo Labs: https://audeolabs.com
- Documento de evaluación: https://huggingface.co/audeolabs/kea-b-0.1/blob/main/EVALUATION.md
