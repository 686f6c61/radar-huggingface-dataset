# mervinpraison/whisper-small-tamil-fleurs

## Resumen

Whisper-small-tamil-fleurs es un ajuste fino (fine-tuning) de openai/whisper-small, el modelo de reconocimiento automático del habla de OpenAI de 244 millones de parámetros, especializado en transcripción de tamil. Lo desarrolla mervinpraison, autor de la herramienta PraisonAI Train, y se entrenó sobre el split de entrenamiento en tamil del dataset google/fleurs, compuesto por 2.367 clips de habla leída procedentes de frases de Wikipedia con licencia CC-BY-4.0.

El modelo resuelve un problema concreto: el Whisper-small original rinde muy mal en tamil (72,3 % de WER en el test de FLEURS), y este ajuste reduce ese error a 44,0 % de WER y 12,2 % de CER, es decir, aproximadamente la mitad de error a nivel de carácter. Es relevante como ejemplo de ajuste ligero y reproducible: 420 pasos de entrenamiento en 7 minutos y 57 segundos sobre una única NVIDIA DGX Spark, con pérdida final de 0,213 y un pico de RAM de 5,9 GB.

Se trata de un modelo encoder-decoder transformer de tipo Whisper, con 241.734.912 parámetros reales según los pesos safetensors, publicado bajo licencia Apache 2.0 y orientado exclusivamente al idioma tamil. No es un modelo de propósito general ni compite con Whisper large: es una prueba de concepto de bajo coste que mejora sustancialmente la línea base en un idioma de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small de OpenAI) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estándar de Whisper); contexto textual no disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos safetensors es convertible a GGUF/INT8/FP16 con herramientas estándar |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Automatic speech recognition (transcripción) |
| Dataset de entrenamiento | google/fleurs, split tamil (2.233 filas de entrenamiento tras reservar 5 % para evaluación) |
| Modelo base | openai/whisper-small |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper-small sin modificaciones estructurales: un encoder que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto, con atención estándar y ventana de audio de 30 segundos. El ajuste fino se realizó con PraisonAI Train 0.2.14 (tarea `speech`) sobre una NVIDIA DGX Spark, con precisión bf16, batch de 16 por dispositivo, 3 épocas, learning rate de 1.0e-5 y warmup del 10 %.

El entrenamiento totalizó 420 pasos en 7 minutos y 57 segundos, con pérdida final de entrenamiento de 0,213 y un pico de 5,9 GB de RAM. El dataset de partida, FLEURS tamil, contiene 2.367 clips de habla leída; tras reservar un 5 % para evaluación quedaron 2.233 filas de entrenamiento. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa. La normalización de texto para evaluar aplicó Unicode NFC, minúsculas y eliminación de puntuación y símbolos, conservando los signos vocálicos del tamil.

## Capacidades

- Transcripción de voz a texto en tamil, con decodificación greedy y `language="tamil"`.
- Reconocimiento de habla leída procedente de frases de Wikipedia (dominio de FLEURS).
- Salida de texto con signos vocálicos tamil preservados en la evaluación.
- Uso mediante pipeline de Transformers (`automatic-speech-recognition`) con `task="transcribe"`.
- No se documenta soporte de traducción a inglés, tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.
- Capacidad multilingüe: únicamente tamil; el resto de idiomas de Whisper no se han evaluado tras el ajuste.

## Casos de uso

- Transcripción de audiolibros y contenido leído en tamil: el modelo está entrenado sobre habla leída de Wikipedia, por lo que es el escenario donde su WER de 44 % resulta más aprovechable, con revisión humana posterior.
- Generación de subtítulos para vídeos educativos en tamil: la ventana de 30 segundos por segmento permite procesar conferencias o tutoriales por bloques y concatenar las transcripciones.
- Indexación y búsqueda de archivos de audio en tamil: transcribir un archivo de entrevistas o podcasts para construir un índice de texto consultable, aceptando la tasa de error a nivel de palabra y corrigiendo términos clave.
- Prototipado rápido de asistentes de voz en tamil: al ocupar 1 GB de repositorio y ejecutarse en una sola GPU, sirve para validar pipelines de ASR antes de invertir en un modelo mayor.
- Investigación en ASR de bajos recursos: como referencia reproducible de ajuste ligero (420 pasos, 8 minutos) para comparar metodologías sobre FLEURS tamil.
- Preetiquetado de corpus de voz en tamil: generar transcripciones iniciales que anotadores humanos corrigen, reduciendo el coste frente a transcribir desde cero, dado el CER del 12,2 %.
- Evaluación comparativa de modelos Whisper: línea base ajustada frente a Whisper-small original para medir el impacto del fine-tuning en un idioma concreto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de FLEURS tamil (primeros 400 clips, decodificación greedy, `language="tamil"`):

| Modelo | WER | CER |
|---|---|---|
| openai/whisper-small | 72,3 % | 25,5 % |
| mervinpraison/whisper-small-tamil-fleurs | 44,0 % | 12,2 % |

No se han publicado resultados de benchmarks adicionales (p. ej. Common Voice tamil, MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,5-1 GB para los pesos (244 M de parámetros) más el overhead de activaciones y del pipeline; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; se ha entrenado en una NVIDIA DGX Spark y funciona en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer: sí, en modelos tan modestos como una GTX 1650 o una RTX 3050 portátil.
- Opciones de despliegue: pipeline de Transformers, vLLM (soporte de Whisper), faster-whisper, llama.cpp (con conversión a GGUF), TGI y servidores propios de PraisonAI.
- Latencia y throughput: no disponibles en la model card; el tiempo de entrenamiento (420 pasos en 7 min 57 s) no es indicativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER tamil (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mervinpraison/whisper-small-tamil-fleurs | 241,7 M | 30 s | 44,0 % | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s | 72,3 % | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| whisper-medium | 769 M | 30 s | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La model card recomienda explícitamente partir de un Whisper de mayor tamaño para uso real, dado que el 44 % de WER sigue siendo alto. No se dispone de cifras de WER tamil para whisper-medium ni whisper-large-v3 en la información proporcionada.

## Limitaciones y advertencias

- El WER del 44 % es elevado: los errores a nivel de palabra son frecuentes porque las palabras tamil son largas y un solo carácter erróneo invalida la palabra completa.
- El entrenamiento se hizo sobre habla leída y limpia de FLEURS; se espera un rendimiento peor en llamadas telefónicas, audio con ruido o habla coloquial.
- Los números hablados generan errores sistemáticos: los transcriptos de FLEURS a veces escriben cifras o palabras en inglés y el modelo sigue su propio criterio, lo que cuenta como error.
- Dataset pequeño (2.233 filas de entrenamiento) y solo 3 épocas; no se ha probado en otros corpus de tamil distintos de FLEURS.
- Solo cubre tamil; no se ha validado el resto de idiomas de Whisper tras el ajuste.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio o ruido, no cuantificado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que el rendimiento no es apto para producción sin revisión humana ni un modelo mayor.
- No hay datos de sesgos demográficos ni de variedades dialectales del tamil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mervinpraison/whisper-small-tamil-fleurs
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/google/fleurs
- Herramienta de entrenamiento: https://pypi.org/project/praisonai-train/
