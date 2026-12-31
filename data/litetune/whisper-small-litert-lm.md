# litetune/whisper-small-litert-lm

## Resumen

Whisper small for LiteRT es una conversión y cuantización de `openai/whisper-small` realizada por litetune, empaquetada para el runtime LiteRT (antes TensorFlow Lite) en CPU y GPU. El modelo resuelve la transcripción automática de audio en dispositivos locales sin necesidad de servidores ni nube: acepta una ventana de log-mel de 80 × 3000 (hasta 30 segundos de audio a 16 kHz) y genera la transcripción en el idioma indicado en el prompt. Con 244 millones de parámetros y una licencia Apache 2.0, es una alternativa ligera para aplicaciones de voz en móvil, edge y escritorio.

La relevancia de esta publicación radica en el formato: no es un checkpoint de Transformers, sino un artefacto `.litertlm` (y un `model.tflite` equivalente) que carga directamente en el runtime de LiteRT mediante `CompiledModel`. El repositorio incluye tres precisiones (fp32, fp16 e int8) con tamaños de 1,94 GB, 1,14 GB y 504 MB respectivamente, lo que permite elegir el equilibrio entre huella de memoria y fidelidad.

El autor reporta que, en su propia evaluación sobre FLEURS en ocho idiomas, ninguna de las versiones cuantizadas presenta una tasa de error superior de forma clara respecto al modelo original. No obstante, el modelo hereda todas las características y limitaciones del Whisper small de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), empaquetado como grafo LiteRT/TFLite |
| Parametros totales | 244 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (80 × 3000 log-mel); hasta 128 posiciones de token en el decodificador |
| Tipos de cuantizacion | fp32, fp16, int8 |
| Idiomas soportados | Multilingue (el repositorio no publica lista; la evaluacion cubre ingles, espanol, aleman, frances, italiano, ruso, chino y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT LM) y `model.tflite`; incluye archivos de tokenizer y processor |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small de OpenAI, un transformer encoder-decoder entrenado sobre 680.000 horas de audio etiquetado. El encoder consume la representación log-mel (80 canales × 3000 frames para 30 segundos) y el decoder autoregresivo genera tokens de texto condicionados por los estados del encoder y una máscara causal. La conversión a LiteRT expone dos firmas de ejecución: `encode` (entrada log-mel, salida de estados ocultos) y `decode` (estados, ids de token y máscara aditiva).

litetune ha realizado la conversión, cuantización y verificación; no se indica reentrenamiento ni ajuste fino adicional. No se documentan detalles sobre el corpus de calibración empleado para la cuantización int8 ni sobre el pipeline de conversión más allá de la mención a la herramienta `litetune` y su paso de verificación. El repositorio tampoco describe innovaciones de inferencia como decodificación especulativa o atención lineal: la ejecución es la estándar del transformer de Whisper adaptada al runtime de LiteRT.

## Capacidades

- Transcripción de voz a texto en hasta 30 segundos por clip, con audio de entrada de 16 kHz mono.
- Detección y selección de idioma mediante tokens de prompt (p. ej. `<|en|>`, `<|de|>`) en el proceso de decodificación.
- Modo transcripción (`<|transcribe|>`) y modo traducción al inglés (`<|translate|>` en Whisper, aunque la model card del repositorio solo demuestra transcripción).
- Decodificación greedy autoregresiva con máscara causal y enmascarado de tokens especiales.
- Inferencia local en CPU y GPU mediante LiteRT (`CompiledModel`), sin dependencia de servidores.
- Compatibilidad con el ecosistema Hugging Face para extracción de características y tokenización (`WhisperFeatureExtractor`, `WhisperTokenizer`).
- No dispone de tool calling, razonamiento con etiquetas think, visión, audio generativo ni capacidades de agente: es un modelo estrictamente de ASR.

## Casos de uso

