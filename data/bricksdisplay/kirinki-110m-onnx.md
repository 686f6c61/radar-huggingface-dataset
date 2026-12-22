# BricksDisplay/kirinki-110m-ONNX

## Resumen

Kirinki-110M (ONNX) es una conversión a ONNX de FeanorLabs/Kirinki-110M, un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por Feanor Labs / Auri. Se trata de un fine-tune de nvidia/parakeet-tdt_ctc-110m, un modelo híbrido basado en arquitectura FastConformer con decodificación TDT (token-and-duration transducer) y cabeza CTC. La conversión exporta únicamente la rama TDT, no la cabeza CTC.

El modelo está orientado a dictado en inglés y se distribuye en formato ONNX con variantes de cuantización para su uso en entornos de inferencia ligeros, incluido el runtime de transformers.js (paquete `@fugood/bricks-transformers`). Con 110 millones de parámetros y un encoder que produce representaciones de 512 dimensiones, es un modelo compacto pensado para despliegue en dispositivos con recursos limitados.

Su relevancia radica en ofrecer una alternativa abierta (CC BY 4.0) y portable (ONNX) para transcripción de voz en inglés, con soporte de cuantización dinámica int8 y fp16, lo que facilita su integración en aplicaciones web y de borde sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (token-and-duration transducer); modelo híbrido TDT+CTC del que solo se exporta la rama TDT |
| Parametros totales | 110M (según nombre del modelo y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR; el encoder procesa features log-mel de 80 canales con máscara de atención) |
| Tipos de cuantizacion | fp32, fp16, int8 dinámico (`_quantized`), `_q4` |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder_model, decoder_model, joint_model) con variantes por dtype |

## Arquitectura y entrenamiento

El modelo original es un fine-tune de nvidia/parakeet-tdt_ctc-110m, un modelo ASR híbrido que combina una arquitectura FastConformer (variante de Conformer con downsampling eficiente) con dos mecanismos de decodificación: TDT (token-and-duration transducer) y CTC. La conversión ONNX exporta solo la rama TDT, que consta de tres grafos: un encoder que recibe `input_features [B,T,80]` y `attention_mask [B,T]` y produce `last_hidden_state [B,T',512]`; una red de predicción (decoder) con estado LSTM (`past_state.h`, `past_state.c` de dimensión `[1,B,640]`); y un joint network que combina estados del encoder y del decoder para producir `token_logits [B,1025]` y `duration_logits [B,5]`.

La decodificación es greedy TDT: se parte del token blank y estado LSTM cero, se ejecuta el joint sobre cada frame del encoder y la última salida de la red de predicción, y se avanza `t` según la duración predicha (con `max_symbols_per_step` tokens por frame cuando la duración es 0). El vocabulario tiene 1025 entradas (blank id 1024) y 5 duraciones posibles. El front-end es log-mel de NeMo (`ParakeetFeatureExtractor`) y el tokenizador es SentencePiece Unigram. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Decodificación TDT con predicción conjunta de token y duración, lo que permite emitir varios tokens por frame.
- Soporte de cuantización a fp16, int8 dinámico y q4 para inferencia en dispositivos con recursos limitados.
- Integración con el pipeline `automatic-speech-recognition` de transformers.js mediante `@fugood/bricks-transformers`.
- No incluye la cabeza CTC del modelo original.
- No incluye el modelo de limpieza Kirinki-Edit-14M ni el Offline ITN del repositorio original.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado en aplicaciones web: el modelo puede integrarse en el navegador mediante transformers.js y el paquete `@fugood/bricks-transformers`, transcribiendo audio en inglés en tiempo real sin enviar datos a un servidor, gracias a su tamaño de 110M y las variantes cuantizadas int8/q4.
- Transcripción de notas de voz en aplicaciones móviles o de escritorio: con 110M de parámetros y formato ONNX, puede ejecutarse en CPU o en GPU de gama baja, procesando grabaciones cortas de dictado en inglés.
- Subtitulado y transcripción de reuniones en inglés: el modelo puede alimentar pipelines de transcripción por lotes donde se segmenta el audio en fragmentos y se decodifica con TDT, aprovechando la predicción de duración para alinear tokens con frames.
- Asistentes de voz para atención al cliente en inglés: como componente ASR en un pipeline mayor (ASR + LLM + TTS), el modelo convierte la entrada de voz del usuario en texto para su procesamiento posterior.
- Indexación y búsqueda de contenido audiovisual en inglés: transcripción masiva de archivos de audio para generar índices de texto buscables, usando la cuantización int8 para reducir costes de inferencia.
- Prototipado e investigación en ASR: al ser una conversión ONNX abierta de un modelo FastConformer-TDT, sirve como base para experimentos de decodificación, comparación de cuantizaciones o integración en runtimes ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 110M de parámetros, en fp32 ocuparía aproximadamente 440 MB de pesos, en fp16 unos 220 MB, en int8 unos 110 MB y en q4 unos 55 MB (estimación basada en el número de parámetros, no en datos publicados).
- GPU recomendadas: no se especifican; por tamaño, el modelo es adecuado para GPU consumer (RTX 3060, RTX 4090) e incluso CPU.
- Cabe en GPU consumer: sí, por su tamaño de 110M de parámetros.
- Opciones de despliegue: ONNX Runtime, transformers.js con `@fugood/bricks-transformers` (pipeline `automatic-speech-recognition`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BricksDisplay/kirinki-110m-ONNX | 110M | No disponible (ASR) | No disponible | CC BY 4.0 | Hugging Face (ONNX) |
| nvidia/parakeet-tdt_ctc-110m | 110M | No disponible (ASR) | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| FeanorLabs/Kirinki-110M | 110M | No disponible (ASR) | No disponible | CC BY 4.0 | Hugging Face (.nemo) |

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- No incluye la cabeza CTC del modelo híbrido original, por lo que no se puede usar decodificación CTC.
- No incluye el modelo de limpieza Kirinki-Edit-14M ni el Offline ITN del repositorio original, lo que puede afectar a la calidad de la transcripción final (puntuación, normalización inversa de texto).
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio con ruido, acentos no representados o vocabulario fuera de dominio; no se han publicado evaluaciones de tasas de error (WER).
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un fine-tune de un modelo entrenado en inglés, puede tener peor rendimiento en variedades dialectales o acentos poco representados.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario cumplir los términos de atribución del modelo original y del modelo base.
- Caveat para producción: el repositorio tiene 21 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación extensa en producción. La documentación de decodificación es detallada pero no se publican métricas de calidad.
- El tamaño del repo es de 1.0 GB, lo que incluye todas las variantes de cuantización; conviene seleccionar solo la variante necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/BricksDisplay/kirinki-110m-ONNX
- Modelo base (FeanorLabs/Kirinki-110M): https://huggingface.co/FeanorLabs/Kirinki-110M
- Modelo original (nvidia/parakeet-tdt_ctc-110m): https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Paquete de runtime mencionado: `@fugood/bricks-transformers` (BRICKS)
