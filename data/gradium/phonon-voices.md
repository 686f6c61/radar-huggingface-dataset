# gradium/phonon-voices

## Resumen

`gradium/phonon-voices` es un repositorio de 165 voces preentrenadas para la familia de modelos de síntesis de voz Phonon de Gradium, una empresa francesa especializada en IA vocal. No se trata de un modelo generativo tradicional, sino de un conjunto de embeddings de hablante en formato `.safetensors` que los modelos TTS Phonon consumen directamente para producir voz sin necesidad de clonación: cada fichero actúa como una identidad vocal predefinida.

El repositorio cubre 17 configuraciones regionales (incluyendo inglés de EE. UU. y Reino Unido, francés, alemán, español de España y México, portugués de Brasil, italiano, árabe, hindi, sueco, coreano, polaco, neerlandés, finés, noruego y japonés), con 79 voces femeninas, 74 masculinas y 12 voces de personaje en inglés. Las muestras de audio publicadas se generan con Phonon S (31 millones de parámetros) para la mayoría de idiomas y con Phonon 40m para los diez idiomas adicionales.

Su relevancia radica en que permite a desarrolladores desplegar agentes de voz multilingües con identidades vocales listas para producción bajo licencia Apache 2.0, sin depender de servicios cerrados de clonación ni de entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de hablante para modelos TTS Phonon (no es un modelo generativo completo) |
| Parametros totales | No aplica: cada voz es un tensor `speaker_wavs` de 1×512×125 en float32 (aproximadamente 256 KB por voz) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al fichero de voces; depende del modelo Phonon que las consume (Phonon S de 31M o Phonon 40m) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en float32 |
| Idiomas soportados | 17 variantes regionales en 15 idiomas: inglés (EE. UU. y Reino Unido), francés, alemán, español (España y México), portugués, italiano, árabe, hindi, sueco, coreano, polaco, neerlandés, finés, noruego y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (formato `ba7a5a45@300`, tensor `speaker_wavs` 1×512×125 float32) |

## Arquitectura y entrenamiento

Cada fichero contiene un único tensor `speaker_wavs` de dimensiones 1×512×125 en float32, identificado con el formato `ba7a5a45@300`. Este tensor codifica la identidad vocal que el modelo TTS Phonon utiliza como condicionamiento para generar voz, sin requerir clonación a partir de audio de referencia proporcionado en tiempo de inferencia.

Los modelos Phonon que consumen estas voces son Phonon S, con 31 millones de parámetros, y Phonon 40m, con 40 millones de parámetros y disponible para un subconjunto de idiomas (italiano, árabe, hindi, sueco, coreano, polaco, neerlandés, finés, noruego y japonés). No se han publicado detalles sobre la arquitectura interna de Phonon, el corpus de entrenamiento, el número de tokens de audio o si se emplearon técnicas de ajuste como RLHF. El repositorio no incluye el código de inferencia ni los pesos de los modelos Phonon, solo las voces.

## Capacidades

- Síntesis de voz multilingüe en 15 idiomas con 17 variantes regionales.
- 165 voces predefinidas distribuidas en 79 femeninas, 74 masculinas y 12 voces de personaje en inglés.
- Uso directo sin clonación: cada voz se carga como embedding y se referencia por su Voice ID.
- Compatibilidad con Phonon S (31M) y Phonon 40m según el idioma.
- Las voces están orientadas a agentes de voz y producción de audio, según el posicionamiento de Gradium.
- No se documentan capacidades de tool calling, agentes, razonamiento ni visión: es un componente de voz, no un LLM.

## Casos de uso

