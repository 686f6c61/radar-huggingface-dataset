# finanfa-tech/finanfa-fon-asr-v6

## Resumen

finanfa-fon-asr-v6 es un modelo de reconocimiento automático del habla (ASR) especializado en fon (fɔngbè), una lengua del grupo gbe hablada principalmente en Benín. Lo desarrolla Finanfa Tech (AWADEME Ronaldo) partiendo de openai/whisper-small, afinado sobre el corpus J'aime Ma Langue y convertido a CTranslate2 en cuantización int8, lo que reduce el peso del repositorio a unos 0,2 GB.

La relevancia del modelo está en que el fon no figura entre las lenguas soportadas nativamente por Whisper. El autor resuelve esto forzando el token de idioma francés durante la decodificación, de modo que el modelo transcribe fon pese a que esa lengua no esté en la lista oficial. La versión 6 duplica los datos de entrenamiento respecto a la v5 (de 5.962 a 11.846 enunciados, 25 horas) y mejora el WER con tonos del 31,8 % al 29,7 % en precisión completa y al 31,6 % en la versión int8 publicada.

Se trata de un modelo pequeño y ligero, pensado para inferencia en CPU, con soporte explícito de los tonos del fon (diacríticos Unicode) y una licencia CC-BY-SA-4.0 heredada del corpus de entrenamiento. No es un modelo de propósito general: es una herramienta vertical para digitalización y transcripción de una lengua de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small), convertido a CTranslate2 |
| Parámetros totales | no disponible (Whisper-small tiene ~244 M en su forma original) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper) |
| Tipos de cuantización | int8 (versión publicada); precisión completa no publicada (pesos en privado) |
| Idiomas soportados | fon (fɔngbè); decodificación forzada con token de idioma francés |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | CTranslate2 (modelo convertido); pesos sin cuantizar no disponibles |

## Arquitectura y entrenamiento

El modelo es un Whisper-small afinado, es decir, un transformer encoder-decoder con atención estándar y procesamiento de audio en ventanas de 30 segundos a 16 kHz mono. Sobre esa base se aplicó un ajuste fino supervisado (no se menciona RLHF ni DPO) partiendo de la versión v5, que a su vez deriva de la v4. El entrenamiento usó 11.846 enunciados (25,0 horas, 368 hablantes) del corpus JML-fon-speech-v1, con transcripciones lingüísticas que conservan los tonos; solo se retiraron las comillas alrededor de nombres y palabras francesas.

Los hiperparámetros documentados son: tasa de aprendizaje 5e-6 con decaimiento lineal y 100 pasos de calentamiento, batch de 16, 3 épocas, precisión fp16, semilla 42 y una GPU Tesla T4 en Kaggle. El script conserva la mejor época según el WER de validación con tonos. La innovación práctica no está en la arquitectura sino en el flujo de trabajo: afinado sobre una lengua ausente del vocabulario de idiomas de Whisper, decodificación forzada al token francés y conversión a CTranslate2 int8 para despliegue en CPU con pérdida mínima (unos 1,9 puntos de WER con tonos respecto a precisión completa).

## Capacidades

- Transcripción de voz a texto en fon con conservación de tonos (diacríticos Unicode).
- Transcripción sin tonos como modo alternativo de evaluación y uso.
- Reconocimiento de habla leída, grabada en condiciones de teléfono por voluntarios.
- Inferencia en CPU mediante CTranslate2 con cuantización int8.
- Decodificación glotona (beam_size=1) y parámetros de generación ajustables (max_length, beam_size).
- Manejo de segmentos de audio de hasta 30 segundos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No soporta visión ni audio más allá de la transcripción.
- No genera marcas de tiempo (timestamps desactivados en el prompt de decodificación).

## Casos de uso

