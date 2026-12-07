# kevinhermawan/whisper-base.en-CoreAI

## Resumen

Whisper base.en-CoreAI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper base.en de OpenAI al formato CoreAI de Apple, pensada para inferencia en dispositivo (on-device). El autor de la conversion es Kevin Hermawan, que parte del checkpoint original `openai/whisper-base.en` y lo descompone en cuatro artefactos `.aimodel` (features, encoder, decoder y un modelo auxiliar de tokens) para ejecutarlo en el stack CoreAI de Apple. El modelo resuelve la transcripcion de audio en ingles a texto sin depender de servicios en la nube.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue. Su interes esta en que demuestra como portar un Whisper de tamano base (alrededor de 74 millones de parametros) al formato nativo de Apple para ASR local, con precision float16 en encoder y decoder y float32 en el extractor de caracteristicas log-mel. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

Conviene subrayar que el modelo solo soporta ingles (`language: en`), que su licencia es MIT heredada de OpenAI y que no se han publicado resultados de benchmarks propios en la informacion disponible. Cualquier evaluacion de calidad debe remitirse al modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), descompuesto en modulos CoreAI separados (features, encoder, decoder) |
| Parametros totales | no disponible (el modelo base Whisper base.en ronda los 74 millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada (ventana fija de Whisper); longitud de secuencia de texto no disponible |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modulo de caracteristicas; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (formato CoreAI de Apple), mas `tokens.json` y `manifest.json` |
| Tamano del repositorio | 0,1 GB |
| Entrada de audio | 30 s, mono, 16 kHz |
| Salida del modulo features | caracteristicas log-mel en float16, calculadas en float32 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder entrenado por OpenAI para reconocimiento del habla con supervision debil a gran escala, tal como se describe en el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022). La variante `base.en` es la version monolingue en ingles de menor tamano de la familia base. El autor de esta conversion no aporta informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; esos detalles pertenecen al modelo original y no se reproducen en la model card.

La innovacion de este artefacto es puramente de despliegue. El pipeline se divide en tres modulos: `features.aimodel` convierte 30 segundos de audio mono a 16 kHz en caracteristicas log-mel; `encoder.aimodel` recibe esas caracteristicas y emite las claves y valores de atencion cruzada de cada capa del decoder; y `decoder.aimodel` recibe tokens y devuelve logits junto con las puntuaciones de atencion cruzada de las cabezas de alineamiento. El autor afirma que, sobre la grabacion de prueba `jfk.flac` de OpenAI, los tokens generados con decodificacion greedy coinciden con los de `generate` de Transformers, lo que sirve como validacion de equivalencia funcional.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre ventanas de 30 segundos a 16 kHz.
- Transcripcion de audio a texto con decodificacion greedy verificada frente a Transformers.
- Extraccion de caracteristicas log-mel integrada en el propio pipeline CoreAI.
- Exposicion de las puntuaciones de atencion cruzada de las cabezas de alineamiento, utiles para tareas de alineamiento temporal (timestamps).
- Ejecucion en dispositivo mediante el stack CoreAI de Apple, sin llamadas a red.
- Soporte de un unico idioma: ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion local de notas de voz en aplicaciones iOS o macOS: el modelo procesa fragmentos de hasta 30 segundos en el dispositivo, lo que evita enviar audio a servidores y simplifica el cumplimiento de privacidad.
- Subtitulado de reuniones o grabaciones en ingles: combinando el decoder con las puntuaciones de las cabezas de alineamiento se pueden derivar marcas temporales para generar subtitulos.
- Dictado por voz en editores de texto: la ventana de 30 segundos encaja con dictados cortos y la inferencia on-device reduce la latencia percibida.
- Preprocesado de audio en pipelines de analitica: transcripcion por lotes de clips cortos en ingles antes de indexarlos o clasificarlos.
- Asistentes conversacionales embebidos: como etapa ASR de un pipeline mayor que luego pase el texto a un LLM, siempre que el idioma sea ingles.
- Prototipado de funciones de accesibilidad: conversion de voz a texto en tiempo real para personas con dificultades motoras, ejecutandose localmente en hardware Apple.
- Evaluacion comparativa de despliegue: util como referencia para medir el rendimiento de CoreAI frente a otros runtimes (Core ML, llama.cpp, ONNX) con el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion mencionada es cualitativa: en `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers. No hay cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el modelo esta pensado para ejecucion en dispositivo con el stack CoreAI de Apple, no para GPUs NVIDIA.
- Memoria estimada: el repositorio pesa 0,1 GB y los pesos estan en float16, por lo que la huella en memoria es del orden de decenas o pocos cientos de megabytes, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponible; el formato `.aimodel` esta orientado a hardware Apple (chips de la serie M y A con soporte CoreAI), no a A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: si, en dispositivos Apple compatibles con CoreAI; no se documenta compatibilidad con GPUs de consumo de otras marcas.
- Opciones de despliegue: exclusivamente el runtime CoreAI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no soportan este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-base.en-CoreAI (este) | no disponible (base.en) | 30 s | Ingles | MIT | `.aimodel` (CoreAI) | Hugging Face, 0 descargas |
| openai/whisper-base.en | no disponible (base.en) | 30 s | Ingles | MIT | PyTorch / safetensors | Hugging Face, ampliamente usado |
| openai/whisper-small.en | mayor que base.en | 30 s | Ingles | MIT | PyTorch / safetensors | Hugging Face |
| whisper-base (multilingue) | no disponible (base) | 30 s | Multilingue | MIT | PyTorch / safetensors | Hugging Face |

La comparacion relevante es contra el checkpoint original de OpenAI: misma arquitectura y mismos pesos, distinto formato de despliegue. Las variantes `small.en` y multilingue ofrecen, respectivamente, mayor capacidad y cobertura de idiomas, a costa de mas computo. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no transcribe otros idiomas, a diferencia de la variante multilingue de Whisper.
- Ventana fija de 30 segundos: audios mas largos requieren segmentacion externa y concatenacion de resultados.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto plausible en tramos de silencio o ruido; no se documentan mitigaciones especificas en esta conversion.
- Sesgos: heredados del entrenamiento de Whisper (datos de supervision debil de internet), con posible peor rendimiento en acentos, dialectos o audio con ruido no representados; no se detallan en la model card.
- Calidad: no hay cifras de WER publicadas para esta conversion; la unica validacion es la coincidencia de tokens en un unico archivo de prueba.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI incluido en `LICENSE`.
- Dependencia de plataforma: el formato `.aimodel` ata el uso al runtime CoreAI de Apple; no es portable a otros entornos sin reconversion.
- Madurez: repositorio sin descargas ni likes, creado y actualizado el mismo dia; no hay evidencia de uso en produccion.
- El autor declara no estar afiliado, respaldado ni patrocinado por Apple ni por OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-base.en-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
