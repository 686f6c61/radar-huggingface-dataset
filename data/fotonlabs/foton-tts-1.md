# fotonlabs/foton-tts-1

## Resumen

Foton TTS 1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Foton Labs como ajuste fino de Pocket TTS de Kyutai. Con 100 millones de parámetros, su propuesta diferencial es la expresividad controlable: permite insertar etiquetas inline (`[laugh]`, `[sigh]`, `[breath]`, `[cough]`, `[gasp]`, `[uhm]`, `[oh]`) en el texto para que el modelo emita esos sonidos de forma natural en lugar de leerlos como palabras. Incluye cuatro voces (Grace, Archer, Emma y Miles) integradas en un único modelo, con loudness igualado entre ellas.

El modelo está diseñado para ejecutarse en CPU y de forma offline una vez descargados los pesos, lo que lo hace adecuado para aplicaciones en dispositivo sin GPU dedicada. Soporta dos motores de inferencia: PyTorch (Windows, Linux y macOS) y MLX (Apple silicon). La salida es de 24 kHz desde el modelo base y de 48 kHz cuando se aplica el enhancer ONNX de 7 millones de parámetros basado en arquitectura AP-BWE.

Su relevancia actual reside en que demuestra que un TTS de 100M puede ofrecer control expresivo fiable (62/62 etiquetas ejecutadas correctamente en tres de las cuatro voces en el conjunto de prueba del autor) con una huella de memoria reducida y sin necesidad de conexión a servicios en la nube. La licencia CC-BY-4.0 permite uso comercial con atribución a Foton Labs y Kyutai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow language model + codec Mimi (base: Kyutai Pocket TTS, english_2026-04) |
| Parametros totales | 100M (modelo principal) + 7M (enhancer AP-BWE, ONNX) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y MLX; el enhancer en ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (PyTorch y MLX), ONNX (enhancer) |
| Frecuencia de muestreo de salida | 24 kHz (modelo), 48 kHz (con enhancer) |
| Voces incluidas | 4 (Grace, Archer, Emma, Miles) |
| Clonación de voz | deshabilitada |
| Librería | pocket-tts |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

Foton TTS 1 parte de Kyutai Pocket TTS (versión `english_2026-04`), un modelo de 100M de parámetros que combina un flow language model con el codec Mimi de Kyutai para generar audio. Sobre esa base, Foton Labs realizó un ajuste fino orientado a la ejecución de etiquetas expresivas inline. El pipeline se complementa con un enhancer de 7M de parámetros basado en la arquitectura AP-BWE (licencia MIT) en formato ONNX, que eleva la salida de 24 kHz a 48 kHz y aplica ajustes de tono por voz.

Los datos de entrenamiento consisten en aproximadamente 6 a 7 horas de habla conversacional sintética por voz, con alrededor del 40 % de las líneas conteniendo etiquetas expresivas. No se especifica en la información disponible si se emplearon técnicas de RLHF, DPO u otras fases de alineación, ni el número total de tokens de entrenamiento. Tampoco se detalla la composición exacta del dataset más allá de la naturaleza sintética y conversacional. La clonación de voz está explícitamente deshabilitada en esta versión.

## Capacidades

- Síntesis de voz en inglés con cuatro voces integradas en un único modelo (Grace, Archer, Emma y Miles), con loudness igualado entre ellas.
- Control expresivo mediante etiquetas inline: `[laugh]`, `[sigh]`, `[breath]`, `[cough]`, `[gasp]`, `[uhm]` y `[oh]`, colocadas donde debe producirse el sonido.
- Ejecución de etiquetas: en el conjunto de prueba de 62 líneas del autor, Grace, Archer y Emma ejecutaron 62/62 etiquetas; Miles, 59/62. El modelo base Pocket TTS pronunciaba la etiqueta como palabra en 8 de 12 tomas en las mismas tres líneas.
- Inferencia en CPU con PyTorch (Windows, Linux, macOS) y en Apple silicon con MLX.
- Funcionamiento offline una vez descargados los pesos del repositorio.
- Salida a 24 kHz nativa y 48 kHz con el enhancer ONNX incluido.
- Interfaz de línea de comandos (`foton-tts`) y API de Python (`foton_tts.Voices`).
- No soporta: clonación de voz, otros idiomas distintos del inglés, tool calling, razonamiento multi-paso ni capacidades multimodales de entrada.

## Casos de uso

