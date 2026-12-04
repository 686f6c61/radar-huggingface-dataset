# ben7697/phowhisper-ggml

## Resumen

PhoWhisper-ggml es una conversión al formato ggml del modelo PhoWhisper de VinAI Research, un ajuste fino de Whisper especializado en reconocimiento automático de voz en vietnamita. El repositorio, publicado por el usuario ben7697, no entrena ni modifica los pesos: únicamente transforma los checkpoints originales en formato transformers de Hugging Face a binarios ggml cuantizados que whisper.cpp puede cargar. Esto resuelve un problema práctico de interoperabilidad, ya que whisper.cpp no puede leer directamente el formato de transformers.

El paquete incluye dos variantes: PhoWhisper-small en cuantización q5_1 (181 MB) y PhoWhisper-medium en q5_0 (514 MB). Ambas están pensadas para inferencia en dispositivos móviles y entornos con recursos limitados, dado el tamaño reducido de los binarios. La licencia BSD-3-Clause del modelo original se mantiene y rige estos ficheros.

La relevancia de esta conversión radica en que permite desplegar un ASR vietnamita de calidad en Android y otras plataformas soportadas por whisper.cpp sin necesidad de infraestructura de GPU. El autor aporta además una medición de tasa de error por palabra sobre un subconjunto de FLEURS que, aunque de muestra pequeña, evidencia que el ajuste fino vietnamita supera a Whisper vanilla de tamaño superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), conversión a ggml |
| Parametros totales | no disponible (small y medium de la familia Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q5_1 (small), q5_0 (medium) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con atención completa, entrenado originalmente por OpenAI para transcripción y traducción de voz multilingüe. PhoWhisper es un ajuste fino de VinAI Research sobre ese modelo base para el vietnamita, publicado en la track Tiny Papers de ICLR 2024. Los detalles concretos de datos de entrenamiento, número de tokens y composición del dataset no están disponibles en la información proporcionada.

Esta conversión no implica reentrenamiento ni ajuste fino adicional; se limita a transformar los pesos a ggml f16 y cuantizarlos posteriormente con la herramienta `whisper-quantize` incluida en whisper.cpp. Una particularidad técnica relevante es que el `added_tokens.json` de PhoWhisper no contiene tokens de marca de tiempo en ningún tamaño, lo que provoca una degradación notable de la precisión cuando se decodifica con timestamps activados.

## Capacidades

- Transcripción de voz a texto en vietnamita (reconocimiento automático de voz).
- Decodificación con o sin marcas de tiempo (aunque con timestamps activados la precisión cae significativamente).
- Fallback de temperatura durante la decodificación para mitigar repeticiones.
- Fijación de idioma (`vi`) para forzar la salida en vietnamita.
- Ejecución en dispositivos móviles y sistemas embebidos mediante whisper.cpp.
- Soporte de segmentación externa por VAD como alternativa a los timestamps nativos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles Android: el binario small q5_1 ocupa 181 MB y consume 349 MB de memoria pico, por lo que puede ejecutarse en un teléfono de gama media sin conexión a red.
- Subtitulado de contenido audiovisual en vietnamita: usando la variante medium q5_0 (4,4 % WER sin timestamps en la medición del autor) para generar subtítulos de precisión aceptable en vídeos de habla leída.
- Dictado por voz en herramientas de productividad: integración en editores de texto o apps de toma de notas que requieran transcripción local sin enviar audio a la nube.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: whisper.cpp permite ejecutar la conversión en CPU, adecuado para pipelines de transcripción masiva de bajo coste.
- Asistentes de voz para atención al cliente en vietnamita: combinado con segmentación por VAD, puede transcribir consultas de usuarios en tiempo casi real en entornos con hardware modesto.
- Accesibilidad para personas con discapacidad auditiva: generación de transcripciones en vivo de conversaciones o medios en vietnamita en dispositivos de bajo consumo.
- Investigación en ASR de bajos recursos: el paquete sirve como referencia reproducible para comparar el ajuste fino vietnamita frente a Whisper vanilla en el mismo runtime.

## Benchmarks y rendimiento

Medición del autor sobre 20 enunciados del split de validación `vi_vn` de FLEURS (589 palabras de referencia), decodificación greedy con fallback de temperatura y idioma fijado a `vi`. WER tras normalización (minúsculas, sin puntuación, dígitos escritos en palabras).

| Modelo | Sin timestamps | Con timestamps |
|---|---|---|
| ggml-phowhisper-small-q5_1 | 7,5 % | 24,1 % |
| ggml-phowhisper-medium-q5_0 | 4,4 % | 7,8 % |
| Whisper small q5_1 (referencia) | 20,2 % | 21,1 % |
| Whisper medium q5_0 (referencia) | 10,9 % | 11,7 % |

El autor advierte que se trata de una medición de cribado, no de un benchmark: 20 enunciados es una muestra pequeña y FLEURS `vi_vn` es habla leída de corpus tipo noticias, no conversación ni audio ruidoso. Los resultados en audio propio diferirán.

## Requisitos de hardware

- Memoria pico medida (VmHWM en Android arm64): 349 MB para small, 822 MB para medium.
- El tamaño de los ficheros es de 181 MB (small q5_1) y 514 MB (medium q5_0).
- Cabe en GPU de consumo y en dispositivos móviles; no requiere GPU dedicada para funcionar.
- Despliegue mediante whisper.cpp (binarios nativos para CPU, incluidas plataformas ARM).
- No se documentan opciones para vLLM, TGI ni Ollama, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | WER sin timestamps | Licencia | Runtime |
|---|---|---|---|---|---|
| PhoWhisper small (este repo) | 181 MB | q5_1 | 7,5 % | BSD-3-Clause | whisper.cpp |
| PhoWhisper medium (este repo) | 514 MB | q5_0 | 4,4 % | BSD-3-Clause | whisper.cpp |
| Whisper small vanilla | comparable | q5_1 | 20,2 % | MIT (original) | whisper.cpp |
| Whisper medium vanilla | comparable | q5_0 | 10,9 % | MIT (original) | whisper.cpp |

El ajuste fino vietnamita de PhoWhisper small supera a Whisper medium vanilla en la medición del autor, lo que equivale a unos dos escalones de tamaño según sus propias conclusiones. No se dispone de comparación con otros ASR vietnamitas en la información proporcionada.

## Limitaciones y advertencias

- La medición de precisión se basa en solo 20 enunciados de habla leída; no es representativa de conversación, ruido de fondo ni audio telefónico.
- Con timestamps activados, PhoWhisper pierde hasta 16,6 puntos de WER en small frente a 0,9 de Whisper vanilla, porque su `added_tokens.json` carece de tokens de timestamp. Se recomienda usar `-nt` o segmentar con VAD.
- El modelo solo soporta vietnamita; no es multilingüe.
- Riesgo de alucinación y repeticiones inherente a Whisper, mitigado parcialmente por el fallback de temperatura.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento.
- La licencia BSD-3-Clause permite uso comercial, pero obliga a atribuir a VinAI Research y citar su paper.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria adicional.
- Los pesos deben verificarse con SHA-256 tras la descarga para garantizar integridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ben7697/phowhisper-ggml
- Modelo base PhoWhisper-small: https://huggingface.co/vinai/PhoWhisper-small
- Modelo base PhoWhisper-medium: https://huggingface.co/vinai/PhoWhisper-medium
- Repositorio PhoWhisper en GitHub: https://github.com/VinAIResearch/PhoWhisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
