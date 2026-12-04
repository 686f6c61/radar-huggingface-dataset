# KlangAI/pianissimo-no-mlx

## Resumen

Pianissimo-no-mlx es la versión optimizada para Apple Silicon del modelo de reconocimiento automático del habla (ASR) en noruego de KlangAI, publicado originalmente como pianissimo-no. Se trata de un modelo FastConformer con decodificación TDT (Token-and-Duration Transducer), convertido del checkpoint original en fp32 a bfloat16 y adaptado para ejecutarse sobre MLX, el framework de Apple para cómputo en GPU de sus chips M-series. El resultado es un modelo de 631,5 millones de parámetros que ocupa 1,26 GB en disco, aproximadamente la mitad que la versión fp32 original (2,53 GB), sin pérdida medible de precisión según los datos del autor.

El modelo cubre las dos normas escritas del noruego, bokmål y nynorsk, y resuelve el problema de la transcripción de audio en una lengua con pocos recursos y dos estándares ortográficos que conviven. La elección de MLX y parakeet-mlx permite inferencia local en Macs con chip M1 o posterior sin depender de PyTorch ni de NeMo, lo que reduce la fricción de despliegue en entornos de escritorio y portátiles.

Es relevante ahora porque el ecosistema MLX está creciendo como alternativa práctica para inferencia local en hardware Apple, y este modelo demuestra que un ASR de calidad competitiva (WER del 12,0 % en bokmål y 18,5 % en nynorsk sobre 200 clips de prueba por variedad) puede ejecutarse en un portátil sin GPU dedicada. El repositorio incluye un cargador propio que reproduce el preprocesado de audio del entrenamiento y añade el prompt de idioma, algo que parakeet-mlx por sí solo no hace.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer) |
| Parametros totales | 631.511.686 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | atención local de 256 frames por lado; audio procesado en fragmentos de 2 minutos con solapamiento de 15 segundos |
| Tipos de cuantizacion | bf16 (esta versión), fp32, 8-bit y 4-bit (versiones separadas) |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un FastConformer, una variante de Conformer con atención por bloques que reduce el coste computacional en secuencias largas, combinado con una cabeza de decodificación TDT. La atención es local con una ventana de 256 frames a cada lado, característica que se conserva en todas las conversiones (bf16, fp32, 8-bit y 4-bit). La decodificación TDT predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y reduce la latencia frente a un transducer convencional.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la ficha del modelo base pianissimo-no para esas cifras. La conversión a MLX mantiene el checkpoint original y aplica cuantización de las capas lineales del encoder con grupos de 64 pesos para 8-bit y de 32 para 4-bit, dejando el resto de pesos (incluidas las capas del prompt de idioma) en bfloat16. El cargador incluido en el repositorio reproduce el preprocesado de audio del entrenamiento y añade el prompt de bokmål o nynorsk según el parámetro `language`.

## Capacidades

- Transcripción de voz a texto en noruego, con soporte de bokmål y nynorsk en los mismos pesos, seleccionable mediante el parámetro `language` (`"nb"` o `"nn"`).
- Procesamiento de grabaciones largas mediante fragmentación automática en bloques de 2 minutos con 15 segundos de solapamiento, configurable con `chunk_duration` (o `None` para una sola pasada).
- Acepta ficheros de audio (con ffmpeg) o arrays NumPy mono a 16 kHz.
- Devuelve marcas de tiempo a nivel de frase y de token en `result.sentences` y `sentence.tokens`.
- Phrase boosting: admite un vocabulario personalizado de nombres y términos para mejorar su ortografía, implementación del phrase boosting de NeMo.
- Inferencia en GPU de Apple Silicon (M1 o posterior) mediante MLX y parakeet-mlx, sin PyTorch ni NeMo.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción; es un modelo ASR puro.

## Casos de uso

- Transcripción de reuniones y entrevistas en noruego: el modelo gestiona audio largo mediante fragmentación con solapamiento y devuelve timestamps por frase, lo que permite generar actas con marcas temporales en entornos corporativos noruegos.
- Subtitulado automático de vídeo: los timestamps a nivel de token y de frase facilitan la alineación de subtítulos, y la ventana de contexto local de 256 frames mantiene la coherencia en clips de varios minutos.
- Dictado local en portátiles Mac: al ejecutarse sobre MLX en la GPU del chip Apple, permite dictado sin conexión ni envío de audio a servidores externos, útil para periodistas y profesionales con requisitos de privacidad.
- Atención al cliente y análisis de llamadas: transcripción de grabaciones telefónicas en bokmål y nynorsk para su posterior análisis de sentimiento o extracción de entidades, con el vocabulario personalizado para nombres de productos y marcas.
- Investigación lingüística y corpus orales: la cobertura de las dos normas escritas del noruego permite construir corpus transcritos comparables y estudiar variación entre bokmål y nynorsk.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido audiovisual noruego, ejecutable en local sin depender de servicios en la nube.
- Archivística y patrimonio oral: digitalización de archivos de audio históricos o entrevistas con vocabulario específico (topónimos, instituciones) mediante phrase boosting.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre 200 clips de prueba de bokmål y 200 de nynorsk (WER en %, menor es mejor):

