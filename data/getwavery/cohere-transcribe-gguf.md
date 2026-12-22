# getwavery/cohere-transcribe-gguf

## Resumen

Repositorio de cuantizaciones GGUF de los modelos de reconocimiento automático del habla Cohere Transcribe 2.0 y Cohere Transcribe 2.0 Nano, desarrollados originalmente por Cohere Labs y convertidos al formato GGUF de transcribe.cpp por handy-computer. getwavery redistribuye los ficheros sin modificarlos para que Wavery Studio descargue desde un repositorio que controla.

El paquete incluye dos variantes en cuantización Q4_K_M: el modelo Nano (334.728.224 bytes) y el modelo completo (1.404.711.296 bytes). El modelo base declarado en los metadatos del Hub suma 456.018.823 parámetros de pesos completos. La pipeline es automatic-speech-recognition y la licencia Apache 2.0.

Su relevancia radica en que permite ejecutar transcripción de voz de Cohere en entornos locales mediante transcribe.cpp, sin depender de infraestructura en la nube, con ficheros de tamaño reducido aptos para equipos de consumo y soporte para 14 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla; detalles de la arquitectura no publicados en la información disponible) |
| Parametros totales | 456.018.823 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits) |
| Idiomas soportados | 14: en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi y ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de Cohere Transcribe 2.0 ni de la variante Nano: no se especifica si emplea un encoder de audio tipo transformer, un decoder autorregresivo o una combinación híbrida, ni se indican datos sobre el corpus de entrenamiento, número de tokens, composición del dataset o técnicas de ajuste como RLHF o DPO.

Lo que sí se documenta es el proceso de conversión: handy-computer transformó los pesos originales de CohereLabs a GGUF y los cuantizó a 4 bits con el esquema Q4_K_M. Los pesos cuantizados no fueron reentrenados y pueden transcribir de forma distinta a los originales; el fichero NOTICE del repositorio registra estas modificaciones. Cada versión publicada es un único fichero que no se sobrescribe y queda marcado con una etiqueta git, lo que facilita la trazabilidad y la verificación mediante los hashes sha256 incluidos en la model card.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Transcripción de audio a texto mediante la librería transcribe.cpp.
- Dos niveles de capacidad y tamaño: variante Nano (334,7 MB en Q4_K_M) y variante completa (1,40 GB en Q4_K_M), lo que permite elegir entre eficiencia y calidad.
- Ejecución local sin conexión a servicios en la nube.
- No se documentan en la información disponible capacidades de traducción, diarización de hablantes, marcas de tiempo, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo convierte grabaciones en texto sin enviar audio a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad o datos sensibles.
- Subtitulado de vídeo y podcast: la variante completa en Q4_K_M (1,40 GB) permite generar transcripciones de contenido audiovisual en cualquiera de los 14 idiomas soportados, ejecutándose en una estación de trabajo convencional.
- Aplicaciones de escritorio con dictado: la variante Nano (334,7 MB) cabe en equipos modestos y permite integrar dictado por voz en editores o herramientas ofimáticas con huella de memoria reducida.
- Procesamiento por lotes de archivos de audio: al ser un fichero GGUF único y versionado con hash sha256 verificable, encaja en pipelines reproducibles que transcriben grandes volúmenes de grabaciones.
- Asistentes de voz y atención al cliente: la transcripción local de consultas permite alimentar sistemas de respuesta sin exponer el audio del usuario a terceros.
- Investigación multilingüe en ASR: el soporte de 14 idiomas, incluidos griego, polaco, vietnamita y árabe, lo hace útil para estudios comparativos de reconocimiento de voz entre familias lingüísticas distintas.
- Integración en flujos de accesibilidad: generación de texto a partir de audio para personas con discapacidad auditiva en aplicaciones que requieran funcionamiento sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia de tamaño de fichero, la variante Nano Q4_K_M ocupa 334,7 MB y la variante completa Q4_K_M ocupa 1,40 GB, por lo que ambas caben holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño de los ficheros cuantizados a 4 bits, ambas variantes son aptas para GPUs de consumo; no se especifican modelos concretos.
- Opciones de despliegue: transcribe.cpp (librería declarada en el repositorio); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, existen dos variantes del mismo modelo base:

| Variante | Fichero | Tamano | Cuantizacion | Licencia |
|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano | cohere-transcribe-2.0-nano-Q4_K_M.gguf | 334.728.224 bytes | Q4_K_M | Apache 2.0 |
| Cohere Transcribe 2.0 | cohere-transcribe-2.0-Q4_K_M.gguf | 1.404.711.296 bytes | Q4_K_M | Apache 2.0 |

No hay datos publicados en la información disponible para comparar con alternativas de otros autores (Whisper, Parakeet u otros sistemas ASR).

## Limitaciones y advertencias

- Los pesos fueron cuantizados a 4 bits por handy-computer y no reentrenados; la model card advierte de que los pesos cuantizados pueden transcribir de forma distinta a los originales.
- No se documentan sesgos conocidos del modelo en la información disponible.
- No se dispone de información sobre tasas de alucinación o errores de transcripción en condiciones de ruido.
- La longitud de contexto y la duración máxima de audio procesable no están disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución y el fichero NOTICE con las modificaciones; ni Cohere ni handy-computer respaldan Wavery Studio.
- getwavery no realizó la conversión: redistribuye los ficheros sin cambios, por lo que la responsabilidad de la cuantización recae en handy-computer.
- El repositorio depende de transcribe.cpp como librería de ejecución; no se documentan integraciones con otros runtimes.
- El repositorio tiene 907 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que su adopción y soporte comunitario son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/cohere-transcribe-gguf
- Modelo base completo: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de conversión Nano: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf/tree/e964315c3683c5c767418452ccce0819f455ac11
- Repositorio de conversión completo: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf/tree/c5ee570b152bafdede71a08da15a10526d889209
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
