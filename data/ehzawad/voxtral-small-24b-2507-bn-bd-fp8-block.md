# ehzawad/Voxtral-Small-24B-2507-bn-BD-FP8-Block

## Resumen

Voxtral-Small-24B-2507-bn-BD-FP8-Block es una cuantizacion en FP8 por bloques del modelo ehzawad/Voxtral-Small-24B-2507-bn-BD, un ajuste fino de Voxtral Small 24B (Mistral AI) especializado en reconocimiento automatico del habla en bengali de Bangladesh. El modelo resuelve la transcripcion de audio en una variante linguistica concreta del bengali, un idioma con recursos limitados en comparacion con el ingles o el chino, y lo hace sobre una base multimodal audio-texto de 24 000 millones de parametros.

La relevancia de esta publicacion es doble. Por un lado, adapta un modelo de audio de gran escala a una variedad dialectal poco cubierta por los sistemas comerciales. Por otro, ofrece una version cuantizada a FP8 con compresion por bloques (compressed-tensors) pensada para servir en vLLM, lo que reduce los requisitos de memoria respecto a los pesos en BF16. El repositorio ocupa 52,6 GB y contiene 24 261 800 960 parametros segun los safetensors publicados.

La licencia es `ehzawad-research-noncommercial-1.0`, de tipo research-only y no comercial, y el acceso esta restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo esta etiquetado como `automatic-speech-recognition` y su idioma declarado es `bn` (bengali).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Voxtral Small 24B, multimodal audio-texto) |
| Parametros totales | 24 261 800 960 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con compresion por bloques (compressed-tensors) |
| Idiomas soportados | bengali (bn), variante de Bangladesh; resto no disponible |
| Licencia | ehzawad-research-noncommercial-1.0 (research-only, no comercial) |
| Formato de pesos | safetensors (formato vLLM, compressed-tensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Voxtral Small 24B, del que deriva, es un modelo multimodal de Mistral AI orientado a audio y texto; esta version concreta es un ajuste fino sobre la variante bengali de Bangladesh (ehzawad/Voxtral-Small-24B-2507-bn-BD), que a su vez parte de Voxtral Small 24B 2507. No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica documentada en este repositorio es la cuantizacion: los pesos se han convertido a FP8 con compresion por bloques mediante compressed-tensors, un esquema que agrupa los valores en bloques y aplica escalas por bloque en lugar de por tensor completo. Esto permite servir el modelo en vLLM con menor huella de memoria y mantiene la compatibilidad con el pipeline de `automatic-speech-recognition`. No se especifican los detalles del calibrado ni el tamano de bloque empleado.

## Capacidades

- Reconocimiento automatico del habla (ASR) en bengali de Bangladesh, tarea principal del modelo.
- Transcripcion de audio a texto con la etiqueta de pipeline `automatic-speech-recognition`.
- Integracion con vLLM como motor de inferencia, gracias al formato compressed-tensors en FP8.
- Capacidades multilingues: solo se declara bengali (`bn`); no hay informacion sobre otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio adicional): no disponible; el modelo base Voxtral es multimodal audio-texto, pero no se detalla en esta ficha.

## Casos de uso

- Transcripcion de reuniones y entrevistas en bengali: el modelo convierte audio de hablantes de Bangladesh en texto, adecuado para actas, subtitulado y archivo documental en organizaciones que operan en la region.
- Subtitulado y doblaje de contenido audiovisual: permite generar transcripciones en bengali para videos, cursos o material formativo, que despues se traducen o se usan como subtitulos.
- Atencion al cliente por voz en bengali: la transcripcion de llamadas permite alimentar sistemas de analitica, busqueda y control de calidad sobre conversaciones telefonicas.
- Investigacion linguistica y sociolinguistica: util para construir corpus de bengali de Bangladesh, estudiar variacion dialectal y entrenar modelos posteriores con datos transcritos.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en comunidades bengaliparlantes, con el modelo servido en vLLM para procesar lotes de audio.
- Documentacion clinica o legal dictada en bengali: transcripcion de notas de voz para su posterior revision y edicion por parte de profesionales.
- Evaluacion comparativa de ASR de bajo recurso: al estar cuantizado en FP8 y disponible para vLLM, sirve como referencia reproducible en experimentos academicos sobre ASR en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 24 261 800 960 parametros en FP8 (1 byte por parametro), los pesos ocupan aproximadamente 24,3 GB; hay que sumar la cache KV y los buffers de audio, por lo que se recomienda al menos 32-40 GB de VRAM para lotes pequenos.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB queda al limite y probablemente no permite cargar el modelo completo con cache KV suficiente.
- Cabe en consumer GPU: solo en GPUs con 24 GB o mas y con margen muy ajustado; no es una opcion fiable en tarjetas de 16 GB o menos.
- Opciones de despliegue: vLLM es la opcion documentada por la libreria del repositorio; llama.cpp, Ollama y TGI no estan confirmados para este formato compressed-tensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voxtral-Small-24B-2507-bn-BD-FP8-Block | 24 261 800 960 | no disponible | research-only, no comercial | gated en Hugging Face |
| ehzawad/Voxtral-Small-24B-2507-bn-BD (base) | 24 261 800 960 | no disponible | no disponible | Hugging Face |
| Voxtral Small 24B (Mistral AI) | 24 000 millones (aprox.) | no disponible | no disponible en esta ficha | Hugging Face / Mistral |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `ehzawad-research-noncommercial-1.0`: uso exclusivamente de investigacion, prohibido el uso comercial sin autorizacion explicita.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Especializado unicamente en bengali de Bangladesh; el rendimiento en otras variedades del bengali o en otros idiomas no esta documentado.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos no representados en el ajuste o solapamiento de hablantes; no hay evaluacion publicada que lo cuantifique.
- Sesgos conocidos: no disponibles; al derivar de un ajuste sobre una variedad dialectal concreta, puede infrarepresentar otras variantes regionales.
- La cuantizacion FP8 puede introducir una perdida de precision respecto al modelo base en BF16; no se ha publicado una comparacion de calidad entre ambas versiones.
- El formato compressed-tensors limita la portabilidad a motores distintos de vLLM.
- No se documentan limitaciones de longitud de contexto ni de duracion maxima de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ehzawad/Voxtral-Small-24B-2507-bn-BD-FP8-Block
- Modelo base del ajuste: https://huggingface.co/ehzawad/Voxtral-Small-24B-2507-bn-BD
- Voxtral Small 24B de Mistral AI: no disponible en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
