# faizath/whisper-tiny-finetuned-minds14

## Resumen

`faizath/whisper-tiny-finetuned-minds14` es un ajuste fino de `openai/whisper-tiny`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI de arquitectura encoder-decoder transformer, realizado por el usuario faizath sobre el subconjunto en ingles estadounidense (en-US) del dataset PolyAI/minds14. El modelo resuelve la transcripcion de audio en ingles en el dominio especifico de MInDS-14, un corpus de grabaciones de llamadas de atencion al cliente en el ambito financiero.

El ajuste se llevo a cabo con la libreria `transformers` (tag `generated_from_trainer`) usando los primeros 450 ejemplos del split de entrenamiento y reservando los 113 restantes para evaluacion, tal como se propone en la Unidad 5 del Hugging Face Audio Course. Con 37,76 millones de parametros y un repositorio de 0,2 GB, es un modelo muy ligero pensado para prototipado rapido, experimentacion docente y despliegue en entornos con recursos muy limitados.

Su relevancia actual es acotada: no es un modelo de proposito general, sino una demostracion reproducible de fine-tuning de ASR con Whisper en un dominio concreto. Resulta util como punto de partida para quien quiera replicar el flujo de entrenamiento o adaptar Whisper a un corpus propio de llamadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion a traves de herramientas externas como llama.cpp/whisper.cpp) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-tiny`: un transformer encoder-decoder con 4 capas de encoder y 4 de decoder, 384 dimensiones de modelo y 6 cabezas de atencion, que procesa audio muestreado a 16 kHz convertido en espectrogramas log-Mel de 80 canales y genera tokens de texto de forma autoregresiva. El vocabulario multilingue de Whisper se conserva, aunque el ajuste se ha realizado unicamente sobre audio en ingles estadounidense.

El entrenamiento consistio en un fine-tuning supervisado sobre el subconjunto `en-US` de PolyAI/minds14: 450 ejemplos para entrenamiento y 113 para evaluacion. No se documenta en la informacion disponible el numero de pasos, la tasa de aprendizaje, el numero de epocas, el uso de tecnicas como RLHF/DPO ni si se aplico alguna estrategia de aumento de datos. Tampoco se indica si se congelaron capas del encoder o si se ajusto el modelo completo. La metrica reportada es el WER normalizado con el `BasicTextNormalizer` de Whisper sobre el split de evaluacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles estadounidense, orientado a grabaciones de llamadas de atencion al cliente del dominio MInDS-14.
- Transcripcion de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audios mas largos mediante la pipeline de `transformers`.
- Generacion de transcripciones con puntuacion y mayusculas basicas, segun el comportamiento estandar de Whisper.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles en la practica, aunque el tokenizador herede el vocabulario multilingue de Whisper.
- No incluye modo de razonamiento (etiquetas think), vision ni audio mas alla de la propia transcripcion.

## Casos de uso

- Prototipado docente de ASR: sirve para ilustrar el flujo completo de fine-tuning de Whisper con `transformers` y `datasets` sobre un corpus pequeno, replicando la Unidad 5 del Hugging Face Audio Course.
- Transcripcion de llamadas de atencion al cliente en ingles: el ajuste sobre MInDS-14 lo hace adecuado para transcribir grabaciones de soporte financiero con vocabulario y acustica similares al corpus de entrenamiento.
- Clasificacion posterior de intenciones en call centers: al generar transcripciones con un WER del 8,03 % en el dominio, puede alimentar pipelines de analitica de conversaciones y deteccion de motivos de llamada.
- Generacion de subtitulos en ingles para audios cortos: con 37,76 millones de parametros puede ejecutarse en CPU y generar subtitulos para clips de hasta 30 segundos en entornos sin GPU.
- Base para fine-tuning adicional en dominios especificos: al ser un checkpoint ligero y con licencia Apache 2.0, es un punto de partida barato para adaptar Whisper a otros corpus de llamadas o de voz en ingles.
- Evaluacion comparativa de tecnicas de ajuste: permite medir el efecto de hiperparametros o estrategias de congelacion de capas frente al Whisper-tiny original en un conjunto de evaluacion pequeno y reproducible.
- Despliegue en dispositivos con recursos muy limitados: su tamano reducido permite integraciones en aplicaciones de escritorio o moviles mediante `whisper.cpp` u ONNX Runtime, siempre que el dominio de audio sea cercano al de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| whisper-tiny-finetuned-minds14-en-US | MInDS-14 (en-US) | train[450:] | WER | 0,0803 |
| whisper-tiny-finetuned-minds14-en-US | MInDS-14 (en-US) | train[450:] | WER Ortho | 0,0802 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, LibriSpeech, Common Voice o MMLU) ni comparaciones con el modelo base `openai/whisper-tiny` sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32), aproximadamente 150-300 MB en fp16/bf16, dado que el modelo tiene 37,76 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100, H100 ni RTX 4090. Una GTX 1060, RTX 3060 o incluso una GPU integrada pueden ejecutar la inferencia sin problemas.
- Cabe holgadamente en GPU consumer y tambien en CPU; el cuello de botella real es el coste del preprocesado de audio (espectrograma Mel) y la generacion autoregresiva, no la memoria.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`, `whisper.cpp` (requiere conversion a GGUF), ONNX Runtime, o servidores como `whisper` de OpenAI o `faster-whisper` (CTranslate2) tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, Whisper-tiny procesa audio en tiempo real o mas rapido en CPU moderna, pero no se han publicado cifras concretas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| faizath/whisper-tiny-finetuned-minds14 | 37,76 M | Ventanas de 30 s | Apache 2.0 | Hugging Face | Fine-tune de Whisper-tiny en MInDS-14 en-US; WER 0,0803 en el split de evaluacion |
| openai/whisper-tiny | 37,76 M | Ventanas de 30 s | Apache 2.0 | Hugging Face / OpenAI | Modelo base multilingue; rendimiento en MInDS-14 no disponible en esta ficha |
| openai/whisper-base | 74,4 M | Ventanas de 30 s | Apache 2.0 | Hugging Face / OpenAI | Mayor tamano y, en general, menor WER que tiny; sin fine-tune en MInDS-14 |
| openai/whisper-small | 244 M | Ventanas de 30 s | Apache 2.0 | Hugging Face / OpenAI | Alternativa de mayor calidad para ASR en ingles; requiere mas recursos |

