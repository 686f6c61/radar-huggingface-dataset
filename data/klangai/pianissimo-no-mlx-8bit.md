# KlangAI/pianissimo-no-mlx-8bit

## Resumen

Pianissimo-no-mlx-8bit es una versión cuantizada a 8 bits del modelo de reconocimiento automático del habla (ASR) KlangAI/pianissimo-no, desarrollado por KlangAI para noruego en sus dos estándares escritos, bokmål y nynorsk. El modelo original se distribuye en fp32 y esta variante está pensada específicamente para ejecutarse en GPUs de Apple silicon (M1 o posteriores) mediante MLX y parakeet-mlx, sin depender de PyTorch ni de NeMo.

La arquitectura subyacente es un FastConformer con decodificación TDT (Token-and-Duration Transducer), un diseño habitual en la familia Parakeet de NVIDIA, del que hereda la implementación de referencia. El modelo cuenta con 631.511.686 parámetros y un repositorio de 0,8 GB, lo que supone menos de un tercio del tamaño de descarga del modelo completo (2,53 GB).

Su relevancia radica en que permite desplegar ASR noruego de calidad prácticamente idéntica a la versión fp32 en hardware de consumo Apple, con una degradación mínima de WER: 12,1 % en bokmål y 18,5 % en nynorsk, frente a 12,0 % y 18,6 % del modelo original. La licencia CC BY 4.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer); atención local de 256 frames por lado |
| Parametros totales | 631.511.686 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de 2 minutos con solapamiento de 15 segundos) |
| Tipos de cuantizacion | 8 bits en las capas lineales del encoder (grupos de 64 pesos); resto de pesos, incluidos los de prompt de idioma, en bfloat16 |
| Idiomas soportados | noruego: bokmål (nb) y nynorsk (nn) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, una variante de Conformer con atención local que reduce el coste computacional en secuencias largas, combinada con un decodificador TDT. La atención local mantiene una ventana de 256 frames a cada lado, característica que se conserva intacta en esta conversión cuantizada. El decodificador TDT predice conjuntamente tokens y duraciones, lo que evita el paso separado de alineamiento de los CTC clásicos y suele mejorar la latencia en streaming.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron etapas de RLHF o ajuste supervisado adicional. La model card indica únicamente que esta versión se convirtió desde el checkpoint publicado del modelo original y que la cuantización se aplicó con las herramientas nativas de MLX sobre las capas lineales del encoder, manteniendo el resto de pesos en bfloat16. El proceso de preprocesado de audio se replica mediante el cargador `pianissimo_mlx.py` incluido en el repositorio, que además añade el prompt de idioma bokmål/nynorsk.

## Capacidades

- Reconocimiento automático del habla en noruego bokmål y nynorsk con selección explícita de idioma de salida mediante el parámetro `language` (`"nb"` o `"nn"`).
- Transcripción de audio de cualquier duración: los archivos de más de 2 minutos se procesan en fragmentos de 2 minutos con solapamiento de 15 segundos, configurable mediante `chunk_duration`.
- Acepta tanto rutas a archivos de audio como arrays NumPy mono a 16 kHz.
- Generación de marcas de tiempo a nivel de frase y de token (`result.sentences` y `sentence.tokens`).
- Phrase boosting o vocabulario personalizado: permite pasar una lista de nombres y términos para mejorar su ortografía en la transcripción.
- Ejecución en GPU de Apple silicon mediante MLX, sin PyTorch ni NeMo.
- No soporta tool calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y actas en noruego: el modelo alterna bokmål y nynorsk en el mismo checkpoint y gestiona audio largo mediante fragmentación automática con solapamiento, lo que permite procesar sesiones de horas sin cortes bruscos.
- Subtitulado de vídeo y podcast: la salida incluye timestamps por frase y por token, adecuados para generar subtítulos sincronizados en herramientas de postproducción.
- Atención al cliente con grabaciones: la transcripción de llamadas en bokmål o nynorsk permite alimentar sistemas de análisis de calidad o búsqueda sobre el texto resultante, con la ventaja de ejecutarse en local en un Mac.
- Documentación clínica o legal dictada: el phrase boosting permite introducir nombres propios, topónimos y terminología específica (por ejemplo, "Stortinget" o "Universitetet i Bergen") para reducir errores ortográficos en dominios especializados.
- Prototipado e investigación en ASR noruego: al ejecutarse en hardware de consumo Apple con MLX, sirve para experimentar con ajustes de chunking, vocabulario y preprocesado sin infraestructura GPU dedicada.
- Aplicaciones de accesibilidad en tiempo casi real: la decodificación TDT y el tamaño reducido (768 MB) permiten integrar dictado por voz en aplicaciones de escritorio para macOS con latencia baja.
- Pipeline de datos para entrenamiento de modelos de lenguaje en noruego: transcripción masiva de corpus de audio a texto con coste de infraestructura mínimo en equipos Apple.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los WER sobre 200 clips de bokmål y 200 de nynorsk procedentes de los quince conjuntos de test del modelo principal, evaluados de la misma forma.

