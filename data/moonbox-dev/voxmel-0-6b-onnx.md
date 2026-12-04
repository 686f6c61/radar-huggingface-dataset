# moonbox-dev/VoxMel-0.6B-ONNX

## Resumen

VoxMel 0.6B ONNX es la conversión a formato ONNX del modelo VoxMel 0.6B desarrollado por VoxDance Lab, una arquitectura de síntesis de voz con clonación zero-shot para inglés y mandarín. La conversión la mantiene moonbox-dev, que distribuye los grafos ONNX junto con un runtime en Python (`pipeline.py`) basado en numpy, pensado para ejecución on-device mediante ONNX Runtime con soporte para CPU, CUDA y DirectML. El modelo toma una grabación de referencia y su transcripción como entrada y produce voz a 24 kHz.

La arquitectura combina un modelo de lenguaje Qwen2 de 896 dimensiones y 24 capas (14 cabezas de consulta y 2 de clave-valor, con atención GQA) que modela espectrogramas mel de forma directa, sin tokenizador de audio aprendido. La generación se organiza en una etapa autorregresiva de frames gruesos (mel de 50 bandas a media tasa mediante una transformada de Haar fija) más dos etapas no autorregresivas que añaden detalle temporal y frecuencial. La síntesis final la realiza un vocoder Vocos a 24 kHz.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue portable del modelo original PyTorch: los grafos ONNX permiten ejecutar clonación de voz en hardware modesto, con un factor de tiempo real (RTF) de 2,22 en CUDA frente al 5,20 del modelo original, según los datos del autor. La licencia Apache 2.0 facilita el uso comercial, aunque el ecosistema de referencia (voxcore) y el modelo base son de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (LLM autorregresivo de frames mel) + cabezal flow-matching + dos etapas no autorregresivas (tier temporal y frecuencial) + vocoder Vocos |
| Parametros totales | 0,6B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (caché KV explicita: 24 capas, 2 cabezas KV, dimension 64) |
| Tipos de cuantizacion | fp16 (unica precision publicada en este repo) |
| Idiomas soportados | ingles y chino (mandarin) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos separados) + tokenizer.json + arrays numpy (.npy) |
| Dimension del modelo LLM | 896 (ancho), 24 capas, 14 cabezas de consulta, 2 cabezas KV, 64 por cabeza |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamano del repo | 2,1 GB |

## Arquitectura y entrenamiento

VoxMel modela espectrogramas mel de forma directa en lugar de predecir tokens de audio discretos. El nucleo es un transformer Qwen2 de 896 dimensiones y 24 capas con atención GQA (14 cabezas de consulta, 2 de clave-valor), que genera frames mel gruesos de 50 bandas a media tasa mediante una pirámide de Haar fija. Sobre esos frames actuan dos etapas no autorregresivas: un transformer bidireccional sobre los frames del prompt y los generados (tier temporal) y una etapa de refinamiento frecuencial, cada una con 32 pasos de Euler de un cabezal de flow-matching. El vocoder final es Vocos (charactr/vocos-mel-24khz), que produce el espectro complejo y una STFT inversa de 1024 puntos con hop 256.

La conversión a ONNX descompone el modelo en ocho grafos: `llm.onnx` (con caché KV explícita), `embed.onnx`, `frame_proj.onnx`, `stop_head.onnx`, `coarse_flow.onnx`, `tier_t.onnx`, `tier_f.onnx` y `vocos.onnx`. Un detalle técnico destacable es que las tres ramas de classifier-free guidance (completa; texto eliminado; texto y hablante eliminados) se ejecutan como un único lote de tamaño 3, con escalas CFG de 3,5 para texto y 3,0 para hablante. El pipeline en Python reproduce la interfaz `VoxMel.generate(text, prompt_wav_path, prompt_text)` de voxcore. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz a partir de texto.
- Clonación de voz zero-shot: requiere una grabación de referencia y su transcripción.
- Soporte de dos idiomas: inglés y mandarín.
- Modelado directo de mel espectrogramas sin tokenizador de audio aprendido.
- Generación con classifier-free guidance para control de fidelidad al texto y al hablante.
- Etapas de refinamiento temporal y frecuencial para detalle espectral.
- Ejecución portable vía ONNX Runtime en CPU, CUDA y DirectML.

## Casos de uso

