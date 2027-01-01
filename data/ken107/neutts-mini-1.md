# ken107/neutts-mini-1

## Resumen

NeuTTS Mini 1 es un modelo de síntesis de voz (text-to-speech) con clonación de voz desarrollado por Neuphonic, distribuido originalmente como `neuphonic/neutts-mini-1`. Este repositorio de ken107 no contiene los pesos originales, sino una redistribución de los mismos en formato GGUF (Q8_0), junto con datos auxiliares y un catálogo de 77 voces listas para usar. El modelo resuelve la generación de audio hablado natural en varios idiomas a partir de texto, con capacidad de imitar una voz de referencia proporcionada por el usuario.

El modelo tiene aproximadamente 37 millones de parámetros y está pensado para ejecutarse en el navegador (es el conjunto de ficheros que descarga `neutts.ttstool.com`), lo que le da un perfil de recursos muy contenido en comparación con sistemas TTS basados en modelos de lenguaje de gran escala. Es relevante ahora porque permite síntesis de voz con clonación local y sin depender de servicios en la nube, con soporte para ocho idiomas y licencia abierta con condiciones comerciales.

La arquitectura concreta no se detalla en la información disponible. La licencia es la NeuTTS Open License 1.1, que restringe el uso comercial a entidades con facturación anual inferior a un millón de dólares estadounidenses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 37.043.409 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | inglés, alemán, español, francés, italiano, coreano, portugués, chino |
| Licencia | NeuTTS Open License 1.1 |
| Formato de pesos | GGUF (dos ficheros: backbone y decoder de audio) |

El repositorio se descompone en dos ficheros GGUF, `neutts-backbone-q8_0.gguf` y `neutts-decoder-q8_0.gguf`, ambos con cuantización Q8_0 sin modificar respecto a los pesos originales de Neuphonic. El tamaño total del repositorio es de 0,1 GB.

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo (si es transformer, un modelo híbrido o un sistema de codec neuronal). Lo único que se puede afirmar es que el sistema se organiza en dos componentes diferenciados: un "backbone" que procesa el texto y un "decoder" que genera la señal de audio, ambos empaquetados como GGUF Q8_0. No se indican datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO.

Sí se documenta el origen de las voces predefinidas. Las 18 voces integradas provienen de grabaciones del corpus FLEURS (Google, CC BY 4.0, con transcripciones de FLoRes, CC BY-SA 4.0) y, en el caso de la voz `arthur`, del VCTK Corpus 0.92 (Universidad de Edimburgo, CC BY 4.0, hablante p232). Además, el repositorio incluye 19 voces clonadas por el autor usando el codificador de voz de NeuTTS a partir de clips de referencia de 5 a 8 segundos del catálogo `kyutai/tts-voices`, seleccionando únicamente voces con licencia CC BY 4.0 o CC0. El codificador de voz no se incluye en el repositorio, por lo que no se pueden crear voces nuevas con lo que aporta este paquete por sí solo.

## Capacidades

- Síntesis de voz a partir de texto en ocho idiomas: inglés, alemán, español, francés, italiano, coreano, portugués y chino.
- Clonación de voz a partir de una referencia (el repositorio incluye 77 voces ya generadas, pero el encoder para crear nuevas no está incluido).
- Normalización de texto de entrada mediante datos auxiliares propios (listas de acrónimos y G2P para chino, copiados del paquete `neutts` 2.1.0).
- Ejecución local y en navegador: el conjunto de ficheros está empaquetado para ser descargado por una aplicación web.
- Voces listas por idioma: 2 a 3 voces por idioma base de Neuphonic y el resto clonadas.
- No se documenta soporte de tool calling, agentes, visión ni capacidades multimodales; se trata de un modelo exclusivamente de texto a audio.

## Casos de uso

