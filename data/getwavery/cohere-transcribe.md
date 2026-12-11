# getwavery/cohere-transcribe

## Resumen

Cohere Transcribe es una compilación cuantizada del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs y redistribuido por el usuario getwavery bajo el paraguas de Wavery Studio. El repositorio no contiene un modelo entrenado desde cero, sino una versión del modelo original cuantizada a 8 bits (Q8_0, tamaño de grupo 64) y empaquetada en un archivo tar.gz versionado que no se sobrescribe entre releases.

El objetivo del repositorio es ofrecer una build ligera y reproducible del modelo base para su uso en pipelines de transcripción de audio. Al tratarse de una cuantización Q8_0, el peso del archivo es de aproximadamente 0,5 GB, lo que lo hace manejable en entornos con recursos limitados, a costa de posibles diferencias en la transcripción respecto a los pesos originales en precisión completa.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa práctica para desplegar ASR de Cohere en producción sin necesidad de los pesos completos; por otro, advierte de que se trata de una redistribución de terceros no avalada por Cohere, con las implicaciones de trazabilidad y verificación que ello conlleva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: CohereLabs/cohere-transcribe-2.0-nano) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (8 bits, tamaño de grupo 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors dentro de archivo tar.gz |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano. La model card únicamente indica que se trata de un modelo de reconocimiento automático del habla (pipeline_tag: automatic-speech-recognition) y que los pesos redistribuidos son una cuantización Q8_0 de los originales, sin cambios adicionales por parte del redistribuidor.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Ejecución en formato cuantizado Q8_0, lo que reduce el peso del archivo a aproximadamente 0,5 GB.
- Empaquetado versionado en tar.gz con verificación de tamaño y SHA-256 registrada en el catálogo de Wavery Studio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede convertir audio de reuniones en texto para generar resúmenes posteriores, aprovechando su formato ligero para despliegue en servidores modestos.
- Subtitulado automático de vídeo: integración en pipelines de postproducción para generar pistas de subtítulos a partir de la banda sonora.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de call centers para su posterior análisis de calidad o extracción de intenciones.
- Indexación y búsqueda de archivos de audio: conversión de archivos de voz a texto para habilitar búsqueda semántica sobre el contenido hablado.
- Accesibilidad: generación de transcripciones en directo o diferidas para personas con discapacidad auditiva.
- Prototipado rápido de aplicaciones ASR: al pesar aproximadamente 0,5 GB en Q8_0, permite iterar en entornos de desarrollo con recursos limitados antes de escalar a los pesos completos.
- Investigación en ASR: uso como baseline cuantizado para comparar el impacto de la cuantización Q8_0 frente a los pesos originales en tareas de transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo Q8_0 ocupa aproximadamente 0,5 GB, por lo que la huella en memoria será del orden de ese tamaño más el overhead del runtime.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: probable dado el reducido tamaño del archivo cuantizado, pero no confirmado por el autor.
- Opciones de despliegue: no documentadas en la model card; al tratarse de safetensors empaquetados en tar.gz, requeriría un runtime compatible con el modelo base original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Se trata de una redistribución de terceros (Wavery Studio / getwavery) no avalada por Cohere Labs, según indica explícitamente la propia model card.
- Los pesos cuantizados a Q8_0 pueden transcribir de forma distinta a los originales en precisión completa; la cuantización introduce degradación potencial en la calidad de la transcripción.
- No se documentan sesgos conocidos, pero al ser una cuantización del modelo base, hereda los sesgos de este, que no están descritos en la información disponible.
- Riesgo de alucinación: no documentado; en modelos ASR el riesgo se manifiesta como transcripciones incorrectas o inventadas en segmentos de audio ruidosos o silenciosos.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero el redistribuidor incluye el texto de la licencia y los avisos del modelo upstream en cada archivo, por lo que conviene conservarlos en cualquier redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria de su funcionamiento.
- Fecha de creación y actualización registradas en 2026-12-11, dato que conviene verificar por si se trata de un error de metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/cohere-transcribe
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
