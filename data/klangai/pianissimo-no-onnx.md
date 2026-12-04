# KlangAI/pianissimo-no-onnx

## Resumen

Pianissimo-no-onnx es la versión exportada a formato ONNX del modelo de reconocimiento automático del habla (ASR) KlangAI/pianissimo-no, desarrollado por KlangAI para el noruego en sus dos estándares escritos: bokmål y nynorsk. Se trata de un modelo basado en la arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer), pensado para ejecutarse en CPU convencional mediante onnxruntime, sin dependencia de PyTorch ni de NeMo.

El modelo resuelve el problema de la transcripción de voz en noruego, un idioma con poca representación en los sistemas ASR comerciales y con la particularidad de tener dos normas escritas oficiales. La versión ONNX mantiene la atención local del checkpoint original (256 fotogramas a cada lado) y ofrece varias cuantizaciones que reducen el peso desde 2,60 GB en fp32 hasta 561 MB en int4, con un impacto mínimo en la tasa de error de palabras (WER).

Es relevante para desarrolladores que necesitan desplegar ASR noruego en entornos sin GPU o con recursos limitados, ya que permite inferencia en CPU con un rendimiento cercano al modelo original y con utilidades prácticas como marcas de tiempo, segmentación de grabaciones largas y refuerzo de vocabulario personalizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | atención local de 256 fotogramas a cada lado |
| Tipos de cuantización | fp32, fp16, int8 (con SmoothQuant), int4 (grupos de 32 con HQQ) |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder-model, decoder_joint-model, nemo128, prompt) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer (transformer convolucional) con cabecera de decodificación TDT, que predice conjuntamente tokens y duraciones para alinear audio y texto de forma eficiente. La exportación a ONNX conserva la atención local de 256 fotogramas por lado del checkpoint original, lo que limita el coste computacional en secuencias largas. El pipeline incluye un extractor de características (`nemo128.onnx`) que convierte el audio en espectrogramas de 128 bandas, y un prompt de idioma (`prompt.onnx`) que se ejecuta tras el encoder para seleccionar la salida en nynorsk.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o ajuste supervisado adicional. Las cuantizaciones se generaron a partir del checkpoint publicado: int8 aplica SmoothQuant antes de cuantizar pesos y cálculos; int4 almacena pesos en grupos de 32 con escala y offset por grupo elegidos mediante HQQ, manteniendo los cálculos en fp32; fp16 almacena los pesos en media precisión. El vocabulario consta de 8.192 tokens más el token en blanco.

## Capacidades

- Transcripción de voz a texto en noruego bokmål y nynorsk desde el mismo conjunto de archivos, seleccionando el idioma de salida con el parámetro `language`.
- Generación de marcas de tiempo por token mediante el método `with_timestamps()`.
- Segmentación automática de grabaciones largas en fragmentos cortados por momentos de silencio con el helper `transcribe_long`.
- Refuerzo de vocabulario personalizado (phrase boosting) al estilo de NeMo, para mejorar la ortografía de nombres propios y términos específicos.
- Ejecución en CPU con onnxruntime, sin necesidad de PyTorch ni NeMo.
- Soporte de cuantizaciones int4, int8, fp16 y fp32 con selección en tiempo de carga.

## Casos de uso

- Transcripción de reuniones y actas en noruego: el modelo procesa audio de 16 kHz mono y, con `transcribe_long`, divide grabaciones extensas en segmentos manejables, lo que lo hace adecuado para generar actas de juntas o sesiones parlamentarias.
- Subtitulado automático de vídeo: las marcas de tiempo por token permiten alinear el texto con el audio para generar subtítulos sincronizados en bokmål o nynorsk.
- Atención al cliente por voz en entornos sin GPU: la versión int8 (720 MB) o int4 (561 MB) puede desplegarse en servidores CPU estándar para transcribir llamadas en tiempo casi real.
- Archivado y búsqueda de contenido audiovisual: la transcripción de archivos históricos de radio o televisión noruega permite indexar y buscar por texto en dos normas escritas.
- Aplicaciones de accesibilidad: dictado y transcripción en vivo para personas con dificultades motoras, ejecutándose localmente en equipos de consumo.
- Investigación lingüística y corpus: generación de transcripciones anotadas de corpus orales en bokmål y nynorsk, con refuerzo de vocabulario para terminología especializada.
- Integración en pipelines de datos: al ser ONNX puro, se puede incrustar en servicios Python o en entornos sin PyTorch para procesar lotes de audio de forma programática.

