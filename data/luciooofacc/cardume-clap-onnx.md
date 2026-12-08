# luciooofacc/cardume-clap-onnx

## Resumen

Cardume CLAP ONNX es una exportación a formato ONNX del codificador de audio y la cabeza de proyección del modelo `laion/larger_clap_music_and_speech`, un modelo de contraste audio-texto desarrollado por LAION. Lo publica el usuario luciooofacc como componente del proyecto Cardume, una aplicación de escritorio que agrupa listas de reproducción largas según cómo suena la música. No se trata de un modelo nuevo ni de un ajuste fino: los pesos originales se mantienen intactos y únicamente se ha convertido el grafo a ONNX en precisión float32.

El modelo resuelve la tarea de generar embeddings de audio de 512 dimensiones alineados con un espacio semántico compartido con texto, lo que permite comparar directamente un fragmento de audio con descripciones textuales de estados de ánimo o estilos musicales. Es relevante para desarrolladores que necesiten inferencia de audio ligera y portable sin depender de PyTorch, ya que ONNX Runtime está disponible en múltiples plataformas y lenguajes.

El repositorio incluye además un fichero NPZ con embeddings de texto precalculados sobre el vocabulario de descriptores de Cardume y un manifiesto JSON con hashes SHA-256. El tamaño total del repositorio es de aproximadamente 0,3 GB y la licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP (contrastive language-audio pretraining), codificador de audio exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 10 s a 48 kHz (entrada log-mel de forma `(batch, 1, 1001, 64)`) |
| Tipos de cuantizacion | float32 (sin cuantizar); no se ofrecen variantes cuantizadas |
| Idiomas soportados | no disponible (el componente de texto no se incluye como modelo, solo embeddings precalculados) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`clap_audio.onnx`) y NPZ (`clap_text.npz`) |

## Arquitectura y entrenamiento

El modelo subyacente es CLAP (Large-scale Contrastive Language-Audio Pretraining with Feature Fusion and Keyword-to-Caption Augmentation, Wu et al., 2023), que aprende un espacio latente conjunto entre audio y texto mediante entrenamiento contrastivo. La exportación incluye únicamente el codificador de audio y la cabeza de proyección, que transforma el log-mel de una ventana de 10 segundos a 48 kHz en un vector de 512 dimensiones no normalizado. El codificador de texto original no se exporta; en su lugar se distribuyen embeddings de texto precalculados sobre el vocabulario de descriptores de Cardume.

La conversión a ONNX se realizó en float32 y se validó contra la implementación en PyTorch con una diferencia absoluta máxima inferior a 1e-3. No se modificaron, cuantizaron ni reentrenaron los pesos. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Generación de embeddings de audio de 512 dimensiones a partir de ventanas de 10 segundos a 48 kHz.
- Alineación audio-texto: los embeddings de audio son comparables con embeddings de texto del mismo espacio, lo que permite clasificación zero-shot mediante similitud coseno.
- Etiquetado de estados de ánimo y estilos musicales usando el vocabulario de descriptores incluido en `clap_text.npz`.
- Inferencia portable mediante ONNX Runtime en múltiples plataformas y lenguajes.
- No incluye generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el componente de texto no se distribuye como modelo ejecutable.

## Casos de uso

- Segmentación de listas de reproducción por similitud sonora: calcular embeddings de cada pista con `clap_audio.onnx` y agrupar mediante clustering (por ejemplo, k-means sobre similitud coseno) para separar bloques coherentes de música. Es el caso para el que se creó el export.
- Etiquetado automático de mood y estilo: comparar el embedding de audio con los embeddings de texto de `clap_text.npz` y asignar las etiquetas de mayor similitud, sin necesidad de entrenar un clasificador.
- Búsqueda semántica de audio: indexar embeddings de una biblioteca musical y recuperar fragmentos por descripción textual, usando los vectores de texto precalculados como consultas.
- Filtrado de contenido en pipelines de ingestión: detectar y clasificar fragmentos de audio por características acústicas antes de almacenarlos o publicarlos.
- Aplicaciones de escritorio multiplataforma: al estar en ONNX, el modelo se integra en apps nativas con ONNX Runtime sin arrastrar la dependencia de PyTorch, reduciendo el tamaño del instalador.
- Prototipado rápido de sistemas de recomendación musical: usar los embeddings de 512 dimensiones como características de entrada para modelos de ranking o similitud entre pistas.
- Validación de exports y reproducibilidad: el manifiesto JSON con SHA-256 permite verificar la integridad de los ficheros en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es la fidelidad del export: diferencia absoluta máxima inferior a 1e-3 frente a la implementación en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB en float32, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponible. Al ser un codificador de audio de tamaño moderado en ONNX, es probable que funcione en GPU consumer, pero no se aportan datos concretos.
- Cabe en GPU consumer: no disponible con confirmación del autor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Formato |
|---|---|---|---|---|---|
| cardume-clap-onnx (este) | CLAP audio encoder | log-mel 10 s a 48 kHz | embedding 512 d | Apache-2.0 | ONNX |
| laion/larger_clap_music_and_speech | CLAP completo (audio + texto) | audio y texto | embeddings alineados | Apache-2.0 | PyTorch |
| laion/clap-htsat-unfused | CLAP completo | audio y texto | embeddings alineados | Apache-2.0 | PyTorch |

La comparativa se limita al ecosistema CLAP porque no se dispone de datos de rendimiento frente a otros modelos de audio-texto. La diferencia principal de este export es la ausencia del codificador de texto ejecutable y el formato ONNX, que facilita el despliegue fuera de PyTorch.

## Limitaciones y advertencias

- Solo se exporta el codificador de audio; el codificador de texto no está incluido como modelo, únicamente como embeddings precalculados sobre un vocabulario concreto. No se pueden generar embeddings de texto arbitrarios con este repositorio.
- La ventana de entrada está fija en 10 segundos a 48 kHz; fragmentos más largos requieren segmentación y agregación manual.
- Los embeddings de salida no están normalizados; hay que normalizar antes de calcular similitud coseno.
- El export es float32 sin cuantizar; no se ofrecen variantes INT8 ni FP16, lo que puede limitar el despliegue en hardware muy restringido.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas si el vocabulario de descriptores no cubre el dominio del audio.
- Sesgos conocidos: no disponible; depende del dataset de entrenamiento del modelo original de LAION.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe mantener la atribución a LAION y a los autores de CLAP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se especifican idiomas soportados ni se documenta el proceso de exportación más allá de la validación numérica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luciooofacc/cardume-clap-onnx
- Modelo base: https://huggingface.co/laion/larger_clap_music_and_speech
- Paper de CLAP (Wu et al., 2023): no disponible en la información proporcionada.
