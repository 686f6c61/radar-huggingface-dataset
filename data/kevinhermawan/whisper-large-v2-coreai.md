# kevinhermawan/whisper-large-v2-CoreAI

## Resumen

Whisper large-v2 CoreAI es una conversión del modelo de reconocimiento automático del habla Whisper large-v2 de OpenAI al formato CoreAI de Apple, pensada para ejecución en dispositivo (on-device). El autor de la conversión es Kevin Hermawan, que no mantiene afiliación con Apple ni con OpenAI. El modelo resuelve el problema de transcribir audio en 99 idiomas sin depender de servicios en la nube, empaquetando el encoder y el decoder como artefactos `.aimodel` listos para el runtime CoreAI.

La arquitectura subyacente es el transformer encoder-decoder de Whisper, con aproximadamente 1550 millones de parámetros en su versión large-v2, entrenado por OpenAI con supervisión débil a gran escala sobre 680 000 horas de audio. Esta conversión mantiene la licencia MIT original y no modifica los pesos más allá de la cuantización a float16 en encoder y decoder, con el extractor de características en float32.

Es relevante ahora porque permite integrar transcripción multilingüe de alta calidad en aplicaciones Apple sin salida de datos a servidores externos, lo que simplifica el cumplimiento de privacidad y reduce la latencia de red. El repositorio ocupa 3,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible en la model card (Whisper large-v2 ronda los 1550 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventanas de audio de 30 s a 16 kHz mono |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el extractor de features |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright OpenAI, 2022) |
| Formato de pesos | `.aimodel` (CoreAI), más `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper: un encoder que procesa espectrogramas log-mel de 80 canales extraídos de ventanas de 30 segundos a 16 kHz, y un decoder autoregresivo que genera tokens de texto con cross-attention sobre las representaciones del encoder. La conversión separa el pipeline en tres artefactos: `features.aimodel` (audio a features log-mel), `encoder.aimodel` (features a claves y valores de cross-attention por capa) y `decoder.aimodel` (tokens a logits y puntuaciones de atención de las cabezas de alineamiento). El manifiesto incluye las constantes de decodificación, los tokens especiales, la lista de idiomas y las cabezas de alineamiento.

No se detalla en la información disponible el proceso de entrenamiento original más allá de la referencia al paper de Radford et al. (2022), que describe entrenamiento con supervisión débil sobre un corpus multilingüe y multitarea masivo, sin RLHF. La conversión a CoreAI preserva el comportamiento del modelo original: en la grabación de prueba `jfk.flac` de OpenAI, los tokens generados con decodificación greedy coinciden con los de `generate` de Transformers.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática de idioma.
- Traducción de voz a texto en inglés desde los idiomas soportados (capacidad heredada de Whisper).
- Segmentación y alineamiento temporal mediante las cabezas de alineamiento incluidas en el decoder.
- Procesamiento de audio en ventanas de 30 segundos con muestreo a 16 kHz y un solo canal.
- Ejecución completamente en dispositivo mediante el runtime CoreAI de Apple.
- No soporta tool calling ni razonamiento multi-paso: es un modelo especializado en ASR.

## Casos de uso

- Transcripción de reuniones en local: la app captura audio, lo divide en ventanas de 30 s y llama a `features.aimodel` y `encoder.aimodel` para producir texto sin enviar datos a la nube, lo que es adecuado por la licencia MIT y la ejecución on-device.
- Subtitulado automático de vídeo en dispositivos Apple: el decoder genera tokens con marcas temporales gracias a las cabezas de alineamiento, permitiendo generar subtítulos sincronizados en el propio dispositivo.
- Dictado por voz multilingüe en aplicaciones de productividad: la detección automática de idioma y la cobertura de 99 idiomas permiten cambiar de idioma sin configuración manual.
- Atención al cliente con transcripción de llamadas: el modelo transcribe conversaciones telefónicas en tiempo casi real en el dispositivo, evitando el envío de audio sensible a servidores externos.
- Accesibilidad para personas con discapacidad auditiva: transcripción en vivo de conversaciones presenciales con latencia baja al no depender de red.
- Archivado y búsqueda de contenido audiovisual: se transcriben grandes volúmenes de audio en lote dentro de la app, y el texto resultante se indexa para búsqueda full-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que los tokens greedy coinciden con los de Transformers en `jfk.flac`, lo que valida la conversión pero no aporta métricas de WER.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 3,1 GB; en ejecución el encoder y el decoder en float16 requieren del orden de 3 GB de memoria unificada, aunque no se especifica en la model card.
- GPU recomendadas: no disponible; el destino es hardware Apple con soporte CoreAI (chips de la familia M y A recientes).
- Cabe en GPU de consumo: no disponible; el formato `.aimodel` está orientado a dispositivos Apple, no a CUDA.
- Opciones de despliegue: runtime CoreAI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v2-CoreAI | no disponible (large-v2 ~1550 M) | ventanas de 30 s | MIT | `.aimodel` | Hugging Face |
| openai/whisper-large-v2 | ~1550 M | ventanas de 30 s | MIT | safetensors, PyTorch | Hugging Face |
| whisper-large-v3 (OpenAI) | ~1550 M | ventanas de 30 s | MIT | safetensors, PyTorch | Hugging Face |
| faster-whisper (CTranslate2) | ~1550 M | ventanas de 30 s | MIT | CTranslate2 | GitHub |

La diferencia principal frente a las alternativas es el formato de despliegue: esta versión está empaquetada para CoreAI, mientras que las demás se ejecutan en PyTorch, CTranslate2 o runtimes CUDA. No hay datos de rendimiento comparativo en la información disponible.

## Limitaciones y advertencias

- Solo procesa audio mono a 16 kHz en ventanas de 30 segundos; audios más largos requieren segmentación manual.
- No se han publicado métricas de WER para esta conversión, por lo que el rendimiento real en producción no está verificado más allá de la prueba de `jfk.flac`.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios largos o música.
- Sesgos heredados del corpus de entrenamiento original de OpenAI, no evaluados en esta conversión.
- El formato `.aimodel` limita el despliegue a hardware Apple con CoreAI; no es portable a CUDA ni a CPU genérica.
- La licencia MIT permite uso comercial, pero el autor declara no estar afiliado a Apple ni a OpenAI; las marcas pertenecen a sus titulares.
- Repositorio sin descargas ni interacciones registradas, lo que reduce la validación comunitaria.

## Enlaces

- [Hugging Face: kevinhermawan/whisper-large-v2-CoreAI](https://huggingface.co/kevinhermawan/whisper-large-v2-CoreAI)
- [Modelo base: openai/whisper-large-v2](https://huggingface.co/openai/whisper-large-v2)
- [Paper: Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356)
