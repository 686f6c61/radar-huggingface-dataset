# cagataydev/parakeet-tdt-0.6b-v3-mlx-4bit

## Resumen

Parakeet TDT 0.6B v3 MLX 4-bit es una versión cuantizada a 4 bits del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, convertida al framework MLX de Apple por el usuario cagataydev. El modelo original lo desarrolla NVIDIA y emplea una arquitectura TDT (Token-and-Duration Transducer), un tipo de transducer que predice conjuntamente tokens y duraciones, orientado a transcripción de voz con alta eficiencia computacional. Esta variante está pensada para ejecutarse en hardware Apple (chips de la serie M y dispositivos iOS) mediante la librería mlx-audio.

El modelo cubre 25 idiomas europeos, entre ellos el castellano, y está publicado bajo licencia CC BY 4.0, lo que permite uso comercial con atribución. El repositorio ocupa 0,5 GB y los pesos se distribuyen en formato safetensors cuantizado a 4 bits (472 MB segun la model card), lo que lo hace adecuado para inferencia local en dispositivos con memoria unificada limitada.

Su relevancia actual radica en la combinación de un modelo ASR multilingüe de NVIDIA con una cuantización agresiva (4 bits) que mantiene, segun los datos del autor, una precisión equiparable o incluso ligeramente superior a la del modelo sin cuantizar en la prueba realizada. Esto habilita transcripción de voz en local sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), modelo base nvidia/parakeet-tdt-0.6b-v3 |
| Parametros totales | 0,6B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta version); existe variante de 8 bits del mismo autor |
| Idiomas soportados | 25 idiomas: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX), 4 bits |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT de NVIDIA, una variante de arquitectura transducer que modela de forma conjunta la emisión de tokens y su duración, lo que permite alinear audio y texto de manera más eficiente que los transducers clásicos. Esta versión no reentrena el modelo: aplica una conversión a MLX y una cuantización a 4 bits sobre los pesos originales de nvidia/parakeet-tdt-0.6b-v3, manteniendo la arquitectura y los pesos aprendidos por NVIDIA.

No se dispone en la información proporcionada de detalles sobre el número de horas de audio de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. La model card del autor solo documenta el proceso de conversión y cuantización, no el entrenamiento original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 idiomas europeos, incluido el castellano.
- Detección automática del idioma de entrada (la evaluación del autor indica que el idioma fue detectado por el propio modelo).
- Transcripción de audio limpio de tipo lectura de frases (evaluado sobre FLEURS).
- Ejecución local en hardware Apple mediante MLX y la librería mlx-audio.
- Inferencia orientada a dispositivos iOS segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede convertir audio de reuniones en texto sin enviar datos a la nube, aprovechando su ejecución sobre MLX en un Mac con chip de la serie M.
- Subtitulado de vídeo multilingüe: al cubrir 25 idiomas europeos, permite generar subtítulos para contenido en castellano, inglés, francés, alemán y otras lenguas desde un único modelo.
- Aplicaciones iOS de dictado: la etiqueta ios y el tamaño reducido (472 MB) permiten integrar dictado por voz en apps nativas de Apple sin conexión.
- Actas y notas de voz en entornos sanitarios o jurídicos: la inferencia local evita enviar grabaciones sensibles a servicios externos, lo que facilita el cumplimiento de requisitos de privacidad.
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de grabaciones para hacerlas buscables por texto en un pipeline por lotes sobre hardware Apple.
- Prototipado rápido de ASR en investigación: la API de mlx-audio permite cargar el modelo con una sola llamada y evaluar hipótesis sobre datos propios con bajo coste de infraestructura.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en dispositivos Apple, gracias a la baja huella de memoria de la cuantización a 4 bits.

## Benchmarks y rendimiento

El autor publica una única métrica de precisión: la tasa de palabras erróneas (WER) sobre los primeros 100 clips de cada conjunto de test de FLEURS, con audio limpio de frases leídas, idioma detectado por el modelo, ignorando mayúsculas y puntuación.

| Version | WER en ingles |
|---|---|
| Original sin cuantizar | 4,6% |
| 8 bits | 4,5% |
| 4 bits (esta version) | 4,2% |

El propio autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar, por lo que la aparente mejora del 4-bit frente al original no debe interpretarse como una ganancia real. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al no ser un modelo de lenguaje. No hay datos de WER para los idiomas distintos del inglés en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,5 GB y los pesos 4-bit pesan 472 MB segun la model card; la memoria necesaria para inferencia será superior a esa cifra por el estado de ejecución, pero no se dispone de una estimación oficial.
- Hardware recomendado: chips Apple Silicon (serie M) y dispositivos iOS, al estar basado en MLX; no está pensado para GPU NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; el equivalente es ejecutarlo en un Mac con memoria unificada, donde el tamaño reducido lo hace viable incluso en configuraciones modestas.
- Opciones de despliegue: MLX con la librería mlx-audio (version 0.6.10 usada en la evaluación); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cagataydev/parakeet-tdt-0.6b-v3-mlx-4bit | 0,6B (no verificado) | no disponible | 25 | CC BY 4.0 | safetensors MLX 4-bit |
| cagataydev/parakeet-tdt-0.6b-v3-mlx-8bit | 0,6B (no verificado) | no disponible | 25 | CC BY 4.0 | safetensors MLX 8-bit |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | 25 | CC BY 4.0 | safetensors sin cuantizar |

La comparación más directa es con la variante de 8 bits del mismo autor (744 MB) y con el modelo original de NVIDIA. Las tres comparten arquitectura, idiomas y licencia; difieren en el tamaño de los pesos y en el WER medido en inglés (4,2% en 4 bits, 4,5% en 8 bits, 4,6% en el original). No se dispone de datos para comparar con otros modelos ASR de la misma categoría.

## Limitaciones y advertencias

- La evaluación de precisión se limita al inglés y a 100 clips de FLEURS con audio limpio de frases leídas; no hay datos de WER para castellano ni para el resto de idiomas, ni para audio con ruido, acentos o habla espontánea.
- El autor advierte que diferencias de un punto de WER con 100 clips pueden ser fruto del azar, por lo que las cifras deben tomarse con cautela.
- Riesgo de errores de transcripción en nombres propios, terminología técnica, cifras y audio degradado, inherente a cualquier modelo ASR.
- El modelo está cuantizado a 4 bits, lo que puede introducir degradaciones no medidas en idiomas distintos del inglés.
- Solo funciona en el ecosistema MLX (hardware Apple); no es desplegable en GPU NVIDIA ni en frameworks estándar de servidor.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución a NVIDIA y al autor de la conversión; deben revisarse los términos del modelo base.
- No se documentan sesgos específicos, pero al ser un modelo entrenado por NVIDIA sobre datos no descritos en esta información, pueden existir sesgos de acento, género o registro no evaluados.
- El recuento de parámetros figura como no verificado en los metadatos; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/parakeet-tdt-0.6b-v3-mlx-4bit
- Variante de 8 bits: https://huggingface.co/cagataydev/parakeet-tdt-0.6b-v3-mlx-8bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
