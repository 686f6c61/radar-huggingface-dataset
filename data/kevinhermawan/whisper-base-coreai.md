# kevinhermawan/whisper-base-CoreAI

## Resumen

Whisper base CoreAI es una conversión del modelo de reconocimiento automático del habla Whisper base de OpenAI al formato CoreAI de Apple, pensada para ejecución local en dispositivos del ecosistema Apple. Lo publica Kevin Hermawan, un desarrollador independiente, y no está afiliado ni respaldado por Apple ni por OpenAI. El modelo original resuelve la transcripción de audio multilingüe y esta variante busca que esa capacidad funcione en el dispositivo, sin depender de servicios en la nube.

La arquitectura subyacente es el transformer encoder-decoder de Whisper, con 74 millones de parámetros en su variante base y una ventana de audio de 30 segundos a 16 kHz en mono. La conversión separa el pipeline en tres artefactos (`features`, `encoder` y `decoder`) en formato `.aimodel`, con pesos en float16 para encoder y decoder, y cálculo en float32 para el extractor de características log-mel.

Su relevancia es práctica: permite desplegar ASR multilingüe en aplicaciones Apple sin enviar audio a servidores externos, lo que simplifica el cumplimiento de privacidad y reduce la latencia de red. El repositorio ocupa 0,1 GB y la licencia es MIT, heredada de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 74 millones (variante base de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio a 16 kHz mono por ventana |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el extractor de features |
| Idiomas soportados | 99 idiomas, entre ellos es, en, fr, de, it, pt, zh, ja, ar, hi, ru, ko, tr, vi, uk, pl, nl, sv, ca, gl y eu |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (CoreAI), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de Whisper base: un encoder que procesa espectrogramas log-mel y un decoder autorregresivo con atención cruzada sobre las representaciones del encoder. La conversión a CoreAI fragmenta el pipeline en tres modelos: `features.aimodel` convierte 30 segundos de audio a 16 kHz mono en features log-mel en float16 (cálculo interno en float32); `encoder.aimodel` recibe esas features y emite las claves y valores de atención cruzada de cada capa del decoder; `decoder.aimodel` recibe tokens y devuelve logits junto con las puntuaciones de atención cruzada de las cabezas de alineación, necesarias para timestamps a nivel de palabra.

No se aportan datos nuevos de entrenamiento en esta conversión: se trata de un proceso de cuantización y reempaquetado del checkpoint original de OpenAI, entrenado con supervisión débil a gran escala (paper arXiv:2212.04356). El autor indica que, sobre la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con los de `generate` en Transformers, lo que sirve como verificación de fidelidad de la conversión.

## Capacidades

- Reconocimiento automático del habla multilingüe en 99 idiomas, con detección automática de idioma.
- Transcripción con timestamps a nivel de palabra mediante las cabezas de alineación expuestas por el decoder.
- Traducción de voz a texto en inglés desde otros idiomas, capacidad nativa de Whisper.
- Ejecución completamente en el dispositivo (on-device), sin llamadas de red.
- Procesamiento por ventanas de 30 segundos, encadenables para audio más largo.
- Salida de tokens decodificables mediante `tokens.json`, que contiene los bytes de cada token codificados en base64.
- No soporta tool calling ni razonamiento multi-paso: es un modelo puramente de ASR.

## Casos de uso

- Transcripción de reuniones en local: la app captura audio, lo segmenta en ventanas de 30 segundos y usa el decoder para generar texto con timestamps, sin que el audio salga del dispositivo.
- Subtitulado de vídeo en apps de edición para macOS/iOS: los timestamps por palabra permiten generar subtítulos sincronizados en varios idiomas.
- Dictado por voz en aplicaciones de productividad: latencia baja al eliminar la ida y vuelta a un servidor, adecuado para escritura en tiempo real.
- Notas de voz accesibles: conversión automática de grabaciones a texto buscable, útil para usuarios con discapacidad auditiva o para indexación.
- Análisis de llamadas de atención al cliente con requisitos estrictos de privacidad: al ejecutarse on-device, evita transferir datos personales a terceros.
- Traducción de voz a inglés en herramientas de viaje: Whisper puede transcribir y traducir al inglés en una sola pasada, útil en apps offline.
- Preprocesado de audio para pipelines de datos: transcripción masiva en lotes sobre hardware Apple antes de alimentar sistemas de búsqueda o resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una verificación cualitativa: en `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de Transformers.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para memoria unificada de dispositivos Apple. El repo pesa 0,1 GB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: hardware Apple con soporte CoreAI (chips de la familia M y A recientes). No hay información sobre compatibilidad con CUDA.
- Cabe en cualquier dispositivo Apple moderno; no requiere GPU dedicada.
- Despliegue: exclusivamente mediante el runtime CoreAI de Apple. No se distribuyen pesos en safetensors, GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-base-CoreAI (este) | 74 M | 30 s | 99 | MIT | CoreAI (.aimodel) |
| openai/whisper-base | 74 M | 30 s | 99 | MIT | PyTorch/safetensors |
| openai/whisper-small | 244 M | 30 s | 99 | MIT | PyTorch/safetensors |
| openai/whisper-tiny | 39 M | 30 s | 99 | MIT | PyTorch/safetensors |

Frente a whisper-base original, esta versión ofrece el mismo tamaño y precisión pero empaquetado para CoreAI; frente a whisper-small, sacrifica precisión de transcripción a cambio de menor huella; frente a whisper-tiny, gana calidad con un coste aún contenido. No hay datos de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Solo funciona con el runtime CoreAI de Apple; no es portable a otras plataformas sin reconversión.
- Ventana fija de 30 segundos: audios largos requieren segmentación y gestión de solapamientos.
- Precisión propia de Whisper base, inferior a variantes small, medium y large, especialmente en audio con ruido o acentos marcados.
- Riesgo de alucinación en silencios, música o audio de baja calidad, comportamiento conocido de la familia Whisper.
- Sesgos heredados del entrenamiento con supervisión débil de OpenAI, con cobertura desigual entre idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria amplia.
- La licencia MIT permite uso comercial, pero el autor declara no estar afiliado a Apple ni a OpenAI; conviene revisar los términos de uso de CoreAI por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-base-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper de Whisper: https://arxiv.org/abs/2212.04356
