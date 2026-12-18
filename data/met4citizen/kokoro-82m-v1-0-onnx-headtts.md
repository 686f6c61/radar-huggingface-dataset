# met4citizen/Kokoro-82M-v1.0-ONNX-HeadTTS

## Resumen

Kokoro-82M-v1.0-ONNX-HeadTTS es una exportación a ONNX del modelo de síntesis de voz Kokoro-82M de hexgrad, adaptada por el usuario met4citizen para su uso en HeadTTS, un proyecto de generación de habla con sincronización labial (visemas y timestamps). El modelo original es un TTS ligero de 82 millones de parámetros, diseñado para ofrecer calidad de voz cercana a modelos mucho más grandes con un coste computacional mínimo.

Esta versión concreta está empaquetada para transformers.js y ONNX Runtime, de modo que puede ejecutarse tanto en navegador como en entornos Node.js sin necesidad de GPU dedicada. Incluye marcas de tiempo por token que permiten alinear el audio con la animación de un avatar, lo que la hace relevante para aplicaciones interactivas de agentes conversacionales con representación visual.

El modelo soporta inglés (variantes americana y británica) con 28 voces diferenciadas por género y acento, y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales. Su tamaño reducido (82M de parámetros, repositorio de 1,4 GB) y la resiliencia a la cuantización lo convierten en una opción práctica para despliegues en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural basado en el modelo Kokoro-82M (arquitectura de síntesis de voz con encoder de texto y decoder de audio); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 82M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base es resiliente a la cuantización; tipos concretos no disponibles |
| Idiomas soportados | Inglés (variantes americana y británica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportación para transformers.js) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo más allá de que se trata de un sistema de text-to-speech de 82M de parámetros basado en Kokoro-82M. La versión aquí descrita es una exportación a ONNX del modelo `onnx-community/Kokoro-82M-v1.0-ONNX-timestamped`, que a su vez deriva de `hexgrad/Kokoro-82M`. El autor indica que las modificaciones respecto a la versión timestamped están "por definir", por lo que no se especifican cambios técnicos concretos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo es resiliente a la cuantización, lo que sugiere que el entrenamiento o la arquitectura permiten reducir la precisión de los pesos sin degradar significativamente la calidad del audio. La característica diferencial de esta variante es la inclusión de timestamps por token, necesarios para la sincronización labial en HeadTTS.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con 28 voces predefinidas: 10 femeninas y 9 masculinas americanas, y 4 femeninas y 4 masculinas británicas.
- Generación de marcas de tiempo (timestamps) por token para alineación con animación labial.
- Ejecución en navegador y en Node.js mediante transformers.js y ONNX Runtime.
- Compatible con el proyecto HeadTTS para avatares parlantes.
- No se mencionan capacidades de clonación de voz, control de emoción, ni soporte multilingüe más allá del inglés.
- No se mencionan tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Avatares parlantes en navegador: el modelo genera audio con timestamps que HeadTTS usa para sincronizar la boca de un avatar 3D o 2D en tiempo real, sin necesidad de servidor GPU.
- Asistentes de voz embebidos en aplicaciones web: al ejecutarse con transformers.js, puede integrarse en una página sin backend, ofreciendo respuestas habladas en inglés con latencia baja.
- Generación de audiolibros y narración de contenido: las 28 voces permiten asignar timbres distintos a personajes o secciones, con calidad suficiente para producción amateur o prototipado.
- Pruebas de accesibilidad: convertir texto dinámico en voz para usuarios con discapacidad visual en aplicaciones web, aprovechando la ejecución local y la licencia permisiva.
- Prototipado de agentes conversacionales: integrar el TTS en un pipeline de agente para obtener respuestas habladas rápidas en entornos de desarrollo sin infraestructura de inferencia dedicada.
- Educación y e-learning: generar locuciones para cursos o tutoriales en inglés con voces americanas y británicas, exportando el audio desde Node.js en un pipeline de CI.
- Demos interactivas de bajo coste: al ser un modelo de 82M y resiliente a cuantización, puede desplegarse en dispositivos de borde o en contenedores pequeños para demos de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de 82M de parámetros, es plausible ejecutarlo en CPU, pero no se confirma.
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en ONNX Runtime, incluyendo CPU y navegador.
- Cabe en GPU consumer: previsiblemente sí por el tamaño reducido, pero no se aportan datos concretos.
- Opciones de despliegue: transformers.js, ONNX Runtime (navegador y Node.js), integración con HeadTTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kokoro-82M-v1.0-ONNX-HeadTTS | 82M | No disponible | Inglés | Apache 2.0 | ONNX | Variante con timestamps para HeadTTS |
| hexgrad/Kokoro-82M | 82M | No disponible | Inglés | Apache 2.0 | No disponible | Modelo base original |
| onnx-community/Kokoro-82M-v1.0-ONNX-timestamped | 82M | No disponible | Inglés | Apache 2.0 | ONNX | Base directa de esta variante |
| Otros TTS open source (p. ej. Piper, Coqui) | No disponible | No disponible | Variable | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés (americano y británico); no hay soporte para castellano ni otros idiomas.
- No se dispone de información sobre sesgos en las voces o en la pronunciación de nombres propios.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos de lenguaje, pero pueden existir errores de pronunciación o prosodia en textos complejos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las voces incluidas.
- Las modificaciones respecto a la versión timestamped están "por definir", lo que introduce incertidumbre sobre el comportamiento exacto de esta exportación.
- No se proporcionan datos de benchmarks ni de latencia, por lo que la evaluación de calidad debe realizarse empíricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/met4citizen/Kokoro-82M-v1.0-ONNX-HeadTTS
- Proyecto HeadTTS: https://github.com/met4citizen/HeadTTS
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Base directa: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX-timestamped
