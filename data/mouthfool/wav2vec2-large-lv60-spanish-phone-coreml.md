# mouthfool/wav2vec2-large-lv60-spanish-phone-coreml

## Resumen

`wav2vec2-large-lv60-spanish-phone-coreml` es una conversión a Core ML del reconocedor de fonemas en español `mouthful/wav2vec2-large-lv60-spanish-phone`, publicada por el usuario `mouthfool`. El modelo original es un wav2vec2-large (arquitectura de autoaprendizaje contrastivo para audio, variante LV-60k) ajustado para reconocimiento de fonemas en español mediante una cabeza CTC, y esta versión lo empaqueta como programa Core ML en precisión fp16 compilado (`model.mlmodelc`, 602 MB) para su ejecución en dispositivos Apple, en concreto el juego de pronunciación Mouthful en iPhone.

El problema que resuelve es la inferencia local de reconocimiento fonemático en iOS sin depender de servidores: recibe un tensor de audio a 16 kHz con máscara de padding y devuelve logits CTC por fotograma (uno cada 20 ms). Es relevante para desarrolladores que necesiten evaluación de pronunciación en el dispositivo, con latencias de decenas de milisegundos y sin coste de red, aunque su ámbito es muy específico (fonemas en español, uso en Apple Silicon).

El repositorio tiene un tamaño de 0,6 GB, 11 descargas y ninguna valoración en el momento de la consulta, y la model card no documenta el proceso de entrenamiento del modelo base más allá de su procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (LV-60k) con cabeza CTC, convertido a Core ML ML Program (fp16) |
| Parametros totales | no disponible (el repo pesa 0,6 GB; el modelo compilado 602 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 2, 4, 6, 8 o 12 s (32000, 64000, 96000, 128000, 192000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML ML Program); el modelo base no especifica otras |
| Idiomas soportados | español (fonemas); el campo de idiomas del repo no está disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML compilado (`model.mlmodelc`), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo base es un wav2vec2-large de la variante LV-60k, un transformer de autoaprendizaje contrastivo sobre audio seguido de un ajuste fino supervisado con objetivo CTC para clasificación de fonemas. La conversión a Core ML mantiene la red y expone una entrada `xm` de forma (1, 2, n): el canal 0 contiene la forma de onda a 16 kHz normalizada a media cero y varianza unitaria, rellenada con ceros hasta `n`, y el canal 1 es una máscara (1 para muestras reales, 0 para padding). La salida son logits (1, n_frames, vocab), de los que deben conservarse los primeros `(len - 400) // 320 + 1` fotogramas, uno cada 20 ms.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo CTC de reconocimiento). La innovación práctica de esta ficha es el empaquetado: conversión directa con `coremltools` a ML Program fp16 y compilación a `model.mlmodelc`, con la advertencia de ejecutar en GPU (`MLComputeUnitsCPUAndGPU`) y evitar el Neural Engine, cuya aritmética de media precisión altera los logits aproximadamente nueve veces más.

## Capacidades

- Reconocimiento de fonemas en español a partir de audio de 16 kHz.
- Salida CTC por fotograma (logits), con `pad_token_id` como token blank según `config.json`.
- Procesamiento por lotes de un único clip con padding enmascarado (canal 1), con longitudes discretas de 2, 4, 6, 8 y 12 s.
- Inferencia local en dispositivos Apple mediante Core ML, sin conexión de red.
- No es un modelo generativo: no produce texto libre, no hace tool calling, no soporta agentes ni razonamiento multi-paso, y no tiene capacidades de visión ni audio generativo.
- No se documentan capacidades multilingües: el ajuste es específico para fonemas en español.

## Casos de uso

- Evaluación de pronunciación en apps de idiomas: el modelo devuelve logits CTC por fotograma que pueden alinearse con la transcripción esperada para puntuar la pronunciación del usuario en el dispositivo, sin enviar audio a servidores.
- Juegos de pronunciación en iOS (caso real de Mouthful): integración de `model.mlmodelc` en una app iPhone para emitir veredictos de apto/no apto en clips de 2 a 12 s con latencias de 22 a 101 ms en iPhone 17.
- Verificación de pronunciación en modo offline: útil en apps educativas sin conectividad o con requisitos de privacidad, ya que el audio nunca sale del dispositivo.
- Transcripción fonética para análisis lingüístico: obtención de secuencias de fonemas en español para corpus de investigación o estudios de acento, con alineación temporal a 20 ms por fotograma.
- Control de calidad de grabaciones: detección automática de errores de pronunciación o de clips mal grabados antes de almacenarlos o enviarlos a un ASR de texto completo.
- Prototipado de ASR en Apple Silicon: uso de la red wav2vec2 como extractor fonético previo a un decodificador de lenguaje en pipelines de reconocimiento de voz en iOS o macOS.
- Evaluación comparativa de modelos: el propio autor documenta que los veredictos coincidieron con el modelo ONNX fp16 en los 594 clips de test (0 discrepancias), lo que permite usar esta versión como referencia de paridad en pruebas de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de paridad y velocidad:

