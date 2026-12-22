# mouthfool/wav2vec2-large-lv60-greek-phone-onnx-fp16

## Resumen
`mouthfool/wav2vec2-large-lv60-greek-phone-onnx-fp16` es un modelo de reconocimiento de fonemas para griego moderno derivado de `wav2vec2-large-lv60` de Facebook/Meta, reentrenado para telefonía/fonemas griegos y exportado a ONNX con pesos en fp16. Lo publica el usuario `mouthfool` y su uso principal declarado es el juego de pronunciación "Mouthful" en dispositivos móviles.

El modelo procesa audio de 16 kHz normalizado a media cero y varianza unitaria, y produce logits por fotograma (un fotograma cada 20 ms) siguiendo un esquema CTC, con el `pad_token_id` como token blank. El repositorio pesa 0,6 GB y contiene `model_fp16.onnx`, `vocab.json` y `config.json`.

Su relevancia es práctica: demuestra cómo comprimir un wav2vec2-large de ~300 M de parámetros a fp16 ONNX manteniendo tasas de acierto equivalentes al modelo original en la tarea concreta, lo que facilita su ejecución en móvil con ONNX Runtime sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder sobre representaciones convolucionales), exportado a ONNX |
| Parametros totales | no disponible (wav2vec2-large base ~317 M; el repo pesa 0,6 GB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable a 16 kHz; un fotograma cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en media precision ONNX); no se documentan otras |
| Idiomas soportados | griego (fonemas); no se detallan variantes |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`) + `vocab.json` + `config.json` |

## Arquitectura y entrenamiento
El modelo parte de `wav2vec2-large-lv60` (arquitectura wav2vec2-large con 24 capas transformer y extractor convolucional de features sobre audio de 16 kHz). Sobre esa base se realizó un ajuste fino con supervisión para reconocimiento de fonemas en griego, usando CTC como función de pérdida y decodificación (el token blank está indicado por `pad_token_id` en `config.json`).

No se detallan en la información disponible el número de horas de audio de entrenamiento, la composición del corpus griego, ni si hubo técnicas adicionales como especulación o destilación. La única innovación destacada es la exportación a ONNX con pesos fp16 para despliegue móvil, con verificación de que las tasas de acierto en el juego coinciden con el modelo en precisión completa.

## Capacidades
- Reconocimiento de fonemas en griego a partir de audio de 16 kHz en formato float32 con forma (1, muestras).
- Salida de logits CTC con un fotograma cada 20 ms, apta para alineamiento temporal y decodificación greedy o con beam search.
- Uso en pipelines de evaluación de pronunciación (comparación de transcripción fonética esperada frente a la producida).
- Ejecución en dispositivos móviles mediante ONNX Runtime con pesos fp16.
- No soporta tool calling, visión, audio generativo ni razonamiento multi-paso: es un modelo discriminativo de fonemas.
- Capacidades multilingües: no disponibles; el modelo está orientado al griego.

## Casos de uso
- Evaluación de pronunciación en apps de idiomas: el modelo transcribe el audio del usuario a fonemas griegos y permite comparar contra la secuencia esperada, con latencia baja gracias a ONNX fp16 en móvil.
- Juego "Mouthful" en teléfonos: el autor indica que las tasas de acierto del juego coinciden con el modelo original (palabras del juego 97,5 %; palabras con un error aceptadas 36,6 % frente a 35,0 %).
- Anonimización o etiquetado fonético offline: procesar grabaciones de 16 kHz en dispositivos sin GPU para obtener transcripciones fonéticas y tiempos por fotograma (20 ms).
- Investigación en fonética griega: análisis de corpus con alineamiento temporal de fonemas para estudios de variación dialectal o acento.
- Sistemas de subtitulado asistido por fonemas: usar los logits CTC como entrada a un decodificador con léxico griego para transcripción aproximada.
- Integración en pipelines de CI o apps web con ONNX Runtime: servir el modelo en CPU para pruebas de pronunciación sin depender de frameworks pesados como PyTorch.
- Prototipado de sistemas de feedback de acento: comparar la secuencia fonética producida con la de referencia y señalar segmentos con mayor divergencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER en corpus públicos) en la información disponible. El autor solo reporta métricas internas del juego:

| Metrica (juego Mouthful) | Valor |
|---|---|
| Palabras del juego acertadas | 97,5 % |
| Palabras con un error aceptadas (fp16) | 36,6 % |
| Palabras con un error aceptadas (precision completa) | 35,0 % |

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente; el repo ocupa 0,6 GB en fp16, por lo que la inferencia cabe holgadamente en menos de 1-2 GB de memoria.
- GPU recomendadas: no se especifican; al ser ONNX fp16 puede ejecutarse en GPU consumer (RTX 3060, RTX 4090) o en CPU.
- Cabe en GPU consumer y en móviles con ONNX Runtime; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML, NNAPI), integración en apps móviles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el autor solo indica un fotograma cada 20 ms como resolución temporal de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wav2vec2-large-lv60-greek-phone-onnx-fp16 | no disponible (~317 M base) | audio variable a 16 kHz | fonemas griegos, ONNX fp16 | apache-2.0 | Hugging Face, 0,6 GB |
| mouthful/wav2vec2-large-lv60-greek-phone | no disponible (~317 M base) | audio variable a 16 kHz | fonemas griegos, precisión completa | no disponible | Hugging Face (modelo base) |
| facebook/wav2vec2-large-lv60 | ~317 M | audio variable a 16 kHz | representaciones de voz auto-supervisadas | MIT (según modelo original) | Hugging Face |

No se dispone de otros modelos comparables específicos de fonemas griegos en la información proporcionada.

## Limitaciones y advertencias
- Modelo especializado en griego y en reconocimiento de fonemas; no es un modelo de lenguaje ni de propósito general.
- Riesgo de errores en audio ruidoso, acentos no representados en el corpus de ajuste o grabaciones que no estén a 16 kHz normalizadas.
- La cuantización fp16 puede introducir pequeñas diferencias numéricas frente al modelo en precisión completa, aunque el autor reporta métricas equivalentes en el juego.
- No se documentan sesgos específicos, pero al ser un ajuste sobre corpus griego puede tener sesgo hacia determinadas variedades o voces.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `wav2vec2-large-lv60` original.
- El pipeline de Hugging Face no está disponible en la ficha; el uso requiere cargar el ONNX directamente con ONNX Runtime.
- No hay información sobre el corpus de entrenamiento, por lo que no se puede evaluar su cobertura dialectal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-greek-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-greek-phone
- wav2vec2-large-lv60 original (referencia): https://huggingface.co/facebook/wav2vec2-large-lv60
- Los resultados de búsqueda web proporcionados no contienen enlaces relevantes al modelo (son páginas de supermercados Lidl en Francia).
