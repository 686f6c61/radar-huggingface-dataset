# KlangAI/pianissimo-no-mlx-4bit

## Resumen

Pianissimo-no-mlx-4bit es una versión cuantizada a 4 bits del modelo de reconocimiento automático del habla (ASR) Klang Pianissimo for Norwegian, desarrollado por KlangAI. Está pensado para ejecutarse en Macs con Apple silicon (M1 o posteriores) mediante el framework MLX y la librería parakeet-mlx, sin necesidad de PyTorch ni NeMo. El modelo transcribe audio en noruego, tanto en la variante Bokmål como en Nynorsk, y elige la variante de salida mediante un prompt de idioma.

La arquitectura subyacente es un FastConformer con decodificación TDT (Token-and-Duration Transducer), un diseño habitual en la familia de modelos Parakeet de NVIDIA NeMo. El modelo cuenta con 631.511.686 parámetros totales y una ventana de atención local de 256 frames por cada lado. Esta versión de 4 bits ocupa solo 537 MB, lo que la convierte en la variante más ligera de la familia y la hace viable en equipos con recursos limitados.

Su relevancia radica en que ofrece ASR de calidad casi idéntica a la del modelo original en Bokmål (WER del 12,1 % frente al 12,0 %) con una reducción de tamaño de más de cuatro veces, a costa de un empeoramiento moderado en Nynorsk (WER del 20,0 % frente al 18,6 %). Es una opción práctica para transcripción local en macOS sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer) |
| Parametros totales | 631.511.686 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | atención local de 256 frames por lado; audio procesado en fragmentos de 2 minutos con solapamiento de 15 segundos |
| Tipos de cuantizacion | 4 bits (grupos de 32 pesos) en las capas lineales del encoder; pesos restantes en bfloat16 |
| Idiomas soportados | noruego (Bokmål `nb` y Nynorsk `nn`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante de Conformer optimizada para audio que combina capas convolucionales y de autoatención con atención local de 256 frames en cada dirección. Sobre el encoder se aplica una cabeza de decodificación TDT, que predice de forma conjunta tokens y duraciones, lo que permite un alineamiento eficiente y transcripción con marcas temporales a nivel de token.

Esta versión concreta se obtiene convirtiendo el checkpoint original fp32 y aplicando la cuantización integrada de MLX a las capas lineales del encoder, con grupos de 64 pesos para 8 bits y de 32 para 4 bits. El resto de pesos, incluidos los de las capas del prompt de idioma, se almacenan en bfloat16. El modelo conserva la atención local del original. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en noruego, con soporte de Bokmål y Nynorsk en los mismos pesos y selección mediante el parámetro `language`.
- Procesamiento de audio de cualquier duración: los fragmentos superiores a 2 minutos se dividen automáticamente en trozos de 2 minutos con 15 segundos de solapamiento.
- Marcas temporales a nivel de frase y de token, accesibles en `result.sentences` y `sentence.tokens`.
- Acepta archivos de audio o arrays NumPy mono a 16 kHz.
- Phrase boosting para vocabulario personalizado: permite indicar nombres y términos para mejorar su ortografía en la transcripción.
- Ejecución en GPU de Apple silicon mediante MLX, sin PyTorch ni NeMo.
- No soporta visión, tool calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripción local en macOS: desarrolladores y profesionales pueden transcribir reuniones o notas de voz directamente en su Mac con Apple silicon, sin enviar audio a servicios externos y con una huella de 537 MB.
- Subtitulado de vídeo en noruego: las marcas temporales por frase y por token permiten generar subtítulos sincronizados para contenido en Bokmål o Nynorsk.
- Actas y documentación de reuniones: la división automática en fragmentos de 2 minutos con solapamiento facilita procesar grabaciones largas de forma fiable.
- Investigación lingüística: la posibilidad de elegir entre Bokmål y Nynorsk con los mismos pesos permite comparar el rendimiento de ambas variantes sobre un mismo corpus.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en entornos de escritorio Mac para usuarios con movilidad reducida.
- Procesamiento por lotes de archivos de audio: al ser un modelo pequeño y ligero, puede ejecutarse sobre grandes volúmenes de grabaciones en un solo equipo sin infraestructura GPU dedicada.
- Integración en pipelines de transcripción con vocabulario específico: el phrase boosting permite adaptar la salida a dominios como administración pública o educación superior (por ejemplo, "Stortinget" o "Universitetet i Bergen").

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de tasa de error por palabra (WER, en %) sobre 200 clips de Bokmål y 200 de Nynorsk procedentes de los quince conjuntos de test del modelo principal:

| Versión | Pesos | Descarga | WER Bokmål | WER Nynorsk |
|---|---|---:|---:|---:|
| pianissimo-no | fp32 original | 2,53 GB | 12,0 | 18,6 |
| pianissimo-no-mlx-8bit | 8 bits | 768 MB | 12,1 | 18,5 |
| pianissimo-no-mlx-4bit | 4 bits | 537 MB | 12,1 | 20,0 |
| pianissimo-no-mlx | bf16 | 1,26 GB | 12,0 | 18,5 |
| pianissimo-no-mlx-fp32 | fp32 | 2,53 GB | 12,0 | 18,5 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 537 MB en disco; la inferencia en MLX requiere espacio adicional para activaciones, por lo que se recomienda al menos 2 GB de memoria unificada disponible.
- GPU recomendadas: cualquier Mac con Apple silicon (M1 o posterior) con GPU compatible con MLX. No está pensado para GPUs NVIDIA ni AMD.
- Cabe en equipos de consumo: sí, en cualquier Mac con chip M1 o superior, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX con parakeet-mlx 0.5.2 y el loader `pianissimo_mlx.py` incluido en el repositorio; requiere `huggingface_hub` y `sentencepiece`, y ffmpeg para leer archivos de audio. Para otras plataformas existen las versiones ONNX del modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER Bokmål | WER Nynorsk | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pianissimo-no-mlx-4bit | 631,5 M | atención local 256 frames; fragmentos de 2 min | 12,1 | 20,0 | CC BY 4.0 | MLX (Apple silicon) |
| pianissimo-no-mlx-8bit | 631,5 M | ídem | 12,1 | 18,5 | CC BY 4.0 | MLX (Apple silicon) |
| pianissimo-no-mlx (bf16) | 631,5 M | ídem | 12,0 | 18,5 | CC BY 4.0 | MLX (Apple silicon) |
| pianissimo-no (fp32) | 631,5 M | ídem | 12,0 | 18,6 | CC BY 4.0 | PyTorch/NeMo |

No se dispone en la información proporcionada de datos sobre modelos ASR alternativos de otros desarrolladores para noruego con los que establecer una comparación externa.

## Limitaciones y advertencias

- Solo cubre noruego (Bokmål y Nynorsk); no soporta otros idiomas.
- El WER en Nynorsk sube hasta el 20,0 % en la versión de 4 bits, frente al 18,5 % de las versiones bf16 y 8 bits, por lo que la cuantización agresiva penaliza esta variante.
- Es exclusivo de Apple silicon con MLX; no funciona en GPUs NVIDIA ni en otros entornos sin adaptación. Para otras plataformas deben usarse las versiones ONNX.
- Es obligatorio usar el loader `pianissimo_mlx.py` incluido en el repositorio; llamar directamente a parakeet-mlx no funciona con este modelo.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya la autoría, pero no se han detallado restricciones adicionales.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario especializado; el phrase boosting mitiga parcialmente este último caso.
- No se dispone de información sobre sesgos demográficos o dialectales del modelo.
- El rendimiento en fragmentos largos depende del solapamiento de 15 segundos; configuraciones no estándar de `chunk_duration` pueden afectar a la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlangAI/pianissimo-no-mlx-4bit
- Modelo base: https://huggingface.co/KlangAI/pianissimo-no
- Versión MLX 8 bits: https://huggingface.co/KlangAI/pianissimo-no-mlx-8bit
- Versión MLX bf16: https://huggingface.co/KlangAI/pianissimo-no-mlx
- Versión MLX fp32: https://huggingface.co/KlangAI/pianissimo-no-mlx-fp32
- Versiones ONNX: https://huggingface.co/KlangAI/pianissimo-no-onnx
- Librería MLX: https://github.com/ml-explore/mlx
- parakeet-mlx: https://github.com/senstella/parakeet-mlx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
