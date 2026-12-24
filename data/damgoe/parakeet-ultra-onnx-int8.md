# damgoe/parakeet-ultra-onnx-int8

## Resumen

Parakeet Ultra ONNX int8 es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) Moondream Parakeet Ultra a formato ONNX con pesos cuantizados a int8. El repositorio lo publica el usuario damgoe y deriva del modelo base `moondream/parakeet-ultra`, que a su vez se apoya en la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, concretamente en `parakeet-tdt-0.6b-v3`. El modelo no ha sido reentrenado: los pesos originales se han convertido y reducido a 8 bits.

La aportación principal es de despliegue: el paquete pesa 0,6 GB (frente a los 1.255.353.386 bytes del `model.safetensors` original) y se compone de un encoder y un decoder-joint en ONNX int8, más el vocabulario. Esto reduce drásticamente los requisitos de memoria y permite ejecutar transcripción multilingüe en entornos con recursos limitados, incluido un Mac con Apple silicon según las mediciones del autor.

Es relevante ahora porque cubre 25 idiomas europeos (inglés, alemán, francés, español, italiano, portugués, ruso, ucraniano, croata, esloveno, letón, lituano, estonio, finés, sueco, danés, neerlandés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, griego y maltés) con una licencia permisiva CC-BY-4.0, y porque el autor verifica que la cuantización int8 no degrada la tasa de error respecto al modelo original en su conjunto de pruebas sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder + decoder_joint, derivada de parakeet-tdt-0.6b-v3 |
| Parametros totales | no disponible (menciona 0.6b en el nombre del modelo base; sin conteo detallado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (sin ventana declarada; la cabecera VAD `vad_head` se ha eliminado, el audio largo debe segmentarse manualmente) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica, una escala por columna en el encoder; convoluciones de ancho 1 expresadas como productos matriciales; resto de convoluciones en float32; decoder y joint también en int8) |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX int8 (`encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`) más `vocab.txt` |

## Arquitectura y entrenamiento

El modelo es una transcripción automática del habla basada en la arquitectura TDT de NVIDIA, que combina un encoder (predominantemente convolucional y de autoatención) con un decoder_joint que predice simultáneamente tokens y duraciones, lo que permite alinear audio y transcripción sin un modelo externo de alineamiento forzado. No se ha realizado ningún entrenamiento adicional en esta conversión: la model card indica explícitamente que el modelo no fue reentrenado, y que Moondream y NVIDIA no revisaron ni respaldaron esta versión.

Las innovaciones técnicas de esta conversión son de despliegue, no de modelado: las convoluciones de ancho 1 del encoder se reescribieron como productos matriciales para poder reducirlas también a int8, las multiplicaciones del encoder se cuantizaron dinámicamente a int8 con una escala por columna, y decoder, joint, embeddings y LSTM se reducen a int8. La cabecera ligera de detección de voz (`vad_head`) se elimina, por lo que la segmentación de audio largo queda en manos del integrador. El autor publica los scripts de conversión (con comentarios en francés), el fichero `versions.txt` con las versiones exactas de los paquetes Python y un script `scripts/recette.sh` que verifica el sha256 de los pesos oficiales antes de reproducir la conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 25 idiomas europeos, con salida de texto plano.
- Generación de marcas de tiempo a nivel de frase según el modo de `parakeet-rs` (`TimestampMode::Sentences`).
- Procesamiento de audio a 16 kHz, mono, como vector `Vec<f32>` en Rust o mediante el pipeline estándar de Hugging Face.
- Ejecución en ONNX Runtime 1.24.4 (comprobada con `parakeet-rs` 0.5.0).
- No dispone de modo de razonamiento ni etiquetas think: es un modelo puramente transductor de voz a texto.
- No ofrece detección de actividad de voz propia (cabecera eliminada).
- No soporta tool calling, agentes ni generación de código.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo acepta audio mono a 16 kHz y devuelve texto con marcas de tiempo por frase, adecuado para actas automáticas.
- Subtitulado offline en aplicaciones de escritorio: el ONNX int8 de 0,6 GB cabe en portátiles y en Apple silicon, lo que permite subtitular sin conexión.
- Búsqueda por voz en aplicaciones móviles o de escritorio: la baja huella de memoria permite embeber un transductor en cliente sin exponer datos a un servidor.
- Análisis de llamadas de atención al cliente: al cubrir 25 idiomas europeos, se puede aplicar a centros de contacto multilingües en una misma infraestructura.
- Indexación y archivado de audio histórico: transcribir grandes volúmenes con el modelo int8 reduce coste de cómputo respecto al checkpoint en precisión completa.
- Procesamiento en el borde (edge) en dispositivos ARM: al no requerir entrenamiento ni servicio en la nube, encaja en kioscos, grabadoras o cajas negras industriales.
- Prototipado rápido en Rust: la integración con `parakeet-rs` permite un pocas líneas de código para obtener transcripción y marcas de tiempo en aplicaciones de sistema.
- Evaluación interna de pipelines ASR: los scripts de conversión permiten reproducir la cuantización y comparar contra los pesos oficiales.

