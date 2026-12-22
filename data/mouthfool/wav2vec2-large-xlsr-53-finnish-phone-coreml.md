# mouthfool/wav2vec2-large-xlsr-53-finnish-phone-coreml

## Resumen

`mouthfool/wav2vec2-large-xlsr-53-finnish-phone-coreml` es un reconocedor de fonemas para finés derivado de `wav2vec2-large-xlsr-53` y afinado específicamente sobre fonemas fineses. El modelo original (`mouthful/wav2vec2-large-xlsr-53-finnish-phone`) se ha convertido directamente a Core ML en formato ML Program con precisión fp16 mediante `coremltools`, con el objetivo de ejecutarlo en el juego de pronunciación Mouthful en iPhone.

El artefacto publicado es un paquete compilado (`model.mlmodelc`) de 602 MB pensado para inferencia en dispositivos Apple, no para entrenamiento ni para servidores GPU convencionales. Su relevancia radica en que demuestra un flujo completo de conversión de un modelo wav2vec2 de reconocimiento fonético a Core ML con cuantización fp16, manteniendo las decisiones de veredicto (pass/fail) idénticas al modelo ONNX fp16 de referencia en 940 clips de prueba.

La información pública disponible es escasa: el repositorio no incluye pipeline declarado, idiomas listados ni métricas de benchmarks estándar, y las descargas son muy reducidas. La ficha se completa con los datos técnicos que sí aparecen en la model card y en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio), convertido a Core ML ML Program |
| Parámetros totales | no disponible (el modelo base es wav2vec2-large, ~300 M, pero no se confirma en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio en ventanas de 2, 4, 6, 8 o 12 s (32.000 a 192.000 muestras a 16 kHz) |
| Tipos de cuantización | fp16 (ML Program) |
| Idiomas soportados | finés (fonemas); no se listan otros idiomas en los metadatos |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML (`model.mlmodelc` compilado), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un wav2vec2-large afinado para reconocimiento de fonemas en finés, heredado de `mouthful/wav2vec2-large-xlsr-53-finnish-phone`, que a su vez parte de `wav2vec2-large-xlsr-53` (preentrenado multilingüe sobre 53 idiomas). La salida es una secuencia de logits por frame con decodificación CTC: una trama cada 20 ms, con `pad_token_id` de `config.json` como blank de CTC. La entrada esperada es un tensor `xm` de forma `(1, 2, n)`, donde el canal 0 contiene la forma de onda a 16 kHz normalizada a media cero y varianza unitaria, rellenada con ceros hasta `n`, y el canal 1 indica con 1 las muestras reales y con 0 el relleno.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de entrenamiento. La conversión a Core ML se realizó con `coremltools` en modo ML Program y fp16. La model card advierte de que la inferencia debe ejecutarse en GPU (`MLComputeUnitsCPUAndGPU`) y no en el Neural Engine, porque la aritmética de media precisión del Neural Engine altera los logits aproximadamente nueve veces más que la GPU.

## Capacidades

- Reconocimiento de fonemas en finés a partir de audio a 16 kHz.
- Salida de logits por trama (una trama cada 20 ms) con decodificación CTC.
- Procesamiento por ventanas de audio de 2, 4, 6, 8 y 12 segundos.
- Ejecución en dispositivos Apple mediante Core ML (ML Program, fp16).
- Inferencia en GPU del dispositivo; el Neural Engine no está recomendado por pérdida de precisión.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del finés.

## Casos de uso

- Evaluación de pronunciación en aplicaciones móviles: el modelo compara los fonemas reconocidos de una grabación del usuario con la pronunciación esperada, lo que permite veredictos pass/fail en el juego Mouthful sobre iPhone.
- Aplicaciones de aprendizaje de finés: integrado en apps de idiomas para dar retroalimentación fonética local en el dispositivo, sin enviar audio a servidores.
- Transcripción fonética offline: generación de transcripciones a nivel de fonema de grabaciones en finés para anotación lingüística o corpus de investigación.
- Procesamiento de audio en entornos sin conectividad: al ejecutarse localmente en Core ML, encaja en escenarios con requisitos de privacidad o sin red.
- Prototipado de pipelines de reconocimiento fonético: sirve como referencia para validar conversiones de wav2vec2 a Core ML frente al modelo ONNX fp16.
- Análisis de calidad de grabación: la salida de logits por trama permite detectar segmentos con baja confianza y señalar problemas de pronunciación o ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta una validación de equivalencia entre el modelo Core ML fp16 y el modelo ONNX fp16:

| Métrica | Resultado |
|---|---|
| Clips de prueba | 940 |
| Veredictos pass/fail que difieren del ONNX fp16 | 0 |
| Diferencia de puntuación en la mayoría de clips | 0,1 o menos |
| Cambio mediano de puntuación | 0 |
| Latencia en iPhone 17 (GPU, modelo coreano de igual tamaño de red) | ~22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio |

## Requisitos de hardware

- Tamaño del paquete compilado: 602 MB (`model.mlmodelc`), repositorio de 0,6 GB.
- Diseñado para ejecución en iPhone (GPU del dispositivo mediante Core ML); la latencia medida se tomó en un iPhone 17 sobre un modelo de igual tamaño de red.
- No se recomienda el Neural Engine por degradación de precisión en los logits.
- No se proporcionan requisitos de VRAM para GPU de escritorio ni compatibilidad con CUDA.
- Opciones de despliegue: Core ML en dispositivos Apple; el modelo base en formato ONNX fp16 se menciona como referencia de comparación, pero no se detallan herramientas de servidor (vLLM, llama.cpp, Ollama, TGI) para este artefacto.
- Latencia y throughput: solo la latencia aproximada por duración de audio indicada en la tabla de benchmarks; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthfool/wav2vec2-large-xlsr-53-finnish-phone-coreml | wav2vec2 fonético, Core ML fp16 | 602 MB (compilado) | Ventanas de 2 a 12 s a 16 kHz | apache-2.0 | Hugging Face |
| mouthful/wav2vec2-large-xlsr-53-finnish-phone | wav2vec2 fonético (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Modelo ONNX fp16 de referencia | wav2vec2 fonético, ONNX fp16 | no disponible | no disponible | no disponible | mencionado en la model card, sin enlace |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la equivalencia de veredictos reportada frente al ONNX fp16.

## Limitaciones y advertencias

- Información pública muy limitada: no hay pipeline declarado, idiomas listados ni métricas de benchmarks estándar.
- El modelo está especializado en fonemas de finés; no se documenta su comportamiento en otros idiomas.
- La precisión depende del backend de ejecución: el Neural Engine altera los logits aproximadamente nueve veces más que la GPU, por lo que debe usarse `MLComputeUnitsCPUAndGPU`.
- La entrada debe ajustarse exactamente al formato esperado: 16 kHz, normalización a media cero y varianza unitaria, relleno con ceros y máscara en el canal 1, con longitudes de 32.000 a 192.000 muestras.
- La salida incluye tramas de relleno; es necesario conservar solo las primeras `(len - 400) // 320 + 1` tramas.
- El modelo está orientado a un juego de pronunciación concreto; su uso en producción fuera de ese contexto no está validado en la información disponible.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo base aparece referenciado como `mouthful/...` en la model card y como `mouthfool/...` en los metadatos de Hugging Face; conviene verificar cuál es la ruta correcta antes de encadenar conversiones.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-xlsr-53-finnish-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-xlsr-53-finnish-phone
