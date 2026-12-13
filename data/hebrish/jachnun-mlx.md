# Hebrish/Jachnun-MLX

## Resumen

Jachnun-MLX es la conversión al formato MLX del modelo Hebrish/Jachnun, un sistema de reconocimiento automático del habla (ASR) especializado en code-switching entre hebreo e inglés. Lo desarrolla el usuario Hebrish y se distribuye bajo licencia CC-BY-4.0 con acceso restringido, lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. El modelo está pensado para transcribir audio en el que los hablantes alternan entre hebreo e inglés dentro de una misma conversación, un escenario habitual en comunidades bilingües y en entornos técnicos de Israel.

La arquitectura se basa en Parakeet, una familia de modelos ASR de NVIDIA construida sobre FastConformer, y cuenta con aproximadamente 618 millones de parámetros en pesos safetensors. La versión MLX está optimizada para ejecutarse en hardware Apple Silicon mediante el framework MLX, lo que la hace adecuada para inferencia local en Mac con GPU unificada.

Su relevancia actual radica en dos factores: por un lado, el soporte nativo de code-switching hebreo-inglés, una capacidad poco frecuente en modelos ASR multilingües genéricos; por otro, la disponibilidad en MLX, que permite desplegar transcripción en local sin depender de servicios en la nube. El contexto de audio máximo, los datos exactos de entrenamiento y los benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet (familia ASR de NVIDIA, basada en FastConformer) |
| Parametros totales | 617.869.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; depende de la longitud del audio de entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en formato MLX) |
| Idiomas soportados | en, he (con code-switching entre ambos) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Parakeet, una familia de sistemas ASR desarrollada por NVIDIA que emplea variantes de FastConformer, un transformer convolucional optimizado para audio. Esta familia está diseñada para transcripción eficiente con attention de alcance limitado y capas convolucionales que capturan dependencias locales en la señal acústica. El modelo base Hebrish/Jachnun fue adaptado específicamente para el par hebreo-inglés con code-switching, y la versión MLX es una conversión de pesos para el framework de Apple.

No se dispone de información sobre el número de horas de audio empleadas en el entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o aumentación de datos. Tampoco se detallan innovaciones específicas de decodificación o mecanismos de atención más allá de lo que implica la arquitectura Parakeet. El repositorio ocupa 4,9 GB y los pesos están en safetensors adaptados a MLX.

## Capacidades

- Reconocimiento automático del habla en hebreo e inglés.
- Transcripción con code-switching: maneja cambios de idioma dentro de una misma frase o conversación.
- Salida de transcripción de audio a texto (pipeline automatic-speech-recognition).
- Ejecución local en hardware Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, visión, audio de salida ni otras capacidades multimodales más allá de la entrada de audio.
- Capacidades multilingües limitadas a los dos idiomas declarados (en, he).

## Casos de uso

- Transcripción de reuniones bilingües hebreo-inglés: el modelo puede procesar audio de equipos donde los participantes alternan idiomas, generando una transcripción unificada sin necesidad de segmentar manualmente por idioma.
- Subtitulado de contenido audiovisual israelí: útil para vídeos, podcasts o clases donde se mezclan hebreo e inglés, con la ventaja de ejecutarse en local en un Mac.
- Atención al cliente en centros de soporte bilingües: permite transcribir llamadas grabadas en las que el cliente cambia de idioma, facilitando el análisis posterior y el cumplimiento normativo.
- Investigación lingüística sobre code-switching: al ejecutarse en MLX en Apple Silicon, permite procesar corpus de audio de forma local y con control sobre los datos, algo relevante para estudios con material sensible.
- Documentación clínica o legal en entornos bilingües: transcripción de entrevistas donde profesionales y pacientes o clientes alternan hebreo e inglés, manteniendo los datos en el dispositivo.
- Prototipado rápido en macOS: desarrolladores que quieran integrar ASR hebreo-inglés en una app nativa de Apple pueden usar MLX sin depender de APIs externas, aunque el acceso restringido exige aceptar la licencia primero.
- Accesibilidad: generación de subtítulos en directo para hablantes bilingües en entornos educativos o conferencias, con despliegue local en equipos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 618 millones de parámetros, los pesos en precisión completa rondan los 2,5 GB; en cuantizaciones de 8 bits o 4 bits podría reducirse aproximadamente a 0,6-1,2 GB, aunque no se documentan cuantizaciones oficiales para esta versión MLX.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el framework MLX está diseñado para estas GPU.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; no está pensado para GPU NVIDIA, ya que MLX es específico de Apple.
- Opciones de despliegue: MLX (librería mlx), con integración en scripts Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Code-switching | Licencia | Formato |
|---|---|---|---|---|---|
| Hebrish/Jachnun-MLX | 618 M | en, he | Sí (hebreo-inglés) | CC-BY-4.0 (gated) | safetensors MLX |
| Whisper large-v3 | 1.550 M | Multilingüe (99 idiomas) | Parcial, sin especialización | MIT | safetensors, GGUF, etc. |
| NVIDIA Parakeet-TDT-0.6B | 600 M | Principalmente inglés | No documentado | CC-BY-4.0 | safetensors (NeMo) |

Whisper large-v3 es la alternativa multilingüe más extendida, con mayor cobertura de idiomas pero sin especialización en code-switching hebreo-inglés y con un tamaño considerablemente mayor. Parakeet-TDT-0.6B comparte familia arquitectónica y tamaño similar, pero está orientado al inglés y no documenta soporte de code-switching. Jachnun-MLX destaca por su especialización bilingüe y su formato MLX para Apple Silicon, aunque su acceso restringido y su escasa adopción (2 descargas) limitan la comparación práctica.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede retrasar la integración en pipelines automatizados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos del modelo base y del acceso gated.
- Idiomas limitados a hebreo e inglés; no se debe esperar buen rendimiento en otros idiomas ni en variedades dialectales no cubiertas.
- Riesgo de alucinación en ASR: en audio con ruido, solapamiento de voces o acentos marcados puede generar transcripciones incorrectas o inventar palabras.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que no se puede evaluar el sesgo demográfico, acentual o de género.
- Sin benchmarks publicados: no hay métricas objetivas (WER) que permitan validar su calidad frente a alternativas.
- Adopción muy baja (2 descargas, 1 like): escasa validación comunitaria y riesgo de errores no detectados en la conversión MLX.
- Dependencia de Apple Silicon: al estar en formato MLX, no se puede desplegar en GPU NVIDIA ni en servidores x86 convencionales sin reconversión.
- Longitud máxima de audio y comportamiento en contextos largos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Hebrish/Jachnun-MLX
- Modelo base: https://huggingface.co/Hebrish/Jachnun
- DOI: https://doi.org/10.57967/hf/11104
- Framework MLX: https://github.com/ml-explore/mlx
- Familia Parakeet (NVIDIA): no disponible en la información proporcionada.
