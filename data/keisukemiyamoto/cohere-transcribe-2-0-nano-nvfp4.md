# KeisukeMiyamoto/cohere-transcribe-2.0-nano-NVFP4

## Resumen

`cohere-transcribe-2.0-nano-NVFP4` es una conversión cuantizada en NVFP4 del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollada por KeisukeMiyamoto para su librería `cohere-transcribe-trt`. El modelo base pertenece a Cohere Labs y se distribuye bajo licencia Apache 2.0; esta versión mantiene esa misma licencia y modifica únicamente el checkpoint, cuantizando 220 proyecciones lineales TensorRT del encoder y del decoder, incluidas las proyecciones agrupadas.

La cuantización emplea pesos FP4 E2M1 empaquetados con escalas de bloque FP8 E4M3 (bloque de 16) y una escala de tensor en FP16. Las activaciones se cuantizan dinámicamente a NVFP4 en tiempo de ejecución mediante escalas de tensor calibradas sobre 192 clips de desarrollo de FLEURS en árabe, inglés, español, japonés, coreano y mandarín. El resultado es un checkpoint de unos 0,3 GB con 279.514.238 parámetros de pesos completos según los metadatos del Hub, pensado para ejecutarse en GPUs NVIDIA Blackwell con TensorRT 11.5.

Su relevancia radica en que permite desplegar un modelo ASR de Cohere Labs en hardware Blackwell con un formato de precisión extremadamente baja (4 bits) sin reentrenar el modelo, manteniendo las capas sensibles (convoluciones, normalizaciones, embeddings de búsqueda de tokens y cabezas de alineamiento) en sus tensores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (arquitectura `cohere_asr_v2`), con proyecciones lineales cuantizadas a NVFP4 |
| Parametros totales | 279.514.238 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4: pesos FP4 E2M1 empaquetados, escalas de bloque FP8 E4M3 (bloque 16), escala de tensor FP16; activaciones cuantizadas dinámicamente a NVFP4 con escalas calibradas |
| Idiomas soportados | No disponibles en la model card; la calibración cubre árabe, inglés, español, japonés, coreano y mandarín |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `cohere-transcribe-trt-nvfp4-v1`), ejecutable con TensorRT 11.5 |

## Arquitectura y entrenamiento

El modelo base `cohere-transcribe-2.0-nano` es un sistema ASR con arquitectura `cohere_asr_v2`, formado por un encoder y un decoder con proyecciones lineales. Esta versión cuantizada no reentrena el modelo: parte del checkpoint de Cohere Labs (revisión `bb5db01cc62986c11ea68c7e141ca95a262cc35b`) y sustituye 220 proyecciones lineales TensorRT del encoder y del decoder por tensores NVFP4 empaquetados, incluyendo proyecciones agrupadas.

Los grupos de proyección almacenan los tensores `packed`, `scales`, `weight_scale`, `activation_scale` y `widths` bajo el prefijo `nvfp4.<nombre de la primera proyección>.*`. Las convoluciones, normalizaciones, embeddings usados para la búsqueda de tokens y las cabezas de alineamiento conservan los tensores del checkpoint original. Las escalas de activación se calibraron con 192 clips de desarrollo de FLEURS en seis idiomas (árabe, inglés, español, japonés, coreano y mandarín). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante la tarea `automatic-speech-recognition`.
- Detección automática de idioma en la transcripción, mediante el parámetro `language="auto"` de la API de cliente.
- Soporte multilingüe parcial: la calibración de activaciones cubre árabe, inglés, español, japonés, coreano y mandarín, aunque la model card no declara una lista oficial de idiomas soportados.
- Ejecución acelerada en GPUs NVIDIA Blackwell mediante motores TensorRT construidos localmente en el primer uso.
- Checkpoint portable entre GPUs Blackwell soportadas; la librería compila el motor específico para la GPU en la que se ejecuta.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede convertir audio en texto con detección automática de idioma (`language="auto"`), lo que resulta adecuado para entornos con participantes de distintos idiomas.
- Subtitulado y transcripción de contenido audiovisual: al ejecutarse sobre TensorRT en GPUs Blackwell con pesos de 4 bits, permite procesar lotes de audio con un consumo de memoria reducido.
- Sistemas de atención al cliente con transcripción en tiempo real: la cuantización NVFP4 reduce el coste de inferencia en servidores Blackwell, facilitando el despliegue de transcripción en pipelines de voz.
- Archivo y búsqueda de grabaciones: transcripción masiva de audio histórico en los seis idiomas cubiertos por la calibración (árabe, inglés, español, japonés, coreano y mandarín) para indexación posterior.
- Integración en aplicaciones de dictado o notas de voz: el cliente `CohereTranscribe2Client` expone una API sencilla (`audio.transcriptions.create`) que facilita la integración en aplicaciones de escritorio o móvil con backend Blackwell.
- Evaluación e investigación en ASR de baja precisión: sirve como referencia para estudiar el impacto de NVFP4 en calidad de transcripción frente al modelo base en FP16/BF16.
- Despliegue en entornos con restricciones de memoria: el checkpoint de 0,3 GB permite cargar el modelo en GPUs con poca VRAM dentro de la familia Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el motor TensorRT se compila para la GPU local en el primer uso).
- TensorRT 11.5 requerido.
- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 0,3 GB en disco, pero el motor TensorRT y las activaciones requieren memoria adicional no cuantificada en la model card.
- No cabe en GPUs consumer no Blackwell (por ejemplo, RTX 4090); no se documenta compatibilidad con otras arquitecturas.
- Opciones de despliegue: librería `cohere-transcribe-trt` con TensorRT; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| `KeisukeMiyamoto/cohere-transcribe-2.0-nano-NVFP4` | 279.514.238 | No disponible | NVFP4 (TensorRT) | Apache 2.0 | NVIDIA Blackwell + TensorRT 11.5 |
| `CohereLabs/cohere-transcribe-2.0-nano` (modelo base) | No disponible | No disponible | Pesos originales (sin cuantizar) | Apache 2.0 | No disponible |
| Otras alternativas ASR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell y TensorRT 11.5; no es ejecutable en GPUs anteriores ni en CPU.
- La cuantización NVFP4 introduce pérdida de precisión potencial frente al modelo base; no se publican métricas de calidad (WER) que cuantifiquen el impacto.
- Las escalas de activación se calibraron con 192 clips de FLEURS en seis idiomas; el comportamiento en otros idiomas o dominios acústicos distintos no está documentado.
- La model card no declara una lista oficial de idiomas soportados ni la longitud de contexto del modelo.
- Riesgo de alucinación en transcripciones con audio ruidoso o de baja calidad; no se documentan mecanismos de mitigación.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta conversión son proyectos independientes; conviene verificar la atribución a Cohere Labs.
- El formato de checkpoint (`cohere-transcribe-trt-nvfp4-v1`) es específico de la librería `cohere-transcribe-trt`, lo que limita la portabilidad a otros frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/KeisukeMiyamoto/cohere-transcribe-2.0-nano-NVFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/bb5db01cc62986c11ea68c7e141ca95a262cc35b
- Repositorio de la librería: https://github.com/KeisukeMiyamoto1324/cohere-transcribe-trt