La comparativa se limita a la familia Whisper porque no se dispone de datos de otros modelos ASR en la informacion proporcionada. No se han publicado resultados comparativos directos entre este checkpoint y los modelos base de la tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Al estar ajustado solo sobre el subconjunto en-US de MInDS-14, hereda los sesgos acusticos y demograficos de ese corpus (llamadas de atencion al cliente en EE. UU.).
- Riesgo de alucinacion: Whisper puede generar texto inventado en segmentos con silencio, ruido o audio fuera de dominio; el ajuste en un corpus pequeno no elimina este comportamiento.
- Limitaciones de contexto e idioma: el modelo esta ajustado unicamente para ingles estadounidense; su rendimiento en otros idiomas o acentos no esta documentado y previsiblemente sera pobre. La ventana de audio es de 30 segundos por segmento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Whisper tiene su propia licencia Apache 2.0 y el dataset MInDS-14 debe revisarse por separado para usos derivados.
- Caveats para produccion: el entrenamiento se realizo con solo 450 ejemplos y la evaluacion con 113, lo que da una estimacion de WER con alta varianza; el checkpoint no ha sido validado en dominios distintos de MInDS-14. No se documentan procesos de verificacion de resultados ni pruebas de robustez frente a ruido.
- No se ha publicado informacion sobre cuantizacion especifica, latencia, throughput ni requisitos de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faizath/whisper-tiny-finetuned-minds14
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset PolyAI/minds14: https://huggingface.co/datasets/PolyAI/minds14
- Hugging Face Audio Course, Unidad 5: https://huggingface.co/learn/audio-course/chapter5/introduction
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
