# moonbox-dev/stable-audio-3-small-music-ONNX

## Resumen

Stable Audio 3 Small Music ONNX es una conversión a formato ONNX del modelo Stable Audio 3 Small Music de Stability AI, realizada por moonbox-dev para su ejecución en dispositivo mediante ONNX Runtime (CPU, CUDA y DirectML). El modelo original genera música instrumental estéreo a 44,1 kHz y hasta 120 segundos de duración a partir de una descripción textual, empleando un esquema de difusión con un transformer (DiT) de aproximadamente 0,46 mil millones de parámetros y un decodificador SAME-S. No admite entrada de letras cantadas: produce únicamente música instrumental.

La relevancia de esta versión radica en su empaquetado: cada carpeta de precisión (fp16 e int8) contiene tres grafos ONNX autocontenidos (codificador de texto, DiT y decodificador) más un `pipeline.py` en numpy que reproduce el comportamiento de la librería oficial de Stability AI, incluyendo la programación de 8 pasos, el muestreo ping-pong y la guía libre de clasificador con prompt negativo. Esto permite desplegar generación de música en entornos sin PyTorch, con soporte para aceleración por hardware variada.

El repositorio ocupa 2,2 GB e incluye dos variantes de precisión. La licencia es la Stability AI Community License, con restricciones para uso comercial, y el codificador de texto (T5Gemma) queda sujeto además a los términos de uso de Gemma.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión con transformer (DiT) + decodificador SAME-S; codificador de texto T5Gemma |
| Parametros totales | DiT: 0,46 B (según model card); total del pipeline no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt con padding aprendido a 256 tokens; audio hasta 120 s) |
| Tipos de cuantizacion | fp16 (pesos fp16, aritmética fp32) e int8 (DiT con MatMulNBits de 8 bits, bloque 32; resto en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Stability AI Community License (código de licencia "other"); codificador de texto bajo Gemma Terms of Use |
| Formato de pesos | ONNX (grafos `text_encoder.onnx`, `dit.onnx`, `decoder.onnx`) + tokenizer.json + config.json + pipeline.py |

## Arquitectura y entrenamiento

El pipeline se compone de tres grafos. El codificador de texto es el encoder de T5Gemma b-b-ul2, que recibe `input_ids`, `attention_mask` y los segundos de duración, y produce condicionamiento de atención cruzada (`cross_attn_cond`, forma [B, 257, 768]) y condicionamiento global (`global_cond`, [B, 768]). El DiT de 0,46 mil millones de parámetros realiza una llamada por paso de difusión tomando latentes ruidosos, el paso temporal, los condicionamientos y una máscara de padding, y devuelve la velocidad predicha. El decodificador SAME-S transforma latentes en audio estéreo a 44,1 kHz, con dos sorteos de ruido normal estándar.

El proceso de generación replica los valores por defecto de `StableAudioModel.generate` de la librería oficial: la longitud se calcula como los segundos solicitados más 6 s de margen, con los latentes enmascarados más allá; la programación usa 8 pasos equiespaciados en log-SNR entre -6,2 y 2,0; se emplea un muestreador ping-pong y guía libre de clasificador opcional con prompt negativo mediante guía proyectada adaptativa. La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de música instrumental a partir de descripción textual, en estéreo a 44,1 kHz.
- Duración de audio de hasta 120 segundos por generación.
- Generación en 8 pasos de difusión, lo que reduce el coste computacional frente a esquemas de más pasos.
- Guía libre de clasificador con prompt negativo para controlar el resultado.
- Condicionamiento por duración en segundos además del prompt de texto.
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- No admite entrada de letras ni generación vocal.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: no disponible.

## Casos de uso

- Producción musical de fondo: generar pistas instrumentales de hasta dos minutos a partir de una descripción de género, instrumentación y tempo, adecuado para bandas sonoras de vídeo o pódcast.
- Creación de prototipos rápidos en estudio: iterar sobre ideas musicales con generaciones de 8 pasos y escucha inmediata, gracias al bajo coste por clip (0,73 s por clip de 30 s en CUDA con fp16).
- Despliegue en dispositivo sin PyTorch: integrar los grafos ONNX en aplicaciones de escritorio o móviles con ONNX Runtime en CPU o DirectML, evitando dependencias de marcos de aprendizaje profundo.
- Generación de música para videojuegos: producir bucles instrumentales parametrizados por duración y estilo, con guía por prompt negativo para evitar instrumentos no deseados.
- Entornos con GPU de consumo: la variante int8 reduce el DiT a 560,5 MB, lo que permite ejecución en hardware modesto con degradación controlada de calidad (log-mel 0,56-0,96 dB frente al original).
- Investigación en generación de audio: servir como referencia ONNX reproducible para comparar fidelidad entre precisiones y medir el impacto de la cuantización en la calidad percibida.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan cada build con el modelo original. No se proporcionan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de audio.

| Build | Primer paso | Coseno de latentes | Log-mel | Decodificador | Tiempo por clip de 30 s (CUDA) |
|---|---|---|---|---|---|
| fp16 | 0,0015-0,0022 | 0,9941-0,9995 | 0,18-0,68 dB (original fp16: 0,18-0,89) | 53-58 dB | 0,73 s |
| int8 | 0,023-0,044 | 0,9896-0,9908 | 0,56-0,96 dB | 53-58 dB | 0,80 s |

El tiempo por clip se midió con la red del modelo hermano de efectos de sonido (sfx), según indica la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El grafo mayor en fp16 es el DiT (920,8 MB) y el codificador de texto ocupa 564,0 MB; en int8 el DiT baja a 560,5 MB.
- GPU recomendadas: no disponibles en la información proporcionada; la model card cita ejecución en CUDA y DirectML.
- GPU de consumo: la variante int8, con DiT de 560,5 MB, está pensada para hardware modesto; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime en CPU, CUDA y DirectML; cada carpeta incluye `pipeline.py` como runtime en numpy.
- Latencia y throughput: 0,73 s por clip de 30 s en fp16 y 0,80 s en int8 sobre CUDA (medido con la red del modelo sfx).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/duración | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Audio 3 Small Music ONNX (este) | DiT 0,46 B | hasta 120 s | ONNX (fp16, int8) | Community License | Hugging Face |
| Stable Audio 3 Small Music (original) | DiT 0,46 B | hasta 120 s | PyTorch | Community License | Hugging Face |
| Stable Audio 3 Small SFX ONNX | no disponible | no disponible | ONNX | Community License | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generación musical en la información proporcionada.

## Limitaciones y advertencias

- No genera voces ni letras: solo música instrumental.
- La cuantización int8 degrada la fidelidad: el coseno de latentes baja a 0,9896-0,9908 y el error log-mel sube a 0,56-0,96 dB frente a 0,18-0,68 dB en fp16.
- Las muestras generadas varían entre ejecuciones, lo que dificulta la reproducibilidad exacta.
- Licencia restrictiva: el uso comercial requiere registro en Stability AI y queda vetado para organizaciones con más de 1 millón de dólares de ingresos anuales, que necesitan licencia enterprise.
- Las salidas no pueden emplearse para construir o mejorar otros modelos fundacionales.
- Obligación de mostrar "Powered by Stability AI" y conservar el archivo `NOTICE`.
- El codificador de texto T5Gemma está sujeto a los Gemma Terms of Use, incluidas las restricciones de la sección 3.2.
- Idiomas soportados no documentados.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/stable-audio-3-small-music-ONNX
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-small-music
- Modelo hermano de efectos de sonido: https://huggingface.co/moonbox-dev/stable-audio-3-small-sfx-ONNX
- Librería oficial: https://github.com/Stability-AI/stable-audio-3
- Licencia comunitaria: https://stability.ai/community-license
- Paper referenciado (arXiv:2605.17991): https://arxiv.org/abs/2605.17991
