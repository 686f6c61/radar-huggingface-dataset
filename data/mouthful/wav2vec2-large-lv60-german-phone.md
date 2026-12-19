# mouthful/wav2vec2-large-lv60-german-phone

## Resumen

mouthful/wav2vec2-large-lv60-german-phone es un modelo de reconocimiento fonetico (phone recognition) para aleman, desarrollado por el usuario mouthful. Se trata de un fine-tuning de facebook/wav2vec2-lv-60-espeak-cv-ft sobre datos abiertos de habla alemana, con el objetivo de transcribir audio a tokens IPA (International Phonetic Alphabet) usando el mismo vocabulario fonetico que su modelo base.

El modelo esta pensado para el juego de pronunciacion Mouthful, donde se utiliza para detectar que sonidos ha emitido el jugador. Con 315,8 millones de parametros y un tamaño de repositorio de 1,3 GB, es un modelo de tamano grande dentro de la familia wav2vec2, orientado a una tarea muy especifica: la transcripcion fonetica en aleman.

Su relevancia radica en que ofrece un modelo de reconocimiento fonetico aleman entrenado exclusivamente con datos de licencia abierta (FLEURS y Common Voice), lo que facilita su uso y redistribucion bajo licencia Apache-2.0 sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones de audio) |
| Parametros totales | 315.840.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada tipica de wav2vec2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un encoder transformer que procesa representaciones de audio auto-supervisadas y produce una secuencia de tokens. El modelo base, facebook/wav2vec2-lv-60-espeak-cv-ft, fue preentrenado con Libri-Light y ajustado con Common Voice (CC0), y emplea un vocabulario de tokens IPA (eSpeak). El fine-tuning de mouthful conserva ese mismo vocabulario fonetico.

El ajuste fino se realizo sobre aproximadamente 80 horas de audio aleman de licencia abierta: FLEURS aleman (CC BY 4.0, de Google) y Common Voice aleman (CC0, de Mozilla). El autor indica explicitamente que no se uso ningun corpus privado ni de solo investigacion. El error fonetico (phone error rate) en clips de FLEURS retenidos es del 12,7 % frente a transcripciones de eSpeak NG. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre el uso de tecnicas como RLHF o DPO, que no aplican de forma tipica a este tipo de modelos de reconocimiento.

## Capacidades

- Reconocimiento fonetico en aleman: transcribe audio a una secuencia de tokens IPA.
- Salida alineada con el vocabulario eSpeak del modelo base, lo que facilita la comparacion con transcripciones foneticas de referencia.
- Procesamiento de audio de habla continua (no solo palabras aisladas).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al aleman; no se ha entrenado para otros idiomas.
- No dispone de modo thinking ni de capacidades de audio mas alla del reconocimiento fonetico.

## Casos de uso

- Juego de pronunciacion (Mouthful): el modelo compara los fonemas emitidos por el jugador con los esperados para evaluar su pronunciacion en aleman, gracias a su salida en tokens IPA.
- Evaluacion de pronunciacion en aprendizaje de idiomas: permite detectar errores foneticos concretos en estudiantes de aleman comparando la transcripcion del modelo con una referencia.
- Investigacion en fonetica: sirve para obtener transcripciones foneticas automaticas de corpus de habla alemana con licencia abierta.
- Analisis de acento y variacion dialectal: al transcribir a IPA, permite estudiar diferencias foneticas entre hablantes o regiones.
- Sistemas de lectura asistida: puede integrarse en aplicaciones que verifican la lectura en voz alta de textos alemanes.
- Generacion de datos de entrenamiento: las transcripciones foneticas producidas pueden usarse para crear datasets etiquetados de fonemas en aleman.
- Integracion en pipelines de evaluacion de TTS: permite comparar la salida fonetica de un sistema de sintesis de voz con la de hablantes reales.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Phone error rate | 12,7 % | FLEURS aleman (clips retenidos, frente a transcripciones eSpeak NG) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 315,8 millones de parametros en precision completa (fp32) se situaria en torno a 1,3 GB de pesos, y en fp16 alrededor de 0,6-0,7 GB, sin contar activaciones ni buffers de audio.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer de gama media y alta (por ejemplo, RTX 3060 o superiores) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libres, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: al ser un modelo transformers con pesos safetensors, puede desplegarse con la libreria transformers de Hugging Face; no se ha confirmado soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-german-phone | 315,8 M | no disponible | 12,7 % PER en FLEURS aleman | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de reconocimiento fonetico en aleman | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base facebook/wav2vec2-lv-60-espeak-cv-ft es la alternativa mas directa, aunque no esta especializado en aleman. No se dispone de datos suficientes para comparar con otros modelos de reconocimiento fonetico aleman.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con FLEURS y Common Voice, puede heredar sesgos de esos corpus en cuanto a acentos, genero o condiciones de grabacion.
- Riesgo de alucinacion: en modelos de reconocimiento fonetico, el riesgo se manifiesta como transcripciones erroneas o inserciones de fonemas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: solo aleman; no se ha entrenado ni evaluado en otros idiomas. La ventana de audio no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor pide mantener el aviso de licencia y los creditos al redistribuir.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, lo que sugiere que no ha sido validado por la comunidad; el pipeline no esta definido en los metadatos; el error fonetico del 12,7 % puede ser insuficiente para aplicaciones que requieran alta precision; no se han publicado datos de latencia ni de consumo de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-german-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
