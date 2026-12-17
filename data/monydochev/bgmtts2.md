# monydochev/bgmtts2

## Resumen

bgmtts2 es un modelo de síntesis de voz (text-to-speech) en búlgaro desarrollado por monydochev como parte del proyecto Glas BG, una iniciativa de BRAIN++ y colaboradores para crear modelos abiertos y gratuitos de lengua búlgara. Es la segunda generación de bgmtts y su principal novedad es el soporte de cinco voces distintas (tres femeninas y dos masculinas) seleccionables mediante etiquetas en el propio texto, además de una mejora notable en expresividad e entonación.

El modelo está diseñado para ejecutarse en CPU convencional mediante onnxruntime, sin necesidad de GPU, y también funciona directamente en el navegador. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace muy ligero y adecuado para despliegues en entornos con recursos limitados. Incluye normalización de texto (números, fechas, unidades, abreviaturas) y un modelo de acentuación que coloca las marcas de estrés en las palabras antes de la síntesis.

Su relevancia actual radica en que cubre un nicho poco atendido —el TTS de calidad en búlgaro— con una licencia MIT permisiva y una arquitectura pensada para inferencia en el borde (edge) y en el navegador, lo que facilita su integración en aplicaciones web, audiolibros y sistemas de accesibilidad sin infraestructura de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato ONNX; el tamaño del repo es de 0,1 GB) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Librería | onnx |
| Pipeline | text-to-speech |
| Voces | 5 (3 femeninas, 2 masculinas) |
| Ejecución | CPU (onnxruntime), navegador |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención, etc.). Se sabe que el modelo se distribuye en formato ONNX y que está optimizado para ejecutarse con onnxruntime en CPU, sin GPU, y también en el navegador. El repositorio ocupa 0,1 GB, lo que indica un modelo compacto.

El modelo incorpora dos componentes auxiliares descritos en la model card: un módulo de normalización de texto que expande números, fechas, unidades de medida y abreviaturas antes de la síntesis, y un modelo de acentuación que inserta marcas de estrés en cada palabra. La model card indica que estos componentes son los mismos que en bgmtts (la generación anterior). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Entre las innovaciones destacadas por el autor están: la selección de voz mediante etiquetas en el texto (`[жена]`, `[мъж]`, `[жена2]`, `[мъж2]`, `[жена3]`), el soporte de habla directa para diálogos con guiones (que se leen como réplicas de personaje en lugar de narración plana), una mayor expresividad en preguntas, exclamaciones y entonación natural, y una ecualización de volumen entre las cinco voces para que puedan mezclarse en un mismo texto.

## Capacidades

