# almatkai/whisper-large-v3-tulpar-gguf

## Resumen

Whisper large-v3 Tulpar GGUF es una conversión no oficial a formato GGUF del modelo de reconocimiento automático del habla `olzhasAl/whisper-large-v3-tulpar`, realizada por el usuario `almatkai`. Se trata de una adaptación de Whisper large-v3 orientada al kazajo (kk), con soporte adicional para ruso (ru) e inglés (en), empaquetada específicamente para ejecutarse en `transcribe.cpp` y en aplicaciones construidas sobre ese runtime.

El modelo pesa aproximadamente 1.543.516.688 parámetros y se distribuye como un único archivo cuantizado Q8_0 (`whisper-large-v3-tulpar-Q8_0.gguf`) dentro de un repositorio de 1,7 GB. Su relevancia inmediata es práctica: permite ejecutar un modelo de reconocimiento del habla de escala large-v3 en hardware modesto mediante cuantización de 8 bits, con tasas de error reportadas por el autor de 11,5 % en kazajo, 6,5 % en ruso y 4,2 % en inglés sobre FLEURS.

La licencia es Apache 2.0, heredada del modelo original, y el pipeline declarado en el Hub es `automatic-speech-recognition`. El repositorio tiene 458 descargas y se publicó el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder para reconocimiento automatico del habla); derivado de `olzhasAl/whisper-large-v3-tulpar` |
| Parametros totales | 1.543.516.688 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | kazajo (kk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`whisper-large-v3-tulpar-Q8_0.gguf`), compatible con transcribe.cpp |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Whisper large-v3, un transformer encoder-decoder especializado en transcripción y traducción de voz, ajustado por `olzhasAl` para kazajo con soporte de ruso e inglés. Esta versión GGUF no aporta cambios arquitectónicos: el autor indica que el archivo se convirtió desde los safetensors originales en el commit `a87c8df9` usando el convertidor propio de transcribe.cpp y después se cuantizó a Q8_0.

No se han publicado en la información disponible detalles sobre el número de horas de audio de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino supervisado o RLHF, ni innovaciones técnicas adicionales más allá de la cuantización a 8 bits realizada para la conversión.

## Capacidades

- Transcripción automática del habla (ASR) en kazajo, ruso e inglés.
- Ejecución en CPU, Vulkan y otros backends soportados por transcribe.cpp (el autor reporta mediciones tomadas con Vulkan).
- Manejo de audio en formato estándar a través del pipeline de transcribe.cpp (no es compatible con whisper.cpp ni con llama.cpp).
- Detección o fijación de idioma en la inferencia ("measured with the language set"), útil en entornos con idioma conocido.
- Capacidad multilingüe limitada a los tres idiomas declarados; no se declara soporte de traducción en la información disponible.
- No se declara soporte de tool calling, agentes, visión ni audio-out.
- Capacidad de ejecución con cuantización Q8_0 con degradación moderada de precisión (WER reportada).

## Casos de uso

- Transcripción de reuniones y llamadas en kazajo o ruso: al ser Whisper large-v3 ajustado al kazajo, permite convertir grabaciones multi-hablante a texto con un WER reportado de 11,5 % (kk) y 6,5 % (ru), suficiente para actas y búsqueda posterior.
- Subtitulado de vídeo en kazajo: integración en pipelines de postproducción que generan ficheros SRT desde audio, aprovechando los pesos GGUF para ejecutarse en servidores sin GPU dedicada.
- Atención al cliente y transcripción de centros de llamadas en Kazajistán: el modelo cubre los idiomas kk/ru/ru y puede desplegarse con transcribe.cpp en infraestructura propia para cumplir requisitos de soberanía de datos.
- Archivo de contenido audiovisual en ruso e inglés: al soportar los tres idiomas, sirve para digitalizar y etiquetar archivos mixtos con una sola pieza de software.
- Aplicaciones de escritorio y móviles con transcripción local: el formato GGUF Q8_0 (1,7 GB) permite ejecución offline en portátiles sin depender de APIs externas.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en tiempo cuasi-real en eventos presenciales con hardware modesto, usando el backend Vulkan o CPU.
- Investigación comparativa sobre cuantización de modelos ASR: el archivo sirve como referencia reproducible con métricas WER publicadas sobre FLEURS para evaluar el efecto de Q8_0 frente a los safetensors originales.

## Benchmarks y rendimiento

Resultados de WER sobre FLEURS (100 clips por idioma, Q8_0 en Vulkan, medido con transcribe.cpp; menor es mejor):

| Modelo | Kazajo (kk) | Ruso (ru) | Inglés (en) |
|---|---|---|---|
| whisper-large-v3-tulpar-Q8_0 (este modelo) | 11,5 % | 6,5 % | 4,2 % |

Advertencia del autor: en voz que mezcla kazajo y ruso, 1 de cada 31 clips entró en bucle de repetición.

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB de pesos en Q8_0; el pico de memoria durante la inferencia depende del tamaño del chunk de audio y del backend (no disponible cifra exacta).
- GPU recomendadas: cualquier GPU con soporte Vulkan o CUDA y al menos 3-4 GB de VRAM; RTX 3060, RTX 4090 y similares son suficientes.
- Cabe en GPU de consumo: sí, es viable en GPUs de gama media y en portátiles modernos; también funciona en CPU con backend transcribe.cpp.
- Opciones de despliegue: únicamente transcribe.cpp (y apps construidas sobre él). No es un archivo compatible con whisper.cpp ni con llama.cpp; vLLM, Ollama y TGI no están soportados por el formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad GGUF |
|---|---|---|---|---|---|
| whisper-large-v3-tulpar-Q8_0 (este) | 1.543.516.688 | no disponible | kk, ru, en | Apache 2.0 | transcribe.cpp |
| olzhasAl/whisper-large-v3-tulpar (safetensors) | no disponible | no disponible | kk, ru, en | no disponible | no disponible |
| Whisper large-v3 original (OpenAI) | ~1.550 millones | no disponible | ~99 idiomas | MIT | whisper.cpp y otros (no transcribe.cpp) |

## Limitaciones y advertencias

- El archivo es una conversión no oficial; el crédito del modelo corresponde a los autores originales de `olzhasAl/whisper-large-v3-tulpar`.
- Solo es compatible con transcribe.cpp; intentar cargarlo en whisper.cpp o llama.cpp fallará.
- Riesgo documentado de bucles de repetición en audio con code-switching kazajo-ruso (1 de cada 31 clips).
- La cuantización Q8_0 introduce cierta degradación de precisión frente a los pesos de precisión completa; no hay datos publicados sobre la magnitud del impacto.
- El modelo está orientado a tres idiomas; el rendimiento en otros idiomas, aunque Whisper large-v3 los soporte, no está garantizado por esta adaptación.
- Riesgo de alucinación típico de los modelos Whisper en silencios o audio de baja calidad.
- Sesgos lingüísticos propios del ajuste fino: el kazajo es el idioma principal, por lo que el comportamiento en ruso e inglés puede estar menos optimizado.
- Uso comercial permitido bajo Apache 2.0, siempre que se mantengan los avisos de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/almatkai/whisper-large-v3-tulpar-gguf
- Modelo base: https://huggingface.co/olzhasAl/whisper-large-v3-tulpar
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo original Whisper large-v3 (referencia): no disponible en la informacion proporcionada
- Paper de Whisper: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
