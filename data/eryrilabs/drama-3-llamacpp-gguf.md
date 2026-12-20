# EryriLabs/drama-3-llamacpp-GGUF

## Resumen

EryriLabs/drama-3-llamacpp-GGUF es una conversión a formato GGUF del modelo de síntesis de voz (text-to-speech) Drama 3 de Fish Audio, preparada por el desarrollador independiente Dwain Barnes (EryriLabs) para su uso con llama.cpp. El modelo original, fishaudio/drama-3, es un sistema TTS conversacional con aproximadamente 34.700 millones de parámetros de pesos completos, según los metadatos del Hub, y una arquitectura que combina un backbone con expertos enrutados (MoE) con una torre de códigos ("codebook tower") y el códec DAC para la generación de audio.

La relevancia de esta conversión radica en que permite ejecutar localmente un modelo TTS de gran tamaño mediante llama.cpp, con cuantizaciones mixtas que reducen el peso total del repositorio a 22,5 GB. El repositorio incluye dos ficheros: el backbone con los expertos enrutados en Q4_K y el resto en Q8_0 (20,8 GB), y un segundo fichero con la torre de códigos y el códec DAC en Q8_0 (1,7 GB). Se distribuye bajo la Fish Audio Community License 1.0 y está etiquetado como compatible con endpoints y de uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone con expertos enrutados (MoE) + torre de codigos y codec DAC |
| Parametros totales | 34.676.863.616 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (expertos enrutados), Q8_0 (resto del backbone y torre de codigos/codec DAC) |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license (Fish Audio Community License 1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Drama 3 de Fish Audio es un sistema de text-to-speech conversacional. Según la información disponible en el repositorio de la conversión, la arquitectura consta de un backbone con expertos enrutados (routed experts), una torre de códigos ("codebook tower") y el códec DAC para la síntesis de audio. El número de parámetros activos, el número de expertos, el dataset de entrenamiento y si hubo etapas de ajuste como RLHF o DPO no están disponibles en la información proporcionada.

La conversión a GGUF se realizó con un conversor del propio autor en su rama de llama.cpp, y aplica una cuantización mixta: los expertos enrutados en Q4_K y el resto de componentes en Q8_0, mientras que la torre de códigos y el códec DAC se empaquetan en un fichero separado en Q8_0. No se dispone de detalles sobre innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) conversacional, según el pipeline declarado en el Hub.
- Generación de audio a partir de texto mediante el códec DAC.
- Uso conversacional (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Soporte de llama.cpp, lo que permite ejecución local con cuantización.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión, audio de entrada o modo de razonamiento: no disponible.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en un flujo de chat por voz usando el demo Docker del repositorio mara-drama3, que descarga los ficheros GGUF y arranca un demo de conversación hablada sin depender de servicios en la nube.
- Prototipado de aplicaciones TTS en llama.cpp: al estar en formato GGUF, se puede cargar con llama.cpp en entornos donde ya exista infraestructura de inferencia local, evitando añadir un runtime distinto.
- Investigación en cuantización de modelos MoE de audio: la combinación Q4_K para expertos y Q8_0 para el resto sirve como caso de estudio reproducible sobre el impacto de la cuantización mixta en calidad de síntesis.
- Generación de voz para contenido educativo o accesibilidad: permite convertir texto en audio en máquinas de desarrollo con GPU de consumo, siempre que se respete la licencia comunitaria.
- Evaluación comparativa de codecs y torres de códigos: el fichero separado con la torre de códigos y el códec DAC en Q8_0 facilita experimentar con la parte de audio de forma aislada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, el texto y el audio no salen de la máquina, lo que encaja en escenarios con datos sensibles.
- Integración en pipelines de accesibilidad web: generación de locuciones bajo demanda para lectores de pantalla o narración de documentos, sujeto a la licencia y a la verificación de calidad del audio generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,8 GB para el backbone Q4_K/Q8_0 más 1,7 GB para la torre de códigos y el códec DAC, es decir, en torno a 22,5 GB de pesos antes de overhead de contexto y buffers de inferencia.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de pesos, se necesitan GPU con al menos 24 GB de VRAM para cargar los ficheros completos sin offload.
- GPU de consumo: el repositorio no indica compatibilidad con GPU de consumo concretas; el tamaño de 22,5 GB de pesos excede la VRAM de la mayoría de tarjetas de consumo de 16 GB o menos, por lo que requeriría offload a CPU o memoria del sistema.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) y el demo Docker del repositorio https://github.com/dwain-barnes/mara-drama3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| EryriLabs/drama-3-llamacpp-GGUF | 34.676.863.616 (pesos completos) | no disponible | GGUF | Fish Audio Community License 1.0 | Conversión comunitaria para llama.cpp |
| fishaudio/drama-3 | 34.676.863.616 (pesos completos) | no disponible | no disponible | Fish Audio Community License 1.0 | Modelo base original de Fish Audio |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La licencia es la Fish Audio Community License 1.0, no una licencia permisiva estándar; es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- El repositorio se declara como una publicación independiente de hobby e investigación ("AS IS"), sin garantías de precisión, fiabilidad, seguridad o idoneidad para un propósito concreto.
- Los modelos de voz y lenguaje pueden alucinar y producir salidas inexactas, incompletas o sesgadas; el autor declara no asumir responsabilidad por los resultados generados.
- El autor advierte explícitamente de que las salidas no constituyen asesoramiento legal, médico, financiero ni de seguridad, y no deben usarse para decisiones de alto riesgo.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- El tamaño de pesos (22,5 GB) limita su despliegue en GPU de consumo sin offload.
- Es una conversión de terceros: la calidad puede diferir del modelo original fishaudio/drama-3, y la cuantización Q4_K en los expertos enrutados puede introducir degradación respecto al modelo sin cuantizar.
- Los ficheros se construyeron con una rama personal de llama.cpp del autor, por lo que puede ser necesario usar esa rama o una versión compatible para cargarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/drama-3-llamacpp-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Demo y setup Docker: https://github.com/dwain-barnes/mara-drama3
- Licencia: fichero LICENSE incluido en el repositorio GGUF
