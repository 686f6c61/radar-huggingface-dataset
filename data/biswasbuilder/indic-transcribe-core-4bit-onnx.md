# BiswasBuilder/indic-transcribe-core-4bit-onnx

## Resumen
Indic-Transcribe core 4-bit ONNX es una versión cuantizada a 4 bits y exportada a ONNX del modelo de reconocimiento automático de habla `bodhan-ai/indic-transcribe-core` (revisión `fbc3f7f`), desarrollado originalmente por Bodhan AI / AI4Bharat. La variante ha sido producida por el usuario BiswasBuilder para la aplicación WordsBetweenUs y no constituye una publicación oficial; ni Bodhan AI ni AI4Bharat la respaldan. El modelo base deriva de `nvidia/canary-1b-v2` (CC BY 4.0).

Resuelve la transcripción de audio en hindi, bengalí e inglés, con soporte específico para code-switching (mezcla de hindi o bengalí con inglés). La transformación consiste en exportar encoder y decoder a ONNX, convertir convoluciones de anchura 1 en multiplicaciones matriciales y almacenar los pesos matriciales en 4 bits con bloques de 32 mediante `MatMulNBits` de onnxruntime. No se ha realizado ningún entrenamiento adicional.

Su relevancia ahora radica en que reduce el repositorio a 0,8 GB y permite ejecutar un ASR multilingüe con code-switching en dispositivo, orientado a un teléfono móvil. Las pruebas del autor sobre el conjunto de test MUCS de code-switching reportan 95,9 palabras correctas de cada 100 en hindi mezclado con inglés (frente a 96,5 del modelo completo) y 93,6 en bengalí mezclado con inglés (frente a 94,7), medidas en servidor y no en teléfono.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer exportado a ONNX (base: nvidia/canary-1b-v2); convoluciones de anchura 1 convertidas en multiplicaciones matriciales |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio en frames mel; se indica la secuencia de prompts de decoding, no una ventana de contexto textual) |
| Tipos de cuantizacion | 4 bits en bloques de 32 (`MatMulNBits`, onnxruntime) |
| Idiomas soportados | Hindi (hi), bengalí (bn), inglés (en); con code-switching entre ellos |
| Licencia | Indic Open Model License 1.0 (etiquetada como `license: other`) |
| Formato de pesos | ONNX (`enc.onnx`, `enc.onnx.data`, `dec.onnx`, `dec.onnx.data`) más `pieces.txt` con 7.152 word pieces |

## Arquitectura y entrenamiento
El modelo es una conversión cuantizada del ASR encoder-decoder de Bodhan AI / AI4Bharat, a su vez derivado de `nvidia/canary-1b-v2`. El encoder consume una representación mel de forma `(1, 128, steps)` y produce claves y valores para la atención cruzada del decoder (`cross`). El decoder ejecuta un paso de generación a la vez: recibe `ids`, `past` y `cross`, y devuelve `logits` y el nuevo estado `past`.

El preprocesado de audio especificado es: 16 kHz, un canal, ventana Hann de 25 ms con salto de 10 ms, FFT de 512 puntos, pre-énfasis de 0,97, 128 bandas mel Slaney, logaritmo natural y normalización por banda a lo largo de la frase. El decoding se inicia con la secuencia `7 4 18`, se selecciona el token de idioma más probable entre `89` (hindi), `42` (bengalí) y `66` (inglés), se envía dos veces y se continúa con `5 9 11 13 15`; la generación se detiene en el token `3`.

No se ha entrenado nada en esta conversión: el autor indica explícitamente que solo se exportó a ONNX y se cuantizaron los pesos matriciales. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el modelo base dentro de la documentación proporcionada.

## Capacidades
- Reconocimiento automático de habla (ASR) en hindi, bengalí e inglés.
- Transcripción con code-switching: hindi-inglés y bengalí-inglés en la misma locución.
- Selección explícita de idioma mediante token de prompt (`89` hindi, `42` bengalí, `66` inglés).
- Procesamiento de audio con background noise: el autor reporta pruebas con ruido añadido en el conjunto MUCS.
- Inferencia en dispositivo mediante ONNX Runtime con pesos de 4 bits.
- Decodificación por pasos con estado `past` reutilizable para generación autoregresiva.
- Vocabulario de 7.152 word pieces cargado desde `pieces.txt`.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio de salida ni modo de razonamiento.

