# litert-community/LFM2.5-Audio-1.5B

## Resumen

LFM2.5-Audio-1.5B es un modelo multimodal de audio y lenguaje desarrollado por LiquidAI, distribuido aquí en formato LiteRT-LM y LiteRT por la comunidad litert-community para su ejecución en dispositivos de borde. El modelo combina un backbone de texto híbrido LFM2.5-1.2B de 16 capas con un codificador de audio NeMo FastConformer de 17 capas y un decodificador TTS basado en RQ-Transformer Depthformer de 6 capas con 8 codebooks, junto con un vocoder neuronal ISTFT a 24 kHz. Resuelve tareas de voz a voz (speech-to-speech) y audio a audio directamente en el dispositivo, sin necesidad de conexión a servidores.

La relevancia de esta distribución concreta reside en su optimización para aceleradores de hardware móvil: los paquetes precompilados cubren CPU portátil (XNNPACK), TPU Google Tensor G6, NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81) y CPU Samsung Exynos 2600. Cada subgrafo dirigido a NPU se compila en una única partición sin operaciones de fallback a CPU, lo que permite un despliegue totalmente offloaded en el acelerador.

El modelo base maneja ventanas de audio de 20,48 segundos que se tokenizan en 256 tokens de audio, con una caché KV de 2.048 posiciones y un vocabulario de 65.536 tokens. Está orientado exclusivamente al idioma inglés y se distribuye bajo licencia LFM1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-lenguaje: backbone de texto híbrido LFM2.5-1.2B (10 convoluciones cortas con compuerta + 6 capas GQA globales), codificador de audio NeMo FastConformer de 17 capas, adaptador MLP fp16, decodificador TTS RQ-Transformer Depthformer de 6 capas con 8 codebooks y vocoder neuronal ISTFT a 24 kHz |
| Parametros totales | no disponible (backbone de texto de 1.2B; tamano agregado del paquete multimodal no desglosado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de cache KV |
| Tipos de cuantizacion | int8 (pesos externalizados dynamic_wi8_afp32 en CPU), int8 con embedder directo int8 en NPU Qualcomm, fp16/bfloat16 en TPU Google Tensor G6 |
| Idiomas soportados | ingles (en) |
| Licencia | LFM1.0 (license_name: lfm1.0) |
| Formato de pesos | .litertlm (paquetes LiteRT-LM) y .tflite (subgrafos LiteRT independientes) |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal compuesto por tres bloques principales. El backbone de texto es un transformer híbrido de 16 capas con dimensión oculta 2.048, que alterna 10 capas de convolución corta con compuerta y 6 capas de atención global con GQA (Grouped Query Attention), y un vocabulario de 65.536 tokens. El codificador de audio es un NeMo FastConformer de 17 capas que procesa PCM a 16 kHz y produce 256 tokens de audio por ventana de 20,48 segundos, empleando pre-énfasis 2D, una matmul de validez triangular superior estática y log-mel de doble ganancia. La salida del codificador pasa por un adaptador MLP en fp16 hacia el backbone de texto.

La generación de voz se realiza mediante un decodificador TTS RQ-Transformer Depthformer de 6 capas con 8 codebooks y 8 pasos de decodificación (step_idx 0..7), que produce logits de codebook de dimensión [1, 1, 2049] y actualiza la caché KV. Un vocoder neuronal ISTFT a 24 kHz convierte 64 tramas de códigos RVQ en una forma de onda PCM de 122.880 muestras mediante overlap-add de medio salto en 8 vías, sin operaciones TRANSPOSE_CONV. El modelo card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta distribución es la fidelidad numérica sobre silicio: todos los productos escalares int8 pre-escala están acotados a un máximo de 65.504 (máximo fp16) mediante reescalados exactos de potencias de dos en pesos y activaciones, se emplean PlainRMSNorm y PlainLayerNorm, y se aplican suelos de log-mel de doble ganancia de al menos 2^-14 (6,103515625e-5) para evitar NaN por flush-to-zero de fp16 en Hexagon HTP. Cada subgrafo NPU se compila en una sola partición DISPATCH_OP sin operaciones de fallback a CPU.

## Capacidades

- Conversión de voz a voz (speech-to-speech) y de audio a audio en el dispositivo.
- Reconocimiento y comprensión de audio mediante el codificador FastConformer.
- Generación de voz sintética a 24 kHz mediante el decodificador Depthformer y el vocoder ISTFT.
- Procesamiento de lenguaje natural y generación de texto a través del backbone LFM2.5-1.2B.
- Ejecución totalmente offloaded en NPU (Qualcomm Snapdragon SM8850 y Google Tensor G6) y en CPU portátil (XNNPACK).
- Soporte de caché KV de 2.048 posiciones para conversaciones multi-turno.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión ni modo thinking.

## Casos de uso

- Asistentes de voz en dispositivos móviles: el modelo procesa audio de entrada y genera respuesta hablada en el propio terminal, con el codificador FastConformer tokenizando ventanas de 20,48 segundos y el decodificador TTS sintetizando la respuesta a 24 kHz sin enviar datos a la nube.
- Traducción o dictado por voz offline: al ejecutarse sobre NPU Qualcomm o TPU Tensor G6, permite transcribir y responder por voz en entornos sin conectividad, aprovechando la caché KV de 2.048 tokens para turnos conversacionales.
- Interfaces de voz para automoción y wearables: el paquete para CPU ARM64 (1,47 GB) y los paquetes NPU (1,61 GB y 2,57 GB) caben en dispositivos de borde, lo que habilita control por voz embebido con latencia local.
- Accesibilidad: conversión de texto a voz y de voz a voz para personas con discapacidad visual o motora, ejecutándose en el propio dispositivo y preservando la privacidad del audio del usuario.
- Atención al cliente en kioscos o terminales: conversaciones multi-turno de voz con contexto de 2.048 tokens, desplegables en hardware con Snapdragon SM8850 o Tensor G6 sin infraestructura de servidores.
- Prototipado de pipelines de audio en investigación: los subgrafos .tflite independientes (proyector TTS, decodificador Depthformer y vocoder) permiten sustituir o analizar cada etapa por separado en flujos de experimentación con LiteRT.
- Demos de voz a voz de baja latencia en Android: el paquete CPU con pesos int8 externalizados permite ejecutar el pipeline completo en dispositivos arm64 sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en disco: paquete CPU portátil de 1,47 GB (int8 dynamic_wi8_afp32); paquete Qualcomm SM8850 de 1,61 GB; paquete Google Tensor G6 de 2,57 GB (fp16/bfloat16). El repositorio completo ocupa 12,2 GB.
- Aceleradores soportados: CPU ARM64 (Android, Linux, macOS) vía XNNPACK; NPU Qualcomm Snapdragon SM8850 (Hexagon HTP v81, vtcm_size=4); TPU Google Tensor G6; CPU Samsung Exynos 2600 (s5e9965).
- GPU de escritorio: no se documenta soporte de GPU en la información disponible; el despliegue está orientado a CPU y NPU/TPU móviles.
- Consumer GPU: no disponible según la información proporcionada.
- Opciones de despliegue: LiteRT-LM (paquetes .litertlm) y LiteRT (subgrafos .tflite). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/Despliegue |
|---|---|---|---|---|---|
| LFM2.5-Audio-1.5B (esta ficha, LiteRT) | backbone 1.2B + codificador 17 capas + TTS 6 capas | 2.048 tokens KV | en | LFM1.0 | .litertlm / .tflite, CPU y NPU/TPU movil |
| LiquidAI/LFM2.5-Audio-1.5B (modelo base) | mismo modelo, pesos originales | no disponible | en | LFM1.0 | safetensors (formato original) |
| Alternativas comparables de audio-lenguaje en dispositivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta cobertura multilingüe.
- La ventana de audio está limitada a 20,48 segundos por tokenización (256 tokens de audio), lo que restringe el procesamiento de clips largos sin segmentación.
- La caché KV de 2.048 tokens limita la longitud de las conversaciones multi-turno.
- Riesgo de alucinación inherente a los modelos de lenguaje y de audio; no se documentan evaluaciones de fidelidad en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la model card.
- La licencia LFM1.0 puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de un despliegue en producción.
- Los paquetes están optimizados para silicios concretos (Snapdragon SM8850, Tensor G6, Exynos 2600); el rendimiento en otros SoC no está verificado.
- La fidelidad numérica depende de los reescalados y suelos documentados; modificaciones en los grafos podrían reintroducir NaN en fp16 sobre Hexagon HTP.
- El modelo base es de LiquidAI; esta distribución es una cuantización y compilación comunitaria, no oficial del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-Audio-1.5B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT (GitHub): https://github.com/google-ai-edge/LiteRT
- Licencia LFM1.0: https://huggingface.co/litert-community/LFM2.5-Audio-1.5B/blob/main/LICENSE
