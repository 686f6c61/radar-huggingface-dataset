# MrKingLollipop/cohere-transcribe-2.0-oQ3e-Sub1GB-MLX

## Resumen

`MrKingLollipop/cohere-transcribe-2.0-oQ3e-Sub1GB-MLX` es una conversión cuantizada en formato MLX del modelo de reconocimiento automático de habla (ASR) `CohereLabs/cohere-transcribe-2.0`, publicado por el usuario MrKingLollipop. El modelo base es un sistema de transcripción de voz de tipo Conformer con decodificador autorregresivo, orientado a la transcripción multilingüe de audio en tiempo real sobre hardware Apple Silicon. Esta variante concreta aplica una cuantización mixta de 3, 4, 6 y 8 bits con GPTQ e Importance-LSQ para reducir el consumo de memoria activa en Metal a aproximadamente 1,01 GiB, lo que supone una reducción del 58 % frente a la versión estándar en 8 bits.

La relevancia de esta conversión radica en su enfoque de despliegue en el borde: permite ejecutar un modelo ASR de 2,15 mil millones de parámetros en Apple Silicon con un pico de memoria cercano a 1 GiB, manteniendo una velocidad declarada de 127,9 veces el tiempo real y una diferencia de palabras del 0,00 % frente a la versión de 8 bits en el conjunto de evaluación del autor. Además, el repositorio incluye un motor Turbo independiente (`cohere_transcribe_turbo_mlx.py`) que añade sesgo de vocabulario mediante prefijos, streaming de tokens en tiempo real, búsqueda por haz vectorizada y marcas de tiempo a nivel de palabra con un sidecar de 24,6 MB cargado de forma perezosa.

