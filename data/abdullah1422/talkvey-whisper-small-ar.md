# Abdullah1422/talkvey-whisper-small-ar

## Resumen

talkvey-whisper-small-ar es una versión ONNX del modelo oddadmix/whisper-small-arabic-dialectal-v2, un ajuste fino de openai/whisper-small (244M parámetros) especializado en reconocimiento automático de habla (ASR) para árabe dialectal. Lo publica el usuario Abdullah1422 en Hugging Face, y su propósito es facilitar la inferencia en el navegador o en entornos JavaScript mediante la librería Transformers.js, evitando la necesidad de un backend Python.

El modelo base resuelve un problema concreto: el Whisper original de OpenAI rinde mal en árabe dialectal porque se entrenó mayoritariamente con árabe estándar moderno (MSA). Este ajuste se entrenó sobre el conjunto dialect-balanced oddadmix/lahgtna-v3-small (52.000 clips de entrenamiento y 2.600 de test, semilla 42), que cubre 13 dialectos: saudí/golfo, iraquí, egipcio, sirio, bareiní, yemení, palestino, libanés, libio, marroquí, sudanés, argelino y tunecino. La salida es texto sin diacríticos.

La relevancia actual radica en dos factores: por un lado, ofrece una alternativa ligera (244M) para transcripción de árabe hablado en producción, con un WER global de 0,403 en el split de test balanceado; por otro, al estar en formato ONNX y ser compatible con Transformers.js, permite desplegar ASR en el cliente (navegador, Electron, Node.js) sin depender de infraestructura GPU en servidor. El repositorio ocupa 7,8 GB, lo que incluye los distintos grafos ONNX y posibles variantes de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX |
| Parámetros totales | 244M (heredados de openai/whisper-small) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper-small usa ventanas de audio de 30 s; el contexto textual es limitado) |
| Tipos de cuantización | No disponible en la información proporcionada (el repo ONNX suele incluir fp32/fp16/int8, pero no se confirma) |
| Idiomas soportados | Árabe (dialectal, 13 variantes regionales); no se declara soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

El modelo es un Whisper-small estándar: un transformer encoder-decoder con 12 capas en cada bloque, atención multi-cabeza y una entrada de audio convertida a espectrograma log-Mel de 80 canales en ventanas de 30 segundos. Sobre esta base, el autor del modelo original (oddadmix) realizó un ajuste fino supervisado sobre el dataset oddadmix/lahgtna-v3-small, un conjunto dialect-balanced con 52.000 clips de entrenamiento y 2.600 de test, con salida normalizada sin diacríticos (clean_text). No se menciona en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

La innovación principal no está en la arquitectura, sino en la curación del dataset: se equilibran los dialectos para evitar que el golfo o el egipcio dominen el entrenamiento, y se reduce la fuga de datos (leakage) respecto a la v1. El resultado es un modelo que, pese a su tamaño reducido, mejora sustancialmente al Whisper-small original en dialectos magrebíes y levantinos, aunque el rendimiento sigue siendo desigual: el WER varía desde 0,227 en saudí/golfo hasta 0,606 en tunecino. La exportación a ONNX se realizó automáticamente mediante el Space onnx-community/convert-to-onnx, sin cambios en los pesos más allá de la conversión de formato.

## Capacidades

- Reconocimiento automático de habla (ASR) para árabe dialectal en 13 variantes regionales (sa, iq, eg, sy, bh, ye, ps, lb, ly, ma, sd, dz, tn).
- Transcripción de audio a texto sin diacríticos, con normalización clean_text.
- Inferencia en navegador y entornos JavaScript mediante Transformers.js y el pipeline automatic-speech-recognition.
- Ejecución en CPU o GPU según el backend ONNX Runtime disponible en el entorno de despliegue.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio generativo).
- Capacidad multilingüe limitada al árabe; no se garantiza buen rendimiento en MSA formal ni en otros idiomas.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Transcripción de audio en navegador: al estar en ONNX y ser compatible con Transformers.js, se puede integrar en una aplicación web que transcriba notas de voz o reuniones sin enviar el audio a un servidor, reduciendo latencia y preservando privacidad.
- Subtitulado de vídeo dialectal: útil para plataformas de contenido árabe donde los creadores hablan en dialectos como egipcio, saudí o sirio; el modelo genera texto base que luego se puede revisar o traducir.
- Atención al cliente en centros de llamadas: permite transcribir grabaciones de llamadas en árabe dialectal para su análisis posterior (búsqueda de palabras clave, control de calidad, cumplimiento normativo), con la ventaja de que el modelo es pequeño y se puede desplegar en infraestructura modesta.
- Investigación lingüística y sociolingüística: facilita la creación de corpus transcritos de dialectos árabes, con la advertencia de que el WER en tunecino (0,606) y argelino (0,486) requiere revisión humana intensiva.
- Asistentes de voz embebidos: al caber en entornos con recursos limitados (ONNX en CPU), se puede usar en dispositivos edge o aplicaciones de escritorio para comandos de voz en árabe dialectal.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido audiovisual en árabe dialectal, especialmente en dialectos del golfo y levantinos donde el WER es más bajo (0,227–0,416).
- Pipeline de preprocesado para traducción automática: la transcripción dialectal puede servir como entrada a un sistema de traducción árabe→castellano, aunque la calidad dependerá del dialecto y de la normalización posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base, sobre el split de test balanceado (~2.600 clips, clean_text, semilla 42):

