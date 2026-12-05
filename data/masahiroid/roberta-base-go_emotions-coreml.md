# masahiroid/roberta-base-go_emotions-coreml

## Resumen

`masahiroid/roberta-base-go_emotions-coreml` es una conversión a formato Core ML del modelo de clasificación de emociones `SamLowe/roberta-base-go_emotions`, un RoBERTa-base ajustado para predecir 28 etiquetas de emoción en inglés mediante 28 cabezas sigmoideas independientes (multietiqueta). El autor de la conversión es el usuario de Hugging Face `masahiroid`, mientras que el modelo original y sus pesos proceden de SamLowe, que conserva la autoría y los derechos de licencia. El repositorio no introduce ningún ajuste fino ni reemplazo de checkpoint: es una exportación F32 del checkpoint original en la revisión `d75048347613a25d77de8cf6412eaae9fa7b26be`.

La relevancia de esta ficha es acotada y muy específica: no se trata de un modelo generativo ni de un LLM, sino de un encoder de clasificación de 125 millones de parámetros aproximadamente (RoBERTa-base) empaquetado como `MLProgram` de Core ML para ejecución en el stack de Apple (macOS 14+, iOS 17+). Su interés práctico está en desplegar clasificación de emociones en local dentro de aplicaciones Apple sin depender de Python en tiempo de inferencia, con una paridad numérica verificada frente a PyTorch (diferencia absoluta máxima de 1,19e-05 y similitud coseno mínima de 0,9999999 en seis casos deterministas).

