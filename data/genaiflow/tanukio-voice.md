# Genaiflow/Tanukio-voice

## Resumen

Tanukio-voice es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicado por Genaiflow bajo la etiqueta de proyecto "Tanukio Studio". Se trata de un modulo de transcripcion de audio a texto derivado de la familia Whisper de OpenAI, que emplea una arquitectura transformer encoder-decoder entrenada originalmente sobre cientos de miles de horas de audio supervisado y pseudolabelado multilingue. El modelo hereda la base arquitectonica y el conocimiento multilingue del modelo original, y el autor lo presenta como el modulo oficial de voz de su suite Tanukio Studio.

La relevancia de este lanzamiento es limitada y debe interpretarse con cautela: la model card publicada es extremadamente escasa (apenas una linea descriptiva) y no documenta el corpus de ajuste, el proceso de entrenamiento, los idiomas cubiertos ni resultados de evaluacion. El repositorio registra cero descargas y cero interacciones en el momento de la consulta, y la fecha de creacion indicada (diciembre de 2026) es posterior a la de esta ficha, lo que sugiere un artefacto reciente o posiblemente incompleto. Para cualquier uso en produccion seria imprescindible validar el modelo contra el checkpoint base antes de adoptarlo.

Al estar basado en whisper-large-v3-turbo, se espera que conserve las caracteristicas generales de esa familia: aproximadamente 809 millones de parametros, soporte para transcripcion y traduccion de voz, y una ventana de audio de 30 segundos por segmento con procesamiento por ventanas deslizantes. No obstante, estos datos corresponden al modelo base y no han sido confirmados por el autor para este fine-tune concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (heredada de Whisper large-v3-turbo) |
| Parametros totales | no disponible (el modelo base whisper-large-v3-turbo tiene ~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es multilingue) |
| Licencia | MIT |
| Formato de pesos | no disponible (el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo: un transformer encoder-decoder con atencion estandar, donde el encoder procesa espectrogramas mel logaritmicos de audio y el decoder genera tokens de texto de forma autorregresiva. La variante "turbo" de Whisper reduce el numero de capas del decoder respecto a large-v3 para disminuir la latencia de inferencia manteniendo buena parte de la precision. El modelo base fue entrenado por OpenAI sobre una gran coleccion de audio multilingue con transcripciones supervisadas y pseudolabeladas, e incluye tareas de transcripcion, traduccion al ingles y deteccion de idioma mediante tokens de tarea.

No se dispone de informacion sobre el proceso de ajuste fino aplicado por Genaiflow: se desconoce el volumen y la composicion del corpus de audio utilizado, si hubo alguna fase de RLHF o preferencia, la duracion del entrenamiento, los hiperparametros o si se congelaron partes del modelo. La unica innovacion tecnica documentada es la propia de la familia base (procesamiento por ventanas de 30 segundos con contexto deslizante y tokens especiales de tarea e idioma). Cualquier afirmacion adicional sobre el entrenamiento de este checkpoint seria especulativa.

## Capacidades

- Transcripcion de voz a texto: se espera que herede la capacidad del modelo base para convertir audio en texto, aunque no hay validacion publicada para este fine-tune.
- Traduccion de voz al ingles: capacidad presente en Whisper large-v3-turbo; no confirmada explicitamente por el autor para este checkpoint.
- Deteccion automatica de idioma: funcionalidad nativa del modelo base mediante token de idioma; cobertura real no documentada.
- Procesamiento multilingue: presumible por herencia del modelo base, pero sin lista de idiomas publicada.
- Segmentacion con marcas de tiempo: el modelo base soporta timestamps a nivel de segmento; no verificado en este ajuste.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio generativo: no disponibles (es un modelo exclusivamente de reconocimiento de voz).

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede convertir el audio de una reunion en texto para su posterior resumen o indexacion, aprovechando el pipeline de ventanas deslizantes de Whisper para audio de larga duracion. Requiere validacion previa contra el checkpoint base.
- Subtitulado automatico de video: generacion de subtitulos con marcas de tiempo a partir de la pista de audio, integrable en herramientas de edicion o plataformas de publicacion de contenido.
- Dictado por voz en aplicaciones: integracion como motor ASR en editores de texto o herramientas de productividad, con la ventaja de una licencia MIT permisiva para uso comercial.
- Analisis de llamadas de atencion al cliente: transcripcion de grabaciones para extraer metricas, detectar temas recurrentes o alimentar sistemas de calidad, siempre que se cumplan los requisitos de privacidad y consentimiento.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos educativos o institucionales.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de podcasts o archivos historicos para habilitar busqueda por texto sobre el contenido hablado.
- Prototipado rapido en investigacion de ASR: al ser un fine-tune de un modelo ampliamente conocido y con licencia MIT, sirve como punto de partida para experimentos de adaptacion a dominios concretos, aunque su escasa documentacion limita su valor como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto. Como referencia, el modelo base whisper-large-v3-turbo (~809 M de parametros) requiere aproximadamente 6-8 GB en FP16 y alrededor de 2-3 GB en cuantizacion de 8 bits, aunque estas cifras no han sido verificadas para este ajuste.
- GPU recomendadas: no disponible. Por herencia del modelo base, una GPU con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti o superior) deberia ser suficiente en FP16; A100 o H100 solo serian necesarias para procesamiento por lotes a gran escala.
- Compatibilidad con GPU de consumo: probable en GPUs consumer con 8 GB o mas de VRAM, aunque no confirmado por el autor.
- Opciones de despliegue: no documentadas. El modelo base es compatible con frameworks como faster-whisper, whisper.cpp, Transformers o vLLM (soporte ASR), pero no hay confirmacion de que este checkpoint funcione en todos ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tanukio-voice (este modelo) | no disponible (~809 M por herencia) | no disponible (~30 s por ventana por herencia) | MIT | Hugging Face, 0 descargas |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por ventana | MIT | Hugging Face, ampliamente usado |
| openai/whisper-large-v3 | ~1.55 B | 30 s por ventana | MIT | Hugging Face, ampliamente usado |
| distil-whisper (variantes) | ~756 M (large-v3) | 30 s por ventana | MIT | Hugging Face |

La comparacion directa de rendimiento no es posible porque el autor no ha publicado metricas. Frente al checkpoint base, este fine-tune solo puede justificarse si demuestra mejoras medibles en el dominio objetivo, algo que actualmente no esta documentado.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe datos de entrenamiento, idiomas, evaluacion ni uso previsto, lo que impide verificar la calidad del ajuste.
- Riesgo de regresion respecto al modelo base: sin metricas publicadas, no puede descartarse que el fine-tune degrade el rendimiento general de Whisper large-v3-turbo.
- Sesgos desconocidos: al no documentarse el corpus de ajuste, se desconoce si el modelo ha heredado o amplificado sesgos de acento, genero, edad o variedad dialectal.
- Riesgo de alucinacion: los modelos Whisper son conocidos por generar texto plausible en segmentos de silencio o ruido; este comportamiento podria persistir o agravarse sin validacion.
- Cobertura idiomatica no confirmada: aunque el modelo base es multilingue, no hay lista de idiomas soportados para este checkpoint.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no exime de las obligaciones legales sobre privacidad de datos de audio ni de las condiciones de uso del modelo base de OpenAI.
- Estado del repositorio: cero descargas y cero interacciones en el momento de la consulta, ademas de una fecha de creacion futura, lo que sugiere que el artefacto no ha sido validado por la comunidad.
- No apto para produccion sin evaluacion previa: se recomienda comparar sistematicamente contra openai/whisper-large-v3-turbo en el dominio de interes antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Genaiflow/Tanukio-voice
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