| Metrica | Valor |
|---|---|
| Paridad con ONNX fp16 | 0 discrepancias en 594 clips de test; diferencia de puntuación de 0,1 o menos en la mayoría; mediana de cambio 0 |
| Latencia en iPhone 17 (GPU) | ~22 / 42 / 54 / 75 / 101 ms para 2 / 4 / 6 / 8 / 12 s de audio |
| Precisión de inferencia | fp16; el Neural Engine degrada los logits ~9 veces más que la GPU |
| Fotogramas de salida | 1 cada 20 ms; conservar `(len - 400) // 320 + 1` |

## Requisitos de hardware

- Inferencia en dispositivos Apple con Core ML: iPhone, iPad o Mac con Apple Silicon; el autor recomienda GPU (`MLComputeUnitsCPUAndGPU`) y desaconseja el Neural Engine.
- Tamaño del modelo compilado: 602 MB en disco; el repositorio completo ocupa 0,6 GB.
- VRAM estimada: no disponible de forma explícita; el modelo fp16 de ~600 MB cabe holgadamente en la memoria unificada de cualquier dispositivo Apple moderno.
- GPU de escritorio (A100, H100, RTX 4090): no aplica para el formato Core ML; el modelo base wav2vec2-large podría ejecutarse con PyTorch/ONNX, pero no se documentan requisitos.
- Opciones de despliegue: Core ML en iOS/macOS (formato nativo del repo); el modelo base está disponible en Hugging Face para otros runtimes, aunque esta ficha no documenta conversiones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~22 ms para 2 s de audio y ~101 ms para 12 s en iPhone 17 con GPU (medido por el autor en el modelo coreano de igual tamaño de red).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-large-lv60-spanish-phone-coreml (este) | no disponible (~600 MB fp16) | audio de 2-12 s a 16 kHz | paridad con ONNX fp16 en 594 clips; 22-101 ms en iPhone 17 | apache-2.0 | Hugging Face, formato Core ML |
| mouthful/wav2vec2-large-lv60-spanish-phone | no disponible | audio a 16 kHz | no disponible | no disponible | Hugging Face (modelo base) |
| wav2vec2-large-lv60 (original de Facebook) | ~317 M | audio a 16 kHz | no disponible en esta ficha | no disponible | Hugging Face |
| Modelo ONNX fp16 del mismo autor | no disponible | audio a 16 kHz | referencia de paridad (0 discrepancias) | no disponible | no disponible en el repo |

## Limitaciones y advertencias

- Modelo especializado en fonemas en español: no es un ASR de texto completo ni un modelo de propósito general; no debe esperarse transcripción ortográfica.
- La salida son logits CTC crudos: requieren decodificación y alineación posteriores; el `pad_token_id` de `config.json` es el token blank.
- Ejecutar en el Neural Engine degrada la precisión de los logits (~9 veces más que en GPU); usar `MLComputeUnitsCPUAndGPU`.
- Entradas restringidas a longitudes discretas (2, 4, 6, 8, 12 s) con padding enmascarado; clips fuera de esos tamaños requieren reempaquetado.
- No hay información sobre sesgos del modelo base ni sobre la composición de su dataset de entrenamiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de clasificación fonética en audio ruidoso o con acentos no representados en el ajuste.
- Licencia apache-2.0 en este repositorio; la licencia del modelo base no está confirmada en la información disponible, por lo que conviene verificarla antes de uso comercial.
- Repositorio con 11 descargas y 0 valoraciones: ecosistema mínimo, sin garantías de mantenimiento.
- No se documentan requisitos de hardware fuera de Apple ni formatos alternativos (GGUF, ONNX, etc.) en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/mouthfool/wav2vec2-large-lv60-spanish-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-spanish-phone
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la búsqueda web proporcionada.