- Agentes de voz para atención al cliente: usar las voces inglesas, españolas o francesas con Phonon S para desplegar agentes conversacionales con identidad vocal consistente y sin clonación.
- Asistentes de voz multilingües en producto: combinar voces de distintos idiomas del repositorio para ofrecer la misma experiencia de marca en 15 idiomas con un único formato de integración.
- Audiolibros y narración: asignar voces femeninas o masculinas según el personaje o el tipo de contenido, manteniendo consistencia vocal en series largas.
- Generación de contenido para e-learning: producir narraciones en español, francés, alemán o portugués sin grabar locutores, reduciendo costes de producción.
- Prototipado rápido de aplicaciones de voz: los ficheros `.safetensors` son ligeros (unos 256 KB por voz), lo que permite cargar catálogos completos en memoria y probar distintos perfiles sin infraestructura pesada.
- Voces de personaje en videojuegos o experiencias interactivas: las 12 voces de personaje en inglés están pensadas para dar personalidad a NPCs o asistentes con un tono distinto.
- Localización de contenido de audio: regenerar la misma pieza para audiencias de distintos países usando las variantes regionales (inglés EE. UU. frente a Reino Unido, español España frente a México, portugués de Brasil).
- Integración en pipelines de Bellas Artes o doblaje: usar los Voice IDs documentados en la model card para seleccionar y versionar voces en producciones de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los ficheros de voz ocupan aproximadamente 256 KB cada uno en float32 (1×512×125), por lo que el repositorio completo de 165 voces ronda los 42 MB.
- La VRAM necesaria depende del modelo Phonon que consume las voces: Phonon S tiene 31 millones de parámetros y Phonon 40m tiene 40 millones, lo que permite inferencia en GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- No se especifican GPUs recomendadas ni requisitos mínimos en la información disponible.
- El repositorio no incluye el código de inferencia ni los pesos de Phonon; para ejecutar la síntesis hay que obtener Phonon S o Phonon 40m por separado (disponibilidad y licencia no detalladas en la información proporcionada).
- No se publican datos de latencia ni throughput. Gradium comercializa su API como "la API de voz más rápida para agentes de voz", pero no se aportan cifras en la información disponible.
- Opciones de despliegue: no disponibles en la documentación encontrada; los ficheros se cargan mediante la librería de `safetensors`, y la inferencia se realiza con el modelo Phonon correspondiente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gradium/phonon-voices | Banco de embeddings de hablante para TTS | No aplica (voces de ~256 KB) | No aplica | Apache 2.0 | Hugging Face |
| Alternativas TTS open source (p. ej. Piper, Coqui XTTS) | Modelos TTS completos | No disponible en la información | No aplica | No disponible | No disponible |

No se dispone de información suficiente en las fuentes proporcionadas para construir una comparativa cuantitativa con modelos equivalentes. Lo que diferencia a este repositorio es que distribuye voces preentrenadas en lugar de un modelo TTS completo, por lo que la comparación directa con otros TTS open source no es homogénea.

## Limitaciones y advertencias

- El repositorio solo contiene las voces; no incluye los modelos Phonon ni el código de inferencia, por lo que su utilidad depende de obtener Phonon S o Phonon 40m por otra vía (no especificada en la documentación).
- Las voces están fijadas: no hay soporte documentado para clonación o ajuste fino de las identidades vocales.
- La cobertura por idioma es desigual: inglés tiene 42 voces (incluyendo 12 de personaje), español 25, mientras que finés y noruego solo tienen 5 voces cada uno. Esto puede limitar la variedad en esos idiomas.
- Las muestras publicadas se generan con modelos distintos según el idioma (Phonon S para la mayoría, Phonon 40m para diez idiomas), por lo que la calidad percibida puede variar entre idiomas.
- No se documentan sesgos ni métricas de evaluación de las voces en la información disponible.
- Licencia Apache 2.0 permite uso comercial y modificación, pero conviene verificar los términos de uso de Gradium y de los modelos Phonon subyacentes antes de desplegar en producción.
- El repositorio aparenta estar en desarrollo activo (creado en octubre de 2026 y actualizado en diciembre de 2026) y podría cambiar sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/gradium/phonon-voices
- Página de Phonon: https://gradium.ai/phonon
- Web de Gradium: https://gradium.ai/
- Studio de Gradium: https://studio.gradium.ai/
- Sobre Gradium: https://gradium.ai/about/who-we-are
- GitHub de Gradium: https://github.com/gradium-ai
- Artículo de Le Monde sobre Gradium: https://www.lemonde.fr/economie/article/2025/12/02/gradium-nouvelle-start-up-francaise-specialiste-d-ia-vocale_6655699_3234.html
