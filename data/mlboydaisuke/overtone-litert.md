# mlboydaisuke/overtone-LiteRT

## Resumen

Overtone LiteRT es una conversión a formato LiteRT/TFLite en float32 de los dos checkpoints (base y small) del modelo de audio Overtone, desarrollado originalmente por el usuario mrfakename. La conversión la firma mlboydaisuke y su propósito es ejecutar el modelo en dispositivos con LiteRT (incluidos móviles Android) sin depender de PyTorch.

Overtone resuelve un problema concreto de restauración de audio: reconstruir audio estéreo comprimido o limitado en banda hasta 48 kHz estéreo. Lo hace mediante un modelo de flow matching con dos pasos de inferencia, donde cada grafo LiteRT implementa la pasada forward aprendida del modelo, mientras que el resto del pipeline (STFT, los dos pasos de flow y la STFT inversa) se ejecuta en un host Python con NumPy y ai-edge-litert.

Es relevante porque demuestra una vía práctica de portar modelos de audio generativos a LiteRT con verificaciones numéricas estrictas frente al modelo PyTorch original, si bien todavía no es apto para audio en tiempo real y no cuenta con versión int8 operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (modelo de audio generativo) convertido a grafos LiteRT float32 |
| Parametros totales | No disponible (tamaño de fichero: 123.7 MB base, 75.3 MB small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa chunks de audio de 2.03 s por paso (2 forwards por chunk) |
| Tipos de cuantizacion | float32 únicamente; int8 falló la comprobación de precisión |
| Idiomas soportados | No aplica (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite/LiteRT (.tflite) + tabla Hann en .npy (hann.npy) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de modelos generativos de flujo continuo (flow matching) para audio. Overtone reconstruye audio estéreo de entrada comprimido o limitado en banda y lo mapea a un objetivo de 48 kHz estéreo mediante dos pasos de flow. En esta versión LiteRT, cada grafo `.tflite` contiene exclusivamente la pasada forward aprendida del modelo, con una única firma `serving_default`: recibe el estado actual y el espectro de entrada (`[1, 4, 1024, 255]` cada uno) más el tiempo escalar (`[1]`, 0 o 0.5), y devuelve el endpoint predicho (`[1, 4, 1024, 255]`), todo en float32.

La conversión se realizó con la herramienta `hf-to-litertlm` a partir del modelo `mrfakename/overtone` en la revisión `779a51098736`, en float32. Los pasos que rodean al grafo (STFT, los dos pasos de flow, STFT inversa) se ejecutan en el host Python usando NumPy y ai-edge-litert. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF/DPO.

## Capacidades

- Restauración de audio estéreo: reconstrucción de audio comprimido o limitado en banda a 48 kHz estéreo.
- Extensión de ancho de banda (bandwidth extension).
- Generación audio-a-audio (pipeline `audio-to-audio`).
- Procesamiento por chunks: cada chunk procesa 2.03 s de audio con dos forwards.
- Ejecución en CPU de dispositivos móviles (verificado en Pixel 8a).
- Reproducibilidad numérica verificada frente al modelo PyTorch original (diferencia máxima de forma de onda 2.1e-05).
- No soporta tool calling ni agentes: no es un modelo de lenguaje.
- No dispone de capacidades multilingües en el sentido textual (es un modelo de audio).

## Casos de uso

- Restauración de archivos musicales históricos: el modelo puede procesar grabaciones comprimidas o de baja frecuencia de muestreo y reconstruirlas a 48 kHz estéreo, adecuado por su foco específico en extensión de ancho de banda.
- Post-procesado de audio en dispositivos móviles: gracias a la versión LiteRT y a la verificación en Pixel 8a CPU, puede integrarse en apps Android que restauren clips ya grabados sin salir del dispositivo.
- Preprocesado en pipelines de producción de contenido: reconvertir material de archivo o entrevistas de baja calidad a 48 kHz estéreo antes de la edición, con procesamiento offline (no requiere tiempo real).
- Investigación en modelos generativos de audio: los grafos LiteRT permiten inspeccionar la pasada forward del modelo fuera de PyTorch y facilitar experimentos en entornos ligeros.
- Prototipado de extensión de ancho de banda en edge: al ejecutarse en CPU móvil con LiteRT, sirve como prueba de concepto de despliegue en hardware con recursos limitados.
- Recuperación de material de radio o podcast: aplicar restauración offline a episodios con compresión agresiva usando el checkpoint base o small según tolerancia de latencia/memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las verificaciones publicadas son numéricas, no perceptuales:

| Prueba | Base | Small | Límite |
|---|---:|---:|---:|
| Diferencia máxima vs. PyTorch (Linux CPU, 5 clips de 8 s) | 2.1e-05 | 1.8e-05 | 0.001 |
| Diferencia máxima vs. LiteRT Linux (Pixel 8a CPU, 8 forwards) | 9.7e-05 | 4.9e-05 | 0.001 |

El autor advierte explícitamente que estas comprobaciones no miden la calidad sonora del resultado.

## Requisitos de hardware

- VRAM/RAM: no se proporciona cifra concreta; los grafos pesan 123.7 MB (base) y 75.3 MB (small), más 8.3 KB para `hann.npy`.
- GPU: el autor recomienda explícitamente usar CPU; en Pixel 8a el acelerador GPU produjo valores erróneos en todos los forwards de ambos grafos.
- Compatibilidad consumer: verificado en Pixel 8a CPU (4 hilos, LiteRT 2.4.1) y en Linux CPU. No hay pruebas publicadas en RTX 4090, A100 ni H100.
- Despliegue: LiteRT/ai-edge-litert con host Python; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: "lejos de tiempo real"; cada chunk procesa 2.03 s de audio y ejecuta dos forwards. La velocidad sigue en ajuste según el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Overtone LiteRT (base) | No disponible (123.7 MB) | No aplica (chunks de 2.03 s) | TFLite float32 | Apache-2.0 | Hugging Face |
| Overtone LiteRT (small) | No disponible (75.3 MB) | No aplica (chunks de 2.03 s) | TFLite float32 | Apache-2.0 | Hugging Face |
| mrfakename/overtone (original) | No disponible | No disponible | PyTorch | Apache 2.0 (según card) | Hugging Face |

## Limitaciones y advertencias

- No es apto para audio en tiempo real: el procesamiento es offline por diseño.
- La versión int8 no es viable: falló la comprobación de precisión en ambos grafos.
- El acelerador GPU de LiteRT en Pixel 8a devuelve resultados incorrectos; debe usarse CPU.
- Las verificaciones son numéricas y no miden calidad perceptual; no hay evaluación auditiva publicada.
- El modelo es específico de audio; no tiene capacidades de texto ni multilingües.
- Licencia Apache-2.0: el repo original no incluye fichero LICENSE, y el texto completo se adjunta en esta conversión; conviene revisar el cumplimiento de atribución al derivar.
- La velocidad aún está en ajuste, por lo que el rendimiento en producción puede variar entre versiones.
- Sesgos específicos del modelo no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/overtone-LiteRT
- Modelo base: https://huggingface.co/mrfakename/overtone
- Herramienta de conversión: https://github.com/john-rocky/hf-to-litertlm
- Documentación de la conversión: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/overtone.md
