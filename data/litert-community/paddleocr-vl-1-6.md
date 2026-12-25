# litert-community/PaddleOCR-VL-1.6

## Resumen

PaddleOCR-VL-1.6 es un modelo de visión-lenguaje (VLM) especializado en análisis de documentos y OCR, desarrollado originalmente por PaddlePaddle y distribuido aquí por la comunidad litert-community en formato LiteRT-LM para inferencia on-device. Combina un codificador visual SigLIP de resolución dinámica estilo NaViT con un decodificador compacto ERNIE-4.5-0.3B, sumando aproximadamente 0,9B parámetros totales y soporte para 109 idiomas, todo empaquetado en un fichero de 1,04 a 1,39 GB.

Su relevancia radica en que es el primer VLM especializado en parsing de documentos en formato LiteRT-LM: permite ejecutar OCR de alta precisión, reconocimiento de tablas, fórmulas y sellos directamente en móviles Android o Macs sin infraestructura cloud. El modelo base alcanza un 96,33% en OmniDocBench v1.6, por delante de alternativas abiertas y cerradas de cualquier tamaño, lo que convierte esta conversión en una opción práctica para aplicaciones edge de procesamiento documental.

Es un modelo "task-prompted": el usuario selecciona la tarea mediante un prompt textual (`OCR:`, `Table Recognition:`, `Formula Recognition:`, `Chart Recognition:`, `Spotting:`, `Seal Recognition:`) en lugar de instrucciones genéricas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM con codificador SigLIP NaViT (27 capas, hidden 1152) + adaptador MLP + decodificador ERNIE-4.5-0.3B (18 capas, hidden 1024, GQA kv2, head_dim 128) |
| Parámetros totales | ~0,9B (según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 (KV cache) |
| Tipos de cuantización | Visión y adaptador en int8; decodificador en fp16 (`PaddleOCR-VL-1.6.litertlm`) o int8 por canal de salida en las 127 capas lineales (`PaddleOCR-VL-1.6_decoder_int8.litertlm`) |
| Idiomas soportados | 109 |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo utiliza un codificador visual SigLIP-so400m de estilo NaViT (27 capas, dimensión oculta 1152) con resolución estática de 560×560 que genera 1600 parches reducidos mediante un merge 2×2 a 400 tokens de imagen. Un adaptador compuesto por LayerNorm, merge espacial 2×2 y MLP (4608→1024) proyecta las representaciones visuales al espacio del decodificador. El decodificador es ERNIE-4.5-0.3B, un transformer denso de 18 capas con hidden 1024, GQA con 2 cabezas KV y head_dim 128. Los pesos de visión y adaptador están cuantizados a int8; el decodificador se ofrece en fp16 o int8 según el fichero.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. Como innovación destacable del ecosistema LiteRT-LM, el fichero fp16 fue reescrito el 15 de noviembre de 2026 para optimizar los grafos de prefill y decode en GPU sin modificar los pesos, logrando 65,8 tok/s en decode y 1810 tok/s en prefill de 1024 tokens sobre la GPU de un Galaxy S26 con LiteRT-LM v0.19.0.

## Capacidades

- Reconocimiento de texto OCR a nivel de página, párrafo y línea (`OCR:`)
- Reconocimiento de tablas a celdas estructuradas en formato `<fcel>`/`<nl>` (`Table Recognition:`)
- Reconocimiento de fórmulas a LaTeX (`Formula Recognition:`)
- Parsing de gráficos y charts (`Chart Recognition:`)
- Detección de texto con cajas delimitadoras mediante tokens `<|LOC_*|>` (`Spotting:`)
- Reconocimiento de texto en sellos y estampillas (`Seal Recognition:`)
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text)
- Soporte multilingüe en 109 idiomas (sin listado detallado)
- Inferencia on-device en Android y Mac mediante LiteRT-LM, con backends GPU y CPU
- Acepta el formato de content-parts de LiteRT-LM 0.18 en su plantilla de chat

## Casos de uso

- Digitalización de documentos en móvil: digitalización de recibos, facturas y formularios directamente en un Android usando el fichero int8 (1,04 GB), sin conexión ni servidores, con la GPU del dispositivo procesando páginas completas a ~65 tok/s.
- Extracción de tablas financieras: uso del prompt `Table Recognition:` para convertir estados de cuenta o informes contables en celdas estructuradas en formato `<fcel>`/`<nl>` que pueden importarse a hojas de cálculo o bases de datos.
- Reconocimiento de fórmulas científicas: conversión de fórmulas matemáticas fotografiadas a LaTeX mediante `Formula Recognition:` para digitalización de apuntes y artículos académicos en dispositivos edge.
- Detección y transcripción de sellos administrativos: uso de `Seal Recognition:` para validar documentos sellados en procesos de compliance o verificación de documentos oficiales.
- Lectura de gráficos en informes: parsing de charts mediante `Chart Recognition:` para extraer datos de gráficos en informes descargados cuando no existe el original estructurado.
- Localización de texto sobre imagen: uso de `Spotting:` para obtener texto junto con coordenadas `<|LOC_*|>`, útil en pipelines de anonimización, redacción sobre documentos escaneados o sistemas de accesibilidad.
- Automatización en kioscos o apps multiplataforma: despliegue en ordenadores Mac mediante el backend WebGPU del paquete PyPI o la ruta Metal de LiteRT-LM, sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| OmniDocBench v1.6 | 96,33% | Según model card, SOTA entre alternativas abiertas y cerradas de cualquier tamaño |

