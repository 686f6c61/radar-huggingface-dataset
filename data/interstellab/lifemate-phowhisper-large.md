# InterstellaB/LifeMate-PhoWhisper-large

## Resumen

LifeMate-PhoWhisper-large es un modelo de reconocimiento automático del habla (ASR) para vietnamita, publicado por InterstellaB como primer componente de su solución para el Zalo AI Challenge 2026. Se trata de un fine-tuning completo de `vinai/PhoWhisper-large` (aproximadamente 1.609 millones de parámetros) sobre el audio de entrenamiento de la competición, durante 13 épocas con una tasa de aprendizaje de 1e-5.

La particularidad del modelo es el entrenamiento con *vocabulary prompts*: permite pasar nombres propios, nombres de aplicaciones y códigos relacionados con la petición como `prompt_ids`, de forma que la transcripción se sesga hacia ese vocabulario específico. Un 30 % de los clips de entrenamiento se procesaron sin prompt, por lo que el modelo también funciona en modo estándar sin indicaciones.

Su relevancia es acotada pero práctica: cubre un caso concreto (ASR vietnamita con vocabulario personalizado o de dominio) sobre una arquitectura Whisper large bien conocida y con licencia permisiva BSD-3-Clause, lo que facilita su integración en producción sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), fine-tuning de `vinai/PhoWhisper-large` |
| Parametros totales | 1.609.692.160 (~1.61 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s estándar de Whisper, según la arquitectura base) |
| Tipos de cuantizacion | no disponible de forma explícita; el ejemplo de uso emplea float16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper estándar de tipo encoder-decoder transformer, heredada de `vinai/PhoWhisper-large`. El fine-tuning se realizó sobre los pesos completos del modelo base durante 13 épocas con learning rate de 1e-5, usando el audio de entrenamiento de la Zalo AI Challenge 2026.

Las técnicas de aumento de datos aplicadas fueron: variación de velocidad, ruido, simulación de canal de radio y SpecAugment. Además, el entrenamiento incorporó *vocabulary prompting* mediante `prompt_ids`, con un 30 % de los clips sin prompt para mantener el comportamiento estándar. No se indica el número total de tokens ni la composición detallada del dataset, y los datos de la competición no se publican. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla en vietnamita (`automatic-speech-recognition`).
- Sesgo de transcripción mediante vocabulario personalizado: nombres propios, nombres de aplicaciones y códigos pasados como `prompt_ids`.
- Funcionamiento tanto con prompt como sin él (el 30 % del entrenamiento se hizo sin prompt).
- Robustez prevista frente a variaciones de velocidad, ruido, canal de radio y SpecAugment gracias al aumento de datos.
- Compatible con `transformers` (`WhisperForConditionalGeneration` y `WhisperProcessor`) y con endpoints de inferencia.
- Decodificación con `num_beams=4` y modo greedy disponibles; idioma y tarea deben fijarse explícitamente (`language="vi"`, `task="transcribe"`).
- No se documentan capacidades de traducción, tool calling, agentes, razonamiento multi-paso ni multimodalidad adicional.

## Casos de uso

- Reconocimiento del habla en vietnamita dentro de asistentes y aplicaciones del concurso LifeMate: el modelo transcribe audio de 16 kHz mono y, al fijar `language="vi"`, cubre el caso de uso principal para el que fue ajustado.
- Transcripción con vocabulario de dominio (nombres de apps o códigos): introduciendo esos términos en `prompt_ids`, se reduce la probabilidad de transcribir mal nombres propios o identificadores frecuentes en la aplicación.
- Servicios de transcripción de audio telefónico o de radio: el entrenamiento con ruido y simulación de canal de radio apunta a mejorar la transcripción en condiciones degradadas.
- Procesamiento por lotes con frameworks de inferencia: al ser compatible con `transformers` y safetensors, se puede carga en float16 para servir peticiones en GPU.
- Generación de subtítulos para contenido en vietnamita: el modelo estándar Whisper con fine-tuning específico cubre segmentos cortos de audio.
- Integración en pipelines de voz de agentes de atención al cliente: combinar la transcripción con prompts de vocabulario (nombres de productos o servicios) facilita transcripciones coherentes con el dominio del negocio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de pesos: aproximadamente 1.61 mil millones de parámetros; el repositorio ocupa 3.2 GB (pesos en safetensors).
- Inferencia en float16: alrededor de 3,2 GB de VRAM para cargar los pesos más memoria adicional para activaciones y atención, por lo que se estima necesario aproximadamente 4-6 GB de VRAM como mínimo práctico (estimación no publicada por el autor).
- Cabe en GPU de consumo: sí, presumiblemente en tarjetas con 6-8 GB de VRAM o superiores (p. ej. RTX 3060, RTX 3070, RTX 4060, RTX 4090) tanto en float16; no se confirma en tarjetas integradas.
- GPU de centro de datos: A100, H100 y L4 son adecuadas pero sobredimensionadas para un modelo de ~1.6 B parametros.
- Opciones de despliegue: `transformers` (ejemplo del autor con `dtype=torch.float16` en CUDA), endpoints compatibles de Hugging Face; no se documenta compatibilidad probada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Notas |
|---|---|---|---|---|
| LifeMate-PhoWhisper-large | ~1.61 B | vi | BSD-3-Clause | Fine-tuning de PhoWhisper-large con vocabulary prompting |
| vinai/PhoWhisper-large | ~1.61 B | vi | BSD-3-Clause | Modelo base; sin vocabulary prompting específico |
| Whisper large (OpenAI) | ~1.55 B | multilingüe | MIT (según variante) | Original multilingüe; no específico para vietnamita |
| Whisper large-v3 | ~1.55 B | multilingüe | MIT | Referencia general para ASR multilingüe |

No se dispone de benchmarks comparativos publicados para LifeMate-PhoWhisper-large, por lo que la comparativa se limita a parámetros, idioma y licencia.

## Limitaciones y advertencias

- El modelo solo está ajustado para vietnamita; no se debe esperar buen rendimiento en otros idiomas.
- No se publican métricas de evaluación (WER/CER); el rendimiento real frente a PhoWhisper-large no está cuantificado.
- No se publica la composición del dataset de entrenamiento de la competición, lo que complica evaluar sesgos y generalización.
- La ventana de audio estándar de Whisper (30 s) no se documenta explícitamente; audios más largos requieren fragmentación previa.
- El uso de `prompt_ids` mal construidos puede sesgar la transcripción; conviene validar la lista de vocabulario en producción.
- La licencia BSD-3-Clause permite uso comercial con cumplimiento de atribución y cláusula de no respaldo; no se mencionan restricciones adicionales, pero conviene revisar el aviso de licencia del modelo base.
- Numero de descargas y uso muy bajo (40 descargas, 1 like a la fecha de la ficha), por lo que no existe validación comunitaria extensiva.
- No se documenta cuantizaciones GGUF/4-bit, lo que limita el despliegue en CPU o entornos muy restringidos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/InterstellaB/LifeMate-PhoWhisper-large
- Modelo base: https://huggingface.co/vinai/PhoWhisper-large
- Codigo de la solucion (incluye pipeline de vocabulary prompting): https://github.com/Lam03tn/ZAIC-2026-Lifemate
- Model card: https://huggingface.co/InterstellaB/LifeMate-PhoWhisper-large/blob/main/README.md