- Digitalización de corpus orales en fon: transcripción por lotes de grabaciones etnográficas o lingüísticas para construir archivos textuales buscables, aprovechando que el modelo conserva los tonos y que corre en CPU sin GPU dedicada.
- Subtitulado de material educativo en fon: procesamiento de lecciones grabadas de menos de 30 segundos por segmento, con revisión humana posterior dado el WER del ~25 % sin tonos.
- Preservación lingüística: generación de transcripciones base para proyectos de documentación de lenguas gbe, donde el coste de una primera pasada automática reduce el trabajo manual de anotación.
- Investigación en ASR de bajos recursos: el modelo sirve como línea base reproducible (test de 1.019 enunciados, 120 hablantes no vistos) para comparar técnicas de adaptación de Whisper a lenguas sin token propio.
- Aplicaciones de accesibilidad en Benín: transcripción de notas de voz en fon para usuarios que prefieren hablar antes que escribir, desplegable en servidores modestos por su tamaño int8 de 248 MB.
- Preprocesado para traducción: convertir audio en fon a texto que alimente un pipeline de traducción fon-francés, asumiendo revisión humana por la tasa de error.
- Evaluación comparativa de cuantización: el par v6 precisión completa / v6 int8 permite medir el impacto de int8 en una tarea real de ASR multilingüe de bajos recursos.

## Benchmarks y rendimiento

Test de 1.019 enunciados con 120 hablantes ausentes del entrenamiento. Decodificación glotona, texto en minúsculas y sin puntuación.

| Modelo | WER con tonos | WER sin tonos | CER con tonos | CER sin tonos |
|---|---|---|---|---|
| v4 | 86,2 % | 63,0 % | 37,6 % | 27,0 % |
| v5 (precisión completa) | 31,8 % | 25,2 % | 13,6 % | 10,6 % |
| v6 (precisión completa, no cuantizada) | 29,7 % | 23,1 % | 12,7 % | 9,9 % |
| v6 int8 (este repositorio) | 31,6 % | 25,2 % | 15,1 % | 12,4 % |

Validación (521 enunciados, 63 hablantes): 28,4 % de WER con tonos. La cuantización int8 cuesta aproximadamente 1,9 puntos de WER con tonos y 2,1 sin tonos respecto a precisión completa.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 pesa 248 MB y está pensado para CPU.
- GPU recomendadas: no necesarias. El entrenamiento se hizo en una Tesla T4; la inferencia documentada es en CPU.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU dedicada, dado el tamaño reducido del modelo convertido.
- Opciones de despliegue: CTranslate2 (librería nativa documentada), faster-whisper como ecosistema compatible; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación int8 se realizó en CPU sobre 1.019 enunciados sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (fon, con tonos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finanfa-fon-asr-v6 | ~244 M (Whisper-small) | 30 s de audio | 31,6 % (int8) / 29,7 % (fp) | CC-BY-SA-4.0 | Pública en HF |
| finanfa-fon-asr-v5 | ~244 M (Whisper-small) | 30 s de audio | 31,8 % (fp) | CC-BY-SA-4.0 | Pública en HF |
| openai/whisper-small | ~244 M | 30 s de audio | no disponible para fon (lengua no soportada) | MIT | Pública en HF |

No se dispone de datos de otros modelos ASR específicos para fon en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con habla leída grabada por teléfono; el habla espontánea, radio, conversaciones y entornos ruidosos no se han probado y el rendimiento puede ser mucho peor.
- El autor no ha verificado si el modelo ha olvidado lo que la v4 sabía sobre sus datos antiguos; no debe considerarse sustituto universal de v4.
- Errores frecuentes: tonos mal colocados, palabras unidas o separadas incorrectamente y nombres propios. Aproximadamente uno de cada cuatro palabras es errónea: no apto para decisiones importantes en salud, derecho o finanzas sin revisión humana.
- Solo procesa segmentos de menos de 30 segundos y no genera marcas de tiempo.
- Ante silencio o audio en otra lengua, Whisper puede inventar texto (alucinación).
- La decodificación debe forzar el token de idioma francés; sin él, el modelo puede producir salidas que no sean fon.
- Licencia CC-BY-SA-4.0: obliga a atribución a J'aime Ma Langue y a compartir las obras derivadas bajo la misma licencia, lo que condiciona el uso comercial.
- Los pesos sin cuantizar se conservan en privado; solo se distribuye la versión int8.
- Solo se ha usado aproximadamente el 19 % del corpus JML; el retorno por datos añadidos disminuye (duplicar datos aportó unos 2 puntos de WER) y se desconoce el límite de mejora.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finanfa-tech/finanfa-fon-asr-v6
- Versión anterior v5: https://huggingface.co/finanfa-tech/finanfa-fon-asr-v5
- Dataset JML-fon-speech-v1: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- DOI del corpus: 10.57967/hf/11698
- Modelo base: https://huggingface.co/openai/whisper-small
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
