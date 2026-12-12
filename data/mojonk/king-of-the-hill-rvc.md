# mojonk/king-of-the-hill-rvc

## Resumen

King of the Hill voice models es una coleccion de cinco modelos de conversion de voz (voice conversion) entrenados con RVC v2 a 40 kHz, derivados de personajes de la serie animada King of the Hill. El autor, mojonk, los entreno en GPUs alquiladas en RunPod entre octubre y noviembre de 2026 y los publica como archivos `.pth` acompanados de su indice de caracteristicas `.index`, listos para cargar en RVC WebUI o cualquier herramienta compatible con RVC v2. No es un modelo de lenguaje: es un conjunto de checkpoints de sintesis y conversion de voz.

Cada voz se entreno con un dataset propio de audio extraido de la serie, con tamanos que van de los 4,8 minutos (Minh) a los 17,8 minutos (Cotton), y entre 100 y 300 epocas segun el caso. El autor documenta en la model card las decisiones de seleccion de checkpoint, tomadas en buena parte "de oido" sobre canciones o frases habladas. El repositorio ocupa 1,7 GB y no registra descargas ni likes en el momento de la consulta.

La relevancia es acotada: se trata de un artefacto de aficionado para doblaje, covers musicales y experimentacion con conversion de voz, no de un modelo con benchmarks publicados ni con garantias de calidad medibles. La licencia "other" sin texto adjunto impide asumir permisos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), muestreo de 40k |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precision de entrenamiento) |
| Idiomas soportados | no disponible (la conversion depende del audio de entrada, no del idioma) |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | `.pth` (checkpoint) + `.index` (indice de caracteristicas), empaquetados en ZIP por voz |

## Arquitectura y entrenamiento

RVC v2 es una arquitectura de conversion de voz basada en recuperacion (retrieval): un codificador extrae caracteristicas del audio de entrada, un indice FAISS (el archivo `.index`) recupera fragmentos acusticos del hablante objetivo y un decoder genera el audio convertido preservando el contenido linguistico y la prosodia del origen. Los modelos se entrenaron a 40 kHz, lo que situa el techo de calidad por encima de los modelos RVC clasicos a 32k o 40k con datasets mayores.

Los datos de entrenamiento son exclusivamente recortes de la serie, con volumen muy dispar: Peggy 264 clips (11,7 min, 300 epocas en RTX 3090, checkpoint e250), Cotton 392 clips (17,8 min, 100 epocas en RTX 3090, e100), Buck Strickland 215 lineas (9,4 min, 250 epocas en RTX A4000, e200), Kahn 449 lineas (16,4 min, 250 epocas en RTX A4000, e250) y Minh 123 lineas (4,8 min, 250 epocas en RTX A4000, e250). No se documenta aumento de datos, limpieza del dataset ni validacion objetiva; la seleccion de checkpoint se hizo por escucha subjetiva.

## Capacidades

- Conversion de voz many-to-one: transforma una locucion o una pista cantada de entrada en la voz del personaje objetivo manteniendo el contenido y la melodia.
- Cambio de tono (pitch shift) configurable, con el valor 0 recomendado por el autor como punto de partida para canto en Peggy.
- Control de "index rate" (peso de la recuperacion del indice), con 0,95 como ajuste inicial sugerido para Peggy en canciones.
- Uso en TTS indirecto: el autor entreno Cotton, Buck, Kahn y Minh convirtiendo salidas de TTS a cada voz, de modo que funcionan como capa de estilo sobre un sintetizador externo.
- Compatibilidad con RVC WebUI y herramientas RVC v2 de terceros mediante la carga conjunta de `.pth` e `.index`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada en formato texto; no es un modelo generativo de lenguaje.

## Casos de uso

- Doblaje de aficionado de clips animados: cargar el `.pth` e `.index` del personaje en RVC WebUI y convertir las lineas originales para reemplazar la pista de voz en un montaje.
- Covers musicales con la voz de Peggy: el autor documenta uso real en canciones con pitch 0 e index rate 0,95, lo que permite reutilizar una pista vocal existente y recolorearla.
- Prototipado de personajes para contenido corto: generar variantes de voz sobre una base TTS para videos de humor o parodia, usando los cuatro modelos entrenados para habla.
- Pruebas de conversion de voz en investigacion de aficionado: comparar el efecto del numero de epocas y del tamano del dataset (4,8 min frente a 17,8 min) sobre la calidad percibida.
- Creacion de mods o contenido derivado para comunidades de fans: el repositorio se distribuye como ZIP por voz, lo que simplifica su integracion en pipelines de edicion ya existentes.
- Demostraciones educativas de RVC v2: sirve para explicar el funcionamiento del indice de recuperacion y del ajuste de pitch e index rate en un caso con parametros documentados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, similitud de hablante, error de prosodia) ni comparaciones cuantitativas; la unica evaluacion mencionada es la seleccion de checkpoint por escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los modelos RVC de este tipo suelen ejecutarse en GPUs de consumo con varios GB de VRAM, pero el autor no publica cifras.
- GPU empleadas en entrenamiento: RTX 3090 (Peggy y Cotton) y RTX A4000 (Buck, Kahn y Minh), segun la model card.
- GPU de consumo: no hay confirmacion oficial; por el tipo de checkpoint cabe esperar que quepan en tarjetas consumer medias, pero debe validarse en la practica.
- Opciones de despliegue: RVC WebUI y "cualquier herramienta RVC v2", segun el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Muestreo | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| King of the Hill voice models (mojonk) | RVC v2, 5 voces | 40k | 4,8 a 17,8 min por voz | other | Hugging Face, 1,7 GB |
| RVC v2 base (RVC-Project) | RVC v2 | 32k/40k | no aplica (herramienta) | MIT (proyecto) | GitHub y WebUI |
| Voces RVC comunitarias de personajes | RVC v2 | variable | variable | variable, a menudo sin especificar | repositorios de la comunidad |

No se dispone de datos de rendimiento comparables entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y calidad: los datasets son muy pequenos (Minh, 4,8 min) y proceden de una unica fuente audiovisual, por lo que la similitud de hablante y la naturalidad pueden degradarse fuera del dominio de entrenamiento.
- Cotton esta entrenado solo para habla y el autor advierte de que las consonantes duras al final de palabra pueden perderse; el canto no esta probado en Cotton, Buck, Kahn ni Minh.
- El dataset de Minh puede contener algo de Connie, ya que comparten actriz de voz, lo que introduce contaminacion en la identidad vocal.
- Riesgo de artefactos y alucinacion acustica: la conversion puede producir ruidos, inestabilidad en tonos sostenidos y perdida de diccion en pasajes rapidos.
- Licencia "other" sin texto publicado: no se puede asumir permiso para uso comercial, redistribucion ni para el entrenamiento de modelos derivados. Los personajes son propiedad de sus titulares y el uso de las voces puede plantear problemas de derechos de imagen y de doblaje.
- Idiomas: no se documenta ningun soporte linguistico concreto; el comportamiento dependera del audio de entrada.
- Sin benchmarks ni validacion objetiva: cualquier evaluacion de calidad es subjetiva y depende del ajuste de pitch e index rate.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/king-of-the-hill-rvc
- RVC WebUI (proyecto RVC): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demos: no disponible