- Clonación de voz en aplicaciones de accesibilidad: generar voz personalizada a partir de una muestra corta del usuario, ejecutando el modelo en local con ONNX Runtime para preservar la privacidad de la grabación de referencia.
- Doblaje y localización de contenido: sintetizar versiones en inglés y mandarín de un mismo guion manteniendo la identidad vocal del hablante original mediante el prompt de referencia.
- Asistentes de voz embebidos: integrar los grafos ONNX en dispositivos con DirectML o CPU para respuestas habladas sin depender de servicios en la nube, gracias al runtime numpy ligero incluido.
- Generación de audiolibros y pódcasts: producir narraciones con una voz de referencia consistente a lo largo de textos largos, usando el modo de clonación con transcripción del prompt.
- Pruebas A/B de voces en producción: comparar variantes de voz con las métricas del autor (WER, CER, similitud de hablante y DNSMOS) antes de desplegar, al disponer de benchmarks reproducibles sobre LibriSpeech y AISHELL-1.
- Investigación en TTS: estudiar el efecto de las etapas de flow-matching y de los tiers no autorregresivos modificando los grafos o el pipeline, al estar los componentes separados y documentados.
- Prototipado rápido en portátiles: ejecutar el modelo en fp16 en GPU de consumo mediante ONNX Runtime CUDA, con un RTF de 2,22 según el autor.

## Benchmarks y rendimiento

Datos publicados por el autor sobre su conjunto de evaluación de TTS (clonación de frases en inglés y chino con prompts de LibriSpeech y AISHELL-1), comparando la build ONNX fp16 con el modelo original PyTorch:

| Metrica | ONNX fp16 (seeds 0-7) | Original PyTorch |
|---|---|---|
| WER (ingles) | 0,45 % | 0,45 % |
| CER (chino) | 2,11 % | 1,46 % |
| Similitud de hablante (ingles) | 0,968 | 0,969 |
| Similitud de hablante (chino) | 0,942 | 0,947 |
| DNSMOS (ingles) | 2,96 | 2,98 |
| DNSMOS (chino) | 2,00 | 1,96 |
| RTF (CUDA) | 2,22 | 5,20 |

En las semillas 0-1 del conjunto original, el autor reporta WER de 0,6 % y CER de 0,0 %, idénticos al modelo original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo de voz.

## Requisitos de hardware

- VRAM estimada: el grafo mayor es `llm.onnx.data` con 1,43 GB en fp16; el conjunto completo ocupa unos 2,1 GB, por lo que se recomienda al menos 3-4 GB de VRAM para inferencia en GPU.
- GPU recomendadas: cualquier GPU con soporte CUDA o DirectML; el autor reporta RTF de 2,22 en CUDA, lo que sugiere que una RTX 4090 o A100 ofrecen margen sobrado.
- GPU de consumo: cabe en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050 en adelante); en CPU es viable pero más lento.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el `pipeline.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: RTF de 2,22 en CUDA según el autor; no se proporcionan cifras de latencia absoluta ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoxMel 0.6B ONNX (este) | 0,6B | no disponible | ingles, chino | apache-2.0 | ONNX |
| VoxMel 0.6B (original) | 0,6B | no disponible | ingles, chino | no disponible en esta ficha | PyTorch |
| Alternativas de clonación zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (clonación de voz zero-shot de tamano similar) en la documentación proporcionada; la comparación principal posible es con el modelo original PyTorch, que presenta un RTF de 5,20 frente a 2,22 de la build ONNX.

## Limitaciones y advertencias

- Solo se publica la precisión fp16; no hay builds cuantizadas a int8 u otras precisiones en este repositorio.
- El modelo solo soporta inglés y mandarín; otros idiomas no están cubiertos.
- Riesgo de alucinación en la transcripción: el CER en chino empeora ligeramente respecto al original (2,11 % frente a 1,46 %).
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; es responsabilidad del desplegador aplicar controles de consentimiento y marcas de agua.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el ecosistema de referencia (voxcore) son de terceros y deben verificarse por separado.
- El runtime `pipeline.py` depende de numpy y torchaudio portado; no se documentan garantías de estabilidad de la API.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el número de tokens utilizados.
- El rendimiento en CPU no está cuantificado; el RTF reportado corresponde a CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/VoxMel-0.6B-ONNX
- Modelo base: https://huggingface.co/VoxDance-Lab/VoxMel-0.6B
- Paper referenciado (arXiv:2611.20254): https://arxiv.org/abs/2611.20254
- Vocoder Vocos: https://huggingface.co/charactr/vocos-mel-24khz
