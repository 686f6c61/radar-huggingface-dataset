# hataphu/wav2vec2-vi-300m

## Resumen

`hataphu/wav2vec2-vi-300m` es un modelo de reconocimiento automático del habla (ASR) en vietnamita, obtenido mediante fine-tuning del modelo base `facebook/wav2vec2-xls-r-300m` de Meta. Lo publica el usuario `hataphu` en Hugging Face con licencia MIT y está orientado a la transcripción de audio en vietnamita mediante la cabeza CTC de Wav2Vec2.

El modelo cuenta con aproximadamente 315,5 millones de parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 1,3 GB. El autor declara haber realizado el fine-tuning sobre 15 GB de datos de audio, alcanzando un WER de 24,46. La model card recomienda explícitamente utilizar otro modelo alternativo (`baryvn/zipformer-k2-vi-cskh-v8`) en lugar de este.

Es relevante como ejemplo de adaptación de un modelo multilingüe preentrenado (XLS-R) a un idioma concreto mediante fine-tuning supervisado, aunque su adopción es muy limitada (9 descargas y 1 like en el momento de la consulta) y el propio autor desaconseja su uso frente a una alternativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer encoder con cabeza CTC) |
| Parametros totales | 315.539.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la muestra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2 de Meta, concretamente la variante XLS-R de 300 millones de parámetros (`facebook/wav2vec2-xls-r-300m`), que es un modelo preentrenado de forma autosupervisada sobre audio multilingüe. Sobre esa base se ha realizado un fine-tuning supervisado con cabeza de clasificación CTC para transcripción de voz en vietnamita.

Según la model card, el fine-tuning se llevó a cabo con 15 GB de datos de audio y el resultado reportado es un WER de 24,46. No se detalla la composición del dataset, el número de tokens de audio, ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se especifica el esquema de entrenamiento (épocas, learning rate, hardware utilizado).

## Capacidades

- Reconocimiento automático del habla (ASR) en vietnamita mediante decodificación CTC.
- Transcripción de audio a texto a partir de ficheros de audio cargados con `torchaudio` o similar.
- Integración con la librería `transformers` mediante `Wav2Vec2Processor` y `Wav2Vec2ForCTC`.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de capacidades multimodales más allá del audio de entrada.
- No se documentan capacidades de diarización, puntuación ni normalización de texto.

## Casos de uso

- Transcripción de reuniones y llamadas en vietnamita: el modelo convierte audio en texto mediante CTC, adecuado para pipelines de post-procesado de grabaciones internas siempre que se acepte el WER declarado del 24,46.
- Subtitulado automático de vídeo en vietnamita: puede integrarse en un pipeline que extraiga audio con `ffmpeg` y genere transcripciones preliminares para revisión humana.
- Atención al cliente con voz: transcripción de llamadas entrantes para su análisis posterior o indexación en sistemas de búsqueda, aunque la tasa de error limita su uso en tiempo real sin verificación.
- Generación de datasets etiquetados: uso como etiquetador preliminar para audio no anotado en vietnamita, con revisión humana posterior.
- Investigación en ASR de bajos recursos: punto de partida para experimentos de fine-tuning adicional o comparación de arquitecturas Wav2Vec2 frente a alternativas como Zipformer.
- Accesibilidad: transcripción de contenido hablado para personas con discapacidad auditiva en aplicaciones en vietnamita, con la salvedad del WER y de la recomendación del autor de usar otro modelo.
- Evaluación comparativa de modelos ASR: referencia para medir el impacto del fine-tuning sobre XLS-R en un idioma concreto.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WER | 24,46 | Reportado por el autor tras fine-tuning con 15 GB de audio |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos en vietnamita o desglose por dominio) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB solo de pesos, más overhead de activaciones; en la práctica, entre 2 y 4 GB según la longitud del audio de entrada.
- VRAM estimada en FP16: alrededor de 0,7 GB de pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo (por ejemplo, GTX 1660, RTX 2060 o superiores) y también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con PyTorch (como muestra la model card), exportación a ONNX, o integración en servidores de inferencia compatibles con modelos de `transformers` (por ejemplo, TGI o vLLM no están específicamente documentados para este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hataphu/wav2vec2-vi-300m | 315,5 M | Audio (ventana Wav2Vec2) | WER 24,46 (autor) | MIT | Hugging Face |
| facebook/wav2vec2-xls-r-300m | ~300 M | Audio (ventana Wav2Vec2) | Multilingüe, sin fine-tuning específico en vi | MIT | Hugging Face |
| baryvn/zipformer-k2-vi-cskh-v8 | no disponible | Audio | no disponible | no disponible | Hugging Face (recomendado por el autor) |

El autor recomienda explícitamente `baryvn/zipformer-k2-vi-cskh-v8` como alternativa, aunque no se aportan métricas comparativas en la información disponible.

## Limitaciones y advertencias

- El propio autor desaconseja el uso de este modelo y recomienda otro alternativo (`baryvn/zipformer-k2-vi-cskh-v8`).
- WER declarado de 24,46, elevado para aplicaciones de producción sin revisión humana.
- Solo soporta vietnamita; no está entrenado para otros idiomas.
- No se documenta la composición del dataset de entrenamiento, por lo que se desconocen sesgos de dominio (acentos, ruido, canales telefónicos, etc.).
- Riesgo de alucinación en transcripciones: los modelos CTC pueden producir errores en audio ruidoso o con solapamiento de hablantes.
- No se documentan mecanismos de puntuación, normalización ni diarización.
- Licencia MIT: permite uso comercial, pero al derivar de `facebook/wav2vec2-xls-r-300m` conviene verificar las condiciones del modelo base.
- Adopción muy baja (9 descargas, 1 like), lo que sugiere falta de validación comunitaria.
- No se especifican requisitos de muestreo de audio; la model card usa `torchaudio.load` sin indicar la frecuencia esperada (Wav2Vec2 suele requerir 16 kHz).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hataphu/wav2vec2-vi-300m
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Alternativa recomendada por el autor: https://huggingface.co/baryvn/zipformer-k2-vi-cskh-v8
- Demo de la alternativa: https://huggingface.co/spaces/baryvn/zipformer-k2-vi-cskh-v8-demo
- DOI: https://doi.org/10.57967/hf/4776
