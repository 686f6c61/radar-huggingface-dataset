# Healthykid/scnet-small-onnx

## Resumen

SCNet Small (ONNX) es una exportación a formato ONNX del modelo SCNet Small, una red de separación de fuentes musicales (music source separation) que divide una canción en cuatro pistas o stems: batería, bajo, otros instrumentos y voz. El modelo original, SCNet (Sparse Compression Network), fue publicado en ICASSP 2024 por Weinan Tong, Jiaxu Zhu, Jun Chen, Shiyin Kang, Tao Jiang, Yang Li, Zhiyong Wu y Helen Meng, con código oficial en el repositorio starrytong/SCNet bajo licencia MIT. Los pesos provienen del checkpoint `scnet_checkpoint_musdb18.ckpt` distribuido en ZFTurbo/Music-Source-Separation-Training v1.0.6, entrenado sobre MUSDB18.

Este repositorio, publicado por el usuario Healthykid, no modifica los pesos: solo cambia el formato. El grafo ONNX (opset 17) almacena los pesos en float16 y los convierte a float32 al cargar la sesión, con una diferencia de 0.00 dB SDR respecto al checkpoint PyTorch original según las pruebas del autor. El objetivo es ejecutar la separación en el navegador (ONNX Runtime Web con WebGPU o WASM) y en dispositivos locales, sin necesidad de PyTorch ni de GPU dedicada.

El modelo tiene aproximadamente 22,97 MB en su variante principal (`scnet_small_T476_f16w.onnx`) y se distribuye junto a un paquete específico para WebGPU de 38,18 MB que divide la red en 13 grafos ONNX para ejecutar las recurrencias LSTM como compute shaders independientes. Es relevante porque demuestra que un modelo de separación de fuentes de calidad competitiva (SDR medio de 9,03 en MUSDB18-HQ) puede desplegarse íntegramente en el cliente, sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet (Sparse Compression Network), red neuronal con compresión dispersa y capas LSTM recurrentes |
| Parametros totales | No disponible (el grafo ONNX pesa 22.970.286 bytes en float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa fragmentos de audio de 485.100 muestras (aproximadamente 11 segundos a 44,1 kHz) |
| Tipos de cuantizacion | Pesos en float16 en el grafo, convertidos a float32 al cargar; entrada y salida en float32 |
| Idiomas soportados | No aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), más un paquete binario propio para WebGPU |

## Arquitectura y entrenamiento

SCNet (Sparse Compression Network) es una arquitectura diseñada específicamente para separación de fuentes musicales. El grafo ONNX mapea un espectrograma a otro espectrograma: la STFT y la ISTFT se ejecutan fuera del grafo, siguiendo el código de referencia (n_fft 4096, hop 1024, estéreo a 44,1 kHz, fragmentos de 485.100 muestras). La entrada `spec` tiene forma `[1, 4, 2049, 476]` con los canales ordenados como `[L re, L im, R re, R im]`, y la salida `out` tiene forma `[1, 16, 2049, 476]` ordenada como `[drums, bass, other, vocals] x [L, R] x [re, im]`. La red incluye 12 capas LSTM recurrentes, que en el paquete WebGPU se separan en grafos independientes para ejecutar cada recurrencia como un compute shader.

Los pesos son los del checkpoint `scnet_checkpoint_musdb18.ckpt` de ZFTurbo/Music-Source-Separation-Training v1.0.6, entrenado sobre el conjunto MUSDB18. No se dispone de información detallada sobre el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de refinamiento posteriores (RLHF/DPO no aplican a este tipo de modelo). La innovación técnica destacable de esta exportación es la conversión a float16 con recuperación a float32 en carga, que reduce el tamaño del repositorio a 0,1 GB manteniendo una coincidencia de 0.00 dB SDR con el checkpoint original, y el paquete WebGPU que permite ejecutar las recurrencias LSTM en el navegador con una diferencia máxima de 4,4e-6 respecto al grafo principal.

## Capacidades

- Separación de audio en cuatro stems: batería, bajo, otros instrumentos y voz.
- Procesamiento de audio estéreo a 44,1 kHz con ventanas de 485.100 muestras (aproximadamente 11 segundos).
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU o WASM.
- Ejecución en dispositivo local mediante ONNX Runtime (sin dependencia de PyTorch).
- Procesamiento por lotes de fragmentos de audio (la forma de entrada incluye dimensión de batch de 1).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada como texto ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode).

## Casos de uso

