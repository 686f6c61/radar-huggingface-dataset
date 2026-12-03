# KlangAI/pianissimo-no-gguf

## Resumen

KlangAI/pianissimo-no-gguf es la distribución en formato GGUF del modelo de reconocimiento automático del habla (ASR) KlangAI/pianissimo-no, desarrollado por KlangAI para transcribir audio en noruego bokmål y nynorsk. Se trata de un modelo de 631,5 millones de parámetros basado en la arquitectura FastConformer con decodificación TDT (Token-and-Duration Transducer), que hereda la arquitectura y el tokenizador de Parakeet v3 de NVIDIA y añade un pequeño prompt de idioma tras el encoder para seleccionar entre bokmål y nynorsk.

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo en CPU o GPU de un ordenador convencional sin necesidad de Python, PyTorch ni NeMo, gracias a la librería transcribe.cpp. El archivo recomendado, Q8_0, ocupa 744 MB (frente a los 2,53 GB del original en fp32) y mantiene un WER de 12,0 en bokmål y 18,3 en nynorsk sobre el conjunto de prueba de 200 clips por idioma, lo que lo convierte en una opción práctica para despliegues ligeros y en producción sin dependencias pesadas.

El modelo se publica bajo licencia CC BY 4.0, igual que el original, y soporta ambas variantes del noruego en todos los archivos cuantizados. La ventana de atención local del encoder es de 256 frames (aproximadamente 20 segundos por lado), lo que permite transcribir grabaciones de cualquier duración en una sola llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (Token-and-Duration Transducer) |
| Parametros totales | 631.511.686 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Atención local de 256 frames del encoder (aprox. 20 s por lado); grabaciones de cualquier duración en una llamada |
| Tipos de cuantizacion | F32, F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), noruego (no) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (también existen original NeMo, ONNX y MLX en repositorios separados) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer, un encoder convolucional-aumentado de tipo transformer optimizado para habla, combinada con un decodificador TDT (Token-and-Duration Transducer) que predice conjuntamente tokens y duraciones. Hereda la arquitectura y el tokenizador de Parakeet v3 de NVIDIA y añade un pequeño prompt de idioma después del encoder que permite seleccionar entre bokmål y nynorsk en tiempo de inferencia. La atención del encoder es local, con 256 frames (unos 20 segundos) en cada lado.

Esta versión GGUF se convirtió desde el checkpoint original con la herramienta `convert-parakeet.py` de transcribe.cpp, con un pequeño arreglo para el prompt de idioma, y se cuantizó con `transcribe-quantize` (commit `5700f12` de transcribe.cpp). No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en noruego bokmål y nynorsk.
- Selección explícita de variante lingüística mediante el flag `-l nb` o `-l nn`; sin flag, el modelo produce bokmål.
- Procesamiento de grabaciones de cualquier duración en una sola llamada gracias a la atención local del encoder.
- Ejecución en CPU o GPU sin Python, PyTorch ni NeMo mediante transcribe.cpp.
- Entrada de audio en formato WAV mono a 16 kHz.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en noruego: el modelo procesa grabaciones de cualquier longitud en una sola llamada gracias a su atención local de 256 frames, lo que lo hace adecuado para actas automáticas en empresas noruegas.
- Subtitulado de vídeo y audio bajo demanda: con archivos Q8_0 de 744 MB y ejecución en CPU vía transcribe.cpp, se puede integrar en pipelines de generación de subtítulos sin infraestructura GPU.
- Archivado y búsqueda de contenido audiovisual: transcribir grandes volúmenes de audio en bokmål o nynorsk para indexar y permitir búsqueda textual en emisoras públicas o archivos institucionales.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo casi real en dispositivos de gama media, al no requerir PyTorch ni NeMo y caber en memoria de un ordenador convencional.
- Despliegue en entornos con restricciones de dependencias: el formato GGUF y transcribe.cpp permiten ejecutar el modelo en sistemas embebidos o contenedores mínimos donde instalar el stack de NeMo no es viable.
- Procesamiento por lotes de encuestas o llamadas de atención al cliente: transcripción masiva de audio noruego con la variante Q4_K_M (489 MB) cuando el espacio es crítico, aceptando un WER algo mayor en nynorsk (19,5 frente a 18,3 de Q8_0).
- Investigación lingüística comparada bokmål/nynorsk: el prompt de idioma permite forzar la variante de salida y comparar el rendimiento del mismo modelo en ambas normas escritas.