La información disponible es la proporcionada por el autor en la model card; no se han encontrado datos independientes de benchmarks ni documentación del modelo base más allá de lo referenciado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder de 48 capas) con decodificador autorregresivo de 8 capas |
| Parámetros totales | 2,15B (modelo base); el decodificador con embeddings atados supone 0,15B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: 3-bit (FFN y convs pointwise, `group_size=64`), 4-bit y 6-bit (self-attention), 8-bit (decodificador y embeddings) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (con proyecciones pre-fusionadas `qkv_proj`/`kv_proj`/`gate_up_proj` y sidecar `alignment_heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer típica para ASR: un encoder de 48 capas con módulos Macaron (FFN de medio paso), convoluciones depthwise y self-attention, seguido de un decodificador autorregresivo de 8 capas con embeddings de vocabulario atados que suman 0,15B de parámetros. La conversión cuantizada aplica GPTQ con calibración sobre habla real y cuantización por importancia (Importance-LSQ) en las FFN Macaron y convoluciones pointwise 1×1 de las capas 1 a 46 a 3 bits, protegiendo las capas frontera 0 y 47 a 4 bits. La self-attention se cuantiza a 4 bits en las capas intermedias y a 6 bits en las fronteras, con `qkv_proj` fusionada. Los 48 módulos BatchNorm se pliegan algebraicamente en las convoluciones depthwise durante la inferencia.

El motor Turbo incluido en el repositorio introduce varias optimizaciones sobre la implementación estándar de `mlx-audio`: convierte las convoluciones pointwise 1×1 (471,9 MB en BF16 sin cuantizar en la versión original) a capas lineales cuantizadas, elimina las barreras de sincronización por capa (`mx.eval`), habilita FlashAttention sin máscara en las 48 self-attentions y 8 cross-attentions del decodificador, y usa `mx.async_eval` para solapar pasos de CPU y GPU con decodificación paralela de múltiples fragmentos. No se dispone de información sobre los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Transcripción automática de voz multilingüe en 14 idiomas (inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano).
- Detección automática de idioma (`language="auto"`) o selección explícita.
- Dos modos de transcripción: literal (`verbatim`) y limpio (`clean`).
- Sesgo contextual de vocabulario mediante prefijos (`initial_prompt` / `hotwords`), útil para nombres propios y términos técnicos.
- Streaming de tokens en tiempo real con un tiempo hasta el primer token declarado de aproximadamente 25 ms.
- Marcas de tiempo a nivel de palabra mediante alineación forzada CTC con sidecar cargado bajo demanda.
- Búsqueda por haz vectorizada para decodificación.
- Decodificación paralela de múltiples fragmentos para grabaciones largas.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de notas de voz en macOS: el modelo cabe en 1,01 GiB de RAM activa en Metal, lo que permite integrarlo en apps nativas de Apple Silicon sin desplazar otras cargas del sistema.
- Subtitulado y generación de actas de reuniones multilingües: con 14 idiomas y detección automática, se puede transcribir una reunión con participantes de distintos países y obtener marcas de tiempo por palabra para alinear subtítulos.
- Dictado por voz en editores y entornos de desarrollo: el streaming con ~25 ms de latencia hasta el primer token y el sesgo de vocabulario permiten dictar identificadores y términos técnicos con mayor precisión.
- Transcripción de contenido audiovisual para indexación y búsqueda: el modo `clean` y las marcas de tiempo por palabra facilitan la construcción de índices buscables sobre pódcast, vídeos y grabaciones.
- Atención al cliente con análisis de llamadas: la transcripción literal con marcas de tiempo permite auditar conversaciones y extraer métricas de calidad sin enviar audio a servicios en la nube.
- Procesamiento local de audio sensible en dispositivos: al ejecutarse íntegramente en Apple Silicon con licencia Apache-2.0, encaja en escenarios con requisitos de privacidad o sin conectividad.
- Integración en pipelines de `mlx-audio` existentes: el parche opcional `--install-into-mlx-audio` permite sustituir el motor estándar por el Turbo sin modificar el código de aplicaciones ya construidas sobre `mlx-audio`.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la model card del autor, medidos sobre su propio conjunto de 17 clips multidominio:

| Métrica | Valor declarado |
|---|---|
| Memoria activa en Metal | 1,01 GiB (1,03 GB), −58 % frente a 8-bit estándar |
| Velocidad de transcripción | 127,9× tiempo real (RTF) |
| Diferencia de palabras frente a 8-bit | 0,00 % |
| Tiempo hasta el primer token (streaming) | ~25 ms |
| Tamaño del sidecar de alineación | 24,6 MB (0 MB residente si no se solicita) |

No se han publicado resultados de benchmarks estándar (WER sobre LibriSpeech, Common Voice, FLEURS u otros) en la información disponible. Las cifras anteriores proceden exclusivamente del autor de la conversión y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 1,01 GiB de memoria activa en Metal para la inferencia con el motor Turbo; el sidecar de alineación añade 24,6 MB solo si se solicitan marcas de tiempo.
- Hardware objetivo: Apple Silicon con soporte MLX (series M1, M2, M3 y M4). No es compatible con GPU NVIDIA ni con CPU x86 en este formato.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada, gracias al perfil de ~1 GiB.
- Opciones de despliegue: `mlx-audio` (con el parche Turbo opcional), el runner independiente `cohere_transcribe_turbo_mlx.py` con CLI, y el servidor `mlx_audio.server` una vez aplicado el parche.
- Latencia y throughput: 127,9× tiempo real y ~25 ms hasta el primer token según el autor; no hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-oQ3e-Sub1GB-MLX (esta ficha) | 2,15B (base) | no disponible | 14 | Apache-2.0 | MLX safetensors, cuantización mixta 3/4/6/8-bit |
| CohereLabs/cohere-transcribe-2.0 (base) | 2,15B | no disponible | 14 | Apache-2.0 | safetensors sin cuantizar |
| mlx-community/cohere-transcribe-2.0-8bit | 2,15B (base) | no disponible | 14 | Apache-2.0 | MLX safetensors, 8-bit uniforme |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas de otros autores en la información proporcionada. Frente a la versión de 8 bits, esta conversión reduce la memoria activa un 58 % con una diferencia de palabras declarada del 0,00 % en la evaluación del autor.

## Limitaciones y advertencias

- Los datos de rendimiento (127,9× RTF, 0,00 % de diferencia de palabras) proceden únicamente del autor y no han sido verificados de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.
- La cuantización a 3 bits en FFN y convoluciones pointwise puede degradar la precisión en dominios acústicos no representados en la calibración, pese a la diferencia nula declarada en el conjunto de prueba del autor.
- El modelo solo funciona en Apple Silicon con MLX; no hay pesos GGUF ni compatibilidad con llama.cpp, vLLM o TGI.
- Requiere aplicar el parche `cohere_transcribe_turbo_mlx.enable()` o instalar el motor Turbo para cargar correctamente el checkpoint, ya que las proyecciones están pre-fusionadas y las convoluciones pointwise cuantizadas; sin el parche, `mlx-audio` estándar no lo carga.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en audio con ruido, música o solapamiento de hablantes.
- La longitud de contexto y la duración máxima de audio soportada no están documentadas.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo base y esta conversión no incluyen garantías ni soporte del autor original de Cohere.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrKingLollipop/cohere-transcribe-2.0-oQ3e-Sub1GB-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante 8-bit de referencia: https://huggingface.co/mlx-community/cohere-transcribe-2.0-8bit
