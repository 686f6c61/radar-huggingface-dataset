# michsethowusu/kolokwa-tts-base

## Resumen

Kolokwa TTS Base es un modelo de sintesis de voz (text-to-speech) especializado en kolokwa, la variedad de ingles liberiano (o pidgin liberiano, codigo ISO `lir`) que se habla en Liberia. Lo desarrolla el autor independiente michsethowusu y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. El modelo resuelve un problema concreto de cobertura linguistica: la mayoria de sistemas TTS comerciales no ofrecen voces para variedades del ingles de Africa Occidental con calidad aceptable.

Tecnicamente es un modelo de 336.068.290 parametros (aproximadamente 336 M) con una arquitectura de backbone acustico Transformer de 24 capas y condicionamiento multi-hablante, integrado en la libreria `pocket-tts`. Genera audio a 24 kHz y se entreno sobre mas de 43 horas de voz en ingles liberiano procedente de los corpus Bible NWT, OmniLingual y AfriSpeech. El repositorio ocupa 5,2 GB e incluye checkpoints en safetensors, el estado del optimizador en PyTorch y los ficheros de configuracion y tokenizador.

Este checkpoint es el modelo "teacher" completo de 24 capas; el autor publica por separado una version destilada de 6 capas orientada a inferencia en tiempo real (`AfriSpeech/kolokwa-tts`). Es relevante para investigadores en TTS de bajos recursos y para desarrolladores que necesiten sintetizar voces liberianas con fidelidad, ademas de servir como base para destilacion o ajuste fino sobre otras variedades linguisticas africanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acustico de 24 capas con condicionamiento multi-hablante |
| Parametros totales | 336.068.290 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles liberiano (`lir`), ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien checkpoint PyTorch `.pt`) |
| Frecuencia de muestreo de audio | 24 kHz |
| Libreria de inferencia | pocket-tts |
| Tamano del repositorio | 5,2 GB |
| Corpus de entrenamiento | 43+ horas (Bible NWT, OmniLingual, AfriSpeech) |

## Arquitectura y entrenamiento

El modelo emplea un backbone acustico Transformer de 24 capas con condicionamiento multi-hablante, lo que permite generar voz a partir de prompts de referencia de hablante incluidos en el directorio `voices/` del repositorio. La salida es audio a 24 kHz, una frecuencia que sitúa la calidad por encima de los 16 kHz habituales en sistemas TTS ligeros. El repositorio incluye `args.yaml` con los hiperparametros completos de entrenamiento y `config.yaml` con la configuracion de inferencia, aunque la model card no detalla la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

El entrenamiento se realizo sobre mas de 43 horas de voz en ingles liberiano de alta fidelidad, combinando los corpus Bible NWT, OmniLingual y AfriSpeech. Se trata de un volumen de datos modesto en terminos absolutos, tipico de la sintesis de voz para lenguas de bajos recursos. El autor publica ademas una variante destilada de 6 capas (`AfriSpeech/kolokwa-tts`) pensada para inferencia en tiempo real, lo que sugiere que este checkpoint de 24 capas actua como teacher en un proceso de destilacion. La model card no menciona innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles liberiano (`lir`) e ingles (`en`) a 24 kHz.
- Condicionamiento multi-hablante: permite seleccionar o clonar voces a partir de prompts de referencia incluidos en `voices/`.
- Generacion de audio de alta fidelidad orientada a lectura de texto y narracion.
- Soporte de la libreria `pocket-tts` para carga e inferencia del modelo.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documentan capacidades multimodales mas alla de la sintesis de voz.
- No se documenta modo de razonamiento (thinking mode) ni capacidades de vision o audio de entrada.

## Casos de uso