## Benchmarks y rendimiento

Los datos disponibles provienen de una única ejecución del autor sobre 147 clips sintéticos de voz y ruido (1.249 segundos), mayoritariamente en francés, en un Mac con Apple silicon:

| Version | Palabras erroneas |
|---|---|
| Pesos oficiales, Transformers | 12 de 2.576 |
| ONNX, precision completa | 12 de 2.576 |
| ONNX int8 (este repositorio) | 12 de 2.576 |

Caveats declarados por el autor: son voces sintéticas, no grabaciones reales; el conjunto es pequeño y se ejecutó una sola vez; los errores no coinciden entre versiones (17 de 147 textos difieren del ONNX a precisión completa, sobre todo en puntuación y números, y en 5 cambian palabras); de 15 clips sin voz el modelo generó texto en 2, igual que la versión oficial; solo dos clips eran en ruso y dos en ucraniano, y la mayoría de los 25 idiomas no se probó; no se compara con `parakeet-tdt-0.6b-v3` ni se reprodujeron los benchmarks de la model card oficial. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 0,6 GB totales en el repositorio (encoder int8 ~613,8 MB; decoder_joint int8 ~18,2 MB; vocab ~94 KB).
- VRAM/RAM estimada: no disponible de forma explícita; el proceso de conversión necesita ~6 GB de disco libre y ~7 GB de memoria en el entorno del autor, mientras que la inferencia con 0,6 GB de pesos debería operar con bastante menos, aunque no se proporcionan cifras medidas de inferencia.
- GPU recomendadas: no disponible en la información proporcionada; el autor verificó la ejecución en un Mac con Apple silicon.
- Cabe en GPU de consumo: no se indica de forma explícita, pero el tamaño de los ficheros (0,6 GB) sugiere que cualquier GPU con ≥2 GB podría cargarlo; no hay medición publicada que lo confirme.
- Opciones de despliegue: `parakeet-rs` 0.5.0 sobre ONNX Runtime 1.24.4 (comprobado). El resto (vLLM, llama.cpp, Ollama, TGI) no aplica o no está documentado para este formato ONNX int8.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| damgoe/parakeet-ultra-onnx-int8 | no disponible (base 0.6b) | 25 idiomas europeos | int8 ONNX | CC-BY-4.0 | Hugging Face |
| moondream/parakeet-ultra | no disponible | 25 idiomas europeos | safetensors FP | CC-BY-4.0 | Hugging Face (modelo base) |
| nvidia/parakeet-tdt-0.6b-v3 | 0.6b (según nombre) | no disponible | safetensors | no disponible en la información | Hugging Face |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmark del modelo frente a alternativas en la información proporcionada; el propio autor indica que no compara con `parakeet-tdt-0.6b-v3`.

## Limitaciones y advertencias

- Es una conversión no oficial: Moondream y NVIDIA no la revisaron ni la respaldaron.
- Los pesos no provienen de reentrenamiento, por lo que heredan los sesgos y errores del modelo base Parakeet Ultra.
- Riesgo de alucinación en audio sin voz: en el conjunto de pruebas el modelo escribió texto en 2 de 15 clips sin habla, igual que la versión oficial.
- Se eliminó la cabecera `vad_head`; sin segmentación manual, el audio largo puede degradar el resultado o provocar cortes.
- Los errores de transcripción no son idénticos a los de la versión en precisión completa: 17 de 147 textos difieren, con cambios de palabras en 5 de ellos.
- La evaluación es pequeña, sintética y de una sola ejecución; no hay validación con hablantes reales ni con la mayoría de los 25 idiomas.
- No se ha verificado el rendimiento en ruso y ucraniano (solo dos clips cada uno).
- La licencia CC-BY-4.0 permite uso comercial pero exige atribución; deben citarse Moondream, NVIDIA y consultar `CREDITS.md`.
- Al ser ONNX int8 con cuantización dinámica por columna en parte de la red, los hashes y resultados pueden variar entre plataformas, como advierte el autor.
- No integrar un export a precisión completa en la misma carpeta: `parakeet-rs` cargaría ese en lugar del int8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/damgoe/parakeet-ultra-onnx-int8
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo de referencia NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Crate parakeet-rs: https://crates.io/crates/parakeet-rs
- Utilidad uv: https://github.com/astral-sh/uv
