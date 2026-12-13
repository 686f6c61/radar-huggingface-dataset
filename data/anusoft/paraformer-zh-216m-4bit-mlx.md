# anusoft/paraformer-zh-216m-4bit-mlx

## Resumen

Paraformer-zh-216m-4bit-mlx es una exportación cuantizada del modelo de reconocimiento automático del habla (ASR) Paraformer-zh, desarrollado originalmente por Alibaba DAMO Academy dentro del proyecto FunASR. Esta versión concreta la publica el usuario anusoft y deriva de una conversión previa a MLX (zealerx/paraformer-zh-mlx), sobre la que se aplica cuantización afín de 4 bits en grupos de 64 y una transposición de determinadas matrices lineales. El checkpoint está pensado para ejecutarse en Apple Silicon mediante el runtime MLX de Python.

El modelo resuelve transcripción de voz a texto en mandarín (zh) y cuenta con 215.781.685 parámetros. Su relevancia radica en que permite ejecutar un ASR especializado en un equipo de sobremesa con GPU integrada de Apple, sin enviar audio a servicios externos: el audio permanece local. Está empaquetado como checkpoint de investigación para un script de evaluación concreto (scripts/speech-bench/mandarin/combined.py) y no como una librería de propósito general.

La licencia es Apache 2.0, heredada del modelo original de FunASR. El repo ocupa 0,1 GB y no incluye código ejecutable: la carga requiere adaptar la arquitectura de referencia para usar `quantized_matmul` sobre las proyecciones transpuestas y cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (ASR no autorregresivo de FunASR, transformer con predictor de duración) |
| Parametros totales | 215.781.685 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; la entrada de audio debe durar entre 0,25 y 25 segundos |
| Tipos de cuantizacion | 4 bits afín (affine) en grupos de 64 sobre matrices lineales elegibles; el resto de tensores conserva su precisión original |
| Idiomas soportados | zh (mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX personalizado (weights.safetensors con packed/scales/biases) |

## Arquitectura y entrenamiento

Paraformer es un modelo ASR no autorregresivo que predice la secuencia completa de tokens en paralelo, apoyándose en un predictor de duración que estima cuántos frames corresponden a cada token. El modelo base (funasr/paraformer-zh) fue entrenado por Alibaba DAMO Academy; esta exportación no introduce ningún reentrenamiento ni ajuste fino. La modificación aplicada por anusoft consiste en transponer determinadas matrices lineales y cuantizarlas a 4 bits afín con tamaño de grupo 64, manteniendo el resto de tensores en su precisión original. El mapa de cuantización documenta el nombre de cada matriz transpuesta.

El checkpoint no incluye código: para cargarlo hay que sustituir en la arquitectura de referencia cada producto `x @ W` de las proyecciones listadas por `mlx.core.quantized_matmul(x, weights[key + ".packed"], weights[key + ".scales"], weights[key + ".biases"], transpose=True, group_size=64, bits=4)`. Las claves restantes se cargan sin cambios. El autor no documenta el volumen de tokens de entrenamiento original ni la composición del dataset, por lo que esos datos se consideran no disponibles en esta ficha.

## Capacidades

- Transcripción de voz a texto en mandarín (reconocimiento de caracteres chinos).
- Entrada de audio de 16 kHz mono con duración entre 0,25 y 25 segundos por clip.
- Conversión interna de caracteres tradicionales a simplificados en la evaluación de referencia.
- Procesamiento local del audio en Apple Silicon mediante MLX, sin llamadas a servicios externos.
- No soporta detección de idioma, traducción ni reconocimiento de conversaciones solapadas según la propia model card.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking) ni de visión o audio más allá del ASR.
- El reconocimiento de tailandés requiere un modelo separado; esta exportación es exclusivamente para mandarín.

## Casos de uso