- Dictado y transcripción en aplicaciones móviles: con la versión int8 (504 MB) cabe en un paquete de app Android/iOS y transcribe clips cortos en el dispositivo sin enviar audio a la nube, algo crítico para privacidad.
- Subtitulado de grabaciones cortas de voz: en aplicaciones de notas de voz o podcasts de menos de 30 segundos por fragmento, el modelo puede procesar segmentos sucesivos y concatenar resultados.
- Atención al cliente con entrada por voz en dispositivos sin conectividad: permite a un sistema embebido aceptar comandos o dictado en múltiples idiomas seleccionando el token de idioma adecuado en el prompt.
- Transcripción de reuniones y entrevistas en la frontera: en lugar de enviar audio a un servicio externo, el modelo corre en un edge box o en un portátil con GPU integrada usando fp16 o int8.
- Sistemas de accesibilidad para personas con dificultades motoras: integración en herramientas de escritorio que convierten voz en texto en tiempo real local, con latencia predecible al no depender de red.
- Investigación en ASR embebido: comparar el impacto de la cuantización fp32/fp16/int8 en un hardware concreto sin tener que reconvertir el modelo a TFLite, gracias a las tres versiones preempaquetadas.

## Benchmarks y rendimiento

El autor publica métricas propias sobre el conjunto de test de FLEURS (`google/fleurs`), comparando cada precisión con el modelo original `openai/whisper-small` en Transformers. Se reporta WER para idiomas con separación por espacios y CER para chino y japonés.

Ejecución en CPU (400 clips, 50 por idioma):

