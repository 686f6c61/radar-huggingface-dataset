# mouthful/wav2vec2-large-xlsr-53-finnish-phone-onnx-fp16

## Resumen

El modelo `mouthful/wav2vec2-large-xlsr-53-finnish-phone-onnx-fp16` es una exportación a ONNX con pesos en media precisión (fp16) del reconocedor de fonemas finlandés `mouthful/wav2vec2-large-xlsr-53-finnish-phone`, desarrollado por el usuario mouthful para el juego de pronunciación Mouthful. Se trata de un modelo de reconocimiento automático de fonemas (phone recognition) basado en la arquitectura wav2vec2-large-xlsr-53 de Meta, adaptado al finlandés y convertido a formato ONNX para su despliegue en dispositivos móviles.

El modelo resuelve el problema de transcribir una señal de audio de 16 kHz a una secuencia de fonemas mediante una cabeza CTC, emitiendo un fotograma de salida cada 20 ms. Su relevancia radica en que permite ejecutar reconocimiento fonético en entornos con recursos limitados (navegadores, móviles) gracias al formato ONNX y a los pesos fp16, manteniendo veredictos de aprobado/suspenso idénticos al modelo de precisión completa en las pruebas del autor.

La información pública disponible es muy escasa: no se detallan parámetros totales, composición del dataset de entrenamiento ni resultados de benchmarks. El repositorio ocupa 0,6 GB e incluye el fichero `model_fp16.onnx`, el `vocab.json` con los identificadores de token y el `config.json`, donde `pad_token_id` corresponde al blank de CTC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer, cabeza CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de longitud variable; salida a 50 fotogramas/s) |
| Tipos de cuantizacion | fp16 (ONNX); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | finlandes (fonemas); no se detallan otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2-large-xlsr-53, un encoder transformer preentrenado de forma autosupervisada sobre audio multilingüe (XLSR-53) y posteriormente ajustado para reconocimiento de fonemas en finlandés con una cabeza de clasificación CTC. La exportación a ONNX conserva la entrada `input_values` (forma `(1, samples)`, float32, 16 kHz, normalizada a media cero y varianza unitaria) y la salida `logits` (forma `(1, frames, vocab)`, float32), con un fotograma cada 20 ms.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la conversión a ONNX con pesos fp16. La model card únicamente indica que los veredictos de aprobado/suspenso del juego fueron idénticos a los del modelo de precisión completa en todos los clips de prueba.

## Capacidades

- Reconocimiento de fonemas a partir de audio de 16 kHz, con salida CTC a 50 fotogramas por segundo.
- Transcripción fonética del finlandés (no se documentan otros idiomas).
- Inferencia en formato ONNX, apta para despliegue en navegador o dispositivos móviles.
- Pesos en fp16 que reducen el tamaño y los requisitos de memoria frente al modelo de precisión completa.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Juego de pronunciación Mouthful: el modelo evalúa la pronunciación del usuario comparando la secuencia de fonemas detectada con la esperada y emite un veredicto de aprobado/suspenso, tal como se describe en la model card.
- Aplicaciones móviles de aprendizaje de finlandés: al estar en ONNX fp16, puede integrarse en apps nativas o web para dar retroalimentación fonética en tiempo real sin depender de servidores.
- Evaluación de pronunciación en entornos educativos: permite puntuar la producción oral de estudiantes de finlandés a nivel fonémico.
- Investigación en fonética computacional: sirve como extractor de secuencias de fonemas para análisis de corpus de habla finlandesa.
- Herramientas de accesibilidad: transcripción fonética para sistemas de apoyo a la comunicación en finlandés.
- Despliegue en navegador mediante ONNX Runtime Web: el formato ONNX y la media precisión facilitan la ejecución cliente-side sin backend dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es cualitativa: los veredictos del juego fueron idénticos al modelo de precisión completa en todos los clips de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que la inferencia fp16 debería caber en GPUs consumer con 2-4 GB de memoria.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer moderna (GTX 1650 o superior, RTX 3060, RTX 4090) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs con al menos 2 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (incluida la variante Web), y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-xlsr-53-finnish-phone-onnx-fp16 | no disponible | audio variable | apache-2.0 | ONNX fp16 | Exportación móvil del reconocedor finlandés |
| mouthful/wav2vec2-large-xlsr-53-finnish-phone | no disponible | audio variable | apache-2.0 | safetensors/PyTorch (presumiblemente) | Modelo base de precisión completa |
| wav2vec2-large-xlsr-53 (Meta) | ~317 M (arquitectura base) | audio variable | apache-2.0 | PyTorch | Preentrenamiento multilingüe, sin ajuste fonético finlandés |

Los datos de parámetros y rendimiento de los modelos comparables no están confirmados en la información proporcionada; la cifra de wav2vec2-large-xlsr-53 corresponde a la arquitectura de referencia y no a una medición de este repositorio.

## Limitaciones y advertencias

- Información muy limitada: no se documentan sesgos, composición del dataset ni evaluación cuantitativa.
- Riesgo de alucinación fonética: como todo modelo CTC, puede emitir secuencias plausibles ante audio ruidoso o fuera de dominio.
- Cobertura lingüística restringida al finlandés; no se garantiza su funcionamiento en otros idiomas.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo está pensado para el juego Mouthful; su uso fuera de ese contexto no ha sido validado.
- La salida es fonémica, no texto ortográfico; requiere un paso adicional de conversión si se necesita transcripción legible.
- No se dispone de información sobre latencia ni throughput en hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-xlsr-53-finnish-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-xlsr-53-finnish-phone
- Arquitectura de referencia wav2vec2-large-xlsr-53 (Meta): https://huggingface.co/facebook/wav2vec2-large-xlsr-53