## Benchmarks y rendimiento

Los datos de WER (%) publicados en la model card, medidos sobre 200 clips de bokmål y 200 de nynorsk con onnxruntime 1.24.1 en CPU:

| Versión | Tamaño | WER bokmål | WER nynorsk |
|---|---:|---:|---:|
| Original fp32 | 2,53 GB | 12,0 | 18,6 |
| int8 | 720 MB | 12,4 | 18,6 |
| int4 | 561 MB | 12,3 | 19,3 |
| fp16 | 1,50 GB | 12,0 | 18,5 |
| fp32 | 2,60 GB | 12,0 | 18,5 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Para comparaciones con otros modelos ASR noruegos, la model card remite a la ficha del modelo original.

## Requisitos de hardware

- VRAM: no aplica en la mayoría de despliegues, ya que el modelo está pensado para CPU; en GPU se puede ejecutar la versión ONNX con onnxruntime-gpu, aunque no se especifican requisitos de VRAM.
- Memoria RAM estimada: en torno a 1-2 GB para int8 e int4, y 3-4 GB para fp32, según el tamaño de los pesos.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU. En Mac existe una variante MLX que aprovecha la GPU.
- GPU de consumo: el modelo cabe en cualquier equipo moderno por CPU; en GPU no se documentan requisitos concretos.
- Opciones de despliegue: onnxruntime (CPU o GPU) mediante la librería onnx-asr; también existen versiones MLX para Mac.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| Pianissimo-no-onnx | Conformer + TDT | noruego (nb, nn) | CC BY 4.0 | ONNX | 561 MB - 2,60 GB |
| KlangAI/pianissimo-no | Conformer + TDT | noruego (nb, nn) | CC BY 4.0 | NeMo/PyTorch | 2,53 GB |
| KlangAI/pianissimo-no-mlx-8bit | Conformer + TDT | noruego (nb, nn) | CC BY 4.0 | MLX | no disponible |
| Alternativas ASR noruego de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con modelos ASR de otros desarrolladores para noruego. La model card remite a la ficha del modelo original para comparaciones adicionales.

## Limitaciones y advertencias

- El modelo solo cubre noruego (bokmål y nynorsk); no soporta otros idiomas.
- El WER en nynorsk (18,5-19,3 %) es notablemente superior al de bokmål (12,0-12,4 %), lo que refleja un menor rendimiento en esa norma.
- La cuantización int4 degrada ligeramente el WER en nynorsk (19,3 frente a 18,5 en fp16), un compromiso a considerar según el caso de uso.
- No se documentan sesgos específicos ni tasas de alucinación, pero como todo modelo ASR puede producir transcripciones incorrectas en audio con ruido, acentos marcados o vocabulario fuera del dominio de entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar a Klang según el BibTeX de la model card.
- Requiere audio de entrada a 16 kHz mono; otros formatos deben remuestrearse previamente.
- El prompt de idioma para nynorsk añade un paso de inferencia adicional tras el encoder, lo que puede incrementar ligeramente la latencia.
- La información sobre datos de entrenamiento y sesgos es escasa en la model card; conviene validar el modelo en el dominio concreto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlangAI/pianissimo-no-onnx
- Modelo original: https://huggingface.co/KlangAI/pianissimo-no
- Versión MLX: https://huggingface.co/KlangAI/pianissimo-no-mlx-8bit
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- onnxruntime: https://onnxruntime.ai
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
