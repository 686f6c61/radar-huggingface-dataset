# litert-community/PaddleOCR-VL-1.6

## Resumen
PaddleOCR-VL-1.6 en formato LiteRT-LM es la conversión on-device del modelo de parsing de documentos PaddleOCR-VL-1.6 de PaddlePaddle, distribuida por la comunidad litert-community para el runtime LiteRT-LM de Google. El modelo combina un encoder de visión SigLIP estilo NaViT de resolución dinámica con un decodificador ERNIE-4.5-0.3B de solo 0,3B parámetros, sumando unos 0,9B parámetros totales en un paquete apto para móvil.

Resuelve el parsing estructurado de documentos en el dispositivo: reconocimiento de texto, tablas, fórmulas, gráficas, sellos y localización de texto con cajas, mediante prompts de tarea explícitos (`OCR:`, `Table Recognition:`, `Formula Recognition:`, `Chart Recognition:`, `Spotting:`, `Seal Recognition:`) y soporte de 109 idiomas según la model card. Su relevancia actual radica en que el modelo base reporta un 96,33 % en OmniDocBench v1.6, por delante de alternativas abiertas y cerradas, y ahora es ejecutable sin conexión en Android o Mac con ventana de contexto de 4096 tokens.

La distribución incluye dos variantes: una con el decodificador en fp16 (~1,39 GB) y otra con las 127 capas lineales del decodificador en int8 (~1,04 GB), ambas con el encoder de visión en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM multimodal: encoder SigLIP-so400m-class NaViT (27 capas, hidden 1152) + adaptador MLP (4608→1024) + decodificador ERNIE-4.5-0.3B (18 capas, hidden 1024, GQA kv2, head_dim 128) |
| Parametros totales | ~0,9B (decodificador de 0,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 (KV cache) |
| Tipos de cuantizacion | Visión y adaptador en int8; decodificador en fp16 (variante principal) o int8 per-output-channel en las 127 capas lineales (variante `decoder_int8`, 350 MB menor) |
| Idiomas soportados | 109 idiomas según la model card del base model (no se detalla la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento
El modelo sigue un esquema encoder-adaptador-decodificador. El encoder de visión es un SigLIP-so400m-class estilo NaViT con 27 capas y dimensión oculta 1152, fijado a resolución estática 560×560: la imagen se divide en 1600 parches que se fusionan 2×2 hasta 400 tokens de imagen, con normalización media/desviación de 0,5 integrada en el encoder y pesos en int8. Un adaptador con normalización de capa, fusión espacial 2×2 y una MLP 4608→1024 proyecta las características al espacio del decodificador.

El decodificador es ERNIE-4.5-0.3B: 18 capas, hidden 1024, atención con GQA de 2 cabezas KV y head_dim 128, con tabla de embeddings en fp16 en su propia sección del paquete. En la variante int8 se cuantizan las 127 capas lineales (siete por capa más la cabeza de salida). No se dispone de información sobre el volumen de tokens de entrenamiento, composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada. La conversión es una cuantización del base model `PaddlePaddle/PaddleOCR-VL-1.6`, y en noviembre de 2026 se reescribió el grafo de prefill/decode para GPU sin cambiar los pesos.

## Capacidades
- Reconocimiento de texto OCR a nivel de página, párrafo y línea mediante el prompt `OCR:`.
- Reconocimiento de tablas a celdas estructuradas en formato `<fcel>`/`<nl>` (`Table Recognition:`).
- Reconocimiento de fórmulas a LaTeX (`Formula Recognition:`).
- Parsing de gráficas (`Chart Recognition:`).
- Detección y transcripción de sellos o estampillas (`Seal Recognition:`).
- Localización de texto con tokens de caja `<|LOC_*|>` (`Spotting:`).
- Procesamiento multimodal imagen-texto con entrada de imagen fijada a 560×560 por el runtime.
- Soporte de 109 idiomas (según la model card).
- Modelo guiado por tareas: el prompt selecciona la tarea; instrucciones genéricas como "describe this image" no devuelven resultado.
- Ejecución on-device en Android y macOS vía LiteRT-LM, con backend GPU y CPU.

## Casos de uso
- Digitalización masiva de documentos en móvil: una aplicación Android puede fotografiar facturas o formularios y transcribirlos localmente con el prompt `OCR:` sin enviar datos a la nube, dado el tamaño de 1,04–1,39 GB y la licencia Apache-2.0.
- Extracción de tablas a hojas de cálculo: con `Table Recognition:` el modelo devuelve celdas estructuradas en formato `<fcel>`/`<nl>`, exportables a CSV o a un modelo relacional.
- Procesamiento de artículos científicos: con `Formula Recognition:` se convierten ecuaciones a LaTeX, útil para gestores de referencias o herramientas de escritura académica offline.
- Automatización de archivo y burocracia: con `Seal Recognition:` y `Spotting:` se leen sellos oficiales y se localizan campos en formularios administrativos para tramitar solicitudes en aplicaciones sin conexión.
- Escaneo de gráficas en informes: `Chart Recognition:` permite extraer series de datos de gráficos impresos en un flujo de análisis documental en el dispositivo.
- Asistencia de accesibilidad: transcripción en pantalla de carteles, menús o documentos mediante la cámara, en un dispositivo con backend GPU (Galaxy S26 reporta 65,8 tok/s de decode a 1,810 tok/s de prefill con LiteRT-LM v0.19.0).
- Procesamiento de documentos sensibles en entornos sin red: plataformas aisladas o con requisitos de privacidad pueden ejecutarlo localmente en CPU, donde la variante int8 decodifica 2,5–2,9 veces más rápido que la fp16 y pico de 1,99 GB frente a 4,21 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos en la información disponible. La model card cita el dato del modelo base: OmniDocBench v1.6 con 96,33 %, por delante de alternativas abiertas y cerradas. También se reportan métricas de inferencia en dispositivo:

| Dispositivo / runtime | Backend | Decode | Prefill | TTFT | Memoria pico |
|---|---|---|---|---|---|
| Galaxy S26 · LiteRT-LM 0.16.0 | GPU | 35,6 tok/s | 1239 tok/s | 190 ms | No disponible |
| Galaxy S26 · LiteRT-LM v0.19.0 (fp16) | GPU | 65,8 tok/s | 1810 tok/s | No disponible | No disponible |
| Galaxy S26 · CPU (int8) | CPU | 2,5–2,9× más rápido que fp16 | No disponible | No disponible | 1,99 GB (fp16: 4,21 GB) |
| Galaxy S26 · CPU (fp16) | CPU | Fallo: repite un carácter en una pregunta de texto sin imagen (2026-09-05) | — | — | — |

## Requisitos de hardware
- VRAM/memoria: la variante int8 de 1,04 GB pico a 1,99 GB en CPU de Galaxy S26; la fp16 de 1,39 GB pico a 4,21 GB.
- GPU recomendadas: no se listan GPU de escritorio; el runtime usa el backend GPU de LiteRT-LM en Android y WebGPU/Metal en Mac (la fila "GPU (Metal)" del documento corresponde a LiteRT-LM 0.15.0).
- Consumer: cabe en un smartphone de gama alta (Galaxy S26, Pixel 11 Pro); no se reportan requisitos para GPU de escritorio.
- Despliegue: LiteRT-LM (CLI `litert-lm run --from-huggingface-repo`) sobre Android, macOS y Linux (no se detalla); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 190 ms, only decode 65,8 tok/s y prefill 1810 tok/s en Galaxy S26 GPU con LiteRT-LM v0.19.0; los datos de CPU y Pixel 11 Pro están referenciados pero no transcritos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.6 (LiteRT-LM) | ~0,9B totales | 4096 | OmniDocBench v1.6: 96,33 % (base) | Apache-2.0 | LiteRT-LM, on-device |
| PaddleOCR-VL-1.6 (base PaddlePaddle) | ~0,9B totales | No disponible | OmniDocBench v1.6: 96,33 % | Apache-2.0 | Hugging Face, sin cuantización LiteRT |
| Alternativas OCR VLM de similar tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Modelo guiado por tareas: una instrucción genérica como "describe this image" no devuelve resultado; hay que usar los prompts de tarea exactos (`OCR:`, etc.).
- En CPU de Galaxy S26, la versión probada en 2026-09-05 entró en un bucle repitiendo un carácter ante una pregunta de texto sin imagen.
- La imagen de entrada está fijada a 560×560 por el runtime; documentos de muy alta resolución o tablas densas pueden perder detalle tras el redimensionado.
- No están disponibles datos sobre sesgos, tasas de alucinación ni composición idiomática por idioma más allá del número de 109 idiomas.
- Contexto limitado a 4096 tokens: páginas muy largas o tablas extensas pueden truncarse.
- Las variantes fp16 e int8 solo se han probado con LiteRT-LM 0.19.0 a 0.19.2; runtimes anteriores no están validados con ellas.
- En macOS, el backend GPU de LiteRT-LM 0.21.0 desde PyPI usa WebGPU, no Metal; requiere Python 3.11 o superior.
- Licencia Apache-2.0: permite uso comercial, pero al ser una conversión cuantizada de un modelo de terceros conviene conservar las atribuciones del base model.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/PaddleOCR-VL-1.6
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Informe de pruebas en dispositivo (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/paddleocr-vl-1.6/CARD.md
- Variante int8: https://huggingface.co/litert-community/PaddleOCR-VL-1.6/blob/main/PaddleOCR-VL-1.6_decoder_int8.litertlm