La limitación estructural más importante es que la conversión fija la entrada en `[1, 128]` (batch 1, longitud de secuencia 128), por lo que cualquier texto debe tokenizarse con padding y truncamiento a exactamente 128 tokens. El modelo está pensado para texto en inglés, aunque la model card menciona pruebas de humo con texto en japonés, entrada vacía y truncamiento, sin que ello implique soporte multilingüe real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con cabeza de clasificación multietiqueta de 28 salidas sigmoideas |
| Parametros totales | no disponible (RoBERTa-base, del orden de 125 M; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens fijos en la exportación Core ML (el modelo base admite hasta 512, pero esta conversión fija 128) |
| Tipos de cuantizacion | F32 (no es una cuantización de 4 bits; el autor lo indica explícitamente) |
| Idiomas soportados | inglés (entrenamiento original); pruebas puntuales con japonés sin garantía de calidad |
| Licencia | MIT (pesos y conversión); el autor remite a los términos upstream en `LICENSE` |
| Formato de pesos | Core ML `MLProgram` (`.mlpackage`), F32; existen variantes MLX, Core AI y GGUF en repos separados |
| Tamano del repositorio | 0,5 GB |
| Entrada | `input_ids` y `attention_mask`, shape `[1, 128]`, tipo int32 |
| Salida | tensor de 28 puntuaciones sigmoideas independientes |
| Entorno de exportación probado | PyTorch 2.14.1, Transformers 4.57.3, coremltools 9.0, NumPy 1.26.4, MLX 0.32.4 |
| Plataformas objetivo | macOS 14+ / iOS 17+ |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder estilo RoBERTa-base, es decir, un BERT preentrenado con objetivos de masked language modeling sobre grandes corpus en inglés y posteriormente ajustado por SamLowe para clasificación de emociones con 28 etiquetas derivadas del dataset GoEmotions de Google. La cabeza de clasificación usa activación sigmoidea por etiqueta en lugar de softmax, de modo que varias emociones pueden activarse simultáneamente para un mismo texto. Esta conversión concreta no añade entrenamiento: es una exportación del checkpoint original a `MLProgram` con cómputo y pesos en F32.

El proceso de conversión incluye scripts reproducibles y artefactos de procedencia (`provenance.json`), además de un fichero `validation.json` con seis casos deterministas comparados contra la implementación PyTorch original. No se documenta en la información disponible ningún proceso de RLHF, DPO ni ajuste adicional por parte del conversor. La innovación técnica relevante no está en el modelo sino en el pipeline de exportación: fijación de shapes estáticos para Core ML, verificación de paridad numérica y publicación paralela en cuatro formatos (MLX, Core ML, Core AI y GGUF) desde una misma fuente.

## Capacidades

- Clasificación de emociones multietiqueta en inglés con 28 categorías, mediante puntuaciones sigmoideas independientes (varias emociones pueden aplicar al mismo texto).
- Detección de texto neutro o sin carga emocional relevante, útil para filtrado y enrutamiento.
- Inferencia local en dispositivos Apple sin dependencia de Python en runtime (Core ML `MLProgram`).
- Procesamiento por lotes de tamaño 1 con secuencias de exactamente 128 tokens (padding y truncamiento obligatorios).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni comportamiento de agente: es un clasificador, no un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingüe no garantizada: solo se documentan pruebas de humo con japonés, sin métricas de calidad.

## Casos de uso

- Moderación y triaje de comentarios en apps iOS/macOS: el clasificador puede puntuar cada mensaje entrante con 28 emociones y enrutar contenido con alta activación de emociones negativas (por ejemplo, enfado o asco) a revisión humana, ejecutándose en el propio dispositivo.
- Análisis de sentimiento fino en reseñas de producto: a diferencia de un clasificador binario positivo/negativo, permite distinguir gratitud, decepción, curiosidad o confusión, lo que facilita informes de producto más matizados.
- Enrutamiento de tickets de soporte: las puntuaciones emocionales pueden priorizar tickets con frustración alta y derivarlos a agentes especializados, con inferencia local que evita enviar texto del cliente a servidores externos.
- Investigación en psicología o ciencias sociales: etiquetado masivo de corpus en inglés con un modelo ligero y reproducible, exportable a GGUF o MLX para ejecutarse en portátiles sin GPU dedicada.
- Filtrado de toxicidad combinado con otras señales: la emoción detectada puede usarse como feature adicional en un pipeline de moderación junto a clasificadores de toxicidad, aprovechando la naturaleza multietiqueta.
- Prototipado rápido en Xcode: al ser un `MLProgram` con shapes fijos, se integra directamente en apps Swift con Core ML, lo que permite validar experiencias de usuario sensibles al tono antes de invertir en infraestructura de servidor.
- Análisis de conversaciones de atención al cliente ya registradas: procesamiento offline por lotes de transcripciones en inglés para medir la evolución emocional a lo largo de un hilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (F1, precisión, recall por etiqueta) en la información disponible. El autor solo documenta validación de paridad numérica de la conversión, no calidad de la tarea:

| Prueba | Resultado |
|---|---|
| Casos deterministas comparados con PyTorch | 6 |
| Diferencia absoluta máxima de salida | 1,1920929e-05 |
| Similitud coseno mínima | 0,9999999 |
| Benchmark de latencia | no disponible (el autor indica explícitamente que no es un benchmark de latencia) |
| Benchmark de calidad de tarea | no disponible |

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU dedicada; el modelo es de ~125 M de parámetros en F32, lo que supone del orden de 0,5 GB de pesos en memoria. El repositorio ocupa 0,5 GB.
- GPU: no requiere GPU dedicada; está diseñado para la Neural Engine y la GPU integrada de chips Apple (series M y A).
- Compatibilidad consumer: cabe holgadamente en cualquier Mac con Apple Silicon y en iPhone/iPad con iOS 17 o superior, aunque el autor solo probó la predicción en macOS, no en iPhone.
- Opciones de despliegue: Core ML (`coremltools` en Python, framework Core ML en Swift); variantes alternativas del mismo autor en MLX, Core AI y GGUF para otros runtimes.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| `masahiroid/roberta-base-go_emotions-coreml` | ~125 M (no confirmado por el autor) | 128 tokens fijos | 28 emociones multietiqueta | MIT | Core ML MLProgram F32 |
| `SamLowe/roberta-base-go_emotions` (original) | ~125 M | hasta 512 tokens | 28 emociones multietiqueta | MIT | PyTorch safetensors |
| `masahiroid/roberta-base-go_emotions-gguf` | ~125 M | contexto original preservado | 28 emociones multietiqueta | MIT | GGUF |
| `masahiroid/roberta-base-go_emotions-mlx` | ~125 M | contexto original preservado | 28 emociones multietiqueta | MIT | MLX |

La comparación relevante no es frente a otros modelos de emoción, sino frente a otras exportaciones del mismo checkpoint: la versión Core ML sacrifica longitud de contexto (128 frente a 512) a cambio de ejecución nativa en el stack de Apple, mientras que las variantes GGUF y MLX preservan el contexto original. No se dispone de datos de calidad comparada entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Contexto truncado a 128 tokens: textos más largos pierden información, y el truncamiento puede alterar la emoción detectada en documentos extensos.
- Solo inglés de forma fiable: las pruebas con japonés son de humo y no constituyen evidencia de calidad multilingüe.
- Riesgo de clasificación errónea en textos irónicos, sarcásticos o con emoción ambigua; las puntuaciones sigmoideas no están calibradas como probabilidades de una única clase.
- El modelo no genera texto ni razona: no debe presentarse como un asistente conversacional.
- Licencia MIT para pesos y conversión, pero el autor remite a los términos upstream; no se implica certificación de seguridad ni licencia comercial adicional.
- Compatibilidad de versiones no garantizada fuera del entorno probado (PyTorch 2.14.1, Transformers 4.57.3, coremltools 9.0); cambios de versión pueden romper la reproducibilidad.
- Validación en dispositivo limitada: la predicción se probó en macOS, no en iPhone, pese a que el target declarado incluye iOS 17+.
- El repositorio tiene 172 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy baja y poca validación comunitaria.
- No se han publicado benchmarks de calidad de tarea; la paridad numérica con PyTorch no equivale a calidad predictiva en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/roberta-base-go_emotions-coreml
- Modelo original: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Revisión concreta del modelo base: https://huggingface.co/SamLowe/roberta-base-go_emotions/tree/d75048347613a25d77de8cf6412eaae9fa7b26be
- Variante MLX: https://huggingface.co/masahiroid/roberta-base-go_emotions-mlx
- Variante Core AI: https://huggingface.co/masahiroid/roberta-base-go_emotions-coreai
- Variante GGUF: https://huggingface.co/masahiroid/roberta-base-go_emotions-gguf
- README en japonés: README.ja.md (incluido en el repositorio)
- Dataset GoEmotions (origen de las etiquetas): no disponible en la información proporcionada
