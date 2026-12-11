# ballcastle/cohere-transcribe-2.0-edx-webgpu

## Resumen

Cohere Transcribe 2.0 EDX WebGPU es una exportación independiente a ONNX y cuantización del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario ballcastle. El modelo base lo desarrolla Cohere Labs y esta variante concreta no está afiliada ni respaldada por Cohere. Su objetivo es permitir la inferencia de un modelo ASR de aproximadamente 2B parámetros directamente en el navegador mediante ONNX Runtime Web con el proveedor de ejecución WebGPU y soporte de shader-f16, sin necesidad del runtime de Transformers.js.

La aportación principal es la compresión del payload: el encoder de 35 segundos se cuantiza con MatMuls INT8 por bloques, pesos de convolución INT8 por canal de salida y almacenamiento FP16 en las cabezas de timestamps, mientras que el decoder expone su caché KV de autoatención y emplea MatMuls Q4 con bloque 32, manteniendo la LM head atada y las proyecciones de atención cruzada en FP16. El payload ONNX combinado ocupa 2.272.784.924 bytes (unos 2,27 GB), lo que lo hace viable en GPUs de escritorio discretas a través del navegador.

Es relevante ahora porque demuestra una vía práctica para desplegar un modelo ASR multilingüe de tamaño medio en el cliente, sin servidor y con aceleración por hardware, manteniendo una fidelidad cercana al modelo original en BF16. La evaluación local del autor, centrada en japonés, reporta una tasa de error de caracteres micro-promediada simétrica del 2,72 % frente al BF16 en 90 filas y del 5,62 % en un clip completo de 266,9 segundos, midiendo concordancia con BF16, no error contra la verdad de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (encoder de 35 s con cabezas de timestamps, decoder autorregresivo con caché KV) |
| Parametros totales | aproximadamente 2B (modelo base); el export ONNX pesa 2.272.784.924 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 35 s en el encoder) |
| Tipos de cuantizacion | INT8 por bloques (MatMuls del encoder), INT8 por canal de salida (convoluciones), Q4 bloque 32 (MatMuls del decoder), FP16 (cabezas de timestamps, LM head atada, proyecciones de atención cruzada) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos con datos externos, runtime.json, manifest.json con hashes SHA-256) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de tipo encoder-decoder transformer de aproximadamente 2B parámetros. El encoder procesa ventanas de audio de 35 segundos y produce representaciones que el decoder consume de forma autorregresiva, exponiendo su caché KV de autoatención para acelerar la decodificación. Esta exportación no reentrena el modelo: parte del checkpoint CohereLabs/cohere-transcribe-2.0 en la revisión 48365bd792a8542f8a833ee468c261106a9dc80d y aplica un esquema de cuantización mixta orientado a WebGPU.

