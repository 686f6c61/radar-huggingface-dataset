# jssaluja/sggs-asr-sravaani-v6-onnx

## Resumen

`jssaluja/sggs-asr-sravaani-v6-onnx` es una exportación a ONNX con cuantización dinámica int8 de un modelo de reconocimiento automático del habla (ASR) para panyabí en escritura gurmukhi, orientado específicamente al dominio del Sri Guru Granth Sahib (SGGS) y textos de Gurbani. Lo publica el usuario `jssaluja` y deriva del checkpoint promediado `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75`, que a su vez es un fine-tune con cabeza CTC del modelo `ARTPARK-IISc/SraVaani-1.0`.

El modelo emplea una arquitectura encoder CTC (sin decoder autorregresivo) con un vocabulario SentencePiece de 512 piezas y una cabeza CTC de 513 clases (blank ID 512). La salida del encoder es de 12,5 frames por segundo, y el grafo ONNX incluye el frontend, el encoder y la cabeza CTC, de modo que la inferencia se reduce a alimentar PCM mono a 16 kHz en float32.

Su relevancia práctica es que ofrece un artefacto listo para CPU (0,6 GB de repositorio, pesos int8 de unos 641 MB) pensado para transcripción de audio religioso en panyabí sin necesidad de GPU, algo poco común en modelos ASR de este dominio. Además expone dos salidas auxiliares opcionales (`base_log_probs` y `first_log_probs`) para las cabezas de letra base y primera letra entrenadas junto al modelo principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder CTC (SraVaani) exportado a ONNX; frontend, encoder y cabeza CTC dentro del grafo |
| Parámetros totales | no disponible (pesos int8 de 641.423.010 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico CTC; salida a 12,5 frames/s) |
| Tipos de cuantización | int8 dinámica sobre operadores MatMul |
| Idiomas soportados | panyabí (`pa`, `pan`), escritura gurmukhi |
| Licencia | no disponible |
| Formato de pesos | ONNX (`sggs-asr-sravaani-v6.int8.onnx`) + tokenizador SentencePiece (`bpe.model`) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR CTC puro: un encoder que procesa audio PCM mono a 16 kHz y produce log-probabilidades CTC por frame, sin decoder de lenguaje ni mecanismo de atención autorregresivo. El vocabulario es un SentencePiece de 512 piezas ajustado a Gurbani, con 513 clases de salida incluyendo el blank (ID 512). El encoder emite 12,5 frames por segundo. Adicionalmente, el grafo expone dos salidas opcionales correspondientes a cabezas auxiliares usadas durante el entrenamiento: una de letra base (46 símbolos más blank) y otra de primera letra de palabra (46 símbolos más blank), cuyos alfabetos se listan en `config.json`.

El entrenamiento parte de `ARTPARK-IISc/SraVaani-1.0` y se fine-tunea sobre el checkpoint promediado `sravaani-sggs-v5-augkirtan-avg-a75`, con aumento de datos orientado a kirtan (según el nombre del checkpoint base). No se dispone de datos sobre número de tokens de audio, composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo CTC). La exportación aplica cuantización dinámica int8 sobre MatMul, lo que reduce el tamaño y permite ejecución en CPU mediante `onnxruntime`.

## Capacidades

- Reconocimiento automático del habla en panyabí (gurmukhi) con decodificación CTC greedy.
- Transcripción de audio de Gurbani y kirtan, dominio para el que fue ajustado el vocabulario SentencePiece.
- Inferencia en CPU mediante `onnxruntime` (proveedor `CPUExecutionProvider`).
- Entrada de audio PCM mono float32 a 16 kHz con longitud variable (`audio` y `audio_len`).
- Salidas auxiliares opcionales de letra base y primera letra de palabra (`base_log_probs`, `first_log_probs`).
- No incluye decoder de lenguaje, timestamps a nivel de palabra ni alineamiento forzado.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de grabaciones de kirtan y recitaciones del SGGS en servidores sin GPU: el modelo corre en CPU con `onnxruntime` y pesos int8 de ~641 MB, adecuado para despliegues modestos.
- Archivado y búsqueda de audio religioso: transcribir horas de grabaciones para indexarlas y permitir búsqueda textual sobre gurmukhi.
- Subtitulado o transcripción de directos y grabaciones de congregaciones, con revisión humana posterior dado que la salida es texto acústico crudo.
- Herramientas de estudio y consulta del SGGS: convertir recitaciones en texto para localizar pasajes, siempre con verificación contra el texto canónico.
- Investigación en ASR de bajos recursos para panyabí: punto de partida reproducible en ONNX para comparar cuantización int8 frente a fp32.
- Pipelines de transcripción por lotes en CPU: procesar colas de audio en entornos con memoria limitada gracias al tamaño reducido del artefacto.
- Experimentación con las cabezas auxiliares de letra base y primera letra para tareas de análisis lingüístico o de recuperación aproximada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto int8 ocupa unos 641 MB en disco; en ejecución en CPU el consumo de memoria es del orden de 1-2 GB, dependiendo de la longitud del audio.
- GPU recomendadas: no es necesario GPU; el modelo está diseñado para `CPUExecutionProvider`. Puede ejecutarse en GPU si se configura otro proveedor de `onnxruntime`, pero no está documentado.
- Cabe en cualquier equipo consumer: sí, al ser un modelo int8 de ~641 MB orientado a CPU.
- Opciones de despliegue: `onnxruntime` (Python) con `huggingface_hub`, `sentencepiece`, `soundfile`, `scipy` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR ONNX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/velocidad | Licencia | Formato |
|---|---|---|---|---|---|
| `jssaluja/sggs-asr-sravaani-v6-onnx` | Encoder CTC ASR | panyabí (gurmukhi) | 12,5 frames/s; sin timestamps | no disponible | ONNX int8 |
| `jssaluja/sravaani-sggs-v5-augkirtan-avg-a75` | Encoder CTC ASR (base) | panyabí (gurmukhi) | 12,5 frames/s | no disponible | no disponible |
| `ARTPARK-IISc/SraVaani-1.0` | ASR base | multilingüe (incluye panyabí) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La salida es texto acústico crudo: debe contrastarse con el texto real de Gurbani antes de mostrarlo a usuarios.
- No realiza decodificación con modelo de lenguaje ni alineamiento forzado; no genera timestamps por palabra.
- Modelo especializado en panyabí/gurmukhi y en el dominio de Gurbani; su rendimiento fuera de ese dominio no está documentado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El modelo base es un fine-tune de `ARTPARK-IISc/SraVaani-1.0`; las restricciones de la licencia original podrían aplicar.
- La cuantización int8 dinámica puede introducir degradación de precisión frente al checkpoint fp32 original, no cuantificada en la información disponible.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con hablantes no nativos; requiere revisión humana en producción.
- No se documentan sesgos específicos, pero al estar entrenado sobre textos religiosos puede presentar sesgo de dominio hacia ese vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v6-onnx
- Modelo base (checkpoint promediado): https://huggingface.co/jssaluja/sravaani-sggs-v5-augkirtan-avg-a75
- Modelo original SraVaani: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
