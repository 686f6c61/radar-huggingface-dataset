# mouthfool/japanese-hubert-base-phoneme-ctc-v4-coreml

## Resumen

`japanese-hubert-base-phoneme-ctc-v4-coreml` es una conversión a Core ML del modelo `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4`, un HuBERT base ajustado para reconocimiento de fonemas en japonés mediante CTC (Connectionist Temporal Classification). Lo publica el usuario `mouthfool` para su uso en el juego de pronunciación Mouthfool en iPhone, con el objetivo de evaluar la pronunciación del usuario en el dispositivo.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: el grafo original en PyTorch se ha convertido directamente con `coremltools` a formato ML Program en fp16, compilado como `model.mlmodelc` de 180 MB. La arquitectura subyacente es HuBERT base (transformer encoder sobre características de audio), con salida de logits CTC por frame a 20 ms.

El interés técnico está en los detalles de la conversión: gestión del padding con normalización por grupo sobre muestras reales únicamente, selección del cómputo en GPU en lugar de Neural Engine y verificación de equivalencia numérica frente al modelo ONNX original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT base (transformer encoder) con cabeza CTC |
| Parametros totales | no disponible (HuBERT base tiene ~95 M, dato no confirmado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio de 2, 4, 6, 8 o 12 s; un frame cada 20 ms) |
| Tipos de cuantizacion | fp16 (ML Program de Core ML) |
| Idiomas soportados | japones (fonemas); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`model.mlmodelc`, ML Program, fp16) |

## Arquitectura y entrenamiento

El modelo base es un HuBERT base ajustado con pérdida CTC para transcripción de fonemas en japonés. HuBERT procesa la forma de onda mediante una convolución inicial con normalización por grupo y un encoder transformer que produce representaciones por frame; la cabeza CTC proyecta cada frame a un vocabulario de fonemas (definido en `vocab.json`), con `pad_token_id` como blank CTC.

La conversión a Core ML se realizó con `coremltools` en formato ML Program y precisión fp16. Un detalle destacable es que la normalización por grupo de la primera convolución de HuBERT se calcula sobre la longitud completa del clip en PyTorch; el grafo convertido la restringe a las muestras reales (canal 1 como máscara), de modo que el modelo con padding coincide con el modelo sin padding hasta 1e-4 en PyTorch. La entrada es un tensor `xm` de forma (1, 2, n) con n en {32000, 64000, 96000, 128000, 192000}, correspondiente a 2, 4, 6, 8 y 12 segundos a 16 kHz. La salida son logits (1, n_frames, vocab), de los que deben conservarse los primeros `(len - 400) // 320 + 1` frames. No se documentan datos de entrenamiento, número de tokens ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento de fonemas en japonés a partir de audio de 16 kHz, con salida CTC por frame (20 ms).
- Inferencia en dispositivo en iPhone mediante Core ML, con cómputo configurado en GPU (`MLComputeUnitsCPUAndGPU`).
- Gestión explícita de audio con padding variable (2, 4, 6, 8 y 12 segundos) mediante máscara en el canal 1.
- Evaluación de pronunciación: el modelo base se usa para dar veredictos de aprobado/suspendido en el juego Mouthfool.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multimodalidad más allá del audio de entrada.

## Casos de uso

- Evaluación de pronunciación en aplicaciones móviles: el modelo permite comparar la secuencia de fonemas reconocida con la esperada para dar una retroalimentación de aprobado/suspendido; la conversión a Core ML y el tamaño de 180 MB lo hacen viable en iPhone sin conexión.
- Juegos educativos de idiomas: integrado en una app de aprendizaje de japonés, puede puntuar la pronunciación del usuario en tiempo real en el dispositivo, con latencia baja al ejecutarse en GPU local.
- Transcripción fonética offline: útil para aplicaciones de dictado o análisis de habla que necesiten una representación fonética en lugar de texto, sin enviar audio a la nube.
- Análisis de habla en investigación de campo: al ejecutarse localmente, permite recoger datos fonéticos en entornos sin conectividad o con requisitos de privacidad.
- Control de calidad de síntesis de voz (TTS): el modelo puede verificar que un audio sintetizado produce la secuencia fonética esperada, como se hizo en la evaluación de 664 clips de prueba.
- Prototipado de pipelines de ASR: como componente acústico previo a un modelo de lenguaje, la salida CTC por frame puede alimentar un decodificador para transcripción de japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es de equivalencia funcional: los veredictos de aprobado/suspendido del juego fueron idénticos a los del modelo ONNX en 664 clips de prueba en japonés (600 de TTS correctos y desajustados, 64 de otro tipo), con un cambio máximo de puntuación de 0,4 puntos. No se reportan métricas de precisión (por ejemplo, tasa de error de fonemas o WER) del modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto compilado ocupa 180 MB en disco, por lo que la huella en memoria es del orden de cientos de MB en fp16.
- GPU recomendadas: no aplica para el despliegue objetivo (iPhone con Core ML en GPU); para ejecutar el modelo base en PyTorch se requeriría una GPU con al menos unos pocos GB de VRAM, aunque no se especifica.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (HuBERT base), aunque la información no detalla requisitos exactos.
- Opciones de despliegue: Core ML en iOS/macOS (`model.mlmodelc`, ML Program, fp16) con `MLComputeUnitsCPUAndGPU`; el modelo base en PyTorch u ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; se indica únicamente que debe ejecutarse en GPU y no en Neural Engine.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas. Como referencia estructural, el modelo base es `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4` (mismo modelo en PyTorch/ONNX), pero no se dispone de comparativas con otros modelos de reconocimiento fonético en japonés.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo entrenado: hereda todas las limitaciones del modelo base `prj-beatrice/japanese-hubert-base-phoneme-ctc-v4`, que no se documentan en esta ficha.
- Solo se documenta soporte para japonés; no hay información sobre otros idiomas.
- La entrada está restringida a duraciones concretas (2, 4, 6, 8 y 12 segundos) y a 16 kHz con normalización zero mean/unit variance; audio fuera de esas condiciones requiere preprocesado.
- Debe ejecutarse en GPU (`MLComputeUnitsCPUAndGPU`); el uso en Neural Engine no está soportado según la model card.
- La evaluación de precisión se limita a una comparación de veredictos frente al modelo ONNX en 664 clips; no hay métricas absolutas de error fonético.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo CTC de reconocimiento, el riesgo principal es de errores de transcripción en audio ruidoso o con acentos no representados en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base enlazado.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/japanese-hubert-base-phoneme-ctc-v4-coreml
- Modelo base: https://huggingface.co/prj-beatrice/japanese-hubert-base-phoneme-ctc-v4
