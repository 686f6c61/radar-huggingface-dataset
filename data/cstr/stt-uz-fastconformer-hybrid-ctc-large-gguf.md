# cstr/stt-uz-fastconformer-hybrid-ctc-large-GGUF

## Resumen

`cstr/stt-uz-fastconformer-hybrid-ctc-large-GGUF` es una conversión a formato GGUF de la rama CTC del modelo de reconocimiento automático de voz (ASR) en uzbeko `nvidia/stt_uz_fastconformer_hybrid_large_pc`, publicado originalmente por el equipo NeMo de NVIDIA. El repositorio, mantenido por el usuario `cstr`, extrae el codificador FastConformer compartido junto con la cabeza CTC auxiliar como un modelo CTC independiente, descartando la red de predicción y el joint del transductor original. El resultado es un modelo compacto de ASR y alineamiento forzado para uzbeko con puntuación y mayúsculas.

Con aproximadamente 109 millones de parámetros y un tamaño de repositorio de 0,7 GB, el modelo está pensado para su uso con el motor CrispASR y se distribuye en tres cuantizaciones (F16 de 219 MB, Q8_0 de 117 MB y Q4_K de 70 MB). Su relevancia radica en que ofrece una alternativa ligera y desplegable en hardware modesto para una lengua con pocos recursos como el uzbeko, además de permitir alineamiento temporal de palabras sobre texto conocido o re-sincronización de subtítulos. La versión Q4_K fue corregida el 28 de diciembre de 2026 para mantener la cabeza CTC en 8 bits, reduciendo los errores de caracteres en FLEURS del 35,5 % al 9,8 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (17 capas) + cabeza Conv1d CTC |
| Parametros totales | ~109,3 millones (metadatos del Hub); ~115 M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K (cabeza CTC en 8 bits en Q4_K) |
| Idiomas soportados | Uzbeko (`uz`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |
| Dimension del modelo (d_model) | 512 |
| Cabezas de atencion | 8 |
| Vocabulario | SentencePiece |
| Caracteristicas de entrada | 80 log-mel |

## Arquitectura y entrenamiento

El modelo deriva de un release híbrido transductor+CTC de NVIDIA. En esta conversión se conserva el codificador FastConformer de 17 capas con `d_model=512` y 8 cabezas de atención, junto con la cabeza CTC Conv1d, y se eliminan la red de predicción RNNT y el joint. La entrada son 80 características log-mel y la salida se decodifica mediante SentencePiece. El resultado es un modelo CTC puro de aproximadamente 109-115 millones de parámetros.

No se realizó entrenamiento, ajuste fino, fusión ni destilación en este repositorio: únicamente conversión de formato y cuantización a GGUF, por lo que la representación numérica de los pesos es lo único que cambia respecto al modelo original. Los datos de entrenamiento, la composición del dataset y cualquier proceso de RLHF o DPO no están documentados en la información disponible y corresponden al proveedor original (NVIDIA).

## Capacidades

- Reconocimiento automático de voz en uzbeko a partir de audio en formato WAV.
- Salida con puntuación y mayúsculas.
- Alineamiento forzado de palabras sobre texto conocido.
- Re-sincronización temporal de subtítulos (por ejemplo, ficheros `.srt`).
- Decodificación CTC mediante el backend `fastconformer-ctc` de CrispASR.
- Ejecución en tres niveles de cuantización según el equilibrio entre precisión y tamaño.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de audio en uzbeko en entornos con recursos limitados: el modelo en Q4_K ocupa 70 MB, lo que permite ejecutar ASR local en CPU o GPU de gama baja sin depender de servicios en la nube.
- Generación de subtítulos con marcas de tiempo: usando el modo de alineamiento forzado sobre el texto transcrito o sobre un guion conocido, se obtienen tiempos por palabra.
- Re-sincronización de subtítulos existentes: el comando `--align-only` con `--text-file` y `--align-output` permite re-temporizar un `.srt` desfasado respecto al audio.
- Integración en pipelines de transcripción por lotes: el formato GGUF y el backend CrispASR facilitan el procesamiento automatizado de grabaciones en servidores sin GPU dedicada.
- Archivado y búsqueda de contenido hablado: la transcripción con puntuación y mayúsculas mejora la legibilidad y la indexación de audio histórico en uzbeko.
- Prototipado de aplicaciones de voz para desarrolladores que necesitan un modelo ASR ligero y de licencia permisiva (CC-BY-4.0) para pruebas locales.

## Benchmarks y rendimiento

La model card reporta únicamente métricas de tasa de caracteres erróneos sobre 12 grabaciones de FLEURS (`uz_uz`):

| Cuantizacion | Caracteres erroneos (FLEURS `uz_uz`, 12 grabaciones) |
|---|---|
| F16 | 7,8 % |
| Q8_0 | 7,6 % |
| Q4_K (version corregida, 2026-12-28) | 9,8 % |
| Q4_K (version anterior, cabeza CTC en 4 bits) | 35,5 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones (F16 219 MB, Q8_0 117 MB, Q4_K 70 MB de pesos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer (por ejemplo, RTX 4090, RTX 3060 o inferiores) y también en CPU.
- Opciones de despliegue: CrispASR con el backend `fastconformer-ctc`; no se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cstr/stt-uz-fastconformer-hybrid-ctc-large-GGUF | ~109 M | No disponible | Uzbeko | CC-BY-4.0 | GGUF |
| nvidia/stt_uz_fastconformer_hybrid_large_pc | No disponible | No disponible | Uzbeko | CC-BY-4.0 | NeMo (original) |

El modelo original de NVIDIA incluye la rama transductora completa, mientras que esta conversión solo conserva la rama CTC. No se dispone de datos de benchmarks ni de parámetros de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; dependen del dataset de entrenamiento original de NVIDIA.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo ASR, pero puede producir transcripciones erróneas o caracteres incorrectos, especialmente en cuantizaciones agresivas.
- La versión Q4_K anterior a la corrección del 28 de diciembre de 2026 añadía letras tras muchas palabras; es necesario descargar la versión corregida.
- Limitación de idioma: el modelo está entrenado únicamente para uzbeko (`uz`).
- Restricción de licencia: CC-BY-4.0 exige atribución; el repositorio no otorga derechos adicionales a los de la licencia original.
- Para producción, las cuestiones sobre contenido de entrenamiento, política de copyright y capacidad del modelo corresponden al proveedor original (NVIDIA) según la nota sobre el artículo 53 del Reglamento (UE) 2024/1689.
- No se documentan capacidades multilingües ni de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/stt-uz-fastconformer-hybrid-ctc-large-GGUF
- Modelo base: https://huggingface.co/nvidia/stt_uz_fastconformer_hybrid_large_pc
- CrispASR: https://github.com/CrispStrobe/CrispASR
