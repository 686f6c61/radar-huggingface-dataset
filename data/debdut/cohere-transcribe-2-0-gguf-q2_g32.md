# debdut/cohere-transcribe-2.0-gguf-q2_g32

## Resumen

`debdut/cohere-transcribe-2.0-gguf-q2_g32` es una conversión a formato GGUF del modelo `CohereLabs/cohere-transcribe-2.0`, un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. El repositorio, publicado por el usuario debdut, empaqueta los pesos en cuantización `q2_g32` (mezcla de tensores F32 y Q2_K) para su uso con runtimes compatibles con GGML y `transcribe.cpp` bajo la arquitectura `cohere_v2`.

El modelo original está orientado a la transcripción de audio en 14 idiomas (más detección automática de idioma), con un frontend integrado de espectrograma log-mel de 16 kHz y 128 bins, y un tokenizador BPE de 16.384 tokens que incluye tokens especiales para control de salida (`<|verbatim|>`, `<|clean|>`, `<|pnc|>`, `<|unklang|>`). El repositorio ocupa 0,7 GB y contiene 1.650 tensores.

Su relevancia radica en que permite ejecutar un modelo ASR de aproximadamente 2.126 millones de parámetros en entornos locales con requisitos de memoria reducidos gracias a la cuantización Q2_K, aunque a costa de una posible pérdida de precisión frente a los pesos originales. No se dispone de información sobre licencia, benchmarks ni detalles de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (transformer para ASR, segun el identificador de arquitectura GGUF) |
| Parametros totales | 2.125.937.680 (~2,13 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (667 tensores) y F32 (983 tensores); esquema `q2_g32` |
| Idiomas soportados | 14 + auto: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, mas `unklang` |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo `cohere-transcribe-2.0-q2_g32.gguf`, 673,8 MB) |

Datos adicionales del repositorio: 1.650 tensores en total, tamaño del repo 0,7 GB, frontend log-mel integrado (16 kHz, 128 bins, `n_fft=512`, `win=400`, `hop=160`, `preemph=0.97`), tokenizador BPE embebido de 16.384 tokens.

## Arquitectura y entrenamiento

La arquitectura declarada en el GGUF es `cohere_v2`, correspondiente al modelo base `CohereLabs/cohere-transcribe-2.0`. Se trata de un modelo de transcripción de voz con un frontend de extracción de características log-mel integrado en el propio modelo (16 kHz, 128 bins, ventana de 400 muestras, salto de 160, preénfasis 0,97), lo que simplifica el pipeline de inferencia al no requerir un extractor externo. El tokenizador es un BPE de 16.384 tokens con tokens especiales de control de formato de salida: `<|verbatim|>` (transcripción literal), `<|clean|>` (texto limpio), `<|pnc|>` (puntuación y mayúsculas) y `<|unklang|>` (detección automática de idioma).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo original. La conversión a GGUF aplica cuantización Q2_K a 667 tensores y mantiene 983 tensores en F32, un esquema mixto que reduce el tamaño a 673,8 MB pero introduce una cuantización agresiva de 2 bits en parte de los pesos.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `<|unklang|>`.
- Control del formato de salida mediante tokens especiales: transcripción literal (`<|verbatim|>`), texto limpio (`<|clean|>`) y puntuación con mayúsculas (`<|pnc|>`).
- Procesamiento de audio a 16 kHz con extracción log-mel integrada (128 bins).
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se indica modo de razonamiento (etiquetas think) ni capacidades multimodales adicionales.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo convierte audio de 16 kHz en texto con puntuación y mayúsculas usando `<|pnc|>`, adecuado para generar actas automáticas en entornos con recursos limitados gracias a su tamaño de 673,8 MB.
- Subtitulado multilingüe: con 14 idiomas y detección automática (`<|unklang|>`), puede generar subtítulos para contenido en español, inglés, francés, alemán, japonés, chino, etc., sin configurar el idioma manualmente.
- Atención al cliente por voz: integrado en un pipeline de ASR local, transcribe llamadas o mensajes de voz en tiempo casi real en CPU o GPU consumer, reduciendo costes frente a APIs en la nube.
- Transcripción de notas de voz y podcasts: el modo `<|verbatim|>` permite obtener transcripciones literales para archivo o análisis posterior, mientras que `<|clean|>` produce texto legible para publicación.
- Procesamiento de audio en el borde (edge): al ser un GGUF de 673,8 MB ejecutable con runtimes GGML, puede desplegarse en dispositivos con poca VRAM o incluso en CPU, útil para aplicaciones de dictado offline.
- Investigación en ASR multilingüe: sirve como punto de partida para experimentos de cuantización y evaluación de precisión Q2_K frente a los pesos originales en 14 idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB para los pesos en Q2_K/F32, más overhead del runtime y del buffer de audio; se estima un total de 1-2 GB en función de la longitud del audio procesado.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna gracias a los 673,8 MB del archivo.
- Opciones de despliegue: `transcribe.cpp` o cualquier runtime GGML/GGUF compatible con la arquitectura `cohere_v2`; también es posible inspeccionar los tensores con la librería `gguf` de Python. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-gguf-q2_g32 | ~2,13 mil millones | no disponible | 14 + auto | no disponible | GGUF (Q2_K/F32) |
| Alternativas de ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización Q2_K (2 bits) en 667 tensores puede degradar notablemente la precisión de transcripción frente a los pesos originales en F32/BF16; se recomienda validar la calidad antes de usar en producción.
- No se dispone de información sobre la licencia del modelo original ni de esta conversión, por lo que no se puede confirmar el uso comercial.
- No se especifican sesgos conocidos, tasas de alucinación ni comportamiento en audio ruidoso o con acentos no representados.
- La longitud máxima de audio por segmento y la ventana de contexto no están documentadas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-18; no hay evidencia de validación comunitaria ni de mantenimiento.
- La compatibilidad se limita a runtimes que implementen la arquitectura `cohere_v2`; no se garantiza soporte en herramientas estándar como llama.cpp u Ollama.
- El tokenizador y los tokens de control (`<|verbatim|>`, `<|clean|>`, `<|pnc|>`, `<|unklang|>`) requieren que el runtime los interprete correctamente; un manejo incorrecto puede producir salidas mal formateadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-gguf-q2_g32
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Descarga local indicada en la model card: `HF_ENDPOINT=http://127.0.0.1:8080 hf download local/cohere-transcribe-2.0-gguf-q2_g32 --local-dir ./cohere-transcribe-2.0-gguf-q2_g32`
