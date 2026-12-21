# mouthful/wav2vec2-large-lv60-spanish-phone-coreml

## Resumen

`mouthful/wav2vec2-large-lv60-spanish-phone-coreml` es la conversión a Core ML (formato ML Program, precisión fp16) del reconocedor de fonemas en español `mouthful/wav2vec2-large-lv60-spanish-phone`, a su vez un fine-tuning de `wav2vec2-large-lv60` de Facebook (Meta) sobre audio en español. El modelo resuelve la tarea de reconocimiento de fonemas (phone recognition) mediante CTC: recibe una forma de onda de 16 kHz y devuelve una secuencia de logits por frame (uno cada 20 ms) sobre un vocabulario de tokens fonéticos definido en `vocab.json`.

La relevancia de esta variante concreta es de despliegue: está empaquetada como `model.mlmodelc` compilado (602 MB) para ejecutarse en iPhone dentro del juego de pronunciación "Mouthful". El autor reporta que los veredictos pass/fail del juego coinciden con el modelo ONNX fp16 en los 594 clips de prueba (0 discrepancias), con una diferencia mediana de puntuación de 0. No es un modelo de propósito general para servidor, sino un artefacto de inferencia en dispositivo (on-device) para iOS.

El repo ocupa 0,6 GB e incluye el paquete Core ML compilado, `vocab.json` y `config.json`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder sobre representaciones convolucionales de audio), cabeza CTC |
| Parametros totales | no disponible (el modelo base es wav2vec2-large, ~300 M típicamente; el autor no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 2, 4, 6, 8 o 12 s (32.000, 64.000, 96.000, 128.000 o 192.000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (ML Program de Core ML); el modelo base ONNX de referencia también en fp16 |
| Idiomas soportados | español (según el nombre del modelo base); no se detalla cobertura en la model card |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML ML Program compilado (`model.mlmodelc/`), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2-large: un extractor de características convolucional seguido de un encoder transformer, entrenado de forma auto-supervisada (wav2vec 2.0) y afinado para reconocimiento de fonemas con una cabeza CTC. El modelo base `mouthful/wav2vec2-large-lv60-spanish-phone` es un fine-tuning sobre audio en español del checkpoint `wav2vec2-large-lv60` de Facebook. La model card de esta variante Core ML no aporta detalles sobre el dataset de fine-tuning, el número de tokens de audio ni si hubo etapas de RLHF/DPO (no aplicables en un modelo CTC de reconocimiento).

La innovación técnica de esta ficha es la conversión: el modelo se exporta con `coremltools` a ML Program en fp16 y se compila a `model.mlmodelc`. La entrada `xm` es un tensor float32 de forma (1, 2, n): el canal 0 contiene la forma de onda a 16 kHz normalizada a media cero y varianza unitaria, con relleno de ceros hasta n; el canal 1 es una máscara (1 para muestras reales, 0 para el relleno). La salida son logits (1, n_frames, vocab), de los que deben conservarse los primeros `(len - 400) // 320 + 1` frames (un frame cada 20 ms). El autor advierte explícitamente de ejecutar en GPU (`MLComputeUnitsCPUAndGPU`) y no en el Neural Engine, porque la aritmética de media precisión del ANE altera los logits aproximadamente 9 veces más.

## Capacidades

- Reconocimiento de fonemas en español a partir de audio de 16 kHz, con salida CTC por frame cada 20 ms.
- Procesamiento de clips de duración fija: 2, 4, 6, 8 o 12 segundos (con relleno de ceros y máscara de validez).
- Inferencia on-device en iOS mediante Core ML (ML Program fp16).
- Ejecución en GPU del dispositivo; el Neural Engine está desaconsejado por pérdida de precisión.
- No soporta tool calling, agentes, generación de texto, visión ni audio más allá de la transcripción fonética.
- No es un modelo multilingüe: está orientado al español según su modelo base.

## Casos de uso

- Evaluación de pronunciación en apps móviles: el modelo compara la secuencia de fonemas reconocida con la esperada para dar un veredicto pass/fail, como hace el juego Mouthful en iPhone; su tamaño (602 MB compilado) y latencia (22-101 ms en iPhone 17) permiten feedback casi en tiempo real sin conexión.
- Corrección de acento en aplicaciones de aprendizaje de idiomas: al obtener logits por frame (cada 20 ms) se puede alinear la producción del usuario con la referencia y señalar fonemas concretos mal pronunciados.
- Investigación fonética de campo: grabaciones de 2 a 12 s procesadas localmente en un iPhone para anotar fonemas sin subir audio a la nube, útil en entornos con privacidad o conectividad limitada.
- Prototipado de pipelines de ASR ligero: los logits CTC pueden alimentar un decodificador o un modelo de lenguaje para transcripción aproximada en español en dispositivos Apple.
- Control por voz en apps iOS con vocabulario cerrado: reconocimiento de comandos fonéticos sin dependencias de red, usando la máscara de relleno para clips de duración variable dentro de los tamaños soportados.
- Evaluación comparativa de exportaciones: servir como referencia de fidelidad de la conversión Core ML frente al ONNX fp16 (0 discrepancias en 594 clips), útil para validar pipelines de conversión de modelos de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (como PER/WER sobre Common Voice o similar) en la información disponible. El autor solo reporta métricas de fidelidad de la conversión y de velocidad:

| Metrica | Valor |
|---|---|
| Coincidencia pass/fail con ONNX fp16 | 594/594 clips (0 flips) |
| Diferencia mediana de puntuación | 0 |
| Diferencia máxima de puntuación | 0,1 o menos en la mayoría de clips |
| Latencia en iPhone 17 (GPU), audio de 2 s | ~22 ms |
| Latencia en iPhone 17 (GPU), audio de 4 s | ~42 ms |
| Latencia en iPhone 17 (GPU), audio de 6 s | ~54 ms |
| Latencia en iPhone 17 (GPU), audio de 8 s | ~75 ms |
| Latencia en iPhone 17 (GPU), audio de 12 s | ~101 ms |

Las latencias se midieron sobre el modelo coreano de la misma arquitectura y tamaño de red, según indica la model card.

## Requisitos de hardware

- Tamaño del artefacto: 602 MB compilado (`model.mlmodelc`), 0,6 GB de repo.
- Diseñado para iPhone con GPU (MLComputeUnitsCPUAndGPU); el Neural Engine no se recomienda por degradación de precisión (logits alterados ~9 veces más).
- Latencia medida en iPhone 17: 22 ms (2 s de audio) a 101 ms (12 s de audio).
- En servidor o escritorio, Core ML no es el runtime natural; para inferencia fuera de Apple habría que usar el modelo base ONNX/PyTorch `mouthful/wav2vec2-large-lv60-spanish-phone`.
- VRAM/RAM estimada para inferencia en GPU de escritorio: no disponible en la información proporcionada.
- Opciones de despliegue: Core ML en iOS/macOS; para otros entornos, el modelo base (formato no detallado en esta ficha).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-spanish-phone-coreml | no disponible (~300 M, wav2vec2-large) | audio de 2-12 s a 16 kHz | Core ML fp16 | Apache 2.0 | Variante on-device para iPhone |
| mouthful/wav2vec2-large-lv60-spanish-phone | no disponible (~300 M) | audio de 2-12 s a 16 kHz | ONNX fp16 (según la model card) | Apache 2.0 | Modelo base de esta conversión, para otros runtimes |
| facebook/wav2vec2-large-lv60 | ~300 M | audio de 16 kHz | PyTorch/safetensors | Apache 2.0 (según el checkpoint original) | Modelo preentrenado original, no afinado a fonemas en español |

No se dispone de comparativas de precisión (PER) frente a otros reconocedores de fonemas en español en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce fonemas en español; no es multilingüe ni un ASR de texto completo.
- Entrada restringida a duraciones fijas (2, 4, 6, 8 o 12 s) con relleno de ceros y máscara; clips más largos deben trocearse.
- El Neural Engine degrada la precisión de los logits (~9 veces más que en GPU); hay que forzar ejecución en GPU.
- Riesgo de errores de reconocimiento en audio ruidoso, con acento no nativo o canales de grabación deficientes; el modelo no reporta tasas de error en la información disponible.
- Es un artefacto de despliegue específico de Core ML: no es directamente usable en vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `wav2vec2-large-lv60` de Facebook.
- Repo con 0 descargas y 0 likes en el momento de la consulta; soporte de la comunidad limitado.
- La model card no documenta sesgos ni composición del dataset de fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-spanish-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-spanish-phone
