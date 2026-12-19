# mouthful/wav2vec2-large-lv60-spanish-phone-onnx-fp16

## Resumen

`mouthful/wav2vec2-large-lv60-spanish-phone-onnx-fp16` es una exportación a ONNX con pesos en precisión media (fp16) del reconocedor de fonemas en castellano `mouthful/wav2vec2-large-lv60-spanish-phone`, desarrollado por el usuario `mouthful`. El modelo deriva de la arquitectura Wav2Vec2-Large-LV60 de Meta y está especializado en reconocimiento de fonemas (phone recognition) sobre audio en castellano, con una salida CTC por fotograma cada 20 ms.

Su relevancia práctica radica en que está pensado para ejecutarse en dispositivos móviles dentro del juego de pronunciación "Mouthful": al estar exportado a ONNX con pesos fp16, reduce el tamaño del repositorio a unos 0,6 GB y permite inferencia local sin depender de servidores. El autor reporta tasas de aprobado del 97,3 % en frases nativas del juego y del 50 % en pares mínimos casi correctos, usando la puntuación específica del juego.

No se dispone de información sobre el pipeline declarado en Hugging Face ni sobre los idiomas formalmente listados en la ficha del repositorio, aunque por su nombre y descripción el modelo está orientado al castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer encoder sobre representaciones convolucionales de audio), exportado a ONNX |
| Parametros totales | no disponible (el modelo base es Wav2Vec2-Large-LV60; el repositorio ocupa 0,6 GB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma de onda de audio a 16 kHz; salida: un fotograma cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en precisión media); el modelo base dispone de una versión cuantizada referenciada en los tags |
| Idiomas soportados | castellano (según nombre y descripción del modelo); no disponible en metadatos de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), acompañado de `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del reconocedor de fonemas `mouthful/wav2vec2-large-lv60-spanish-phone`, que a su vez se basa en la arquitectura Wav2Vec2-Large-LV60. Wav2Vec2 combina un extractor de características convolucional con un encoder transformer que procesa representaciones latentes del audio; en este caso la cabeza de salida es CTC (Connectionist Temporal Classification), ya que el `pad_token_id` de `config.json` corresponde al token blank de CTC.

La entrada esperada es `input_values`, una forma de onda float32 de forma `(1, samples)` muestreada a 16 kHz y normalizada a media cero y varianza unitaria. La salida es `logits` de forma `(1, frames, vocab)` en float32, con un fotograma cada 20 ms. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La exportación a ONNX con pesos fp16 es la innovación práctica destacable, orientada a despliegue en móvil.

## Capacidades

- Reconocimiento de fonemas (phone recognition) sobre audio en castellano a 16 kHz.
- Salida CTC alineada temporalmente con un fotograma cada 20 ms, adecuada para comparar pronunciaciones.
- Evaluación de pronunciación en el contexto del juego Mouthful: frases nativas del juego y pares mínimos.
- Inferencia local en dispositivos móviles mediante ONNX Runtime con pesos fp16.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del castellano.

## Casos de uso

- Juego de pronunciación en móvil: el modelo evalúa la pronunciación del usuario comparando la secuencia de fonemas reconocida con la esperada, con tasas de aprobado reportadas del 97,3 % en frases nativas y del 50 % en pares mínimos casi correctos.
- Aplicaciones de aprendizaje de idiomas: permite dar retroalimentación fonética por fotograma (cada 20 ms) para señalar qué segmento de la palabra se pronuncia de forma incorrecta.
- Evaluación automática de acento o pronunciación en castellano: útil en plataformas de práctica oral donde se necesita una señal objetiva a nivel de fonema sin enviar audio a la nube.
- Detección de pares mínimos: el modelo puede distinguir entre palabras que difieren en un solo fonema, lo que sirve para ejercicios de discriminación auditiva y producción oral.
- Transcripción fonética para investigación lingüística: la salida CTC por fotograma permite alinear audio y fonemas para estudios de corpus orales en castellano.
- Despliegue offline en dispositivos con recursos limitados: al ser ONNX fp16 y ocupar 0,6 GB, puede integrarse en aplicaciones móviles o embebidas que requieran privacidad y baja latencia sin conexión.
- Preprocesado para pipelines de voz: la secuencia de fonemas puede alimentar sistemas posteriores de corrección o evaluación de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente métricas propias del juego:

| Metrica | Valor |
|---|---|
| Tasa de aprobado en frases nativas del juego (clips de test) | 97,3 % |
| Tasa de aceptación en pares mínimos casi correctos (puntuación del juego en castellano) | 50 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB en fp16, por lo que la huella en memoria es del orden de esa cifra más los buffers de activación.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en móvil con ONNX Runtime, por lo que no requiere GPU de datacenter.
- Compatibilidad con GPU de consumo: no disponible; por tamaño (0,6 GB en fp16) es plausible su ejecución en GPUs de consumo, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de reconocimiento de voz.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo se sitúa en la categoría de reconocedores de fonemas basados en Wav2Vec2 para castellano, con la particularidad de estar exportado a ONNX fp16 para despliegue móvil.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-spanish-phone-onnx-fp16 | no disponible (repo 0,6 GB fp16) | no disponible (audio 16 kHz, salida cada 20 ms) | 97,3 % frases nativas / 50 % pares mínimos (métricas del juego) | Apache 2.0 | Hugging Face |
| mouthful/wav2vec2-large-lv60-spanish-phone | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas de phone recognition en castellano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta la composición del dataset de entrenamiento ni posibles sesgos por acento, género o variedad dialectal.
- Riesgo de alucinación: en reconocimiento de fonemas el riesgo se traduce en inserciones, sustituciones o borrados de fonemas, especialmente en pares mínimos, donde la tasa de aceptación reportada es del 50 %.
- Limitaciones de contexto o idioma: el modelo está orientado al castellano; no se documenta comportamiento en otros idiomas ni en audio con ruido o condiciones acústicas adversas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base Wav2Vec2-LV60 de Meta.
- Caveats para producción: el pipeline no está declarado en Hugging Face, los metadatos de idioma no están disponibles y las métricas reportadas son específicas del juego Mouthful, no benchmarks estándar; la precisión fuera de ese dominio no está verificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso y validación comunitarios muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-spanish-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-spanish-phone
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