- Transcripción de notas de voz en mandarín: clips cortos de hasta 25 segundos pueden transcribirse en local en un Mac con Apple Silicon, útil para dictado personal sin subir audio a la nube.
- Subtitulado de fragmentos de audio en aplicaciones de escritorio: integrado en un pipeline que trocee el audio en segmentos de 0,25 a 25 segundos, el modelo genera texto simplificado listo para revisión.
- Evaluación comparativa de ASR en mandarín: el checkpoint está empaquetado específicamente para el script de benchmark del proyecto Konjac, lo que permite medir CER sobre FLEURS u otros conjuntos con el mismo protocolo.
- Prototipado de asistentes de voz locales: al ejecutarse con MLX y mantener el audio en el dispositivo, encaja en demos de privacidad por diseño donde no se permite salida de datos.
- Investigación sobre cuantización de modelos ASR: sirve para estudiar el impacto de la cuantización afín de 4 bits en grupos de 64 sobre la precisión de un modelo Paraformer.
- Procesamiento por lotes de audios cortos en entornos macOS: scripts que recorran directorios de clips y transcriban cada uno con el runtime MLX, sin dependencia de GPU dedicada.
- Verificación de pipelines de conversión de pesos: el mapa de cuantización y la transposición documentada permiten validar implementaciones propias de carga de safetensors MLX.

## Benchmarks y rendimiento

| Conjunto | Muestra | Metrica | Resultado |
|---|---|---|---|
| Google FLEURS (test, primer shard) | Primeros 80 IDs de frase distintos, mandarín | CER (caracteres simplificados, sin puntuación ni espacios) | 9,97 % (287 errores sobre 2.880 caracteres) |

El autor advierte que la muestra es pequeña y de habla leída, por lo que no mide conversaciones en vivo, solapamiento de habla, detección de idioma ni traducción. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,1 GB, por lo que el checkpoint cuantizado cabe holgadamente en memoria unificada; con 215,8 M de parámetros y cuantización de 4 bits en parte de las matrices, el consumo es de unos pocos cientos de MB.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y posteriores) con runtime MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA ni AMD.
- Opciones de despliegue: runtime MLX de Python con la arquitectura de referencia adaptada; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de entrada: audio de 16 kHz mono, entre 0,25 y 25 segundos, un solo idioma por grabación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anusoft/paraformer-zh-216m-4bit-mlx | 215,8 M | Audio de 0,25 a 25 s | CER 9,97 % en 80 frases de FLEURS | Apache 2.0 | Hugging Face, formato MLX |
| funasr/paraformer-zh (modelo base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, FunASR |
| zealerx/paraformer-zh-mlx (conversión intermedia) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks de los modelos base o intermedios en la información proporcionada, por lo que la comparación de rendimiento queda limitada al resultado del checkpoint cuantizado.

## Limitaciones y advertencias

- Solo reconoce mandarín; no hay soporte de otros idiomas ni detección automática de idioma.
- La evaluación se limita a 80 frases de habla leída de FLEURS; no hay evidencia sobre conversaciones espontáneas, ruido de fondo o hablantes solapados.
- El CER del 9,97 % es alto para producción en comparación con sistemas ASR modernos; conviene validar con datos propios antes de desplegar.
- Es un checkpoint de investigación empaquetado para un script concreto; no incluye código ejecutable y requiere adaptar la arquitectura de referencia.
- La carga depende de un formato MLX personalizado con claves packed/scales/biases y transposición de matrices; un error en el mapeo produce resultados incorrectos sin aviso.
- El audio debe cumplir estrictamente 16 kHz mono y 0,25-25 segundos; fuera de ese rango el comportamiento no está documentado.
- No se documentan sesgos específicos del modelo; al derivar de un ASR entrenado principalmente con datos de mandarín, es esperable un sesgo hacia variedades y acentos presentes en el corpus original.
- Riesgo de alucinación: en ASR, la salida puede contener texto plausible no presente en el audio, especialmente con ruido o solapamiento.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia original de FunASR y verificarse las condiciones de los pesos derivados.
- El autor menciona pesos tailandeses incluidos en el script de ejecución, lo que puede confundir sobre el alcance real del modelo; el reconocimiento de tailandés requiere un modelo separado.

## Enlaces

- Hugging Face: https://huggingface.co/anusoft/paraformer-zh-216m-4bit-mlx
- Modelo base: https://huggingface.co/funasr/paraformer-zh
- Conversión intermedia MLX: https://huggingface.co/zealerx/paraformer-zh-mlx
- Arquitectura de referencia (speech-mlx): https://github.com/xiaozealer/speech-mlx/tree/db515bc9273a195e92934eae7d37cb1fbc7dcab0
- Proyecto FunASR: https://github.com/modelscope/FunASR
