# Mk2Oracle/Kokoro-82M-GSQ

## Resumen

Kokoro-82M-GSQ es una cuantización experimental del modelo de síntesis de voz hexgrad/Kokoro-82M (v1.0), publicada por el usuario Mk2Oracle. El objetivo es reducir el consumo de VRAM durante la inferencia manteniendo la calidad de audio del modelo original. Para ello aplica GSQ (una variante de cuantización a bloques GGML K-quant) sobre los pesos y los mantiene comprimidos en la GPU, expandiendo una capa cada vez durante la ejecución. El resultado es una reducción de los pesos en memoria de 541 MB a entre 37 y 51 MB, con un consumo total del proceso de 860-880 MB frente a los 1.400 MB del original.

El modelo base, Kokoro-82M, es un TTS de 82 millones de parámetros con arquitectura StyleTTS2 e iSTFTNet, orientado a síntesis de voz en inglés de alta calidad con un coste computacional muy bajo. Esta versión cuantizada conserva esa arquitectura y solo modifica la representación numérica de los pesos, por lo que las capacidades y limitaciones del modelo original se mantienen.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental con 21 descargas y sin likes, publicado en diciembre de 2026, y el propio autor advierte de que una versión anterior (GSQ-RCO) contenía errores de calibración y fue reconstruida. Es útil como referencia técnica para quienes necesiten desplegar Kokoro en entornos con VRAM ajustada, pero no debe considerarse un modelo de producción estable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 con decoder iSTFTNet (modelo base Kokoro-82M) |
| Parámetros totales | 81.763.410 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por chunks; la memoria de trabajo no crece con la longitud del texto) |
| Tipos de cuantización | GSQ sobre bloques GGML K-quant, en tiers de 4.25, 3.75, 3.50, 3.25, 3.00 y 2.75 BPW objetivo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un fichero por tier) |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M emplea la arquitectura StyleTTS2, un sistema TTS de dos etapas que combina un modelo de estilo y un decoder iSTFTNet para generar waveform directamente desde representaciones latentes. Con 82 millones de parámetros, es un modelo deliberadamente compacto que prioriza la eficiencia frente a los TTS de gran escala. Esta variante no reentrena ni modifica la arquitectura: únicamente cuantiza los pesos existentes.

La innovación técnica de esta ficha es el esquema GSQ: los pesos se almacenan en bloques K-quant de GGML y permanecen comprimidos en la GPU, expandiéndose capa por capa durante la inferencia. El autor indica que Kokoro es lo bastante pequeño como para asignar bits de forma exacta sin necesidad de RCO (una técnica de optimización de rangos que se descartó). Cada fichero incluye un recibo JSON con su SHA-256 para verificación de integridad. No se dispone de información sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO, ya que corresponden al modelo base y no se detallan en la model card.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Soporte de múltiples voces predefinidas, entre ellas `af_heart` (voz femenina) y `am_michael` (voz masculina), referenciadas en los ejemplos de audio.
- Síntesis de pasajes largos mediante procesamiento por chunks, con memoria de trabajo constante independientemente de la longitud del texto.
- Reproducción con timing natural según los samples publicados por el autor.
- No soporta tool calling, function calling ni razonamiento multi-step: es un modelo TTS puro.
- No dispone de capacidades multilingües más allá del inglés.
- No incluye visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Síntesis de voz en dispositivos con VRAM limitada: el consumo total de 860-880 MB permite ejecutar el modelo en GPUs de gama media o en portátiles, frente a los 1.400 MB del original.
- Empaquetado en aplicaciones de escritorio: los ficheros de 28,8 a 44,1 MB (frente a 327 MB del original) facilitan su inclusión en instaladores o contenedores sin penalizar el tamaño de la distribución.
- Lectura de textos largos en pipelines de accesibilidad: la memoria de trabajo no crece con la longitud del texto, por lo que un pasaje de tres minutos consume lo mismo que una frase suelta.
- Generación de audiolibros o locuciones por lotes: el tier GSQ 4.25 (4,32 BPW efectivos) es el más próximo al original y el recomendado como opción por defecto de calidad.
- Prototipado de asistentes de voz en inglés: al ser un TTS ligero y con licencia Apache 2.0, sirve para validar flujos de conversación antes de invertir en modelos mayores.
- Despliegue en edge devices: el tier GSQ 2.75 (28,8 MB, 2,82 BPW efectivos) está pensado por el autor para dispositivos con almacenamiento muy ajustado y para empaquetado.
- Evaluación comparativa de cuantización: los seis tiers permiten medir el compromiso entre tamaño y calidad de audio con los samples publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente aporta métricas de VRAM y tamaño de fichero medidas en una RTX 5080 Laptop GPU durante la síntesis de un pasaje de tres minutos:

| Métrica | Original FP32 | GSQ (cualquier tier) |
|---|---|---|
| VRAM total del proceso | 1.400 MB | 860-880 MB |
| Pesos del modelo en GPU | 541 MB | 37-51 MB |
| Contexto CUDA | 250 MB | 250 MB |
| Memoria de trabajo durante la síntesis | 460 MB | 460 MB |
| Tamaño de descarga | 327 MB | 28,8-44,1 MB |

## Requisitos de hardware

- VRAM estimada: 860-880 MB para el proceso completo en cualquier tier, medido en RTX 5080 Laptop GPU. El ahorro proviene casi por completo de los pesos, que se reducen más del 90%.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el autor midió en una RTX 5080 Laptop. No se especifican modelos concretos adicionales.
- Cabe en GPU de consumo: sí, con el margen indicado; el cuello de botella es el contexto CUDA (250 MB) y la memoria de trabajo (460 MB), comunes a todos los tiers.
- Opciones de despliegue: el autor documenta uso directo con PyTorch, safetensors, la librería `kokoro==0.9.4`, `soundfile` y spaCy (`en_core_web_sm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica que la memoria de trabajo no crece con la longitud del texto porque el modelo sintetiza por chunks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-GSQ (esta ficha) | 81,76 M | no disponible | Apache 2.0 | safetensors cuantizado GSQ | Hugging Face, 21 descargas |
| hexgrad/Kokoro-82M (base) | 82 M | no disponible | Apache 2.0 | safetensors FP32 | Hugging Face, modelo de referencia |
| Otros TTS de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base: misma arquitectura, mismos parámetros y misma licencia, con una reducción de pesos en GPU superior al 90% y un consumo total de proceso un 37-39% menor. No se dispone de datos de benchmarks de calidad de audio (MOS u otros) para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta explícitamente como tal y advierte de que la versión anterior (GSQ-RCO) tenía errores de calibración y fue reconstruida; si se descargaron los ficheros antiguos, deben sustituirse.
- Solo inglés: no hay soporte multilingüe.
- Sin benchmarks de calidad: no se aportan métricas objetivas de calidad de audio (MOS, WER u otras) para ninguno de los tiers; la evaluación disponible se limita a samples de audio escuchables.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base conviene verificar las condiciones de hexgrad/Kokoro-82M y de las voces utilizadas.
- El ahorro de VRAM tiene un techo: contexto CUDA y memoria de trabajo (710 MB combinados) son fijos, por lo que los tiers inferiores solo reducen el tamaño de descarga, no el consumo total.
- Sin datos de latencia ni throughput: no es posible estimar rendimiento en producción a partir de la información disponible.
- Adopción muy baja (21 descargas, 0 likes): no hay evidencia de uso en producción ni de validación por terceros.
- Riesgo de artefactos de audio en los tiers más agresivos (2.75 y 3.00 BPW): el autor recomienda 4.25 y 3.75 como opciones por defecto, lo que sugiere que los tiers bajos sacrifican calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Ficheros cuantizados: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/tree/main/safetensors
- Tier GSQ 4.25 (recomendado): https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/resolve/main/safetensors/kokoro-82m-gsq-4p25.safetensors
- Tier GSQ 3.75 (compacto recomendado): https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/resolve/main/safetensors/kokoro-82m-gsq-3p75.safetensors
- Tier GSQ 2.75 (mínimo): https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/resolve/main/safetensors/kokoro-82m-gsq-2p75.safetensors
- Samples de audio, voz `af_heart`: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/resolve/main/samples/af_heart/00-original.wav
- Samples de audio, voz `am_michael`: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/resolve/main/samples/am_michael/00-original.wav
- Texto del pasaje de prueba: https://huggingface.co/Mk2Oracle/Kokoro-82M-GSQ/blob/main/samples/long_passage.txt
