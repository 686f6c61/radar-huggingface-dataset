# nadinev/naija-voice-model

## Resumen

Naija voice model es un ajuste fino mediante LoRA del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-large-v3-turbo`, orientado especificamente al reconocimiento de ingles nigeriano y acentos del oeste de Africa. Lo publica el usuario nadinev en Hugging Face bajo licencia Apache 2.0, aunque el repositorio esta restringido (gated) y requiere aceptar condiciones de acceso. El modelo resuelve un problema concreto: los sistemas ASR generalistas rinden peor ante variantes del ingles con acento marcado, y este adaptador busca mejorar la transcripcion en ese dominio.

Tecnicamente se trata de un adaptador LoRA sobre la arquitectura Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder especializado en speech-to-text con unos 809 millones de parametros totales en los pesos publicados y un repositorio de 1,6 GB. La ventana de contexto y la tokenizacion son las heredadas de Whisper, y el modelo esta pensado para audio en ingles, con enfasis en nigerian english.

Su relevancia es acotada pero clara: cubre un nicho linguistico poco atendido (variedades del ingles africano) con una licencia permisiva y un formato compatible con la libreria `transformers` y el pipeline `automatic-speech-recognition`. No obstante, la informacion publica disponible es muy escasa (4 descargas y 1 like en el momento de redactar esta ficha), por lo que debe evaluarse con cautela antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder para ASR) con ajuste fino LoRA |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Whisper large-v3-turbo; Whisper procesa audio en ventanas de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de transformers, no confirmado por el autor) |
| Idiomas soportados | en (ingles), con enfasis en nigerian english |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-large-v3-turbo |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, la variante optimizada de Whisper large-v3 que reduce el numero de capas del decoder para acelerar la inferencia manteniendo calidad cercana al modelo completo. Sobre esa base se aplica un ajuste fino mediante LoRA (Low-Rank Adaptation), una tecnica que congela los pesos originales e inserta matrices de bajo rango entrenables, lo que permite adaptar el modelo a un dominio concreto con un coste computacional reducido y un incremento minimo del tamano del repositorio.

No se dispone de informacion publica sobre el dataset de entrenamiento (numero de horas de audio, composicion, procedencia de las grabaciones, procesos de limpieza), ni sobre si se aplicaron tecnicas adicionales como especificacion de decodificacion o aumentacion de datos. Tampoco se documenta el numero de pasos de entrenamiento ni los hiperparametros de LoRA (rango, alpha, modulos objetivo). Todo ello debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en ingles, con especializacion en nigerian english y acentos del oeste de Africa.
- Transcripcion de audio a texto mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de traduccion, deteccion de idioma, diarizacion, timestamps a nivel de palabra ni tool calling.
- No se documentan capacidades multimodales mas alla del audio de entrada propio de Whisper.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas de equipos con hablantes de ingles nigeriano: el ajuste LoRA sobre Whisper large-v3-turbo mejora la precision frente al modelo base en ese acento, reduciendo errores en nombres propios y terminologia local.
- Subtitulado de contenido audiovisual africano: util para plataformas de video que necesitan subtitulos en ingles de producciones nigerianas, aprovechando la ventana de 30 s por segmento de Whisper.
- Atencion al cliente en centros de contacto con agentes o clientes de Nigeria: permite transcribir conversaciones para analitica, control de calidad o generacion de resumenes posteriores.
- Investigacion linguistica y sociolinguistica: corpus de transcripciones de habla nigeriana para estudios de variacion del ingles, con la ventaja de una licencia Apache 2.0 que facilita la publicacion de resultados.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en ingles nigeriano.
- Preprocesado en pipelines de voz a texto para asistentes virtuales orientados al mercado nigeriano, donde los ASR genericos fallan con mayor frecuencia.
- Generacion de datos etiquetados: transcripcion masiva de audio para construir datasets de entrenamiento de otros modelos de NLP en variantes africanas del ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~809 M de parametros, la inferencia en fp16 requiere aproximadamente 1,6-2 GB de VRAM, mas el overhead de activaciones y del procesador de audio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) pueden ejecutarlo con holgura. En entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque permitirian mayor throughput por batching.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition`, endpoints de Hugging Face (el modelo esta marcado como compatible), y potencialmente `whisper.cpp` o `faster-whisper` si se exportan los pesos (no confirmado por el autor).
- Latencia y throughput estimados: no disponibles; dependen del hardware, la duracion del audio y el tamano de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| nadinev/naija-voice-model | 808.878.080 | ventanas de 30 s (Whisper) | en (nigerian english) | apache-2.0 | gated |
| openai/whisper-large-v3-turbo | ~809 M | ventanas de 30 s | multilingue (99 idiomas) | apache-2.0 | abierto |
| openai/whisper-large-v3 | ~1.550 M | ventanas de 30 s | multilingue (99 idiomas) | apache-2.0 | abierto |

La comparacion directa con el modelo base es la mas informativa: `naija-voice-model` sacrifica cobertura multilingue a cambio de una supuesta mejora en ingles nigeriano, sin documentar publicamente la magnitud de esa mejora. Frente a `whisper-large-v3` completo, este modelo es aproximadamente la mitad en parametros, lo que reduce coste de inferencia a cambio de menor capacidad general.

## Limitaciones y advertencias

- No se han publicado metricas de evaluacion (WER, CER) que cuantifiquen la mejora frente al modelo base; la eficacia del ajuste LoRA es, por tanto, no verificada publicamente.
- El modelo solo declara soporte para ingles; no se garantiza comportamiento correcto en otros idiomas ni en code-switching ingles-nigeriano.
- Riesgo de alucinacion tipico de Whisper: en audio con ruido, silencios largos o habla no inglesa puede generar texto inventado o repetitivo.
- Posibles sesgos derivados del dataset de ajuste no documentado: sobrerrepresentacion de determinados registros, generos o regiones de Nigeria.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de despliegues y la integracion en CI/CD.
- Licencia Apache 2.0 permisiva para uso comercial, pero al derivar de Whisper conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Escasa adopcion (4 descargas, 1 like): no hay evidencia de comunidad, issues resueltos ni validacion independiente.
- No se documentan hiperparametros de LoRA ni el procedimiento de entrenamiento, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nadinev/naija-voice-model
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (referenciado en los tags): https://arxiv.org/abs/2212.04356
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
