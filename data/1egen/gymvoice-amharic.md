# 1egen/gymvoice-amharic

## Resumen

GymVoice Amharic es un paquete de datos acústicos y de decodificación para Vosk, empaquetado como complemento offline para la aplicación Android GymVoice. Lo publica el usuario 1egen y está orientado a reconocimiento automático del habla (ASR) en amhárico (`am`). No se trata de un modelo de lenguaje ni de un transformer entrenado de forma convencional: el repositorio contiene datos de decodificación para el motor nativo Vosk, mientras que el parser de comandos y el runtime nativo de Vosk se distribuyen dentro de la propia aplicación, no en esta descarga.

El paquete está pensado como recurso móvil ligero (el repositorio ocupa 0,0 GB según los metadatos de Hugging Face) y declara explícitamente que no incluye grabaciones, manifiestos de transcripción, credenciales, scripts, librerías nativas ni el runtime de Needle. La model card indica que el checkpoint entrenado de Needle sigue siendo un artefacto de investigación separado que este paquete móvil no ejecuta.

Su relevancia actual es limitada y muy específica: sirve como dato de decodificación para integraciones Vosk en Android con el contrato de parser `am-v1`. La calificación de investigación reportada (23/23 grabaciones nativas expuestas y 14/14 clips de desarrollo Kore superados con el bundle de parser de investigación) no constituye una puntuación independiente de precisión ni una validación de release móvil, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vosk (datos acústicos/decoder para motor Vosk, no un transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | amhárico (`am`) |
| Licencia | Apache 2.0 |
| Formato de pesos | datos de decoder Vosk (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El paquete no describe una arquitectura de red neuronal propia: se etiqueta como `vosk` y `automatic-speech-recognition`, y contiene datos acústicos y de decodificación para el motor Vosk, que se ejecuta de forma nativa en la aplicación Android. El parser de comandos y el runtime nativo de Vosk forman parte de la app, no de esta descarga, por lo que la lógica de reconocimiento no reside en el repositorio.

Las fuentes de entrenamiento declaradas son el dataset `snapwre/amharic-speech`, `google/WaxalNLP`, `google/fleurs`, los cinco corpus dialectales de `leyu-amharic` y grabaciones nativas autorizadas por el usuario. La model card no detalla número de horas, composición exacta del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en amhárico para integración con Vosk en Android.
- Decodificación offline mediante datos acústicos y de decoder empaquetados para el contrato de parser `am-v1`.
- Soporte de comandos de voz dentro de la aplicación GymVoice (el parser de comandos se implementa en la app, no en este paquete).
- No incluye grabaciones, manifiestos de transcripción, credenciales, scripts, librerías nativas ni runtime de Needle.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio adicional ni modo thinking.
- Cobertura multilingüe limitada al amhárico.

## Casos de uso

- Integración de dictado por voz en Android con Vosk: el paquete proporciona los datos de decoder necesarios para que el motor nativo de la app reconozca amhárico sin conexión, adecuado para entornos con conectividad limitada.
- Comandos de voz en aplicaciones de fitness: el contrato `am-v1` permite mapear enunciados cortos a acciones de la app GymVoice, siempre que el parser de comandos de la aplicación esté implementado y validado.
- Prototipado de ASR offline en amhárico: útil para investigadores que quieran evaluar el motor Vosk con datos de decoder específicos sin depender de servicios en la nube.
- Validación en dispositivos móviles: sirve como artefacto de prueba para verificar el comportamiento del runtime Vosk nativo en teléfonos Android antes de un release interno.
- Investigación comparativa de corpus: al declarar fuentes como FLEURS, WaxalNLP y corpus dialectales de leyu-amharic, puede emplearse como referencia para estudiar variación dialectal en amhárico.
- Despliegue en entornos con requisitos de privacidad: al ser offline y no incluir credenciales ni scripts, encaja en escenarios donde los datos de voz no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta una calificación de investigación de 23/23 grabaciones nativas expuestas y 14/14 clips de desarrollo Kore superados con el bundle de parser de investigación, pero el propio autor aclara que no son puntuaciones independientes de precisión ni de release móvil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican requisitos de GPU).
- GPU recomendadas: no disponible; el paquete está orientado a ejecución en dispositivos Android mediante Vosk.
- Compatibilidad con GPU de consumo: no aplica según la información disponible.
- Opciones de despliegue: motor nativo Vosk dentro de la aplicación Android; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de ASR en amhárico ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La calificación reportada (23/23 y 14/14) corresponde a una validación de investigación con el bundle de parser de investigación, no a una puntuación independiente de precisión ni a un release móvil.
- El parser de Android es una implementación separada y requiere validación en teléfono y en la pista interna de Play; no está validado por este paquete.
- El checkpoint entrenado de Needle es un artefacto de investigación separado que este paquete móvil no ejecuta.
- El paquete no contiene grabaciones, manifiestos de transcripción, credenciales, scripts, librerías nativas ni runtime de Needle.
- Cobertura lingüística limitada al amhárico; no se documentan otros idiomas.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto, al no ser un modelo generativo de texto.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte de que no debe subirse el directorio de investigación completo como descarga móvil.
- El repositorio aparece con 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/1egen/gymvoice-amharic
- Dataset `snapwre/amharic-speech`: https://huggingface.co/datasets/snapwre/amharic-speech
- Dataset `google/WaxalNLP`: https://huggingface.co/datasets/google/WaxalNLP
- Dataset `google/fleurs`: https://huggingface.co/datasets/google/fleurs
- Corpus dialectales `leyu-amharic`: https://huggingface.co/leyu-amharic
