# ampixa/limbu-tts

## Resumen

Limbu TTS es un modelo de sintesis de voz (text-to-speech) desarrollado por el usuario ampixa y publicado en Hugging Face bajo el identificador `ampixa/limbu-tts`. Su proposito es convertir texto en lengua limbu (tambien conocida como yakthung, codigo ISO `lif`) en audio inteligible, cubriendo una de las lenguas kiranti habladas principalmente en el este de Nepal y en zonas de Sikkim (India). Se trata, por tanto, de un modelo orientado a un idioma de bajos recursos, un ambito donde la mayoria de los sistemas TTS comerciales no ofrecen cobertura.

Tecnicamente se apoya en la arquitectura VITS y se distribuye en formato ONNX, con la etiqueta `piper` que sugiere compatibilidad con el motor de sintesis Piper. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto y presumiblemente ligero para inferencia en CPU. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos.

La relevancia del modelo reside en su caracter de recurso linguistico para una lengua minoritaria, mas que en su rendimiento absoluto. Con solo 20 descargas y ninguna interaccion social en el momento de redactar esta ficha, se trata de una publicacion reciente y de nicho, cuya evaluacion cuantitativa no esta documentada publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS), segun etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX |
| Idiomas soportados | limbu (codigo ISO `lif`) |
| Licencia | CC BY-NC-ND 4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,1 GB |
| Acceso | restringido (gated) |
| Libreria declarada | onnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo se basa en VITS, un esquema de sintesis extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta, con alineamiento monotono aprendido (MAS) para evitar necesidad de anotaciones foneticas a nivel de frame. La etiqueta `piper` indica que el modelo esta empaquetado para el motor Piper, un frontend de sintesis neuronal ligero orientado a ejecucion en CPU y dispositivos de bajos recursos, lo que explica el tamano reducido del repositorio.

No se dispone de informacion publica sobre el volumen de datos de entrenamiento, la composicion del corpus, el numero de hablantes, la duracion total de audio ni si se aplicaron tecnicas de adaptacion como fine-tuning desde un modelo multilingue o entrenamiento desde cero. Tampoco se documenta el uso de RLHF ni de preferencias humanas, algo por otra parte poco habitual en TTS. Cualquier afirmacion sobre estos extremos seria especulativa y no se incluye aqui.

## Capacidades

- Sintesis de voz a partir de texto en lengua limbu (yakthung), con salida de audio.
- Ejecucion mediante ONNX Runtime y, presumiblemente, a traves del motor Piper.
- Modelo compacto (~0,1 GB), apto para despliegue en entornos con recursos limitados.
- Cobertura de un unico idioma; no se declaran capacidades multilingues.
- No se documenta soporte de control de prosodia, emocion, hablante multiple ni clonacion de voz.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documentan capacidades de vision ni audio de entrada.

## Casos de uso

- Accesibilidad para hablantes de limbu: lectura en voz alta de textos digitales (noticias, documentos, mensajes) para personas con discapacidad visual o dificultades lectoras en esta lengua, aprovechando que el modelo cubre un idioma sin alternativas comerciales.
- Preservacion linguistica: generacion de material audio para diccionarios, corpus y recursos educativos en limbu, facilitando la documentacion y ensenanza de la lengua en comunidades de Nepal y Sikkim.
- Interfaces conversacionales locales: integracion en asistentes de voz o sistemas de informacion para administraciones y ONG que atienden a comunidades kiranti, usando el modelo como capa de salida de voz.
- Contenido educativo y divulgativo: produccion de audiolibros, materiales de alfabetizacion o anuncios comunitarios en limbu sin necesidad de grabaciones de estudio.
- Sistemas de megafonia y avisos automatizados: despliegue en dispositivos de bajo coste (Raspberry Pi o similar) gracias al formato ONNX y al reducido tamano del modelo, para emitir avisos en limbu en entornos rurales.
- Investigacion en TTS de bajos recursos: uso como linea base o punto de partida para experimentos de adaptacion, evaluacion de inteligibilidad y comparacion de arquitecturas en lenguas minoritarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas objetivas (MOS, MCD, WER de ASR sobre la salida) ni comparaciones con otros sistemas TTS para limbu.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (~0,1 GB) el modelo es compatible con inferencia en CPU y con GPUs de gama baja.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, GTX 1650 o superior) seria suficiente en principio, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se documenta oficialmente.
- Opciones de despliegue: ONNX Runtime; el etiquetado `piper` sugiere uso con el motor Piper, que ejecuta en CPU. No se documenta soporte de vLLM, TGI ni llama.cpp (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos TTS comparables para la lengua limbu en la documentacion proporcionada. Como referencia generica de categoria (TTS de bajos recursos basado en VITS/Piper), podrian citarse proyectos como Piper multilingue o MMS-TTS de Meta, pero no se han facilitado datos de rendimiento que permitan una comparacion rigurosa, por lo que se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ampixa/limbu-tts | no disponible | no aplica | CC BY-NC-ND 4.0 | gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-ND 4.0: prohibe el uso comercial y la creacion de obras derivadas; cualquier despliegue en producto o servicio de pago queda excluido sin autorizacion expresa del titular.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que anade friccion a la integracion automatizada y a la reproducibilidad.
- Cobertura limitada a un unico idioma (limbu); no es util para otras lenguas.
- Ausencia total de documentacion sobre datos de entrenamiento, hablantes y calidad, lo que impide evaluar sesgos de voz, acento o prosodia.
- Riesgo de pronunciacion incorrecta o inteligibilidad reducida en palabras fuera del vocabulario del corpus de entrenamiento, algo habitual en lenguas de bajos recursos.
- No se documentan evaluaciones de calidad (MOS) ni pruebas de robustez; el uso en produccion requeriria validacion propia.
- Modelo con muy poca traccion (20 descargas, 0 likes): sin comunidad ni soporte, con riesgo de abandono o falta de mantenimiento.
- No apto para clonacion de voz ni para sintesis expresiva, segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/limbu-tts
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
