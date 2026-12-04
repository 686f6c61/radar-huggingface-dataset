# CEVYQ/cevyq-whisper-th-large-v3-distill-coreml

## Resumen

CEVYQ/cevyq-whisper-th-large-v3-distill-coreml es una conversión al formato Core ML del modelo de reconocimiento automático de voz (ASR) biodatlab/distill-whisper-th-large-v3, publicada por el usuario CEVYQ para su aplicación Listen. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: toma los pesos del modelo destilado de Whisper large-v3 desarrollado por Biodatlab y los empaqueta en el formato que consume WhisperKit, el framework de inferencia on-device de Argmax para plataformas Apple.

El modelo base es una versión destilada de Whisper large-v3 orientada al idioma tailandés, lo que implica que hereda la arquitectura encoder-decoder transformer de Whisper y el entrenamiento multilingüe del original, pero con un student de menor coste computacional ajustado para transcripción en tailandés. La conversión se realizó con las herramientas oficiales argmaxinc/whisperkittools (commit 84f77a8), lo que garantiza compatibilidad con el pipeline de WhisperKit.

Su relevancia es acotada pero concreta: permite ejecutar un ASR destilado de calidad large-v3 directamente en dispositivos Apple (macOS, iOS) sin infraestructura de servidor, algo útil para aplicaciones de transcripción local con requisitos de privacidad o funcionamiento offline. El repositorio ocupa 1,6 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), destilado, convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 admite ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (formato Core ML; WhisperKit suele ofrecer variantes fp16/int8, no confirmado en este repo) |
| Idiomas soportados | no disponible en la model card; el modelo base esta orientado al tailandes |
| Licencia | MIT |
| Formato de pesos | Core ML (whisperkit) |
| Tamano del repositorio | 1,6 GB |
| Modelo base | biodatlab/distill-whisper-th-large-v3 |
| Libreria | whisperkit |
| Herramienta de conversion | argmaxinc/whisperkittools (commit 84f77a8) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un encoder transformer que procesa espectrogramas mel logarítmicos de ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto, con tokens especiales de idioma y tarea. Sobre esa base, biodatlab/distill-whisper-th-large-v3 aplica destilación de conocimiento desde Whisper large-v3 hacia un student más pequeño, un enfoque habitual para reducir latencia y memoria manteniendo buena parte de la precisión del teacher. El sufijo "th" indica especialización en tailandés.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o ajuste fino supervisado adicionales en el modelo base. La conversión a Core ML realizada por CEVYQ no modifica los pesos ni el entrenamiento: únicamente transforma el grafo y los tensores al formato que WhisperKit carga en Apple Neural Engine y GPU integradas. Tampoco se documentan innovaciones técnicas propias de esta conversión más allá del propio pipeline de whisperkittools.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) sobre ventanas de hasta 30 segundos, con concatenación para audios más largos.
- Especialización en tailandés heredada del modelo base; el comportamiento en otros idiomas no está documentado en esta conversión.
- Inferencia on-device en plataformas Apple mediante WhisperKit, sin necesidad de servidor.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No se documentan capacidades de visión, audio generativo ni modo thinking.
- Capacidades multilingües: no confirmadas para esta conversión concreta.

## Casos de uso

- Transcripción local en aplicaciones iOS y macOS: la conversión Core ML permite integrar ASR en la app Listen sin enviar audio a la nube, lo que ayuda a cumplir requisitos de privacidad y a funcionar offline.
- Subtitulado de contenido en tailandés: para vídeos, pódcast o reuniones en ese idioma, el modelo destilado ofrece una alternativa más ligera que Whisper large-v3 completo en dispositivos Apple.
- Dictado por voz en productividad: integrado en editores de texto o apps de notas para macOS, aprovechando la latencia reducida de un modelo destilado frente al large-v3 original.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos donde no hay conectividad.
- Procesamiento por lotes en equipos de sobremesa Apple: transcripción de archivos de audio almacenados en un Mac con chip de la serie M, sin coste de API.
- Prototipado de pipelines ASR: servir como componente de referencia para comparar calidad y velocidad de un modelo destilado frente a Whisper large-v3 en el mismo hardware Apple.
- Investigación en destilación de ASR: el artefacto permite reproducir la evaluación del student destilado en un entorno Core ML estandarizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER, latencia ni comparativas con el modelo base.

## Requisitos de hardware

- Almacenamiento: 1,6 GB para el repositorio completo; el espacio en memoria al cargar depende de la variante Core ML concreta, no documentada.
- Plataformas: exclusivamente Apple (macOS, iOS, iPadOS) a través de WhisperKit y Core ML; no es ejecutable en GPUs NVIDIA ni en CPU x86 sin conversión adicional.
- GPU recomendadas: no aplica en el sentido convencional; se ejecuta sobre Apple Neural Engine y GPU integrada de chips de la serie M y A.
- ¿Cabe en hardware de consumo? Sí, en equipos Apple de consumo recientes (Mac con chip M1 o superior, iPhone/iPad compatibles con Core ML), aunque no se especifican requisitos mínimos exactos.
- Opciones de despliegue: WhisperKit (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CEVYQ/cevyq-whisper-th-large-v3-distill-coreml | no disponible (destilado de large-v3) | ventanas de 30 s (heredado) | no disponible (base orientada a tailandes) | MIT | Core ML |
| biodatlab/distill-whisper-th-large-v3 | no disponible | ventanas de 30 s | tailandes | MIT | safetensors (presumible) |
| openai/whisper-large-v3 | 1.550 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | safetensors, GGUF (comunidad) |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue | MIT | safetensors, GGUF |

La comparación relevante es con el modelo base (mismos pesos, distinto formato) y con Whisper large-v3 completo: el destilado busca menor coste computacional a cambio de cierta pérdida de precisión, aunque no hay métricas publicadas que cuantifiquen esa diferencia en esta conversión.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo nuevo: cualquier limitación del modelo base se hereda íntegramente.
- La model card no documenta idiomas soportados ni calidad de transcripción; el uso fuera del tailandés es una incógnita.
- Riesgo de alucinación típico de los modelos Whisper, especialmente en audio con ruido, silencios largos o habla solapada.
- Sesgos potenciales del dataset de entrenamiento del modelo base, no documentados.
- Dependencia de la plataforma Apple: no es portable a otros entornos sin reconversión.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base (biodatlab/distill-whisper-th-large-v3), también MIT según los tags.
- Repositorio con muy poca tracción (20 descargas, 0 likes) y sin documentación adicional; para producción conviene validar el WER en el dominio objetivo antes de desplegar.
- No hay garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CEVYQ/cevyq-whisper-th-large-v3-distill-coreml
- Modelo base: https://huggingface.co/biodatlab/distill-whisper-th-large-v3
- Herramienta de conversión: https://github.com/argmaxinc/whisperkittools
- WhisperKit: https://github.com/argmaxinc/WhisperKit
- Whisper large-v3 (OpenAI): https://huggingface.co/openai/whisper-large-v3
