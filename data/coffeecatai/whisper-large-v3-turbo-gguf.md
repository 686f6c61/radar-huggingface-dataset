# coffeecatai/whisper-large-v3-turbo-gguf

## Resumen

Whisper large-v3-turbo en formato GGUF es una conversión del modelo de reconocimiento automático del habla (ASR) `openai/whisper-large-v3-turbo` de OpenAI, publicada por el usuario coffeecatai. El modelo original es una variante optimizada de Whisper large-v3 en la que el decodificador se reduce de 32 a 4 capas, lo que rebaja el número de parámetros de aproximadamente 1550 millones a unos 809 millones y multiplica la velocidad de inferencia sin degradar de forma significativa la calidad de transcripción.

El repositorio contiene un único archivo cuantizado en Q8_0 (`whisper-large-v3-turbo-Q8_0.gguf`), comprimido con zstd, lo que lo hace apto para su uso con implementaciones en C/C++ como whisper.cpp y con herramientas derivadas que consumen GGUF. El tamaño del repositorio es de 0,8 GB, coherente con una cuantización de 8 bits de un modelo de ~809 millones de parámetros.

La relevancia de esta ficha es práctica: permite desplegar un modelo ASR multilingüe de calidad cercana al estado del arte en hardware de consumo, sin dependencias de PyTorch ni de CUDA, a costa de asumir que se trata de una conversión de terceros sin métricas publicadas ni garantías de mantenimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador reducido a 4 capas |
| Parametros totales | ~809 millones (modelo base large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper; no disponible en tokens) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible en la model card (el modelo base es multilingue, ~99 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (comprimido con zstd, extension `.zst`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder entrenado con aprendizaje supervisado sobre pares audio-transcripción a gran escala, con un encoder que procesa espectrogramas Mel de 30 segundos y un decodificador autorregresivo que emite tokens de texto y marcas de tiempo. La variante turbo reduce el decodificador de 32 a 4 capas, lo que concentra la mayor parte de los parámetros en el encoder y acelera la generación.

Esta publicación concreta no aporta información sobre el proceso de entrenamiento, la composición del dataset, ni si hubo ajuste fino adicional. Se trata de una conversión de formato del checkpoint de OpenAI, no de un reentrenamiento. La model card únicamente documenta la cuantización Q8_0 y la compresión zstd de los archivos de más de 1 MB.

## Capacidades

- Transcripción de audio a texto en una ventana de 30 segundos por segmento, con encadenamiento para audios más largos.
- Traducción de audio a texto en inglés desde otros idiomas (capacidad heredada de Whisper).
- Detección de idioma y transcripción multilingüe (el modelo base declara cobertura de decenas de idiomas; la lista exacta no está en la model card).
- Generación de marcas de tiempo a nivel de segmento y de palabra, según la implementación que consuma el GGUF.
- Ejecución en CPU sin dependencias de PyTorch mediante whisper.cpp u otros runtimes compatibles con GGUF.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No dispone de modo thinking ni capacidades de visión o audio más allá del propio ASR.

## Casos de uso

- Transcripción local de reuniones: con ventanas de 30 segundos y un runtime como whisper.cpp, se puede procesar audio de forma completamente offline en un portátil, sin enviar datos a servicios externos.
- Subtitulado automático de vídeo: las marcas de tiempo por segmento permiten generar ficheros SRT o VTT en pipelines de postproducción, ejecutables en CPU.
- Indexación de archivos de audio para búsqueda: transcribir un corpus de podcasts o grabaciones y alimentar un motor de búsqueda de texto completo, aprovechando que el modelo corre en hardware modesto.
- Asistentes de voz embebidos: integración en aplicaciones de escritorio o dispositivos edge donde no hay GPU disponible y se requiere un binario autocontenido.
- Cumplimiento y auditoría: transcripción de llamadas de atención al cliente en entornos con requisitos de residencia de datos, al no depender de APIs externas.
- Prototipado rápido en investigación: evaluación de la calidad ASR de Whisper turbo en distintos idiomas y dominios antes de invertir en infraestructura GPU o en un modelo mayor.
- Preprocesado de datasets de voz: generación de transcripciones pseudo-etiquetadas para entrenar o evaluar otros sistemas, con coste de cómputo bajo gracias a la cuantización de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio no incluye métricas de WER, latencia ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa aproximadamente 0,8 GB, por lo que la inferencia requiere del orden de 1 a 2 GB de memoria, ya sea VRAM o RAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre; una RTX 3060, RTX 4060 o superior ofrece margen amplio. En A100 o H100 el modelo está sobredimensionado para el hardware.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna y también en iGPU con memoria compartida suficiente.
- Despliegue: whisper.cpp es el runtime de referencia para GGUF; también puede consumirse desde bindings de Python sobre whisper.cpp. No es compatible directamente con vLLM ni con TGI, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. La variante turbo del modelo base está diseñada para ser varias veces más rápida que large-v3, pero no hay cifras publicadas para esta conversión concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coffeecatai/whisper-large-v3-turbo-gguf | ~809 M | 30 s por ventana | GGUF Q8_0 | MIT | Hugging Face (0 descargas) |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por ventana | safetensors (PyTorch) | MIT | Hugging Face (oficial) |
| openai/whisper-large-v3 | ~1550 M | 30 s por ventana | safetensors (PyTorch) | MIT | Hugging Face (oficial) |
| whisper.cpp (conversiones GGUF de la comunidad) | variable | 30 s por ventana | GGUF multiples cuantizaciones | MIT | GitHub / Hugging Face |

La diferencia principal frente al checkpoint oficial es el formato: el GGUF permite ejecución en CPU sin PyTorch, mientras que el original requiere el stack de Transformers. Frente a large-v3, la variante turbo sacrifica algo de precisión a cambio de una velocidad notablemente mayor. No se dispone de datos de rendimiento comparativo para esta conversión específica.

## Limitaciones y advertencias

- Conversión de terceros: no está publicada por OpenAI ni verificada por el equipo original; no hay garantía de que la cuantización Q8_0 preserve exactamente el comportamiento del checkpoint de referencia.
- Sin métricas: no se han publicado evaluaciones de WER ni comparaciones, por lo que la calidad real de esta conversión es desconocida.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- Archivos comprimidos: los ficheros de más de 1 MB están en zstd (`.zst`) y deben descomprimirse antes de usarse; un pipeline que espere un `.gguf` directo fallará.
- Ventana de audio limitada: 30 segundos por segmento; audios largos requieren segmentación y encadenamiento, con riesgo de errores en las fronteras.
- Sesgos y alucinaciones: hereda los sesgos de Whisper, incluidas alucinaciones en silencios o ruido y peor rendimiento en acentos y lenguas de bajos recursos.
- Idiomas: la model card no declara la lista soportada; hay que remitirse al modelo base para conocerla.
- Licencia MIT: permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si añaden atribuciones adicionales.
- Sin mantenimiento conocido: la fecha de creación y actualización es la misma, lo que sugiere una publicación puntual sin seguimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/coffeecatai/whisper-large-v3-turbo-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
