# Glimpse-Dictation/Parakeet-Unified-EN-0.6B-coreml

## Resumen

Parakeet Unified EN 0.6B coreml es una distribución empaquetada del modelo de reconocimiento automático del habla (ASR) Parakeet Unified EN 0.6B de NVIDIA, preparada por Glimpse-Dictation para su uso en la aplicación de dictado Glimpse. El repositorio no contiene un modelo nuevo ni un ajuste fino: ofrece dos artefactos derivados del checkpoint original, un GGUF Q8_0 completo de 731,4 MB y un encoder compilado en Core ML de 1,09 GB destinado al Neural Engine de Apple Silicon. El modelo base resuelve transcripción de voz a texto en inglés con arquitectura RNN-T y 618.309.121 parámetros.

La relevancia de este repositorio es de ingeniería de despliegue, no de investigación: demuestra cómo llevar un modelo ASR de NVIDIA a inferencia local en Mac mediante Core ML, con una aceleración medible de 34 ms frente a 119 ms por ventana de 15 segundos en un M2 Pro. No es un ejecutable autónomo; requiere el adaptador Parakeet Core ML de transcribe.cpp y el GGUF completo como acompañante, ya que el encoder Core ML solo cubre la ruta de atención de contexto completo para transcripción de archivos completos.

El contexto de este modelo es limitado por diseño: el encoder Core ML acepta hasta 1501 frames (unos 15 segundos) y las entradas que exceden esa capacidad recaen en el encoder ggml del GGUF. Está pensado exclusivamente para inglés y su licencia es la NVIDIA Open Model License, que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) para ASR; encoder exportado a Core ML con atención de contexto completo offline |
| Parametros totales | 618.309.121 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1501 frames de mel (aproximadamente 15 segundos) por ventana en el encoder Core ML; entradas mayores recaen en el encoder ggml |
| Tipos de cuantizacion | Q8_0 (GGUF); FP16 en computación Core ML |
| Idiomas soportados | en (inglés) |
| Licencia | nvidia-open-model-license (permite uso comercial) |
| Formato de pesos | GGUF (Q8_0) y Core ML compilado (.mlmodelc dentro de ZIP) |
| Entrada del encoder | 128 bins mel, con máscara de longitud |
| Tamaño del repo | 1,8 GB |
| Descargas | 9 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es Parakeet Unified EN 0.6B de NVIDIA, un sistema ASR con arquitectura RNN-T (recurrent neural network transducer), que combina un encoder acústico con un predictor y una capa de unión para decodificar secuencias de tokens de forma incremental. El repositorio de Glimpse-Dictation no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos detalles corresponden a la model card original de NVIDIA, referenciada pero no reproducida aquí.

La innovación técnica de esta distribución está en la conversión: el encoder se ha dividido en cuatro programas encadenados para que el compilador del Neural Engine los acepte, usa computación FP16 en Core ML con CPU y Neural Engine habilitados y GPU excluida, y exporta la ruta de atención de contexto completo offline de Unified. El decodificador RNN-T se ejecuta en CPU. La conversión se realizó con el script `scripts/convert-parakeet-gguf-to-coreml.py` de transcribe.cpp a partir del GGUF de handy-computer, que a su vez es una copia sin modificar del checkpoint de NVIDIA. El GGUF conserva su propio encoder para streaming en GPU; el encoder Core ML solo se emplea en transcripción de archivos completos, que Glimpse trocea en ventanas de 15 segundos.

## Capacidades

- Transcripción de voz a texto en inglés mediante arquitectura RNN-T.
- Transcripción de archivos completos con el encoder Core ML en el Neural Engine de Apple Silicon.
- Streaming en vivo usando el encoder ggml incluido en el GGUF sobre GPU.
- Manejo de ventanas de audio de hasta 1501 frames (unos 15 segundos) con máscara de longitud.
- Fallback automático al encoder ggml cuando la entrada excede la capacidad del encoder Core ML.
- Ejecución local en dispositivo, sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Dictado en dispositivo en macOS: la aplicación Glimpse usa el encoder Core ML para transcribir grabaciones completas en el Neural Engine, reduciendo el consumo energético y la latencia frente a la ruta Metal.
- Dictado en Windows: la misma aplicación emplea el GGUF Q8_0 con el encoder ggml, lo que permite reutilizar el mismo modelo en una plataforma sin Neural Engine.
- Transcripción por lotes de notas de voz: al trocear grabaciones largas en ventanas de 15 segundos, se puede procesar un archivo completo con el encoder Core ML y recomponer el texto.
- Integración en herramientas de accesibilidad: un dictado local y sin conexión es adecuado para usuarios que no pueden enviar audio a servicios externos por privacidad o conectividad.
- Prototipado de pipelines ASR con transcribe.cpp: el GGUF Q8_0 sirve como referencia para validar conversiones y comparar latencia entre la ruta ggml y la ruta Core ML.
- Evaluación de despliegue en Apple Silicon: útil para medir el rendimiento real de un encoder ASR en el Neural Engine antes de adoptar Core ML en un producto.

