# mouthful/wav2vec2-large-lv60-spanish-phone

## Resumen

mouthful/wav2vec2-large-lv60-spanish-phone es un modelo de reconocimiento de fonemas para espanol basado en la arquitectura wav2vec2-large, desarrollado por el usuario mouthful para su juego de pronunciacion Mouthful. El modelo toma audio en espanol y lo transcribe a una secuencia de simbolos IPA (Alfabeto Fonetica Internacional), usando el mismo vocabulario de fonemas que su modelo base facebook/wav2vec2-lv-60-espeak-cv-ft.

Se trata de un fine-tuning del checkpoint facebook/wav2vec2-lv-60-espeak-cv-ft sobre aproximadamente 78 horas de audio en espanol de fuentes abiertas (FLEURS y Common Voice 17.0). Con 315,8 millones de parametros y licencia Apache-2.0, es relevante para desarrolladores que necesitan evaluacion de pronunciacion, transcripcion fonetica o sistemas de ensenanza de idiomas sin depender de corpus privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | 315.840.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la longitud de la entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (espanol) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2-large, un encoder transformer que procesa representaciones latentes extraidas de la forma de onda mediante una pila de capas convolucionales. El modelo base facebook/wav2vec2-lv-60-espeak-cv-ft fue preentrenado con Libri-Light y ajustado con Common Voice (CC0) para emitir tokens IPA via eSpeak NG. Sobre ese checkpoint, mouthful realizo un fine-tuning adicional con aproximadamente 78 horas de audio en espanol: FLEURS espanol (Latinoamerica, CC BY 4.0) y Common Voice espanol (CC0).

El autor indica explicitamente que no se uso ningun corpus privado ni de investigacion restringida. El error de fonema (phone error rate) en clips held-out de FLEURS es del 23,1 % frente a transcripciones de eSpeak NG. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento de fonemas en espanol con salida en simbolos IPA.
- Transcripcion fonetica de audio para evaluacion de pronunciacion.
- Deteccion de los sonidos concretos emitidos por un hablante (uso principal en el juego Mouthful).
- Procesamiento de audio de fuentes abiertas (FLEURS, Common Voice) con calidad variable.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de audio.
- Capacidad multilingue limitada al espanol.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Evaluacion de pronunciacion en apps de aprendizaje de idiomas: el modelo transcribe el audio del estudiante a fonemas IPA y permite comparar contra la pronunciacion objetivo, gracias a su entrenamiento especifico en fonemas espanoles.
- Juegos de pronunciacion (caso original de Mouthful): identificar que sonidos ha emitido el jugador para validar la respuesta en tiempo real.
- Herramientas de analisis fonetico para linguistas: generar transcripciones IPA automaticas de grabaciones en espanol sin necesidad de anotacion manual.
- Sistemas de subtitulado fonetico o asistencia a personas con discapacidad auditiva: convertir audio en representaciones foneticas que alimenten interfaces visuales.
- Investigacion en reconocimiento de habla: servir como componente fonetico en pipelines de ASR hibridos o para analisis de errores de pronunciacion.
- Control de calidad de locuciones: detectar desviaciones foneticas en audios grabados para doblaje o sintesis de voz.
- Filtrado de datos de audio: clasificar clips por contenido fonetico antes de entrenar otros modelos de habla.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Phone error rate (FLEURS held-out) | 23,1 % | Transcripciones eSpeak NG |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en precision completa (fp32) para los 315,8 millones de parametros; alrededor de 650 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100 o RTX 4090 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de texto generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouthful/wav2vec2-large-lv60-spanish-phone | 315,8 M | no disponible | PER 23,1 % en FLEURS | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-lv-60-espeak-cv-ft | ~315 M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-large-xlsr-53-spanish | ~300 M | no disponible | no disponible | Apache-2.0 | Hugging Face |

El modelo de mouthful es un fine-tuning directo del checkpoint de Facebook, por lo que comparte arquitectura y vocabulario IPA con el, pero anade ajuste especifico sobre FLEURS y Common Voice en espanol.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el entrenamiento con FLEURS (Latinoamerica) y Common Voice puede no representar todas las variantes del espanol.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir transcripciones foneticas erroneas con audio ruidoso o acentos no representados.
- Limitaciones de contexto o idioma: solo espanol; no soporta otros idiomas ni tareas de texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor exige mantener el aviso de licencia y los creditos al redistribuir.
- Caveats para produccion: el PER del 23,1 % indica un margen de error considerable; para aplicaciones criticas se recomienda validar con datos propios. El modelo no ha sido evaluado en dominios distintos a FLEURS/Common Voice.

## Enlaces

- Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-spanish-phone
- Modelo base: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