- Narración y audiolibros locales: el modelo puede sintetizar textos largos en ocho idiomas con las voces predefinidas o con una voz clonada, ejecutándose en local sin enviar contenido a servicios externos.
- Asistentes de voz en aplicaciones web y de escritorio: al estar empaquetado para el navegador (es el conjunto que consume `neutts.ttstool.com`), permite añadir lectura de respuestas con voz natural a aplicaciones frontend sin backend de TTS.
- Accesibilidad y lectura de documentos: lectura en voz alta de interfaces, notificaciones o mensajes en español, inglés o alemán con apenas recursos de cálculo dado el tamaño de ~37 millones de parámetros.
- Prototipos de doblaje y locución multilingüe: generación de pistas de audio en varios idiomas con las voces incluidas para pruebas de producto o prototipos de contenido, siempre dentro de los términos de cada voz (CC BY 4.0 o CC0).
- Sistemas de atención por voz en entornos con restricciones de privacidad: al funcionar en local con GGUF, es adecuado para contextos donde el texto del usuario no debe salir del dispositivo.
- Evaluación e investigación comparativa de TTS: el catálogo de 77 voces con muestras en MP3 y transcripciones de referencia facilita montar pruebas de calidad subjetiva y comparaciones entre modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy reducida. El repositorio completo ocupa 0,1 GB en disco; con cuantización Q8_0, el modelo cabe en menos de 1 GB de memoria en inferencia, aunque la especificación exacta no está publicada.
- GPU recomendadas: dado el tamaño, no requiere GPU dedicada. Cualquier CPU moderna debería poder ejecutarlo; con GPU, cualquier tarjeta consumer (RTX 4090, RTX 3060, incluso iGPUs con soporte de operaciones GGUF) es sobrada.
- Cabe en GPU consumer: sí, con amplio margen, además de en CPU y en el navegador mediante el runtime correspondiente.
- Opciones de despliegue: el paquete Python y el runtime oficiales están en `github.com/neuphonic/neutts` (versión 2.1.0 usada para los datos auxiliares); el formato GGUF permite usar ejecutores basados en llama.cpp, aunque no se detallan los comandos concretos. También existe despliegue en navegador vía `neutts.ttstool.com`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni de especificaciones de modelos comparables en la información disponible. A modo orientativo de categoría, podría considerarse junto a sistemas TTS ligeros con clonación, pero no se dispone de cifras de terceros para comparar parámetros, contexto, calidad o latencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuTTS Mini 1 (Q8_0) | 37.043.409 | no disponible | NeuTTS Open License 1.1 | Repositorio HF (`ken107/neutts-mini-1`) y base `neuphonic/neutts-mini-1` |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es del autor del repositorio: es una redistribución sin modificar de `neuphonic/neutts-mini-1` en cuantización Q8_0 bajo la NeuTTS Open License 1.1.
- Restricción comercial: según el apartado 5 de la licencia, las entidades con ingresos anuales de un millón de dólares estadounidenses o más necesitan una licencia separada de Neuphonic.
- El codificador de voz no se incluye: no se pueden clonar voces nuevas con este paquete, solo usar las 77 incluidas.
- El japonés no está incluido, a pesar de existir en el paquete base de NeuTTS; las voces japonesas y las obsoletas quedaron fuera de esta redistribución.
- La transparencia técnica es limitada: no hay datos publicados de arquitectura, contexto, benchmarks ni rendimiento, lo que dificulta evaluar calidad frente a alternativas.
- Cada voz incluida tiene su propia licencia (CC BY 4.0 o CC0) y origen; el uso de una voz concreta obliga a respetar las condiciones de su fuente, debiendo citar el origen cuando la licencia lo exija.
- Existen sesgos desconocidos en la generación de voces y en los idiomas no cubiertos por las voces predeterminadas; al ser un modelo TTS generativo, pueden producirse artefactos y errores de pronunciación que no se documentan cuantitativamente.
- Por su tamaño reducido (37 millones de parámetros), es razonable esperar una calidad de síntesis inferior a la de sistemas de voz basados en modelos de miles de millones de parámetros; no hay mediciones disponibles para confirmarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ken107/neutts-mini-1
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Sitio web de Neuphonic: https://neuphonic.com
- Runtime y paquete Python de NeuTTS: https://github.com/neuphonic/neutts
- Aplicación web de prueba: https://neutts.ttstool.com
- Catálogo de voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Voces de Alba MacKenna: https://huggingface.co/kyutai/tts-voices/tree/main/alba-mackenna
- VCTK Corpus (Universidad de Edimburgo): https://datashare.ed.ac.uk/handle/10283/3443
- Voice-Zero (LibriVox): https://github.com/OwenTyme/voice-zero