- Accesibilidad y lectura de contenido: el modelo puede convertir articulos, documentos o interfaces en audio para usuarios liberianos, con una pronunciacion adaptada al ingles liberiano que los TTS genericos no cubren.
- Localizacion de contenidos para Liberia: medios digitales, ONG y administraciones pueden generar versiones en audio de sus materiales en kolokwa, ampliando el alcance a poblacion con baja alfabetizacion.
- Educacion y alfabetizacion: sintesis de material didactico y libros de texto en ingles liberiano para programas de lectura, aprovechando las 43 horas de voz de entrenamiento.
- Asistentes de voz regionales: integracion en sistemas de atencion telefónica o IVR dirigidos a hablantes de kolokwa, donde los TTS comerciales ofrecen voces inadecuadas.
- Investigacion en TTS de bajos recursos: el checkpoint de 24 capas sirve como teacher para destilacion, ajuste fino o evaluacion comparativa frente a la variante de 6 capas.
- Generacion de audiolibros y narracion: el condicionamiento multi-hablante y la salida a 24 kHz permiten producir narraciones con varias voces de referencia.
- Prototipado de aplicaciones de voz: al estar bajo licencia MIT y en safetensors, se puede integrar en pipelines propios de PyTorch sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: en torno a 1,3-1,5 GB solo para pesos (336 M de parametros), mas el overhead del runtime de `pocket-tts` y del decodificador de audio; el repositorio completo ocupa 5,2 GB por incluir checkpoints de entrenamiento y muestras.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para lotes grandes o servicio concurrente, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: la libreria oficial es `pocket-tts`; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje y no a TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada. La existencia de una variante destilada de 6 capas para tiempo real sugiere que este checkpoint de 24 capas es mas lento que dicha variante.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Frecuencia de audio | Licencia | Notas |
|---|---|---|---|---|---|
| Kolokwa TTS Base (este) | 336 M | `lir`, `en` | 24 kHz | MIT | Teacher de 24 capas, multi-hablante |
| AfriSpeech/kolokwa-tts | no disponible (6 capas) | `lir`, `en` | no disponible | no disponible | Variante destilada para tiempo real del mismo autor |
| TTS comerciales multilingues (p. ej. ElevenLabs, Azure) | no disponible | amplio, sin `lir` documentado | variable | propietaria | No cubren ingles liberiano de forma especifica |

La comparacion con sistemas comerciales es cualitativa: la informacion disponible no incluye metricas objetivas (MOS, WER, latencia) que permitan una comparacion cuantitativa. La ventaja principal de Kolokwa frente a alternativas genericas es la cobertura especifica del ingles liberiano y la licencia MIT.

## Limitaciones y advertencias

- El corpus de entrenamiento es limitado (43+ horas), lo que puede reducir la robustez ante textos fuera de dominio, nombres propios o prestamos linguisticos.
- No se documentan evaluaciones de sesgo; al entrenarse con corpus religiosos (Bible NWT) y academicos (OmniLingual, AfriSpeech), la distribucion de voces y estilos puede estar sesgada hacia registros formales o narrativos.
- Riesgo de alucinacion acustica: como todo TTS, puede producir pronunciaciones incorrectas o artefactos en palabras desconocidas o fuera del vocabulario del tokenizador.
- Cobertura limitada a dos idiomas (`lir` y `en`); no se documenta soporte de otras lenguas.
- La longitud de contexto no esta especificada, por lo que no se puede garantizar la sintesis de textos largos en una sola pasada.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre derechos de las voces de referencia incluidas en `voices/`.
- El repositorio incluye checkpoints de entrenamiento (`best_checkpoint.pt`) que no son necesarios para inferencia y elevan el peso de la descarga a 5,2 GB.
- No se documenta cuantizacion, lo que limita las opciones de optimizacion en entornos con poca memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/michsethowusu/kolokwa-tts-base
- Modelo destilado asociado: https://huggingface.co/AfriSpeech/kolokwa-tts
- Corpus AfriSpeech: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Repositorio de la libreria `pocket-tts`: no disponible en la informacion proporcionada
