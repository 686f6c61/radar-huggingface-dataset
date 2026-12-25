# Ijiyoonie/Fukoiland

## Resumen

Fukoiland es un adaptador de tipo LoRA/adaptador de transformers publicado por el usuario Ijiyoonie sobre el modelo base FunAudioLLM/SenseVoiceSmall, un modelo de reconocimiento y procesamiento de voz de la familia SenseVoice. El adaptador esta orientado al idioma coreano (ko) y se distribuye bajo licencia BSD-2-Clause.

El modelo se presenta con pipeline "any-to-any" y fue afinado sobre el dataset JetBrains-Research/JuNE, una coleccion de datos de voz en coreano, con la metrica METEOR como referencia de evaluacion. La model card esta practicamente vacia: solo contiene metadatos YAML, sin descripcion tecnica, sin resultados de benchmarks ni instrucciones de uso.

Es relevante como ejemplo de adaptacion ligera de un modelo de audio pequeno y abierto (SenseVoiceSmall) a un idioma concreto, pero el adaptador tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad. La model card incluye un campo `new_version: Sandflow/dust-research-v1-9b` que apunta a una supuesta version posterior no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (adapter-transformers) sobre modelo base FunAudioLLM/SenseVoiceSmall; arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | BSD-2-Clause |
| Formato de pesos | Pesos de adapter-transformers (formato no especificado en la model card; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Fukoiland es un adaptador sobre FunAudioLLM/SenseVoiceSmall, un modelo de la familia SenseVoice orientado a reconocimiento y comprension de voz. La libreria indicada es `adapter-transformers`, lo que implica que el adaptador se carga sobre los pesos congelados del modelo base y anade modulos entrenables pequenos. La arquitectura concreta del adaptador, el rango, los modulos objetivo y el numero de parametros entrenables no aparecen en la model card.

El entrenamiento se realizo sobre el dataset JetBrains-Research/JuNE, centrado en coreano, con la metrica Usmankiani256/meteor como criterio de evaluacion. No se documentan numero de tokens, composicion del dataset, hiperparametros de entrenamiento, fases de RLHF/DPO ni innovaciones tecnicas. La model card menciona un campo `new_version` que apunta a Sandflow/dust-research-v1-9b, pero no se aporta informacion sobre que cambia respecto a esa version.

## Capacidades

- Procesamiento de audio y voz en coreano, heredado del pipeline any-to-any del modelo base SenseVoiceSmall.
- Reconocimiento de voz (ASR) en coreano, segun la tarea tipica de la familia SenseVoice.
- Generacion de texto derivada de la transcripcion o de la salida del adaptador.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitado a coreano (ko) segun la metadata.
- Modo de razonamiento o thinking: no documentado.
- Vision, audio de entrada adicional o cualquier otra modalidad: no documentada.

## Casos de uso

- Transcripcion de reuniones en coreano: el adaptador puede aplicarse sobre SenseVoiceSmall para convertir audio de reuniones en texto en coreano, aprovechando que el modelo base esta disenado para audio y el adaptador ajusta el comportamiento al idioma.
- Subtitulado de contenido audiovisual coreano: se usaria para generar subtitulos a partir de la salida ASR, integrante de un pipeline de video.
- Atencion al cliente en coreano: transcripcion de llamadas o mensajes de voz en un centro de contacto, con el modelo base procesando el audio y el adaptador adaptando el idioma.
- Analisis de voz en investigacion linguistica: uso en corpus de coreano, por ejemplo los derivados de JuNE, para extraer transcripciones y estudiarlas.
- Prototipado de interfaces de voz en coreano: integracion en aplicaciones de dictado o asistentes de voz para usuarios coreanos.
- Experimentos de adaptacion eficiente: por ser un adaptador de adapter-transformers, sirve como ejemplo de como ajustar SenseVoiceSmall a un idioma nuevo sin reentrenar el modelo completo.
- Evaluacion comparativa de adaptadores sobre SenseVoiceSmall: util para investigar el impacto de LoRA/adapters en un modelo de audio pequeno y abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia es la metrica Usmankiani256/meteor declarada en los metadatos, sin valores numericos asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo base SenseVoiceSmall es pequeno, pero no se documenta el tamano del adaptador ni el requisito concreto.
- GPU recomendadas: no disponibles. El modelo base SenseVoiceSmall es lo bastante pequeno para ejecutarse en GPU consumer, pero la model card no lo confirma.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano del modelo base es probable, pero no hay datos publicados.
- Opciones de despliegue: adapter-transformers (libreria indicada), sobre el modelo base FunAudioLLM/SenseVoiceSmall. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ijiyoonie/Fukoiland | No disponible | No disponible | No disponible (solo metrica METEOR declarada sin valor) | BSD-2-Clause | Hugging Face, 0 descargas |
| FunAudioLLM/SenseVoiceSmall (base) | No disponible en esta ficha | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Sandflow/dust-research-v1-9b | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card como nueva version |

No se han encontrado comparativas fiables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el adaptador solo declara el idioma coreano, sin analisis de sesgo.
- Riesgo de alucinacion: no documentado; al derivar de un modelo de audio, el riesgo se concentra en transcripciones erroneas o generacion de texto incoherente, pero no se ha evaluado.
- Limitaciones de contexto o idioma: el unico idioma declarado es el coreano (ko), por lo que no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Restricciones de licencia: BSD-2-Clause permite uso comercial y redistribucion con atribucion y texto de licencia. Sin embargo, la licencia del modelo base SenseVoiceSmall debe verificarse por separado para asegurar compatibilidad.
- Model card incompleta: no incluye descripcion del adaptador, rango, hiperparametros ni instrucciones de uso; no se puede reproducir facilmente.
- Sin validacion de la comunidad: 0 descargas y 0 likes; no hay evidencia externa de calidad.
- El campo `new_version` apunta a Sandflow/dust-research-v1-9b, una referencia sin documentacion en la model card; la relacion entre ambas versiones no esta clara.
- La libreria `adapter-transformers` tiene menor soporte ecosistema que `peft` o `transformers`; puede requerir dependencias especificas.
- No se documenta el formato de pesos exacto, lo que complica el despliegue en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Ijiyoonie/Fukoiland
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Dataset de entrenamiento: https://huggingface.co/datasets/JetBrains-Research/JuNE
- Metrica: https://huggingface.co/Usmankiani256/meteor
- Nueva version referenciada: https://huggingface.co/Sandflow/dust-research-v1-9b