- Audiolibros y narración expresiva: el modelo permite insertar `[sigh]`, `[laugh]` o `[breath]` en el texto para que la narración de diálogos suene natural sin edición manual de audio. La tasa de error de palabra (WER) de 0,8 %–1,4 % medida con Whisper large-v3 respalda la inteligibilidad en producción.
- Asistentes de voz en dispositivo: al ejecutarse en CPU y offline, puede integrarse en aplicaciones de escritorio o sistemas embebidos con recursos limitados, sin depender de APIs en la nube ni de GPU dedicada.
- Videojuegos y experiencias interactivas: las cuatro voces con loudness igualado y las etiquetas expresivas permiten generar líneas de diálogo dinámicas con reacciones (risas, suspiros, toses) en tiempo de ejecución.
- Accesibilidad y lectura de contenido: la salida a 48 kHz con el enhancer y el WER bajo lo hacen adecuado para lectores de pantalla o conversión de artículos y documentos a audio de calidad.
- Prototipado rápido de interfaces conversacionales: la CLI (`foton-tts "texto" --voice grace -o salida.wav`) y la API de Python permiten generar muestras en segundos para validar guiones y tono antes de producir audio final.
- Generación de contenido para redes y podcasting: la velocidad de 10x tiempo real en CPU (PyTorch) y 14x con MLX en un Apple M5 Max permite producir lotes de clips de voz con expresividad controlada sin infraestructura de GPU.
- Doblaje y localización de material en inglés: al no soportar clonación de voz, se limita a las cuatro voces incluidas, pero es útil para contenido donde no se requiere imitar una voz concreta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre su conjunto de prueba de líneas conversacionales con etiquetas y transcritos con Whisper large-v3:

| Metrica | Grace | Archer | Emma | Miles |
|---|---|---|---|---|
| Etiquetas ejecutadas (prueba de 62 líneas) | 62 / 62 | 62 / 62 | 62 / 62 | 59 / 62 |
| Word error rate | 0,9 % | 0,9 % | 0,8 % | 1,4 % |
| Reconocida como la voz correcta | 100 % | 100 % | 100 % | 100 % |

Comparación cualitativa con el modelo base: en las mismas tres líneas, Pocket TTS base pronunció la etiqueta como palabra en 8 de 12 tomas, mientras que Foton TTS 1 no lo hizo en ninguna.

Rendimiento de velocidad en Apple M5 Max, con enhancer incluido: 10x más rápido que tiempo real con PyTorch en CPU y 14x con MLX.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: el modelo principal tiene 100M de parámetros y el enhancer 7M; con pesos en fp32 el modelo principal ocupa del orden de 0,4 GB, y el repositorio completo pesa 0,9 GB. No se especifica el tipo de cuantización ni el consumo exacto de memoria en la información disponible.
- GPU recomendadas: no se especifican GPU concretas; el modelo está diseñado para ejecutarse en CPU. En Apple silicon se recomienda el backend MLX para mayor velocidad (14x tiempo real en M5 Max frente a 10x con PyTorch en CPU).
- Cabe en GPU consumer: sí, por tamaño (100M de parámetros), aunque la información disponible no detalla requisitos de VRAM ni GPUs concretas como RTX 4090.
- Opciones de despliegue: PyTorch (Windows, Linux, macOS), MLX (Apple silicon) mediante `mlx-audio`, y el enhancer en ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: 10x tiempo real con PyTorch en CPU y 14x con MLX en un Apple M5 Max, con el enhancer incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Foton TTS 1 | 100M + 7M enhancer | inglés | no disponible | CC-BY-4.0 | 4 voces, etiquetas expresivas inline, CPU/MLX |
| Kyutai Pocket TTS (base) | 100M | inglés | no disponible | CC-BY-4.0 | Modelo base; pronuncia las etiquetas como palabras en 8/12 tomas |
| Alternativas TTS de código abierto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa más relevante es con el modelo base Kyutai Pocket TTS, del que Foton TTS 1 es un ajuste fino. La diferencia principal documentada es la ejecución fiable de etiquetas expresivas (62/62 frente a la pronunciación literal en 8/12 tomas del base). No se han proporcionado datos de otros modelos TTS comparables en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- La clonación de voz está deshabilitada: solo se dispone de las cuatro voces incluidas (Grace, Archer, Emma y Miles).
- La voz Miles ejecutó 59/62 etiquetas en el conjunto de prueba del autor, ligeramente por debajo de las otras tres voces (62/62).
- Los datos de entrenamiento son habla sintética (6–7 horas por voz), lo que puede introducir sesgos o artefactos propios de la síntesis; no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación o artefactos de audio no cuantificado en la model card; el WER de 0,8 %–1,4 % es la única métrica de fidelidad publicada.
- Restricciones de licencia: CC-BY-4.0 exige atribución a Foton Labs y Kyutai; el uso comercial está permitido con esa condición. El enhancer AP-BWE y el motor MLX (mlx-audio) tienen licencia MIT.
- Advertencia de uso responsable del autor: las voces no son grabaciones ni clones de personas reales; no deben usarse para suplantar identidades, presentar audio generado como grabación real, fraude o acoso.
- No se especifican la longitud de contexto ni los tipos de cuantización disponibles, lo que limita la planificación de despliegues con requisitos estrictos de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fotonlabs/foton-tts-1
- Modelo base Kyutai Pocket TTS: https://huggingface.co/kyutai/pocket-tts
- Código y documentación: https://github.com/aaryansachdeva/foton-tts
- Arquitectura AP-BWE (enhancer): https://github.com/yxlu-0102/AP-BWE
- Motor MLX (mlx-audio): https://github.com/Blaizzy/mlx-audio
- Muestras de audio: https://huggingface.co/fotonlabs/foton-tts-1/tree/main/samples