| Modelo | Parámetros | WER | CER |
|---|---|---|---|
| whisper-large-v3-v2 | 1,54B | 0,320 | 0,120 |
| whisper-large-v3-turbo-v2 | 809M | 0,332 | 0,125 |
| whisper-medium-v2 | 769M | 0,342 | 0,128 |
| whisper-small-v2 (este modelo) | 244M | 0,403 | 0,153 |
| nemotron-3.5-asr-v2 (streaming) | 638M | 0,423 | 0,148 |
| qwen3-asr-1.7b-v2 | 1,7B | 0,478 | 0,182 |
| cohere-transcribe-arabic-07-2026-dialectal-v2 | 2,07B | 0,514 | 0,294 |
| qwen3-asr-0.6b-v2 | 0,6B | 0,551 | 0,215 |

Desglose por dialecto (WER / CER, 200 clips por dialecto):

| Dialecto | WER | CER |
|---|---|---|
| Saudí/Golfo (sa) | 0,227 | 0,064 |
| Iraquí (iq) | 0,311 | 0,091 |
| Egipcio (eg) | 0,340 | 0,159 |
| Sirio (sy) | 0,356 | 0,130 |
| Bareiní (bh) | 0,397 | 0,152 |
| Yemení (ye) | 0,410 | 0,152 |
| Palestino (ps) | 0,411 | 0,173 |
| Libanés (lb) | 0,416 | 0,156 |
| Libio (ly) | 0,416 | 0,162 |
| Marroquí (ma) | 0,431 | 0,139 |
| Sudanés (sd) | 0,462 | 0,186 |
| Argelino (dz) | 0,486 | 0,187 |
| Tunecino (tn) | 0,606 | 0,253 |
| Global | 0,403 | 0,153 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 244M parámetros, en fp32 requiere aproximadamente 1 GB; en fp16, unos 500 MB; en int8, alrededor de 250 MB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos confirmados en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está pensado para ejecutarse también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers.js (navegador/Node.js) es la vía principal declarada; también se puede usar ONNX Runtime directamente en Python, C++, C# o Java. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que estos están orientados a modelos de lenguaje y no a ASR Whisper en ONNX.
- Latencia y throughput: no disponibles en la información proporcionada. Dependerán del backend (WASM, WebGPU, CPU nativa) y del hardware; para un modelo de 244M en CPU moderna se espera una latencia de segundos por ventana de 30 s, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (test balanceado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| talkvey-whisper-small-ar (este) | 244M | Ventana de audio 30 s | 0,403 | Apache 2.0 | Hugging Face, ONNX |
| whisper-medium-v2 | 769M | Ventana de audio 30 s | 0,342 | Apache 2.0 (heredada de OpenAI) | Hugging Face |
| whisper-large-v3-turbo-v2 | 809M | Ventana de audio 30 s | 0,332 | Apache 2.0 (heredada de OpenAI) | Hugging Face |
| nemotron-3.5-asr-v2 (streaming) | 638M | Streaming | 0,423 | No disponible | Hugging Face |
| qwen3-asr-0.6b-v2 | 0,6B | No disponible | 0,551 | No disponible | Hugging Face |

La comparativa muestra que el modelo de 244M no es el más preciso, pero ofrece la mejor relación tamaño/precisión entre los modelos pequeños y es el único de la lista con exportación ONNX declarada para Transformers.js. whisper-medium-v2 y whisper-large-v3-turbo-v2 mejoran el WER en 0,06 y 0,07 puntos absolutos respectivamente, a costa de triplicar o cuadruplicar el tamaño.

## Limitaciones y advertencias

- El rendimiento es muy desigual entre dialectos: el tunecino (WER 0,606) y el argelino (0,486) están lejos de ser utilizables sin revisión humana, mientras que el saudí/golfo (0,227) es aceptable para muchas aplicaciones.
- Riesgo de alucinación en audio con ruido, música o habla solapada; Whisper tiende a inventar texto cuando la señal es pobre, y este ajuste no corrige ese comportamiento.
- La salida es sin diacríticos (undiacritized), lo que puede ser insuficiente para aplicaciones que requieran vocalización o análisis morfológico fino.
- No se declara soporte para árabe estándar moderno (MSA) ni para otros idiomas; usarlo fuera de los dialectos cubiertos puede degradar gravemente la calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (openai/whisper-small) también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene verificar la licencia del dataset lahgtna-v3-small si se redistribuye.
- El repositorio ocupa 7,8 GB, lo que puede ser excesivo para despliegues en navegador si no se selecciona una variante cuantizada concreta; no se confirma qué archivos ONNX están disponibles ni sus tamaños.
- No hay garantía de que la conversión automática a ONNX preserve exactamente el comportamiento del modelo PyTorch original; se recomienda validar con un conjunto propio antes de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah1422/talkvey-whisper-small-ar
- Modelo base (PyTorch): https://huggingface.co/oddadmix/whisper-small-arabic-dialectal-v2
- Versión v1 del modelo base: https://huggingface.co/oddadmix/whisper-small-arabic-dialectal
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/lahgtna-v3-small
- Whisper-small original: https://huggingface.co/openai/whisper-small
- Documentación de Transformers.js para ASR: https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.AutomaticSpeechRecognitionPipeline
- Space de conversión a ONNX: https://huggingface.co/spaces/onnx-community/convert-to-onnx