| Modelo | Pesos | Descarga | WER bokmål (%) | WER nynorsk (%) |
|---|---|---:|---:|---:|
| pianissimo-no | fp32 | 2,53 GB | 12,0 | 18,6 |
| pianissimo-no-mlx-8bit | 8 bits | 768 MB | 12,1 | 18,5 |
| pianissimo-no-mlx-4bit | 4 bits | 537 MB | 12,1 | 20,0 |
| pianissimo-no-mlx | bf16 | 1,26 GB | 12,0 | 18,5 |
| pianissimo-no-mlx-fp32 | fp32 | 2,53 GB | 12,0 | 18,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de ASR y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB y el modelo tiene 631,5 M de parámetros; en la práctica requiere menos de 1 GB de memoria unificada en inferencia.
- GPU recomendadas: cualquier Apple silicon M1 o posterior, ya que MLX aprovecha la GPU integrada y la memoria unificada.
- Cabe holgadamente en cualquier Mac con Apple silicon; no está pensado para GPUs NVIDIA ni para CPU x86 (para esos entornos el autor remite a las versiones ONNX).
- Opciones de despliegue: MLX con parakeet-mlx 0.5.2 y el cargador `pianissimo_mlx.py` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER bokmål (%) | WER nynorsk (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pianissimo-no-mlx-8bit | 631,5 M | nb, nn | 12,1 | 18,5 | CC BY 4.0 | MLX (Apple silicon) |
| pianissimo-no (fp32) | 631,5 M | nb, nn | 12,0 | 18,6 | CC BY 4.0 | Pesos originales |
| pianissimo-no-mlx-4bit | 631,5 M | nb, nn | 12,1 | 20,0 | CC BY 4.0 | MLX (Apple silicon) |
| pianissimo-no-mlx (bf16) | 631,5 M | nb, nn | 12,0 | 18,5 | CC BY 4.0 | MLX (Apple silicon) |

No se dispone en la información proporcionada de datos de otros modelos ASR noruegos comparables (por ejemplo, variantes de Whisper o Wav2Vec2) para ampliar la comparativa.

## Limitaciones y advertencias

- Solo cubre noruego bokmål y nynorsk; no transcribe otros idiomas ni code-switching con lenguas distintas.
- El WER en nynorsk (18,5 %) es notablemente superior al de bokmål (12,1 %), lo que refleja un sesgo de rendimiento hacia el estándar mayoritario.
- Riesgo de alucinación y errores ortográficos en nombres propios y terminología especializada; se mitiga parcialmente con phrase boosting.
- La decodificación se hace por fragmentos de 2 minutos con solapamiento de 15 segundos, lo que puede introducir duplicaciones o cortes en las fronteras si no se ajusta `chunk_duration`.
- No funciona llamando directamente a parakeet-mlx: es obligatorio usar el cargador `pianissimo_mlx.py` del repositorio para aplicar el prompt de idioma y el preprocesado correcto.
- Depende de MLX y de hardware Apple silicon; no es desplegable en GPU NVIDIA ni en servidores x86 sin recurrir a las versiones ONNX del modelo base.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución a Klang y conservar el aviso de licencia.
- No se han publicado detalles sobre composición del dataset de entrenamiento ni sobre sesgos demográficos o dialectales, lo que dificulta evaluar su comportamiento en variedades no estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlangAI/pianissimo-no-mlx-8bit
- Modelo base: https://huggingface.co/KlangAI/pianissimo-no
- Versión MLX bf16: https://huggingface.co/KlangAI/pianissimo-no-mlx
- Versión MLX fp32: https://huggingface.co/KlangAI/pianissimo-no-mlx-fp32
- Versión MLX 4 bits: https://huggingface.co/KlangAI/pianissimo-no-mlx-4bit
- Versiones ONNX: https://huggingface.co/KlangAI/pianissimo-no-onnx
- Repositorio MLX: https://github.com/ml-explore/mlx
- Parakeet MLX: https://github.com/senstella/parakeet-mlx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
