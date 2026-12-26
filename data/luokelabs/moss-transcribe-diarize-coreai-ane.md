# luokelabs/MOSS-Transcribe-Diarize-CoreAI-ANE

## Resumen

MOSS-Transcribe-Diarize-CoreAI-ANE es una conversión cuantizada a int8 del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize (0,9 B de parámetros) realizada por Luoke Labs para ejecutar transcripción automática de voz con diarización de hablantes en el Apple Neural Engine (ANE) y en la GPU de dispositivos Apple. El modelo original unifica en una sola pasada la transcripción y la identificación de quién dice qué y cuándo, y esta versión lo adapta a un runtime propio en Swift para iOS 27 y macOS 27.

El paquete incluye dos carpetas: `ane/` (1,4 GB, con decodificador `cai_i8_shared`, tabla de embeddings `embed.i8`, encoders Core ML de 30 s y de ventanas de 8 y 20 s, y un modelo de huellas de voz) y `gpu/` (1,3 GB, con pesos safetensors para MLX Swift). La relevancia radica en que demuestra transcripción con diarización en tiempo real completamente en dispositivo, con un pico de 1,6 GB de memoria en ANE y actualizaciones típicas de 0,85–1,05 s en un iPhone 17 Pro Max.

Es una publicación de investigación de Luoke Labs, sin garantías de soporte ni actualizaciones, y no funciona con `transformers`, `mlx-lm` ni `mlx-audio`: requiere el runtime Swift del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de audio a texto con diarización de hablantes; decodificador basado en Qwen3-0.6B; encoder Core ML (30 s y ventanas de 8/20 s); modelo de huellas de voz WeSpeaker ResNet34-LM |
| Parametros totales | 0,9 B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventanas de audio de 8, 20 y 30 s |
| Tipos de cuantizacion | int8 (decodificador, embeddings, encoder); una escala por fila en la tabla de embeddings para ANE |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0; `speaker.mlmodelc` es un modelo WeSpeaker convertido bajo CC BY 4.0 |
| Formato de pesos | Core ML (`cai_i8_shared`, `embed.i8`, `enc.mlmodelc`, `enc_win.mlmodelc`, `speaker.mlmodelc`) para ANE; safetensors + `quant.json` para MLX Swift en GPU |

## Arquitectura y entrenamiento

El modelo es una conversión del modelo base OpenMOSS-Team/MOSS-Transcribe-Diarize, de 0,9 B de parámetros, que combina transcripción y diarización en una única salida (quién dijo qué y cuándo). El decodificador se basa en Qwen3-0.6B y se convirtió a pesos int8. El encoder de 30 s conserva los pesos originales cuantizados a int8; el encoder para ventanas de 8 y 20 s es una destilación de la misma arquitectura entrenada para audio corto con datos de Common Voice zh-CN (CC0) y ASCEND (CC BY-SA 4.0). Las huellas de voz se obtienen con WeSpeaker ResNet34-LM convertido a Core ML sin entrenamiento adicional.

No se especifican en la información disponible el número de tokens de entrenamiento del modelo original, la composición completa del dataset ni si hubo RLHF o DPO. La conversión de Luoke Labs no menciona ningún ajuste fino adicional sobre el decodificador ni sobre el encoder de 30 s. La innovación técnica destacable es la compilación nativa para el Apple Neural Engine (Core AI + Core ML), con un runtime Swift propio y la división en variantes ANE y GPU (MLX Swift).

## Capacidades

- Transcripción automática de voz (ASR) con salida alineada temporalmente.
- Diarización de hablantes integrada en la misma pasada, hasta 8 personas por grabación.
- Procesamiento en directo (streaming) con actualizaciones típicas inferiores a un segundo en ANE.
- Soporte multilingüe limitado a chino e inglés.
- Ejecución completamente en dispositivo en iPhone y Mac, con memoria acotada (pico de 1,6 GB en ANE).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta razonamiento multi-paso ni capacidades de visión o audio más allá del ASR con diarización.

## Casos de uso

