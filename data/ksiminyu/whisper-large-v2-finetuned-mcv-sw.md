# ksiminyu/whisper-large-v2-finetuned-mcv-sw

## Resumen

Whisper large-v2 finetuned mcv-sw es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario ksiminyu. Se trata de un ajuste fino de openai/whisper-large-v2 sobre el subconjunto de suajili (sw) del corpus Common Voice 26.0, con el objetivo de mejorar la transcripcion de voz leida en kiswahili respecto al modelo base multilingue. El modelo resuelve la tarea de convertir audio en texto para suajili, un idioma con recursos limitados en comparacion con las lenguas mayoritarias.

Arquitectura transformer encoder-decoder propia de la familia Whisper, con 1.543.304.960 parametros totales y pesos en formato safetensors. La ventana de contexto de audio es de 30 segundos por segmento, el estandar de Whisper. El ajuste se realizo sobre 70,24 horas de audio de entrenamiento y se detuvo a los 4.900 pasos con early stopping sobre la tasa de error de palabras (WER) de validacion.

Es relevante para desarrolladores e investigadores que necesiten transcripcion de suajili en aplicaciones de voz, dado que parte de un modelo robusto y se evalua con metricas concretas (WER 0,1696 y CER 0,0578) sobre un corpus publico. Su licencia MIT facilita el uso comercial, aunque el alcance esta limitado a voz leida y clips cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | 1.543.304.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (estandar Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | suajili (sw) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v2 de OpenAI: un transformer encoder-decoder con atencion completa, disenado para transcripcion y traduccion de voz. El ajuste fino se realizo sobre el subconjunto de suajili de `mozilla-foundation/common_voice_26_0`, compuesto por grabaciones de voz leida de frases de Wikipedia en kiswahili y actividades de escritura comunitaria. Los splits empleados fueron 70,24 horas de entrenamiento, 18,44 horas de desarrollo y 18,65 horas de test, con una duracion media de clip de aproximadamente 5,4 a 5,6 segundos.

Los hiperparametros se seleccionaron mediante busqueda en rejilla con Optuna (`GridSampler`, 1.000 pasos por trial) sobre tasa de aprendizaje, weight decay, planificador y variante de Whisper. La configuracion final uso learning rate 5e-05, weight decay 0,1, planificador lineal sin warmup, batch size 32 por dispositivo, precision bf16 y optimizador AdamW. El entrenamiento se ejecuto en una NVIDIA B300 SXM6 AC (135 GB) durante hasta 10.000 pasos, deteniendose a los 4.900 por early stopping (paciencia 5) sobre `eval_wer`. No se aplico spec augment ni dropout de atencion o activacion.

## Capacidades

- Reconocimiento automatico del habla en suajili sobre audio de voz leida.
- Transcripcion de clips cortos (duracion media de entrenamiento en torno a 5,4 segundos).
- Manejo de segmentos de audio de hasta 30 segundos por inferencia, segun el estandar de Whisper.
- Generacion de transcripciones con puntuacion y mayusculas propias del formato Whisper.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al suajili tras el ajuste fino.
- No se documentan capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de audiolibros y contenido leido en suajili: el modelo esta entrenado sobre voz leida con clips cortos, por lo que es adecuado para narraciones y textos locutados segmentados en fragmentos de pocos segundos.
- Subtitulado de videos educativos en kiswahili: se puede dividir el audio en segmentos de hasta 30 segundos y transcribir cada uno, aprovechando la ventana estandar de Whisper.
- Digitalizacion de corpus de voz comunitaria: util para convertir grabaciones de Common Voice u otros corpus de voz leida en texto para investigacion linguistica.
- Accesibilidad para personas con discapacidad auditiva en contenido en suajili: generacion de transcripciones de material hablado previamente grabado.
- Creacion de datasets de texto a partir de audio para entrenamiento de modelos de lenguaje en suajili: el modelo puede servir como etiquetador automatico de audio leido, con revision humana posterior.
- Prototipos de asistentes de voz para lectura de noticias o documentos: al limitarse a voz leida, encaja en escenarios de lectura de textos estructurados mas que en conversacion espontanea.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER | 0,1696 |
| CER | 0,0578 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las metricas corresponden a la evaluacion del autor sobre el split de test de Common Voice 26.0 en suajili.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 6-7 GB solo para pesos, mas memoria para activaciones y buffer de audio.
- VRAM estimada en bf16/fp16: aproximadamente 3-4 GB para pesos, con margen adicional para el encoder de audio.
- GPU recomendadas: NVIDIA A100, H100 o B300 para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o similares con 24 GB para inferencia comoda.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en cuantizacion o precision reducida; en fp32 puede requerir 12 GB o mas.
- Opciones de despliegue: transformers con pipeline de ASR, vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper de forma estandar, alternativas como faster-whisper, WhisperX o TGI con soporte de Whisper segun version.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ksiminyu/whisper-large-v2-finetuned-mcv-sw | 1.543.304.960 | 30 s por segmento | suajili | MIT | Hugging Face |
| openai/whisper-large-v2 | 1.550 millones aprox. | 30 s por segmento | multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | 30 s por segmento | multilingue | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. El modelo ajustado deberia superar al base en suajili sobre voz leida de Common Voice, pero no se aportan cifras del base para contrastar.

## Limitaciones y advertencias

- Entrenado exclusivamente con voz leida y clips cortos (media 5,4 s), por lo que puede degradarse en habla espontanea, conversacional o telefonica.
- Los prestamos linguisticos y las entidades nombradas son la categoria con mas errores segun el autor.
- Riesgo de alucinacion tipico de Whisper en segmentos con ruido, silencio o audio no reconocible.
- Cobertura limitada al suajili; no se garantiza un buen rendimiento en otros idiomas tras el ajuste fino.
- El corpus Common Voice es de origen colaborativo y puede contener sesgos de pronunciacion, acento y dominio.
- Licencia MIT permite uso comercial, pero el modelo base Whisper large-v2 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- Solo 42 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- No se documentan pruebas en produccion ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksiminyu/whisper-large-v2-finetuned-mcv-sw
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Dataset Common Voice 26.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_26_0