- Síntesis de voz en búlgaro con cinco voces seleccionables mediante etiquetas en el texto: `[жена]`, `[мъж]`, `[жена2]`, `[мъж2]`, `[жена3]`.
- Normalización automática de texto: números, fechas, unidades de medida y abreviaturas se expanden a su forma hablada.
- Acentuación automática: un modelo de estrés coloca las marcas de acento en cada palabra antes de la síntesis.
- Habla directa: los diálogos con guiones (por ejemplo, «— Бързо! — извика тя.») se leen como réplicas de personaje, adecuado para cuentos y audiolibros.
- Expresividad mejorada: preguntas, exclamaciones, vacilación y alegría se sintetizan con entonación natural; las pausas y la melodía siguen el sentido de la frase.
- Ecualización de volumen entre las cinco voces para permitir mezclas en un mismo texto.
- Ejecución en CPU mediante onnxruntime, sin GPU.
- Ejecución en el navegador (demo disponible en Hugging Face Spaces).
- No se menciona soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Audiolibros y narración de cuentos: el modelo permite alternar entre las cinco voces con etiquetas en el texto y leer diálogos con guiones como réplicas de personaje, lo que facilita la producción de audiolibros con múltiples personajes sin necesidad de grabar varias pistas por separado.
- Aplicaciones web de accesibilidad: al ejecutarse en el navegador mediante ONNX, puede integrarse en sitios web para leer contenido en búlgaro a usuarios con discapacidad visual o dificultades de lectura, sin depender de servicios en la nube.
- Sistemas de atención al cliente en búlgaro: puede generar respuestas habladas en aplicaciones de IVR o asistentes virtuales que funcionen en CPU, reduciendo costes de infraestructura frente a soluciones con GPU.
- Publicidad y anuncios locutados: la voz `жена3` (descrita como clara, fresca y energética) y las demás voces permiten generar locuciones publicitarias con entonación expresiva y volumen ecualizado directamente desde texto.
- Contenido educativo y materiales de aprendizaje de búlgaro: la normalización de números, fechas y abreviaturas y la acentuación automática facilitan la generación de audio para lecciones, ejercicios de pronunciación y materiales didácticos.
- Prototipado rápido de productos de voz: al ocupar 0,1 GB y ejecutarse en CPU, es adecuado para pruebas de concepto y demos en entornos sin GPU, como portátiles o contenedores ligeros.
- Integración en pipelines de generación de contenido: puede combinarse con sistemas de generación de texto para producir audio de forma automática en aplicaciones de noticias, blogs o redes sociales en búlgaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU mediante onnxruntime, sin GPU.
- GPU recomendadas: no aplica (el modelo no requiere GPU). No se dispone de datos sobre rendimiento en GPU.
- Cabe en consumer GPU: sí, aunque no es necesario; el modelo está pensado para CPU.
- Opciones de despliegue: onnxruntime en CPU, ejecución en el navegador (demo en Hugging Face Spaces), y cualquier entorno que soporte ONNX Runtime.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 0,1 GB.

## Comparativa con modelos similares

| Modelo | Idioma | Voces | Ejecución | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| bgmtts2 | Búlgaro | 5 | CPU (ONNX), navegador | MIT | 0,1 GB | Hugging Face |
| bgmtts (generación anterior) | Búlgaro | no disponible | CPU (ONNX) | no disponible | no disponible | Hugging Face |
| Otros modelos TTS multilingües | Múltiples | Variable | GPU/CPU | Variable | Variable | no disponible |

La información disponible solo permite comparar con bgmtts, la generación anterior del mismo autor, de la que se indica que bgmtts2 añade cinco voces, habla directa, mayor expresividad y ecualización de volumen, manteniendo la misma normalización y modelo de acentuación. No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado información sobre sesgos en la model card.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero la calidad de la síntesis depende de la normalización y acentuación automáticas; errores en estos módulos pueden producir pronunciaciones incorrectas.
- Limitaciones de contexto o idioma: el modelo solo soporta búlgaro (bg). No se indica soporte para otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligación de incluir el aviso de copyright y la licencia.
- Caveats para producción: no se dispone de datos de latencia, throughput ni calidad objetiva (MOS) en la información proporcionada. La arquitectura interna y el número de parámetros no están documentados, lo que dificulta evaluar su escalabilidad o compararlo con otros modelos. El número de descargas es 0 en el momento de la consulta, lo que indica un modelo reciente o poco difundido.

## Enlaces

- Hugging Face: https://huggingface.co/monydochev/bgmtts2
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmtts2-demo
- Proyecto Glas BG: https://brainplusplus.bg/bg/glas-bg/
- Generación anterior (bgmtts): https://huggingface.co/monydochev/bgmtts
- Ejemplos de audio: https://huggingface.co/monydochev/bgmtts2/resolve/main/samples/story.wav, https://huggingface.co/monydochev/bgmtts2/resolve/main/samples/five_voices.wav, https://huggingface.co/monydochev/bgmtts2/resolve/main/samples/ad.wav, https://huggingface.co/monydochev/bgmtts2/resolve/main/samples/direct_speech.wav, https://huggingface.co/monydochev/bgmtts2/resolve/main/samples/tale.wav, https://huggingface.co/monydochev/bgmtts2/resolve/main/samples/audiobook.wav
