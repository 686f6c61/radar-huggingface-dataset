# gradium/phonon-voices

## Resumen

`gradium/phonon-voices` es un repositorio de 165 embeddings de voz (voice embeddings) para los modelos de síntesis de voz (TTS) de la familia Phonon, desarrollados por Gradium, una startup francesa especializada en IA vocal. No es un modelo generativo en sí: cada voz es un fichero `.safetensors` con un único tensor `speaker_wavs` de dimensiones 1×512×125 en float32 (formato identificado como `ba7a5a45@300`), que los modelos Phonon consumen directamente sin necesidad de clonación.

El repositorio cubre 153 voces del catálogo de Gradium en 17 locales más 12 voces de personaje en inglés. La distribución por idioma incluye 42 voces en inglés (US y UK), 25 en español, 15 en francés, 13 en alemán, 12 en portugués y entre 5 y 6 voces para italiano, árabe, hindi, sueco, coreano, polaco, neerlandés, finés, noruego y japonés. Cada voz dispone de una muestra de audio reproducible en la propia model card, generada con el modelo Phonon 40m de su idioma correspondiente o con Phonon S (31M) para el resto.

Su relevancia radica en que proporciona un catálogo listo para producción de timbres vocales preentrenados bajo licencia Apache 2.0, lo que permite a desarrolladores integrar voces consistentes en aplicaciones TTS sin entrenar embeddings propios ni recurrir a clonación de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de voz para modelos TTS Phonon (tensor `speaker_wavs`, 1×512×125, float32, formato `ba7a5a45@300`) |
| Parametros totales | No aplica (no es un modelo generativo; cada fichero es un embedding de voz) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores float32) |
| Idiomas soportados | 17 locales: en (US/UK), fr, de, es (ES/MX), pt, it, ar, hi, sv, ko, pl, nl, fi, no, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (un tensor `speaker_wavs` por voz) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de un modelo neuronal completo, sino un conjunto de embeddings de hablante diseñados para ser consumidos por los modelos TTS de la familia Phonon. Según la model card, cada voz se almacena como un tensor `speaker_wavs` de forma 1×512×125 en float32, empaquetado en `.safetensors` con el identificador de formato `ba7a5a45@300`. El uso es directo: el modelo Phonon carga el embedding y sintetiza voz con ese timbre, sin pasar por un proceso de clonación a partir de audio de referencia.

Las muestras de audio incluidas en la model card se generaron con dos variantes de modelo según el idioma: las voces de italiano, árabe, hindi, sueco, coreano, polaco, neerlandés, finés, noruego y japonés se sintetizaron con el modelo Phonon 40m específico de cada lengua, mientras que el resto utilizó Phonon S (31M). No se proporcionan detalles sobre el dataset de entrenamiento de los embeddings, el número de tokens, ni si hubo etapas de ajuste fino o preferencias (RLHF/DPO); estos datos figuran como no disponibles.

## Capacidades