- Transcripción de reuniones en directo en iPhone o Mac: el modelo produce en una sola pasada el texto y la atribución de cada intervención a su hablante, con ventanas de 8, 20 o 30 s y actualizaciones de ~1 s en ANE, lo que permite seguir una reunión en tiempo real sin subir audio a la nube.
- Aplicaciones de notas de voz con separación de interlocutores: al procesar grabaciones de hasta 8 personas, el modelo etiqueta cada turno con el hablante correspondiente, útil para actas o resúmenes posteriores en apps nativas de iOS/macOS.
- Accesibilidad en tiempo real: la transcripción con diarización puede alimentar subtítulos en directo para personas con discapacidad auditiva, aprovechando la latencia baja del ANE y la ejecución on-device sin red.
- Entrevistas y podcasts en chino o inglés: con memoria pico de 1,6 GB en ANE y pesos int8 en un paquete de 1,4 GB, es viable procesar audio en un iPhone 17 Pro Max y exportar JSON con marcas de tiempo y hablantes.
- Investigación en ASR y diarización on-device: el runtime Swift y los benchmarks publicados permiten reproducir experimentos de cuantización y destilación en ventanas cortas con datos públicos (Common Voice zh-CN y ASCEND).
- Aplicaciones de privacidad por diseño: al no requerir conexión ni envío de audio a servidores, encaja en escenarios sanitarios, legales o empresariales con requisitos de procesamiento local en dispositivos Apple.
- Mitigación de fatiga de batería en sesiones largas: en la medición de 10 minutos con batería en ANE la actualización pasa de 1,0 a 1,05 s, frente a 1,0 a 2,45 s en GPU, lo que favorece sesiones prolongadas sobre ANE.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un iPhone 17 Pro Max, en directo, sobre 3 grabaciones sintéticas con 8 personas cada una:

| Metrica | ANE | GPU |
|---|---|---|
| Memoria de app, pico | 1,6 GB | 2,6–2,9 GB |
| Actualización típica | 0,85–1,05 s | 1,0–1,1 s |
| Persona correcta, primeros turnos / turnos posteriores | 22/24, 38/40 | 22/24, 38/40 |
| Tasa de error de palabras (WER) | 5,2 / 4,2 / 8,8 % | 3,9 / 1,6 / 7,8 % |
| 10 minutos con batería: actualización típica inicio → final | 1,0 → 1,05 s | 1,0 → 2,45 s |

No hay datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni WER sobre corpus públicos de referencia) en la información disponible.

## Requisitos de hardware

- Apple Neural Engine con Core AI + Core ML, en dispositivos con iOS 27 o macOS 27; también GPU mediante MLX Swift.
- Memoria: pico de app de 1,6 GB en ANE y 2,6–2,9 GB en GPU (medido en iPhone 17 Pro Max).
- Tamaño de artefactos: 1,4 GB para `ane/` y 1,3 GB para `gpu/`.
- Compilación inicial del modelo ANE: 1 a 2,5 minutos en un iPhone 17 Pro Max; arranques posteriores en torno a 1 s.
- Despliegue: runtime Swift del repositorio `github.com/luokelabs/moss-transcribe-diarize-ane` (esquema `mossbench`); no compatible con `transformers`, `mlx-lm` ni `mlx-audio`.
- No hay datos de despliegue en vLLM, llama.cpp, Ollama o TGI, ni mediciones de latencia o throughput fuera del iPhone 17 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Diarizacion | Licencia | Ejecucion on-device |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-CoreAI-ANE | 0,9 B | ventanas de 8, 20 y 30 s | Sí, hasta 8 hablantes | Apache-2.0 (speaker: CC BY 4.0) | Sí, ANE y GPU Apple (iOS/macOS 27) |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | 0,9 B | no disponible | Sí (modelo original) | Apache-2.0 | No especificado; orientado a framework estándar |
| WeSpeaker ResNet34-LM | no disponible | no disponible | Huellas de voz (no transcripción) | CC BY 4.0 | Usado aquí como componente `speaker.mlmodelc` |

No se dispone en la información proporcionada de comparativas con otros sistemas de ASR con diarización (Whisper, etc.).

## Limitaciones y advertencias

- Máximo de 8 personas por grabación; no está probado con más.
- Mayor tasa de error de palabras que en GPU, sobre todo con muchas lenguas o idiomas mezclados (WER de 5,2/4,2/8,8 % en ANE frente a 3,9/1,6/7,8 % en GPU).
- No probado en reuniones largas, en segundo plano ni en Mac con los archivos ANE de esta carpeta.
- Solo chino e inglés; no se documentan otros idiomas.
- Requiere iOS 27 o macOS 27 y un runtime Swift propio; no funciona con `transformers`, `mlx-lm` ni `mlx-audio`.
- Publicación de investigación de Luoke Labs sin garantías de soporte ni de actualizaciones.
- Licencia Apache-2.0 del modelo base; el componente `speaker.mlmodelc` deriva de WeSpeaker y queda bajo CC BY 4.0, con obligación de atribución.
- Riesgo de alucinación y errores de atribución de hablante inherente a modelos de ASR; los propios datos muestran 22/24 aciertos en primeros turnos.
- La compilación inicial del modelo ANE tarda entre 1 y 2,5 minutos, lo que afecta al tiempo de arranque en frío.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/MOSS-Transcribe-Diarize-CoreAI-ANE
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Repositorio con código, runtime y mediciones: https://github.com/luokelabs/moss-transcribe-diarize-ane
- Resultados detallados: https://github.com/luokelabs/moss-transcribe-diarize-ane/blob/main/docs/results.md
- WeSpeaker ResNet34-LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