## Benchmarks y rendimiento

La model card solo proporciona una medida de latencia del encoder, no resultados de benchmarks de precisión (WER, MMLU u otros). No se han publicado resultados de benchmarks en la información disponible.

| Medición | Valor |
|---|---|
| Codificación de ventana de 15 s en Apple M2 Pro (Core ML, Neural Engine) | 34 ms |
| Codificación de ventana de 15 s en Apple M2 Pro (encoder ggml Metal) | 119 ms |

## Requisitos de hardware

- Apple Silicon obligatorio para el encoder Core ML; el GGUF Q8_0 funciona en cualquier plataforma soportada por transcribe.cpp.
- Tamaño en disco: 1,09 GB para el ZIP del encoder Core ML y 731,4 MB para el GGUF Q8_0.
- VRAM/RAM estimada: no disponible de forma explícita; el GGUF Q8_0 de 618 M de parámetros ocupa aproximadamente 0,73 GB en pesos, más overhead de runtime.
- GPU recomendadas: no se especifican; el encoder Core ML excluye la GPU y usa CPU y Neural Engine. El GGUF puede ejecutarse con el encoder ggml en GPU (ruta Metal en Apple, según la model card).
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; el GGUF es de tamaño reducido para GPUs consumer, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: transcribe.cpp con el adaptador Parakeet Core ML y la aplicación Glimpse; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 34 ms por ventana de 15 s en M2 Pro con Core ML frente a 119 ms con ggml Metal. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, el modelo base NVIDIA Parakeet Unified EN 0.6B es el punto de comparación directo: este repositorio no altera los pesos, solo añade un encoder Core ML y un empaquetado GGUF. Otras alternativas de ASR local (por ejemplo, Whisper de OpenAI) no aparecen documentadas en la información disponible, por lo que no se comparan parámetros, contexto ni rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Parakeet Unified EN 0.6B coreml (este repo) | 618.309.121 | 1501 frames (~15 s) por ventana Core ML | nvidia-open-model-license | GGUF Q8_0 + Core ML |
| nvidia/parakeet-unified-en-0.6b | 618.309.121 | no disponible | nvidia-open-model-license | no disponible |
| Alternativas ASR locales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- El encoder Core ML está limitado a 1501 frames (unos 15 segundos); entradas más largas requieren troceado o el fallback al encoder ggml.
- La salida FP16 de Core ML puede diferir ligeramente de la del encoder ggml, lo que puede afectar a la consistencia de transcripciones entre rutas.
- Core ML puede ejecutar operaciones en CPU; no hay garantía de ejecución exclusiva en el Neural Engine.
- No es un ejecutable autónomo: requiere transcribe.cpp, el adaptador Parakeet Core ML y el GGUF completo como acompañante.
- El encoder Core ML solo funciona en Apple Silicon; en otras plataformas se usa únicamente el GGUF.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR; no se documentan sesgos específicos en esta información.
- La licencia NVIDIA Open Model License permite uso comercial, pero el repositorio no es una release oficial de NVIDIA y solo realiza la conversión; deben consultarse los términos completos en el archivo LICENSE y en la model card de NVIDIA.
- Con 9 descargas y 0 likes, el artefacto tiene muy poca validación comunitaria; conviene verificar los hashes SHA-256 publicados antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Glimpse-Dictation/Parakeet-Unified-EN-0.6B-coreml
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- GGUF de origen: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf
- Aplicación Glimpse: https://tryglimpse.cc
- Código fuente de Glimpse: https://github.com/glimpse-hq/Glimpse