- **Aplicación web de karaoke o eliminación de voz en el navegador**: el modelo puede ejecutarse íntegramente en el cliente con ONNX Runtime Web (WebGPU o WASM), separando la voz del resto de instrumentos sin enviar el audio a un servidor, lo que reduce la latencia y protege la privacidad del usuario.
- **Edición de audio en DAWs basadas en navegador**: integración en herramientas de producción musical web para extraer stems de una mezcla y permitir al usuario ajustar niveles, aplicar efectos o reordenar pistas sin necesidad de software de escritorio.
- **Generación de pistas de acompañamiento para práctica instrumental**: un músico puede cargar una canción y obtener la pista de bajo o batería aislada para practicar sobre ella, con procesamiento local en el dispositivo.
- **Preprocesamiento en pipelines de análisis musical**: extracción de stems como paso previo a tareas de transcripción, detección de acordes o análisis de estructura, ejecutándose en el mismo dispositivo donde se realiza el análisis posterior.
- **Aplicaciones móviles o de escritorio con ONNX Runtime**: despliegue en dispositivos con recursos limitados gracias al tamaño reducido del grafo (22,97 MB) y a la conversión float16, sin requerir GPU dedicada.
- **Prototipado rápido de investigaciones en separación de fuentes**: uso del grafo ONNX como referencia reproducible para comparar resultados con el checkpoint PyTorch original, ya que los autores reportan coincidencia de 0.00 dB SDR.
- **Servicios de remezcla o mashup en tiempo real**: separación de stems en el cliente para permitir al usuario combinar pistas de distintas canciones sin subir archivos a un servidor.

## Benchmarks y rendimiento

Los únicos datos de benchmarks disponibles provienen de la model card, que cita los resultados reportados en ZFTurbo/Music-Source-Separation-Training sobre el conjunto de test MUSDB18-HQ:

| Metrica | Valor |
|---|---|
| SDR medio | 9,03 |
| SDR bajo (bass) | 8,89 |
| SDR batería (drums) | 10,44 |
| SDR voz (vocals) | 9,90 |
| SDR otros (other) | 6,89 |

No se han publicado en la información disponible resultados comparativos con otros modelos de separación de fuentes (por ejemplo, Demucs, Spleeter o Open-Unmix), ni latencias o throughput medidos en hardware concreto.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; el grafo pesa 22,97 MB en float16 y se carga en float32, por lo que el uso de memoria es reducido (del orden de decenas de MB, sin contar buffers de activación).
- **GPU recomendadas**: no se especifican modelos concretos. El paquete WebGPU está diseñado para ejecutarse en navegadores con soporte de WebGPU (Chrome, Edge, etc.) sobre GPUs integradas o dedicadas.
- **Compatibilidad con GPU de consumo**: sí, el tamaño reducido del modelo permite ejecutarlo en GPUs de consumo e incluso en GPUs integradas mediante WebGPU o WASM.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, etc.), ONNX Runtime Web (WebGPU o WASM). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos de separación de fuentes musicales (como Demucs, Spleeter, Open-Unmix o HTDemucs). La model card solo cita los resultados del propio SCNet Small en MUSDB18-HQ. Por tanto, la comparativa con alternativas no está disponible.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos; al estar entrenado sobre MUSDB18, el rendimiento puede degradarse en géneros musicales poco representados en ese dataset.
- **Riesgo de alucinación**: no aplica en el sentido habitual de modelos de lenguaje, pero la separación puede introducir artefactos o bleed entre stems en pasajes complejos.
- **Limitaciones de contexto o idioma**: el modelo procesa fragmentos de 485.100 muestras (aproximadamente 11 segundos a 44,1 kHz); canciones más largas requieren segmentación y concatenación externa, lo que puede introducir discontinuidades en las fronteras.
- **Restricciones de licencia**: licencia MIT, que permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright. Tanto el código oficial (starrytong/SCNet) como los pesos (ZFTurbo/Music-Source-Separation-Training) son MIT.
- **Caveats para producción**: la STFT y la ISTFT deben implementarse fuera del grafo ONNX siguiendo los parámetros exactos (n_fft 4096, hop 1024, 44,1 kHz estéreo); cualquier desviación en el orden de canales o en el formato de entrada/salida produce resultados incorrectos. El paquete WebGPU tiene un formato binario propio (cabecera u32 con longitud, JSON de metadatos y partes) que requiere un cargador específico. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Healthykid/scnet-small-onnx
- Paper SCNet (arXiv:2401.13276): https://arxiv.org/abs/2401.13276
- Código oficial SCNet: https://github.com/starrytong/SCNet
- Repositorio de entrenamiento y pesos (ZFTurbo): https://github.com/ZFTurbo/Music-Source-Separation-Training
