# kaptionai/Rumble-2-Flash-GGUF

## Resumen

Rumble-2-Flash es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder derivado de Qwen3-ASR-0.6B. Lo desarrolla Reson8 como fine-tune del modelo base de Alibaba Qwen, recortando el decodificador a 14 capas y el vocabulario a 99.630 tokens, lo que reduce el total a 322.255.360 parámetros. La ficha que nos ocupa es el repositorio GGUF mantenido por kaptionai, un espejo sin modificar de los ficheros publicados por AtomicChat para su uso con llama.cpp.

El modelo resuelve transcripción de voz a texto multilingüe en 45 idiomas, con un tamaño lo bastante pequeño (191-283 MB en cuantización Q4_K_M o Q5_K_M) para ejecutarse en CPU o en GPUs de consumo. Es relevante porque permite montar un pipeline de ASR local, sin dependencias de API, con licencia Apache 2.0 y compatible con el ecosistema llama.cpp mediante libmtmd.

El repositorio incluye dos ficheros de AtomicChat (decodificador de texto en Q5_K_M y encoder/proyector de audio en Q8_0) más una cuantización Q4_K_M añadida por Kaption en diciembre de 2026. La model card documenta límites medidos por el propio mantenedor: peor rendimiento en chino que el modelo original, alucinación sobre silencio digital y ausencia de timestamps por palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ASR), derivada de Qwen3-ASR-0.6B con decodificador recortado a 14 capas |
| Parametros totales | 322.255.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (decodificador de texto), Q8_0 (encoder de audio y proyector), Q4_K_M (decodificador, añadido por Kaption) |
| Idiomas soportados | 45: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-ASR-0.6B, un sistema ASR encoder-decoder. Reson8 recortó el decodificador a 14 capas y redujo el vocabulario a 99.630 tokens, lo que explica que el total de parámetros quede en 322 millones frente a los 0,6 mil millones del modelo original. El repositorio GGUF separa el decodificador de texto (fichero AD-Q5_K_M, 283 MB) del encoder de audio más el proyector multimodal (fichero mmproj-Q8_0, 214 MB).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del espejo tampoco detalla innovaciones técnicas más allá del recorte de capas y vocabulario. La inferencia se realiza con llama.cpp y libmtmd, que aporta el soporte de audio de Qwen3-ASR; se recomienda decodificación greedy (temperatura 0) y pasar el idioma como parámetro para evitar que la salida empiece con la etiqueta `language <Name>` seguida de la etiqueta asr_text.

## Capacidades

- Transcripción de voz a texto en 45 idiomas, incluidos español, inglés, portugués, chino, árabe, hindi y yue.
- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`) sobre audio de entrada.
- Ejecución local en CPU (x86-64 con AVX2 y ARM64) o GPU mediante llama.cpp.
- Integración con llama-server y el par de ficheros GGUF (decodificador + mmproj).
- Salida en texto plano, sin timestamps por palabra.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR, no un LLM conversacional.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo cabe en 191-283 MB y corre en CPU, por lo que se puede desplegar en un portátil o un servidor modesto sin enviar audio a la nube.
- Subtitulado de vídeo multilingüe: con 45 idiomas y un WER medido de 3,9 en en/es/pt sobre FLEURS, es adecuado para generar subtítulos en pipelines de postproducción.
- Atención al cliente con transcripción de llamadas: se puede integrar detrás de un sistema de telefonía para convertir grabaciones en texto antes de pasarlas a un LLM.
- Dictado por voz en aplicaciones de escritorio: el par de ficheros GGUF se ejecuta en Windows con llama.cpp, lo que permite añadir dictado a herramientas ofimáticas.
- Investigación en ASR de bajo coste: su tamaño reducido y licencia Apache 2.0 permiten experimentar con fine-tuning o comparación de cuantizaciones sin grandes recursos.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la cuantización Q4_K_M de Kaption está pensada para CPUs x86-64 con AVX2, con un WER de 5,06 medido en 48 clips de FLEURS.
- Transcripción de contenido en español y portugués: el mantenedor reporta mejor rendimiento en estos idiomas que en chino, lo que lo hace útil para medios en esas lenguas.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado | Condiciones |
|---|---|---|---|
| FLEURS (chino, CER) | Rumble-2-Flash (Q5_K_M + mmproj Q8_0) | 7,4 | Apple silicon, encoder Core ML, 40 clips |
| FLEURS (chino, CER) | Qwen3-ASR-0.6B (Q4_K_M) | 5,4 | Apple silicon, 40 clips |
| FLEURS (en/es/pt, WER) | Rumble-2-Flash (Q5_K_M + mmproj Q8_0) | 3,9 | llama.cpp en Metal, 240 clips |
| FLEURS (en/es/pt, WER) | Qwen3-ASR-0.6B (Q4_K_M) | 5,6 | 240 clips |
| FLEURS (en/es/pt, WER) | Rumble-2-Flash (Q4_K_M + mmproj Q8_0) | 5,06 | CPU x86-64 AVX2, 48 clips |

## Requisitos de hardware

- VRAM estimada: el par completo (decodificador Q5_K_M + mmproj Q8_0) ocupa unos 498 MB en disco; en memoria, la inferencia requiere menos de 1 GB, por lo que cabe en cualquier GPU de consumo.
- La cuantización Q4_K_M del decodificador ocupa 191,7 MB y se usa junto con el mmproj Q8_0 de 214,4 MB.
- GPU recomendadas: cualquier GPU compatible con llama.cpp (Metal en Apple silicon, CUDA en NVIDIA). No se requiere A100 ni H100.
- Cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y también en iGPU y CPU.
- Opciones de despliegue: llama.cpp con libmtmd (llama-server), en CPU o GPU. No se documentan opciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rumble-2-Flash | 322 M | no disponible | 45 | Apache 2.0 | GGUF |
| Qwen3-ASR-0.6B | 0,6 B | no disponible | no disponible | Apache 2.0 | safetensors |
| Whisper (variantes small/base) | 244 M / 74 M | no disponible | ~99 | MIT | safetensors, GGUF |

Rumble-2-Flash ofrece un WER de 3,9 en en/es/pt frente a 5,6 de Qwen3-ASR-0.6B en las mismas condiciones, pero empeora en chino (CER 7,4 frente a 5,4). Frente a Whisper, no se dispone de comparación directa en la información proporcionada.

## Limitaciones y advertencias

- Chino más débil que el modelo base: CER de 7,4 frente a 5,4 de Qwen3-ASR-0.6B en FLEURS.
- Alucinación sobre silencio digital: en clips sintéticos sin habla genera frases en bucle; es necesario anteponer un detector de actividad de voz (VAD).
- Clips cortos: llama.cpp estándar pasa el padding de ceros como sonido, lo que añade palabras inexistentes al final; requiere el arreglo descrito en la model card de AtomicChat.
- Sin hebreo: los 45 idiomas son los listados en los metadatos.
- Sin timestamps por palabra: la salida es solo texto.
- Riesgo de sesgos y alucinaciones no documentado en la información disponible.
- Es un espejo no oficial: no está respaldado por Reson8, AtomicChat ni Alibaba Qwen; la licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los pesos.
- La cuantización Q4_K_M es de Kaption, no de AtomicChat; su SHA-256 está documentado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaptionai/Rumble-2-Flash-GGUF
- Repositorio upstream de AtomicChat: https://huggingface.co/AtomicChat/Rumble-2-Flash-GGUF
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