| Carpeta | Ingles (WER) | Espanol (WER) | Aleman (WER) | Frances (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japones (CER) | Global WER | Global CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 8,8 % | 8,1 % | 10,6 % | 13,9 % | 10,0 % | 10,7 % | 27,0 % | 14,5 % | 10,4 % | 5,0 % |
| `fp32/` | 8,8 % | 8,1 % | 10,6 % | 13,9 % | 10,0 % | 10,7 % | 27,0 % | 14,5 % | 10,4 % | 5,0 % |
| `fp16/` | 8,8 % | 8,1 % | 10,6 % | 13,9 % | 10,0 % | 10,7 % | 27,0 % | 14,5 % | 10,4 % | 5,0 % |
| `int8/` | 8,5 % | 8,0 % | 10,6 % | 13,5 % | 10,0 % | 11,8 % | 26,4 % | 14,4 % | 10,4 % | 5,1 % |

Ejecución en GPU (200 clips, 25 por idioma, usando el grafo de `model.litertlm`):

| Carpeta | Ingles (WER) | Espanol (WER) | Aleman (WER) | Frances (WER) | Italiano (WER) | Ruso (WER) | Chino (CER) | Japones (CER) | Global WER | Global CER |
|---|---|---|---|---|---|---|---|---|---|---|
| Modelo original | 9,1 % | 9,5 % | 11,1 % | 13,2 % | 10,5 % | 11,7 % | 22,9 % | 13,9 % | 10,9 % | 4,9 % |
| `fp32/` | 9,1 % | 9,5 % | 11,1 % | 13,2 % | 10,5 % | 11,7 % | 22,9 % | 13,9 % | 10,9 % | 4,9 % |
| `fp16/` | 9,1 % | 9,5 % | 11,1 % | 13,2 % | 10,5 % | 11,7 % | 22,9 % | 13,9 % | 10,9 % | 4,9 % |
| `int8/` | 9,4 % | 9,8 % | 11,8 % | 10,1 % | 10,6 % | 11,7 % | 23,1 % | 14,4 % | no publicado | no publicado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible: al ser un modelo ASR, las métricas relevantes son WER/CER sobre conjuntos de voz, que se recogen en las tablas anteriores.

## Requisitos de hardware

- VRAM/RAM para inferencia: el tamaño del artefacto marca el mínimo. `int8/` ocupa 504 MB, `fp16/` 1,14 GB y `fp32/` 1,94 GB; a ello se suman los estados del encoder y las cachés de decodificación (del orden de decenas de MB con ventana de 128 posiciones), por lo que la RAM total ronda 0,6–2,2 GB según precisión.
- Cabe en GPU de consumo: sí. Con `int8/` o `fp16/` funciona en integradas (Apple Silicon, Intel/AMD iGPU) y discreta de gama media. `fp32/` es viable en GPU discretas con 4 GB o más.
- GPU recomendadas para producción: no aplica en el sentido de LLM; LiteRT está orientado a SoC de móvil (Snapdragon, Tensor, Apple), GPUs integradas y GPUs discretas modestas. No se menciona soporte explícito para A100/H100.
- Opciones de despliegue: runtime `ai-edge-litert==2.4.1` en Python (ejemplo en la model card con `CompiledModel`); los `.litertlm` se cargan en apps que soportan LiteRT LM. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI: el formato `.tflite`/`.litertlm` no es compatible con esas herramientas.
- Latencia y throughput: no publicados en la información disponible. La arquitectura (Whisper small, 244 M de parámetros) implica una inferencia por clip que depende de la plataforma; el modelo no ofrece datos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/voz | Formato desplegable | Licencia | Notas |
|---|---|---|---|---|---|
| `litetune/whisper-small-litert-lm` | 244 M | 30 s de audio | `.litertlm`, `.tflite` | Apache 2.0 | Enfocado a LiteRT (CPU/GPU), tres precisiones |
| `openai/whisper-small` | 244 M | 30 s de audio | safetensors / Transformers | Apache 2.0 | Modelo original; requiere PyTorch o CTranslate2 |
| `litetune/whisper-small-onnx-genai` | 244 M | 30 s de audio | ONNX GenAI | Apache 2.0 | Mismo modelo en ONNX, publicado por el mismo autor |
| Whisper base (OpenAI) | 74 M | 30 s de audio | safetensors | Apache 2.0 | Menor tamaño y precisión inferior; referencia ligera |

La principal ventaja específica de esta versión sobre el modelo original es la ejecución mediante LiteRT en dispositivos móviles y embebidos; la principal limitación es la ausencia de integraciones con los runtimes de LLM más populares (vLLM, llama.cpp, TGI), que quizás sí soportan otros modelos ASR.

## Limitaciones y advertencias

- Sesgos conocidos: al ser Whisper small, hereda los sesgos del modelo original de OpenAI en cuanto a acento, género, vocabulario y calidad de audio; no se documentan análisis propios.
- Riesgo de alucinación: Whisper puede generar texto inexistente en silencios o audio muy ruidoso; no se menciona ningún mecanismo de filtrado en esta versión.
- Limitación de contexto: clips de hasta 30 segundos; audio más largo debe segmentarse. El decodificador está fijado a 128 posiciones de token, lo que restringe transcripciones muy largas por segmento.
- Idiomas: no se publica lista completa; la evaluación cubre ocho idiomas y los resultados son peores en ruso (int8) y chino (CER ~27 %). No se garantiza calidad fuera de los idiomas evaluados.
- Licencia: Apache 2.0 permite uso comercial, pero es responsabilidad del usuario cumplir con las obligaciones atribución del modelo base y del dataset de evaluación si lo distribuye.
- Disponibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; el mantenimiento depende de un autor o proyecto (litetune) de terceros, no de OpenAI.
- Integración: el ejemplo de la model card solo demuestra decodificación greedy con tokens de prompt; quien necesite beam search, timestamps o batch deberá implementarlo por su cuenta.
- En int8, el WER en ruso sube de 10,7 % a 11,8 % (CPU) respecto al modelo original, según las cifras del autor; valorar el impacto por idioma antes de elegir precisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/whisper-small-litert-lm
- Modelo base: https://huggingface.co/openai/whisper-small
- Versión ONNX del mismo modelo: https://huggingface.co/litetune/whisper-small-onnx-genai
- Página del modelo en litetune.dev: https://litetune.dev/models/speech/whisper-small
- Herramienta litetune: https://litetune.dev
- Repositorio GitHub de litetune: https://github.com/DenisovAV/litetune
- Conjunto de evaluacion citado (FLEURS): `google/fleurs` en Hugging Face
