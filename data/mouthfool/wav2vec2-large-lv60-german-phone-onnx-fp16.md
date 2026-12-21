# mouthfool/wav2vec2-large-lv60-german-phone-onnx-fp16

## Resumen

`mouthfool/wav2vec2-large-lv60-german-phone-onnx-fp16` es un modelo de reconocimiento de fonemas para aleman derivado de `mouthful/wav2vec2-large-lv60-german-phone` y exportado a formato ONNX con pesos en precision media (fp16). Lo publica el usuario `mouthfool` y su proposito declarado es servir de motor de reconocimiento de pronunciacion en el juego de pronunciacion "Mouthful" para telefonos.

El modelo parte de la arquitectura wav2vec2-large-lv60 de Meta/Facebook (familia de modelos auto-supervisados de reconocimiento de voz) y se ha afinado para clasificacion de fonemas en aleman con salida CTC. La exportacion a ONNX fp16 reduce el tamano del repositorio a unos 0,6 GB, lo que facilita el despliegue en dispositivos moviles y entornos sin GPU dedicada.

Su relevancia es acotada pero practica: no es un modelo generalista de transcripcion, sino un componente especializado de puntuacion fonetica para una aplicacion concreta, con metricas de exito reportadas por el propio autor para el juego (94,7 % en frases nativas del juego).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large-lv60 (transformer encoder auto-supervisado, cabeza CTC para fonemas) |
| Parametros totales | no disponible (el modelo base wav2vec2-large tiene aproximadamente 300 M; el dato exacto de esta exportacion no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma de onda de 16 kHz; salida: un frame cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en media precision); exportacion ONNX |
| Idiomas soportados | aleman (fonemas alemanes; el campo de idiomas del repo no esta cumplimentado) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2-large-lv60, un encoder transformer preentrenado de forma auto-supervisada sobre audio sin etiquetar (el checkpoint lv60 de la familia wav2vec2 2.0 de Meta) y posteriormente ajustado para reconocimiento de fonemas en aleman. La salida es una matriz de logits por frame con paso temporal de 20 ms, pensada para decodificacion CTC; el `pad_token_id` de `config.json` corresponde al token blank de CTC.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del corpus de ajuste ni si se aplicaron tecnicas de regularizacion o aumento de datos. La unica innovacion tecnica documentada es la exportacion a ONNX con pesos fp16 para reducir huella y latencia en dispositivos moviles.

## Capacidades

- Reconocimiento de fonemas en aleman a partir de audio de 16 kHz (forma de onda normalizada a media cero y varianza unitaria).
- Salida de logits por frame (una trama cada 20 ms) compatible con decodificacion CTC.
- Puntuacion de pronunciacion orientada a un juego: el autor reporta tasas de aprobado del 94,7 % en frases nativas del juego y del 37,5 % en "near misses" de pares minimos aceptados con la puntuacion alemana del juego.
- Inferencia via ONNX Runtime, apta para entornos moviles y CPU.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Juego de pronunciacion en movil: el modelo evalua la pronunciacion del usuario comparando la secuencia de fonemas reconocida con la esperada, usando la puntuacion alemana descrita por el autor; su tamano de 0,6 GB y formato ONNX encajan con despliegue en telefono.
- Correccion de pronunciacion en apps de aprendizaje de aleman: permite dar retroalimentacion a nivel de fonema (no solo de palabra) gracias a la salida CTC por frames de 20 ms.
- Ejercicios de pares minimos: util para detectar confusiones entre fonemas alemanes cercanos, aunque el autor advierte que la tasa de aceptacion de near misses es del 37,5 %.
- Evaluacion automatizada de lectura en voz alta: se puede integrar en un pipeline que compare la transcripcion fonetica del audio del alumno con la referencia.
- Prototipado de ASR fonetico en aleman en entornos sin GPU: la exportacion ONNX fp16 permite ejecutar inferencia en CPU o dispositivos de baja potencia.
- Investigacion en fonetica computacional: como extractor de secuencias de fonemas para analisis de corpus de audio en aleman.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER en corpus publicos, etc.) en la informacion disponible. El autor solo reporta metricas internas del juego:

| Metrica | Valor |
|---|---|
| Frases nativas del juego (pass rate) | 94,7 % |
| Near misses de pares minimos aceptados (puntuacion alemana del juego) | 37,5 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,6 GB en fp16, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria en CPU o GPU.
- GPU recomendadas: no se especifican; al ser ONNX fp16, funciona en CPU y en GPUs de consumo (RTX 3060, RTX 4090, etc.) sin requisitos especiales.
- Cabe en GPU de consumo: si, y tambien en CPU y dispositivos moviles.
- Opciones de despliegue: ONNX Runtime (principal, segun el formato del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es `mouthful/wav2vec2-large-lv60-german-phone` (mismo modelo sin exportar a ONNX fp16), y la familia wav2vec2-large-lv60 de Meta es el origen arquitectonico, pero no hay cifras comparativas publicadas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wav2vec2-large-lv60-german-phone-onnx-fp16 | no disponible (~300 M base) | no disponible | 94,7 % frases nativas del juego | Apache 2.0 | Hugging Face (ONNX) |
| mouthful/wav2vec2-large-lv60-german-phone | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| wav2vec2-large-lv60 (Meta, origen) | ~300 M | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en fonemas alemanes; no es un sistema de transcripcion general ni multilingue.
- La tasa de aceptacion de near misses es baja (37,5 %), lo que indica sensibilidad a variaciones de pronunciacion.
- Riesgo de alucinacion o de transcripcion erronea en audio ruidoso o con acentos no representados en el ajuste; no hay datos de robustez.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base `mouthful/wav2vec2-large-lv60-german-phone` del que deriva.
- El campo de idiomas del repositorio no esta cumplimentado; el soporte de aleman se deduce de la model card y del nombre del modelo.
- No se documentan sesgos, composicion del dataset de ajuste ni evaluaciones fuera del juego.
- La fecha de creacion del repositorio (2026-12-19) y el bajo numero de descargas (25) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-german-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-german-phone