| Version | Pesos | Descarga | WER bokmål | WER nynorsk |
|---|---|---:|---:|---:|
| pianissimo-no | fp32 original | 2,53 GB | 12,0 | 18,6 |
| pianissimo-no-mlx-8bit | 8-bit | 768 MB | 12,1 | 18,5 |
| pianissimo-no-mlx-4bit | 4-bit | 537 MB | 12,1 | 20,0 |
| pianissimo-no-mlx | bf16 | 1,26 GB | 12,0 | 18,5 |
| pianissimo-no-mlx-fp32 | fp32 | 2,53 GB | 12,0 | 18,5 |

La versión bf16 iguala el WER del modelo original en bokmål (12,0) y lo mejora ligeramente en nynorsk (18,5 frente a 18,6). La cuantización a 4-bit degrada el nynorsk hasta 20,0, mientras que la de 8-bit se mantiene prácticamente sin pérdida. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: al ejecutarse sobre memoria unificada de Apple Silicon, el modelo bf16 necesita aproximadamente 1,3 GB de memoria; la versión 4-bit baja a unos 540 MB y la 8-bit a unos 770 MB.
- GPU recomendadas: cualquier Mac con chip M1 o posterior (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). No hay soporte para GPU NVIDIA ni AMD en esta versión; para esas plataformas el autor remite a las versiones ONNX.
- Cabe en cualquier Mac consumer con Apple Silicon, incluidos los modelos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX con parakeet-mlx 0.5.2, el cargador `pianissimo_mlx.py` incluido en el repositorio y ffmpeg para leer audio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan esta arquitectura ASR.
- Latencia y throughput: no disponibles en la información proporcionada. La fragmentación en bloques de 2 minutos con 15 segundos de solapamiento condiciona la latencia en audios largos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER nynorsk | Licencia | Despliegue |
|---|---|---:|---:|---|---|
| KlangAI/pianissimo-no-mlx (bf16) | 631,5 M | no, nb, nn | 18,5 | CC BY 4.0 | MLX (Apple Silicon) |
| KlangAI/pianissimo-no (fp32) | 631,5 M | no, nb, nn | 18,6 | CC BY 4.0 | PyTorch/NeMo |
| KlangAI/pianissimo-no-mlx-4bit | 631,5 M | no, nb, nn | 20,0 | CC BY 4.0 | MLX (Apple Silicon) |
| KlangAI/pianissimo-no-onnx | no disponible | no, nb, nn | no disponible | CC BY 4.0 | ONNX |

La información proporcionada no incluye comparaciones con modelos ASR de otros desarrolladores (por ejemplo, Whisper de OpenAI o modelos de NB-Ai-Lab), por lo que no se pueden aportar cifras frente a ellos. La model card remite a la ficha del modelo base para comparativas adicionales.

## Limitaciones y advertencias

- Solo soporta noruego (bokmål y nynorsk); no transcribe otros idiomas y no es un modelo multilingüe.
- El WER en nynorsk (18,5 %) es notablemente superior al de bokmål (12,0 %), lo que refleja menos datos o mayor variabilidad en esa norma.
- La cuantización a 4-bit degrada el nynorsk hasta un WER del 20,0 %; para producción en esa variedad conviene usar bf16 u 8-bit.
- Riesgo de alucinación y errores en nombres propios, siglas y términos técnicos; el phrase boosting mitiga parcialmente el problema pero no lo elimina.
- El uso directo de parakeet-mlx sin el cargador `pianissimo_mlx.py` no funciona con este modelo, ya que es necesario el prompt de idioma y el preprocesado específico.
- Requiere hardware Apple Silicon; no hay soporte para GPU NVIDIA, AMD ni CPU en esta versión (el autor ofrece ONNX para otras plataformas).
- La licencia CC BY 4.0 permite uso comercial con atribución, pero obliga a citar al autor y a indicar los cambios realizados.
- El modelo fue creado en diciembre de 2026 y tiene muy poca tracción (19 descargas, 0 likes), por lo que la validación comunitaria es escasa.
- No se han publicado detalles de sesgos del dataset de entrenamiento ni de su composición demográfica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlangAI/pianissimo-no-mlx
- Modelo base: https://huggingface.co/KlangAI/pianissimo-no
- Versión 8-bit: https://huggingface.co/KlangAI/pianissimo-no-mlx-8bit
- Versión 4-bit: https://huggingface.co/KlangAI/pianissimo-no-mlx-4bit
- Versión fp32 para MLX: https://huggingface.co/KlangAI/pianissimo-no-mlx-fp32
- Versiones ONNX para otras plataformas: https://huggingface.co/KlangAI/pianissimo-no-onnx
- MLX: https://github.com/ml-explore/mlx
- parakeet-mlx: https://github.com/senstella/parakeet-mlx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