- Catálogo de 165 voces preentrenadas: 79 femeninas, 74 masculinas y 12 voces de personaje en inglés.
- Cobertura multilingüe en 17 locales, con variantes regionales para inglés (US y UK) y español (ES y MX).
- Integración directa con los modelos TTS Phonon (Phonon S de 31M y Phonon 40m por idioma) mediante carga del tensor `speaker_wavs`.
- Uso sin clonación: no requiere audio de referencia en tiempo de inferencia.
- Muestras de audio por voz incluidas en la model card para evaluación previa.
- No se documentan capacidades de tool calling, razonamiento, visión, audio de entrada ni modos de pensamiento, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Asistentes de voz multiidioma: seleccionar un embedding por locale (por ejemplo, una voz española para usuarios de España y otra mexicana para LatAm) y pasarlo al modelo Phonon correspondiente para mantener un timbre consistente en toda la aplicación.
- Atención al cliente automatizada: asignar voces distintas por departamento o marca (voces femeninas y masculinas del catálogo inglés o español) para diferenciar flujos de soporte, ventas o reclamaciones sin entrenar embeddings propios.
- Audiolibros y narración de contenidos: usar las 12 voces de personaje en inglés para distinguir narrador y diálogos, o combinar varias voces del catálogo para proyectos de ficción sonora.
- Sistemas de megafonía y anuncios dinámicos: generar avisos en transporte, aeropuertos o comercios en varios idiomas (árabe, hindi, polaco, neerlandés, etc.) aprovechando la cobertura de 17 locales.
- Integración en IVR telefónico: desplegar el modelo Phonon S (31M) con un embedding del catálogo para respuestas de voz de baja latencia en centralitas virtuales, dado el tamaño reducido del modelo.
- Localización de contenidos audiovisuales: doblar vídeos o tutoriales a varios idiomas manteniendo un timbre coherente entre versiones mediante el mismo embedding cuando el locale lo permite.
- Prototipado rápido de productos de voz: evaluar las muestras `.ogg` de la model card antes de integrar el embedding en producción, reduciendo el coste de selección de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los embeddings en sí, que son ficheros de muy pequeño tamaño (tensor float32 de 1×512×125, del orden de decenas de KB por voz). El requisito real depende del modelo TTS Phonon que consuma el embedding.
- GPU recomendadas: no disponible en la información proporcionada. Los modelos Phonon referenciados (31M y 40m) son de tamaño reducido y, por su número de parámetros, son aptos para GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los modelos Phonon (31M y 40m), pero no se confirma en la documentación disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el consumo se realiza a través de los modelos Phonon de Gradium).
- Latencia y throughput: no disponible para este repositorio. La web de Gradium menciona 74 ms hasta el primer audio para su API TTS, pero no se asocia específicamente a estos embeddings.

## Comparativa con modelos similares

| Modelo | Tipo | Voces / cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| gradium/phonon-voices | Catálogo de embeddings de voz para TTS Phonon | 165 voces en 17 locales | Apache 2.0 | Hugging Face |
| Alternativas de catálogos de voz TTS open source | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la búsqueda realizada; los catálogos de voces preentrenadas para TTS con licencia permisiva y cobertura multilingüe equivalente no aparecen documentados en las fuentes consultadas.

## Limitaciones y advertencias

- El repositorio no incluye los modelos TTS Phonon: los embeddings solo son útiles si se dispone de acceso a los modelos Phonon de Gradium (Phonon S 31M o Phonon 40m por idioma).
- No se documenta el proceso de entrenamiento de las voces, por lo que no es posible evaluar sesgos demográficos o acústicos de los timbres incluidos.
- La cobertura por idioma es desigual: inglés y español concentran la mayor parte del catálogo (42 y 25 voces), mientras que finés y noruego solo tienen 5 voces cada uno.
- No hay información sobre latencia, calidad objetiva (MOS) ni rendimiento en producción de cada voz.
- Aunque la licencia es Apache 2.0, el uso comercial de las voces podría estar sujeto a los términos de uso de los modelos Phonon subyacentes, que no se detallan en la model card.
- El repositorio figura con 0 descargas y tamaño de 0.0 GB en los metadatos, lo que sugiere que los ficheros podrían no estar completamente disponibles o que las métricas no se han actualizado.
- No se especifican restricciones sobre el uso de las voces para fines sensibles (suplantación, contenido engañoso), aunque la ausencia de clonación reduce ese riesgo frente a sistemas de voice cloning.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gradium/phonon-voices
- Web de Gradium: https://gradium.ai/
- Documentación de la API de Gradium: https://docs.gradium.ai/
- Página de Text to Speech de Gradium: https://gradium.ai/text-to-speech
- Gradium Studio: https://studio.gradium.ai/
- Artículo de Le Monde sobre Gradium: https://www.lemonde.fr/economie/article/2025/12/02/gradium-nouvelle-start-up-francaise-specialiste-d-ia-vocale_6655699_3234.html
