# lllzt/irodori-tts-v41-hexagon-v75

## Resumen

Irodori-TTS v4.1-Small — Hexagon V75 QNN Binaries es un paquete de binarios precompilados para Qualcomm QNN HTP del modelo de síntesis de voz Irodori-TTS v4.1-Small, orientado específicamente a Snapdragon 8 Gen 3 (SM8650, arquitectura DSP `v75`) con QAIRT `2.53.0.261127`. Lo publica el usuario `lllzt` en Hugging Face bajo licencia MIT, con el modelo original atribuido a Aratako.

El paquete resuelve un problema muy concreto: ejecutar un pipeline completo de text-to-speech (frontend de texto, predictor de duración, DiT de difusión y decodificador de waveform DACVAE) sobre la NPU Hexagon de un SoC móvil, sin necesidad de compilar los grafos QNN en el dispositivo. Incluye pesos en FP16 y W8A16 ya convertidos al formato de contexto QNN, junto con checksums SHA-256 para verificar integridad.

Es relevante porque demuestra la viabilidad de TTS neuronal de calidad en hardware móvil de consumo con un presupuesto de disco de 1,41 GB y un consumo de RAM de aproximadamente 2,09 GB, con un RTF medio de 0,418 (es decir, síntesis más rápida que tiempo real en el dispositivo objetivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS: frontend ModernBERT (encoder de texto) + predictor de duración + DiT (Diffusion Transformer) con weight-sharing en 3 buckets + decodificador DACVAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | FP16 (frontend, proyecciones, DiT, predictor de duración) y W8A16 (decodificador DACVAE T=20) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | MIT |
| Formato de pesos | Binarios QNN HTP context (`.bin`), más `modernbert_tokenizer.json`, `modernbert_tok_emb_fp16.npy` y `frontend_aux_consts.npz` |

## Arquitectura y entrenamiento

El pipeline se compone de varias etapas encadenadas. El frontend de texto usa un encoder ModernBERT en FP16 (`modernbert_s64_fp16_v75.bin`) junto con proyecciones de texto y de caption (`text_proj_s64_fp16_v75.bin`, `cap_proj_s32_fp16_v75.bin`) y un predictor de duración (`duration_pred_s64_fp16_v75.bin`). La generación acústica corre a cargo de un Diffusion Transformer con weight-sharing en tres buckets de tamaño (`s112`, `s160`, `s256`) y `S_SPK=16` para embeddings de hablante, con dos variantes de contexto (`dit_rf_ctx_kv_s16_fp16_v75.bin` y `dit_rf_ws_v3_s16_fp16_v75.bin`). El waveform final se sintetiza con un decodificador DACVAE cuantizado en W8A16 con T=20 pasos (`dacvae_dec_t20_w8a16_v75.bin`).

La inferencia emplea 14 pasos de Sway con Alternating CFG, lo que produce un RTF medio de 0,418 en el dispositivo objetivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación algorítmica del muestreo "Sway" más allá de su nombre y del número de pasos. Los embeddings de hablante no vienen incluidos: el usuario debe aportar su propio `.speaker.safetensors`, `.npz` o `.pt` en tiempo de inferencia.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto y un embedding de hablante externo.
- Control de duración mediante predictor de duración dedicado.
- Condicionamiento por caption (`cap_proj`), lo que sugiere control de estilo o características de la voz.
- Soporte multi-hablante a través de embeddings de hablante (`S_SPK=16`), aunque los embeddings no se distribuyen.
- Ejecución en NPU Hexagon V75 mediante QNN HTP, con grafo compilado y listo para desplegar.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en dispositivos Snapdragon 8 Gen 3: el modelo puede integrarse en aplicaciones Android para leer respuestas en japonés con latencia inferior al tiempo real (RTF 0,418) y un consumo de RAM de ~2,09 GB, compatible con el presupuesto de memoria de un móvil de gama alta.
- Lectura de notificaciones y accesibilidad: el pipeline convierte texto de notificaciones o de pantalla en audio en japonés, usando el predictor de duración para ajustar el ritmo de lectura.
- Audiolibros y contenido bajo demanda en local: al no requerir conexión a la nube ni GPU dedicada, permite sintetizar pasajes largos en el propio dispositivo con la voz de un hablante predefinido mediante embedding.
- Integración en apps de navegación o conducción: la síntesis local y rápida permite anunciar instrucciones en japonés sin depender de servicios externos, reduciendo latencia y coste de red.
- Prototipado de interfaces conversacionales en japonés: el paquete permite a desarrolladores evaluar un TTS neuronal completo en un SoC concreto sin montar infraestructura de servidor.
- Generación de voz para contenido educativo o de e-learning en japonés: el condicionamiento por caption y la selección de embedding de hablante permiten variar el estilo de locución entre lecciones.
- Investigación en TTS on-device: los binarios QNN y los checksums SHA-256 facilitan reproducir experimentos de despliegue en NPU y comparar el RTF con otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es el RTF medio de 0,418 con 14 pasos de Sway y Alternating CFG en el dispositivo objetivo (Snapdragon 8 Gen 3, Hexagon V75).

## Requisitos de hardware

- VRAM/RAM: aproximadamente 2,09 GB de delta de `MemAvailable` al cargar y ~2,16 GB activos, según la model card. Disco: 1,41 GB en `models/`.
- GPU/NPU recomendada: NPU Hexagon V75 de Qualcomm (Snapdragon 8 Gen 3 / SM8650) con QAIRT `2.53.0.261127`. Los binarios QNN HTP están compilados para `dsp_arch: v75`, por lo que no son portables a otras arquitecturas DSP sin recompilación.
- No cabe en GPU de consumo en su forma actual: los artefactos son binarios QNN para NPU, no pesos estándar para CUDA/ROCm.
- Opciones de despliegue: runtime QNN de Qualcomm con el worker incluido (`runtime/qnn_worker_v3`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: RTF medio de 0,418 (14 pasos), lo que implica síntesis más rápida que tiempo real en el dispositivo objetivo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS on-device para Hexagon V75 ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Solo soporta japonés (`ja`); no hay evidencia de capacidades multilingües.
- Los binarios están compilados exclusivamente para Hexagon V75 (SM8650) con QAIRT `2.53.0.261127`; cualquier otro SoC o versión de QAIRT requerirá recompilación.
- No se incluyen embeddings de hablante: sin un `.speaker.safetensors`, `.npz` o `.pt` propio, el modelo no puede generar voz.
- El paquete no redistribuye las librerías del runtime de Qualcomm QAIRT; el usuario debe obtenerlas por su cuenta y respetar sus términos.
- Riesgo de alucinación o artefactos acústicos no cuantificado: no hay benchmarks publicados de calidad subjetiva (MOS) ni de inteligibilidad.
- Licencia MIT del modelo upstream (Irodori-TTS, Aratako), pero la licencia del runtime QNN de Qualcomm es independiente y puede restringir el uso comercial del despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de los binarios.

## Enlaces

- Hugging Face: https://huggingface.co/lllzt/irodori-tts-v41-hexagon-v75
- Modelo upstream citado en la model card: Irodori-TTS de Aratako (sin URL directa en la información disponible)
- Runtime Qualcomm QAIRT `2.53.0.261127` (sin URL directa en la información disponible)