Mediciones on-device (model card):

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT | Memoria pico |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 (edge-compat) | GPU | 35,6 tok/s | 1239 tok/s | 190 ms | n/d (914 ops delegadas) |
| Galaxy S26 | LiteRT-LM 0.19.0 | GPU (fichero fp16 reevaluado) | 65,8 tok/s | 1810 tok/s (1024 tokens) | n/d | n/d |
| Galaxy S26 | LiteRT-LM CLI | CPU (fichero int8) | 2,5–2,9× más rápido que fp16 | n/d | n/d | 1,99 GB (vs 4,21 GB fp16) |

Nota: en CPU con Galaxy S26 y LiteRT-LM 0.16.0 se documentó un fallo de repetición de carácter al formular una pregunta de texto sin imagen, registrado el 5 de septiembre de 2026.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 1,99 GB en CPU con fichero int8; pico de 4,21 GB en CPU con fichero fp16 (Galaxy S26, LiteRT-LM CLI).
- GPU recomendadas: GPU de dispositivos Android (probado en Galaxy S26 y Pixel 11 Pro) y GPU de Mac (backend WebGPU en PyPI; Metal en LiteRT-LM 0.15.0).
- ¿Cabe en GPU consumer? Sí: el modelo está pensado para ejecutarse en teléfonos y Macs, con ficheros de 1,04 GB (int8) y 1,39 GB (fp16). No hay datos publicados para GPUs de escritorio tipo RTX 4090, A100 o H100.
- Opciones de despliegue: LiteRT-LM (runtime oficial, CLI `litert-lm` y paquete `litert-lm` de PyPI, requiere Python 3.11+ en versiones 0.21.0). No hay soporte documentado en la información proporcionada para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 65,8 tok/s y prefill de 1024 tokens a 1810 tok/s en GPU Galaxy S26 (LiteRT-LM 0.19.0, fichero fp16 reescrito); TTFT de 190 ms en pruebas previas con 0.16.0.
- Selección de fichero: para CPU (por defecto del CLI) se recomienda el int8, ya que decodifica 2,5–2,9× más rápido y consume menos memoria. Para GPU, el fp16 prefill más rápido y el int8 decodifica más rápido; la model card ofrece ambos compromisos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.6 (LiteRT) | ~0,9B | 4096 | OmniDocBench v1.6 96,33% | Apache-2.0 | Hugging Face (litert-community), LiteRT-LM |
| PaddleOCR-VL-1.6 (base) | ~0,9B (según original) | no disponible en esta ficha | OmniDocBench v1.6 96,33% | Apache-2.0 | Hugging Face (PaddlePaddle) |
| Otras alternativas cerradas y abiertas de cualquier tamaño | no disponible | no disponible | Inferiores a PaddleOCR-VL en OmniDocBench v1.6 según la model card | no disponible | no disponible |

La model card afirma que el modelo supera a alternativas abiertas y cerradas "a cualquier tamaño" en OmniDocBench v1.6, pero no enumera competidores concretos ni sus cifras.

## Limitaciones y advertencias

- Modelo "task-prompted": una instrucción genérica tipo "describe esta imagen" no devuelve resultado; es obligatorio usar el prompt específico de la tarea (`OCR:`, `Table Recognition:`, etc.).
- En la información disponible no se detallan sesgos concretos del modelo.
- Riesgo de alucinación: no se han publicado métricas de alucinación; como modelo generativo que transcribe contenido, no hay controles documentados frente a errores en zonas de baja resolución.
- Contexto limitado a 4096 tokens de KV cache, lo que puede restringir páginas muy densas o conversaciones multi-turno largas.
- Reproducido en pruebas de la model card: en CPU con Galaxy S26 y LiteRT-LM 0.16.0, una pregunta de texto sin imagen provocó repetición de un único carácter; el caso se documentó sin confirmar resolución.
- El fichero fp16 fue reescrito el 15-11-2026 con nuevos grafos de prefill/decode; solo se ha validado con LiteRT-LM 0.19.0–0.19.2, sin pruebas documentadas con versiones anteriores.
- La plantilla de chat acepta el formato content-parts de LiteRT-LM 0.18; versiones anteriores del runtime pueden tener incompatibilidades no documentadas.
- Requiere LiteRT-LM >= 0.21.0 para Python 3.11+, con backend WebGPU en Mac desde PyPI; no hay soporte documentado para servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama).
- Licencia Apache-2.0: uso comercial permitido; no obstante, al ser una conversión de terceros, conviene revisar obligaciones de atribución.

## Enlaces

- Repositorio LiteRT-LM en Hugging Face: https://huggingface.co/litert-community/PaddleOCR-VL-1.6
- Modelo base original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Repositorio de LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de compatibilidad edge-compat en GitHub: https://github.com/john-rocky/edge-compat/blob/main/cards/paddleocr-vl-1.6/CARD.md