## Benchmarks y rendimiento

Resultados de WER (%) sobre 200 clips de bokmål y 200 de nynorsk, según la model card:

| Archivo | Tamano | WER bokmål | WER nynorsk | Transcripciones idénticas al original (bokmål, nynorsk) |
|---|---:|---:|---:|---:|
| Original fp32 (NeMo) | 2,53 GB | 12,0 | 18,6 | — |
| pianissimo-no-Q8_0.gguf | 744 MB | 12,0 | 18,3 | 178, 173 de 200 |
| pianissimo-no-Q5_K_M.gguf | 553 MB | 12,4 | 18,2 | 157, 142 de 200 |
| pianissimo-no-Q4_K_M.gguf | 489 MB | 12,1 | 19,5 | 141, 112 de 200 |
| pianissimo-no-F16.gguf | 1,26 GB | 12,1 | 18,5 | 190, 192 de 200 |
| pianissimo-no-F32.gguf | 2,53 GB | 12,1 | 18,5 | 191, 190 de 200 |

La model card recomienda Q8_0 por ofrecer aproximadamente un tercio del tamaño de descarga del original con una precisión comparable en este conjunto de prueba.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 489 MB (Q4_K_M) y 2,53 GB (F32) solo para los pesos; el consumo real añade overhead del runtime.
- GPU recomendadas: no se especifican en la información disponible; al ejecutarse vía transcribe.cpp en CPU o GPU, cualquier GPU compatible con el backend de la librería debería servir.
- Cabe en GPU de consumo: sí, dado que el archivo mayor (F32) ocupa 2,53 GB y el recomendado Q8_0 solo 744 MB.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`); para Python, el modelo original con NeMo o las versiones ONNX; en Mac, las versiones MLX 8-bit.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| KlangAI/pianissimo-no-gguf | 631,5 M | Noruego (nb, nn) | GGUF | CC BY 4.0 | Ejecución sin Python/PyTorch/NeMo vía transcribe.cpp |
| KlangAI/pianissimo-no (original) | 631,5 M | Noruego (nb, nn) | NeMo | CC BY 4.0 | Requiere NeMo/PyTorch; WER 12,0 / 18,6 |
| KlangAI/pianissimo-no-onnx | 631,5 M | Noruego (nb, nn) | ONNX | CC BY 4.0 | Para uso desde Python |
| KlangAI/pianissimo-no-mlx-8bit | 631,5 M | Noruego (nb, nn) | MLX | CC BY 4.0 | Ejecución en GPU en Mac |

No se dispone en la información proporcionada de comparaciones con modelos ASR de otros autores (por ejemplo, Whisper u otros modelos noruegos).

## Limitaciones y advertencias

- Solo soporta noruego (bokmål y nynorsk); no está entrenado para otros idiomas.
- El WER en nynorsk (18,3 en Q8_0) es notablemente superior al de bokmål (12,0), lo que refleja un peor rendimiento en esa variante.
- Las cuantizaciones agresivas degradan la fidelidad: Q4_K_M solo reproduce idénticamente 112 de 200 transcripciones en nynorsk frente al original.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio ruidoso o con acentos marcados; no se documentan sesgos específicos.
- La licencia CC BY 4.0 permite uso comercial pero exige atribución a KlangAI.
- Requiere audio WAV mono a 16 kHz como entrada en el CLI de transcribe.cpp.
- No se documentan garantías de latencia ni throughput para producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/KlangAI/pianissimo-no-gguf
- Modelo original (NeMo): https://huggingface.co/KlangAI/pianissimo-no
- Versiones ONNX: https://huggingface.co/KlangAI/pianissimo-no-onnx
- Versiones MLX 8-bit: https://huggingface.co/KlangAI/pianissimo-no-mlx-8bit
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- README de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp#readme
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