## Casos de uso
- Transcripción de voz en aplicaciones móviles sin conexión: el peso total del repositorio (0,8 GB) y el formato ONNX con cuantización de 4 bits permiten empaquetar el modelo en una app de teléfono para transcribir dictados en hindi, bengalí o inglés sin enviar audio a la nube.
- Subtitulado de contenido bilingüe: para vídeos o pódcasts donde el hablante alterna hindi o bengalí con inglés, el modelo está diseñado y evaluado específicamente sobre code-switching, lo que evita segmentar el audio por idioma antes de transcribir.
- Grabación de notas de voz en contextos ruidosos: el autor validó el modelo con ruido de fondo añadido sobre el test MUCS, por lo que es adecuado para capturas en entornos con otras personas hablando, siempre que se anteponga un detector de actividad de voz.
- Accesibilidad y documentación clínica no crítica: transcripción de conversaciones para actas o resúmenes internos en hindi y bengalí, con la advertencia de no usar el modelo para asuntos médicos, legales o de seguridad.
- Integración en pipelines de transcripción por lotes: el decoder por pasos con estado `past` y la entrada mel de forma fija facilitan el despliegue con ONNX Runtime en servidores o dispositivos embebidos para procesar archivos pregrabados.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de precisión al pasar de un ASR en precisión completa a 4 bits; el autor reporta 95,9 frente a 96,5 palabras correctas en hindi-inglés y 93,6 frente a 94,7 en bengalí-inglés.
- Aplicaciones de aprendizaje de idiomas: la selección de idioma por token (`89`, `42`, `66`) permite forzar la transcripción en una lengua concreta para ejercicios de pronunciación o dictado.

## Benchmarks y rendimiento
Los únicos datos disponibles son las pruebas de precisión del autor sobre el conjunto de test MUCS de code-switching, con una métrica propia basada en cómo suenan las palabras (palabras correctas de cada 100), ejecutado en servidor y no en teléfono.

| Prueba | 4-bit ONNX | Modelo completo |
|---|---|---|
| Hindi mezclado con inglés, con ruido añadido | 95,9 | 96,5 |
| Bengalí mezclado con inglés | 93,6 | 94,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco hay datos de WER/CER convencionales, latencia ni throughput.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 0,8 GB, lo que da una cota superior del peso de los parámetros en disco (incluyendo encoder y decoder con cuantización de 4 bits y sus ficheros `.data`); la memoria de trabajo adicional para activaciones mel y estado `past` no está cuantificada.
- GPU recomendadas: no disponible. El autor reporta pruebas en servidor, sin especificar modelo de GPU.
- GPU de consumo: no disponible. El objetivo declarado es ejecución en teléfono, por lo que el modelo está dimensionado para hardware móvil, pero no se indican dispositivos probados.
- Opciones de despliegue: ONNX Runtime (requerido, ya que usa el operador `MatMulNBits`); el autor indica que el modelo se ejecutó en un servidor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiswasBuilder/indic-transcribe-core-4bit-onnx | no disponible | audio mel, 128 bandas; sin ventana textual | hi, bn, en | Indic Open Model License 1.0 | Hugging Face, ONNX, 0,8 GB |
| bodhan-ai/indic-transcribe-core | no disponible | igual que el anterior | hi, bn, en | Indic Open Model License 1.0 | Hugging Face (modelo base) |
| nvidia/canary-1b-v2 | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face (modelo del que deriva el base) |

Los tres modelos comparten linaje, por lo que la diferencia relevante no es de arquitectura sino de formato y cuantización: la variante ONNX 4 bits es 0,8 GB frente al modelo base sin cuantizar, a costa de una pérdida de 0,6 y 1,1 puntos en las dos pruebas MUCS reportadas. No hay datos de rendimiento del modelo base ni de canary-1b-v2 en la información proporcionada para una comparación más amplia.

## Limitaciones y advertencias
- El modelo escribe palabras aunque nadie esté hablando: el autor recomienda colocar un detector de actividad de voz delante y no confiar en él para asuntos médicos, legales o de seguridad.
- Es una conversión no oficial: ni Bodhan AI ni AI4Bharat respaldan esta versión; cualquier incidencia debe atribuirse al autor de la conversión y no al modelo base.
- Licencia Indic Open Model License 1.0: limita algunos usos y la publicación del modelo como servicio para terceros; es obligatorio revisar `LICENSE.md` antes de un despliegue comercial.
- El modelo base deriva de `nvidia/canary-1b-v2` bajo CC BY 4.0, por lo que aplican condiciones de atribución acumuladas.
- Solo se han evaluado tres idiomas (hindi, bengalí, inglés) y las pruebas se realizaron en servidor, no en el dispositivo móvil objetivo; no hay evidencia publicada de latencia, consumo de batería ni precisión en teléfono.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni tasas de alucinación más allá de la advertencia de falsas transcripciones sin habla.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación de terceros.
- Depende de ONNX Runtime con soporte para `MatMulNBits`; entornos sin ese operador no podrán cargar los pesos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BiswasBuilder/indic-transcribe-core-4bit-onnx
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-core
- Modelo del que deriva el base: https://huggingface.co/nvidia/canary-1b-v2
- Licencia: `LICENSE.md` en el repositorio del modelo