La innovación técnica está en la estrategia de cuantización por componente: el encoder usa MatMuls INT8 con bloqueo y convoluciones INT8 por canal de salida, mientras que el decoder emplea MatMuls Q4 con bloque 32 y mantiene en FP16 las partes sensibles (LM head atada, proyecciones de atención cruzada y cabezas de timestamps). Las proyecciones K/V cruzadas del lado del encoder permanecen en INT8 bloqueado. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de timestamps a nivel de segmento mediante cabezas dedicadas, con una desviación máxima observada de 160 ms respecto a BF16 en una prueba de navegador sobre GPU discreta de escritorio.
- Decodificación greedy con la política EDXFAST, que incluye aborto temprano y un reintento con control de repetición.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU y shader-f16, sin Transformers.js.
- No soporta prompts de forma libre ni vocabulario personalizado, según advierte el autor.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en el navegador sin servidor: el modelo se ejecuta íntegramente en el cliente con WebGPU, de modo que el audio no sale del dispositivo, lo que resulta adecuado para aplicaciones de dictado o subtitulado con requisitos de privacidad.
- Subtitulado de vídeo en tiempo casi real: las cabezas de timestamps permiten alinear los segmentos transcritos con la pista de audio, con una desviación observada de hasta 160 ms frente a BF16.
- Herramientas de accesibilidad web: integración en editores o formularios para dictado por voz multilingüe en 14 idiomas, aprovechando que el payload de 2,27 GB puede cargarse desde un CDN y ejecutarse en GPUs de escritorio.
- Actas y notas de reuniones: transcripción de clips de hasta 35 segundos por ventana del encoder, encadenando ventanas para cubrir grabaciones más largas en aplicaciones de productividad.
- Aplicaciones de escritorio multiplataforma basadas en web (Electron, Tauri con webview): el uso de ONNX Runtime Web permite reutilizar el mismo artefacto en distintos sistemas operativos sin recompilar.
- Evaluación e investigación de cuantización en el borde: sirve como referencia para estudiar el impacto de esquemas mixtos INT8/Q4/FP16 en la calidad de transcripción frente al modelo BF16 original.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| CER micro-promediada simétrica (japonés) | 2,72 % | 90 filas, frente a BF16, espacio de lectura normalizado |
| CER en clip completo (japonés) | 5,62 % | Clip de 266,9 s, frente a BF16 |
| Desviación máxima de timestamp | 160 ms | Prueba en navegador, GPU discreta de escritorio, frente a BF16 |

Estas cifras son mediciones propias del autor y miden concordancia con el modelo BF16, no error contra la verdad de referencia. No se han publicado resultados de benchmarks oficiales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el payload ONNX combinado es de 2,27 GB; se recomienda al menos 3-4 GB de VRAM libre para grafos y buffers de ejecución, aunque el autor no publica una cifra oficial.
- GPU recomendadas: GPU discreta de escritorio con soporte de WebGPU y shader-f16; el autor menciona pruebas en una GPU discreta de escritorio sin especificar el modelo.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con WebGPU y FP16 (gama media-alta), aunque no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime Web con el proveedor WebGPU; no requiere Transformers.js. Los grafos y sus datos externos se cargan según runtime.json, pasando cada shard con su nombre relativo exacto como ruta y su URL como dato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-edx-webgpu | ~2B | ventana de audio de 35 s | apache-2.0 | ONNX (INT8/Q4/FP16) | Orientado a WebGPU en navegador |
| CohereLabs/cohere-transcribe-2.0 | ~2B | no disponible | no disponible en la información | BF16 (checkpoint original) | Modelo base, referencia de fidelidad |
| Whisper large-v3 | ~1,55B | ventana de audio de 30 s | MIT | safetensors, GGUF, ONNX | Alternativa ASR multilingüe ampliamente desplegada |
| Whisper large-v3-turbo | ~809M | ventana de audio de 30 s | MIT | safetensors, GGUF, ONNX | Variante reducida con menor coste de inferencia |

La comparación con Whisper se ofrece como referencia de categoría; los datos de parámetros y contexto de Whisper corresponden a conocimiento general y no proceden de la información proporcionada para este modelo.

## Limitaciones y advertencias

- El autor advierte de que esta exportación es independiente y no está afiliada ni respaldada por Cohere.
- Las etiquetas de idioma describen el modelo base, no una evaluación de cada idioma en esta exportación concreta; la evaluación publicada se centra en japonés.
- No soporta prompts de forma libre ni vocabulario personalizado, lo que limita su adaptación a dominios específicos.
- Las métricas de calidad miden concordancia con BF16, no error contra transcripciones de referencia, por lo que no deben interpretarse como precisión absoluta.
- No se detallan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de licencia más allá de apache-2.0.
- El uso en producción depende de la disponibilidad de WebGPU y shader-f16 en el navegador y la GPU del cliente; entornos sin estas capacidades no podrán ejecutarlo.
- El modelo está pensado para ventanas de audio de 35 segundos; grabaciones más largas requieren segmentación y gestión de solapamientos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ballcastle/cohere-transcribe-2.0-edx-webgpu
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/48365bd792a8542f8a833ee468c261106a9dc80d
- Repositorio del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
