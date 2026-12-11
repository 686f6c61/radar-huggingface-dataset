# litert-community/Nemotron-H-4B-Instruct-128K

## Resumen

Nemotron-H-4B-Instruct-128K es un modelo de lenguaje de 4.000 millones de parámetros desarrollado originalmente por NVIDIA, distribuido bajo la licencia NVIDIA Internal Scientific Research and Development Model License. El repositorio analizado, publicado por la comunidad litert-community, contiene una conversión del modelo al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivos móviles y edge mediante el runtime LiteRT-LM de Google, sucesor de TensorFlow Lite. Es relevante porque representa uno de los primeros Nemotron-H convertidos a LiteRT y demuestra la viabilidad de arquitecturas híbridas Mamba2 en hardware de consumo.

La arquitectura es un transformer híbrido de tres tipos de capa: 24 capas Mamba2 de escaneo selectivo, 24 capas MLP convencionales y 4 capas de atención con grouped-query attention, sumando 52 capas. Esta combinación mantiene el estado recurrente de tamaño constante en las capas Mamba2 y solo requiere caché KV en las 4 capas de atención, lo que hace que el consumo de memoria crezca muy poco con la longitud de contexto, hasta la ventana declarada de 128.000 tokens.

Un dato crítico: el archivo convertido `Nemotron-H-4B-Instruct-128K_int8.litertlm` fue retirado del repositorio el 15 de octubre de 2026 por restricciones de licencia. La sección 3 de la licencia de NVIDIA no permite distribuir el modelo ni modelos derivados, y la conversión se realizó cuando el repositorio original ya portaba esa licencia. Por tanto, el artefacto no está disponible actualmente para descarga desde este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas Mamba2 (selective scan) + 24 capas MLP + 4 capas de atención GQA (52 capas totales) |
| Parámetros totales | 4.000 millones (aproximado, según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (ventana declarada); presupuesto KV de 4.096 tokens en las capas de atención de la conversión LiteRT |
| Tipos de cuantización | int8 dinámica en capas lineales y embedding; convoluciones y escaneo en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Internal Scientific Research and Development Model License |
| Formato de pesos | `.litertlm` (LiteRT-LM); pesos originales del modelo base no disponibles en este repositorio |

## Arquitectura y entrenamiento

El modelo base Nemotron-H-4B-Instruct-128K emplea una arquitectura híbrida que combina capas Mamba2 de escaneo selectivo con capas MLP y un pequeño número de capas de atención. En la conversión a LiteRT-LM, las 24 capas Mamba2 mantienen un estado recurrente de convolución y SSM de tamaño constante, las 24 capas MLP no mantienen estado alguno y solo las 4 capas de atención conservan caché KV, con un presupuesto de 4.096 tokens. El resultado es que la memoria de inferencia permanece prácticamente plana respecto a la longitud de contexto, una ventaja sustancial para despliegue en dispositivos con memoria limitada.

La conversión se realizó con `litert_torch.convert` (anteriormente `ai-edge-torch`) y el runtime LiteRT-LM, requiriendo versión 0.15 o superior. La verificación de correctitud reportada incluye paridad de logits frente al modelo PyTorch original con una diferencia máxima de 5,8e-05 y correlación de 1.000000 en 8 posiciones de decodificación, con top-1 y top-5 idénticos en cada posición. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia de Nemotron-H.
- Razonamiento multi-turno y respuesta a preguntas factuales y aritméticas (verificado en pruebas de sanidad con 8/8 aciertos en CPU y GPU).
- Soporte de tool calling, evidenciado por la emisión de marcado `<TOOLCALL>[]</TOOLCALL>` en las pruebas del runtime.
- Inferencia en GPU y CPU con respuestas idénticas entre backends en la sonda compuesta (7/8 clases).
- Ejecución completamente delegada en GPU en dispositivos móviles (probado en iPhone 17 Pro con Metal).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos móviles: el modelo cabe en un archivo de 4,81 GB y se ejecuta en GPU móvil (iPhone 17 Pro con Metal), lo que permite asistentes locales sin conexión con respuestas de baja latencia.
- Aplicaciones Android de procesamiento de lenguaje natural: mediante el runtime LiteRT (`com.google.ai.edge.litert:litert`), se puede integrar generación de texto en apps nativas con delegación GPU.
- Respuesta a preguntas factuales y aritmética básica en el dispositivo: las pruebas de sanidad confirman respuestas correctas a preguntas como capitales y multiplicaciones, adecuado para asistentes de productividad offline.
- Agentes con tool calling en edge: el modelo emite marcado de llamada a herramientas, lo que permite integrarlo en flujos de agente locales que invoquen APIs del dispositivo o servicios externos.
- Procesamiento de documentos con contexto largo: la ventana de 128.000 tokens del modelo base y el estado recurrente de tamaño constante permiten manejar entradas extensas con consumo de memoria casi plano, útil para resumen o extracción en local.
- Prototipado e investigación en arquitecturas híbridas: sirve como referencia para evaluar el rendimiento de Mamba2 frente a atención pura en hardware de consumo, con métricas de prefill y decodificación publicadas.
- Despliegue en entornos con restricciones de memoria: la combinación de estado constante en Mamba2 y solo 4 capas con KV lo hace adecuado para dispositivos con RAM limitada donde un transformer denso equivalente no cabría.

## Benchmarks y rendimiento

Rendimiento medido con `litert-lm benchmark` (litert-lm 0.16.0) en Apple M4 Max, con `-p 256 -d 256 --runs 3 --cache no`:

| Backend | Prefill (256 tokens) | Decodificación | TTFT |
|---|---|---|---|
| GPU | 724 tok/s | 75,0 tok/s | 0,37 s |
| CPU | 99 tok/s | 20,1 tok/s | 2,63 s |

Pruebas de correctitud reportadas:

| Prueba | Resultado |
|---|---|
| Paridad de logits vs PyTorch (8 posiciones) | max\|diff\| 5,8e-05, correlación 1.000000, top-1 y top-5 idénticos |
| Sanidad de 8 preguntas en CPU | 8/8 |
| Sanidad de 8 preguntas en GPU | 8/8 |
| Sonda compuesta en iPhone 17 Pro (Metal) | 7/8 clases, con un fallo aritmético idéntico en ambos backends |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo int8 ocupa 4,81 GB (4.806.777.392 bytes); se requiere al menos esa cantidad de memoria más overhead del runtime.
- GPU recomendadas: Apple M4 Max (medido), iPhone 17 Pro con Metal (medido), Galaxy S26 (referencia de paridad del runtime). Para servidor, no disponible.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB de VRAM o más; el archivo de 4,81 GB cabe en tarjetas tipo RTX 3060 (12 GB) o superiores, aunque no se han publicado mediciones en estas.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm run`), con backends CPU y GPU; requiere litert-lm ≥ 0.15.
- Latencia y throughput: prefill de 724 tok/s y decodificación de 75 tok/s en GPU (M4 Max); 99 tok/s y 20,1 tok/s en CPU; TTFT de 0,37 s en GPU y 2,63 s en CPU.
- Nota de estabilidad: en litert-lm 0.18.0, reutilizar un Engine para una segunda conversación reutiliza estado recurrente de la conversación anterior; se recomienda crear un Engine nuevo por conversación. Existe un fix en LiteRT-LM main desde el 3 de noviembre de 2026 (commit e1f86b05) no incluido aún en release (v0.19.1 no lo incorpora).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-H-4B-Instruct-128K (LiteRT) | ~4B | 128K (4.096 KV en conversión) | Híbrida Mamba2 + MLP + GQA | NVIDIA Internal Scientific Research and Development Model License | Artefacto retirado del repositorio el 2026-10-15 |
| Nemotron-H-4B-Instruct-128K (original) | ~4B | 128K | Híbrida Mamba2 + MLP + GQA | NVIDIA Internal Scientific Research and Development Model License | Disponible en nvidia/Nemotron-H-4B-Instruct-128K |
| Alternativas de ~4B en edge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- El artefacto convertido fue retirado el 15 de octubre de 2026 por incompatibilidad con la sección 3 de la licencia de NVIDIA, que prohíbe distribuir el modelo o modelos derivados. No está disponible para descarga.
- La licencia NVIDIA Internal Scientific Research and Development Model License restringe el uso comercial y la redistribución; debe revisarse antes de cualquier despliegue en producción.
- La model card originalmente indicaba la NVIDIA Open Model License, lo que constituye un error corregido; la licencia aplicable es la Internal Scientific Research and Development.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; las pruebas de sanidad son limitadas (8 preguntas).
- Limitación de contexto en la conversión: aunque el modelo base declara 128K, la conversión LiteRT usa un presupuesto KV de 4.096 tokens en las 4 capas de atención, lo que puede limitar el contexto efectivo.
- Bug de estado recurrente en litert-lm 0.18.0: reutilizar un Engine entre conversaciones mezcla estado; requiere crear un Engine por conversación hasta que se publique un release con el fix.
- En la sonda compuesta se observó un fallo aritmético idéntico en CPU y GPU, atribuido a la cuantización int8, no a un bug del backend.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Sin datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Nemotron-H-4B-Instruct-128K
- Modelo base: https://huggingface.co/nvidia/Nemotron-H-4B-Instruct-128K
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-internal-scientific-research-and-development-model-license/
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue de estado recurrente: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit del fix: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Benchmark de paridad en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
