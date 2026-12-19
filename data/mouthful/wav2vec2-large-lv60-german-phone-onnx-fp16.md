# mouthful/wav2vec2-large-lv60-german-phone-onnx-fp16

## Resumen

`mouthful/wav2vec2-large-lv60-german-phone-onnx-fp16` es una exportación a ONNX con pesos en media precisión (fp16) del reconocedor de fonemas alemán `mouthful/wav2vec2-large-lv60-german-phone`, desarrollado por el usuario mouthful. Se trata de un modelo derivado de la familia wav2vec2-large-lv60 de Meta, ajustado para la tarea de reconocimiento de fonemas (phone recognition) en alemán mediante CTC, y empaquetado específicamente para su uso en el juego de pronunciación "Mouthful" en dispositivos móviles.

El objetivo del modelo es convertir una señal de audio a 16 kHz en una secuencia de logits por fotograma (uno cada 20 ms) que representan fonemas, permitiendo evaluar la pronunciación de frases en alemán en tiempo real. Su relevancia radica en que ofrece una versión cuantizada a fp16 y en formato ONNX, pensada para inferencia ligera en móvil, con un tamaño de repositorio de 0,6 GB y licencia Apache 2.0.

No se dispone de información sobre el pipeline declarado, los idiomas formalmente listados ni el número exacto de parámetros; los datos disponibles se limitan a la model card y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + auto-atencion, entrenamiento auto-supervisado lv60) |
| Parametros totales | no disponible (familia wav2vec2-large, ~317 M en el modelo base, no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma (1, samples) a 16 kHz; salida: (1, frames, vocab), 1 fotograma cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en media precisión en ONNX) |
| Idiomas soportados | alemán (reconocimiento de fonemas; no se listan idiomas en metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), más `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `mouthful/wav2vec2-large-lv60-german-phone`, que a su vez deriva de wav2vec2-large-lv60, una arquitectura de reconocimiento de voz auto-supervisada basada en un extractor convolucional de características seguido de un transformer de auto-atención. El ajuste fino se orienta a reconocimiento de fonemas en alemán con decodificación CTC: la salida son logits por fotograma y el `pad_token_id` de `config.json` corresponde al token blank de CTC.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo CTC de reconocimiento). La innovación destacable es la exportación a ONNX con pesos fp16 para inferencia en móvil, con una entrada normalizada a media cero y varianza unitaria y una tasa de salida de un fotograma cada 20 ms.

## Capacidades

- Reconocimiento de fonemas en alemán a partir de audio a 16 kHz.
- Salida de logits por fotograma (cada 20 ms) apta para decodificación CTC.
- Inferencia en formato ONNX con pesos fp16, orientada a dispositivos móviles.
- Evaluación de pronunciación: la model card reporta tasas de aprobado del juego del 94,7 % en frases nativas y del 37,5 % en "near misses" de pares mínimos aceptados (con la puntuación alemana del juego).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del alemán.

## Casos de uso

- Evaluación de pronunciación en aplicaciones de aprendizaje de alemán: el modelo convierte el audio del usuario en logits de fonemas y permite comparar la secuencia reconocida con la esperada, usando la tasa de acierto de fonemas como métrica de feedback.
- Juegos de pronunciación en móvil: es el caso de uso declarado por el autor ("Mouthful pronunciation game on phones"), donde la inferencia ONNX fp16 reduce el tamaño y el coste computacional en el dispositivo.
- Detección de pares mínimos: la capacidad de aceptar/rechazar "near misses" (37,5 % de aceptación reportada) permite construir ejercicios de discriminación fonética entre palabras similares.
- Transcripción fonética para análisis lingüístico: la salida por fotogramas cada 20 ms sirve para alinear y estudiar la producción fonética de hablantes en corpus de investigación.
- Verificación de calidad de grabaciones: detectar si un audio contiene la secuencia de fonemas esperada antes de almacenarlo o procesarlo en un pipeline de datos.
- Integración en pipelines de evaluación automática de habla: al ser ONNX, puede ejecutarse con ONNX Runtime en servidores o edge sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER, PER) en la información disponible. Los únicos datos de rendimiento son las tasas del juego reportadas en la model card:

| Metrica | Valor |
|---|---|
| Tasa de aprobado en frases nativas del juego | 94,7 % |
| Tasa de aceptación de "near misses" de pares mínimos | 37,5 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB y los pesos están en fp16, por lo que la huella en memoria es del orden de cientos de MB (estimación orientativa, no confirmada).
- GPU recomendadas: no disponible; al ser ONNX fp16 está pensado para inferencia ligera, incluida CPU y móvil.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido en fp16, aunque no se especifica.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas (no hay benchmarks ni parámetros confirmados). Como referencia cualitativa:

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-german-phone-onnx-fp16 | wav2vec2 ONNX fp16, fonemas alemán | audio 16 kHz, salida cada 20 ms | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| mouthful/wav2vec2-large-lv60-german-phone | wav2vec2 original (modelo base) | audio 16 kHz | apache-2.0 (según base) | Hugging Face |
| wav2vec2-large-lv60 (Meta) | wav2vec2 auto-supervisado | audio 16 kHz | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo ajustado a frases de un juego concreto, puede estar sesgado hacia ese dominio y vocabulario.
- Riesgo de alucinación: en reconocimiento CTC no aplica como en modelos generativos, pero puede producir transcripciones fonéticas incorrectas en audio ruidoso o fuera de dominio.
- Limitaciones de contexto o idioma: solo alemán; entrada fija a 16 kHz normalizada; no se documentan idiomas adicionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de ajuste.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin pipeline declarado ni benchmarks estándar; la tasa de aceptación de "near misses" (37,5 %) es baja y puede generar falsos negativos en evaluación de pronunciación. La salida es en logits crudos, por lo que se requiere decodificación CTC externa.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-german-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-german-phone
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
