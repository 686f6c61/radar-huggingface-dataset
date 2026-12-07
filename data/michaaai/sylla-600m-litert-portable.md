# MichaaAI/sylla-600m-litert-portable

## Resumen

Sylla 600M LiteRT Portable es una exportación del modelo Sylla 600M v1, un sistema de alineamiento de letras y reconocimiento automático del habla desarrollado por radiant-lyrics y portado a LiteRT (antes TensorFlow Lite) por el usuario MichaaAI. El modelo original se ha dividido en cuatro grafos secuenciales que se ejecutan en cadena sobre CPU, con el objetivo de ofrecer inferencia portátil sin dependencia de un runtime de PyTorch.

La arquitectura subyacente es un modelo acústico tipo CTC de aproximadamente 600 millones de parámetros que procesa ventanas de 599 frames con 160 características por frame y produce logits CTC de 599 × 921 (vocabulario de 921 símbolos). La exportación aplica cuantización dinámica INT8 a los pesos, reduciendo el tamaño del repositorio a 0,6 GB y permitiendo su despliegue en entornos con recursos limitados.

Su relevancia radica en que demuestra un patrón de despliegue de modelos ASR de tamaño medio en dispositivos sin GPU, algo poco habitual en modelos de esta escala. No obstante, la validación publicada es muy limitada: solo se reporta una comparación sobre una única ventana de audio real, con un 96,66 % de coincidencia top-1 frente a la referencia FP32 en TFLite, lo que no constituye una evaluación de precisión sobre corpus amplios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico CTC (transformer) exportado como cuatro grafos LiteRT secuenciales |
| Parametros totales | Aproximadamente 600 M (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 599 frames de audio, 160 características por frame |
| Tipos de cuantizacion | INT8 dinámica en pesos; entradas y salidas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | LiteRT (TFLite), cuatro ficheros de grafo; vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

El modelo base Sylla 600M v1 es un sistema de alineamiento de letras y ASR con salida CTC sobre un vocabulario de 921 tokens. La exportación a LiteRT conserva la indexación de posiciones relativas dentro de los propios grafos, de modo que no se necesita una matriz de posiciones separada en tiempo de inferencia. Los cuatro grafos se encadenan de forma secuencial: la parte 0 consume la ventana de entrada (599 × 160) y las partes 1 a 3 consumen la activación 599 × 1.024 de la etapa anterior; la parte 3 emite los logits CTC 599 × 921 en el orden del vocabulario.

La model card no proporciona información sobre el corpus de entrenamiento del modelo original, el número de tokens de audio procesados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La única innovación documentada en esta exportación es la fusión de conversiones de pesos constantes y la cuantización dinámica INT8, orientadas a reducir el coste computacional en CPU.

## Capacidades

- Reconocimiento automático del habla con salida CTC a nivel de frame.
- Alineamiento de letras con audio (lyrics alignment), que es la tarea declarada en las etiquetas del modelo.
- Procesamiento de ventanas fijas de 599 frames, pensado para audio segmentado.
- Inferencia exclusivamente en CPU mediante el runtime LiteRT.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio más allá del ASR) ni modo de razonamiento explícito.
- Cobertura multilingüe no disponible en la información proporcionada.

## Casos de uso

- Alineamiento de letras en reproductores musicales: el modelo puede generar marcas temporales a nivel de frame para sincronizar letras con audio, aprovechando la salida CTC de 599 frames por ventana.
- Subtitulado automático en dispositivos sin GPU: al ejecutarse en LiteRT sobre CPU, puede integrarse en aplicaciones de escritorio o móviles que necesiten transcripción sin acelerador dedicado.
- Preprocesado de audio en pipelines de karaoke o visualización musical: la alineación frame a frame permite resaltar la sílaba o palabra activa en tiempo real.
- Transcripción por lotes en servidores modestos: el tamaño de 0,6 GB y la cuantización INT8 permiten ejecutar varias instancias en CPU sin agotar memoria.
- Investigación en alineamiento de letras: sirve como referencia reproducible para comparar exportaciones LiteRT frente a FP32 en tareas de alineación.
- Despliegue embebido en sistemas con restricciones de memoria: la división en cuatro grafos facilita la carga escalonada de pesos y reduce el pico de memoria frente a un único grafo monolítico.

## Benchmarks y rendimiento

La única métrica publicada es la comparación entre la cadena LiteRT de cuatro partes y la referencia FP32 en TFLite sobre una ventana de audio real:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 frente a referencia FP32 (una ventana) | 96,66 % |
| Salidas finitas en la cadena de cuatro partes | Sí |
| Evaluación sobre corpus amplio de letras | No realizada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU.
- Memoria RAM estimada: en torno a 0,6 GB de pesos más las activaciones intermedias de 599 × 1.024 por etapa; se recomienda al menos 2 GB de RAM libre.
- GPU recomendadas: no aplica para esta exportación; el runtime objetivo es LiteRT en CPU.
- Cabe en cualquier equipo de consumo actual, incluidos portátiles y dispositivos embebidos con suficiente RAM.
- Opciones de despliegue: runtime LiteRT (TFLite) en Python, C++ o Android; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sylla 600M LiteRT Portable | ~600 M | Ventana fija de 599 frames | ASR y alineamiento de letras | GPL-3.0 | Hugging Face (LiteRT) |
| Sylla 600M v1 (original) | ~600 M | No disponible | ASR y alineamiento de letras | No disponible en esta ficha | Hugging Face (checkpoint original) |
| Whisper (variantes pequeñas/medianas) | 39 M – 769 M | 30 s de audio | ASR multilingüe | MIT | Hugging Face, múltiples runtimes |
| Wav2Vec 2.0 Base | ~95 M | Variable | ASR | MIT / Apache-2.0 según variante | Hugging Face |

La comparación con Whisper y Wav2Vec 2.0 es orientativa: no se dispone de métricas de WER de Sylla que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- La validación publicada se limita a una única ventana de audio; no hay evidencia de precisión sobre corpus amplios de letras o habla.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial en productos propietarios requiere revisión legal y, en general, la distribución del código derivado bajo la misma licencia.
- No se documentan los idiomas soportados, lo que impide garantizar cobertura multilingüe.
- La ventana de entrada es fija (599 frames), por lo que el audio debe segmentarse externamente; no hay gestión de contexto largo.
- Riesgo de alucinación y errores de alineación inherente a los modelos CTC, especialmente en pasajes con música, ruido o voces superpuestas.
- No se documentan sesgos demográficos, acentos o variedades dialectales del modelo original.
- El repositorio no presenta descargas ni validación comunitaria, por lo que la fiabilidad del artefacto no está contrastada por terceros.
- La cuantización INT8 dinámica puede degradar la precisión frente a FP32 en condiciones distintas a la ventana evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaaAI/sylla-600m-litert-portable
- Checkpoint original Sylla 600M v1: https://huggingface.co/radiant-lyrics/sylla-600m-v1/tree/0a228acf0c1351ad0e2734604ee921d497d861e8
- Modelo base en Hugging Face: https://huggingface.co/radiant-lyrics/sylla-600m-v1
