# ItsAllGoodGames/interpreter-assist-languages

## Resumen

Interpreter Assist language files es un repositorio de modelos de traduccion automatica, no un modelo unico. Lo publica el usuario ItsAllGoodGames como paquete de artefactos para la aplicacion Interpreter Assist, y consiste en conversiones sin modificaciones de modelos OPUS-MT desarrollados por el Language Technology Research Group de la Universidad de Helsinki. Los pesos estan convertidos a CTranslate2 con cuantizacion int8, un formato orientado a inferencia eficiente en CPU.

El repositorio agrupa 22 pares de traduccion (principalmente bidireccionales con el ingles y modelos multilingues `tc-big` hacia y desde familias como lenguas romance, eslavas, arabe, hebreo, turco, vietnamita y chino), ademas de una conversion de Whisper Medium para reconocimiento de voz en equipos sin GPU NVIDIA. Su relevancia practica es la de un paquete listo para desplegar en aplicaciones de interpretacion en tiempo real, con pesos ligeros y ejecutables en CPU.

No se trata de un modelo generativo de proposito general: son modelos transformer encoder-decoder especializados en traduccion, con arquitectura y tamano heredados de cada modelo OPUS-MT original. El repositorio ocupa 7,3 GB en total y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT, MarianMT) |
| Parametros totales | no disponible (varia por cada submodelo; los `tc-big` son mayores que los estandar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2); Whisper Medium tambien en int8 |
| Idiomas soportados | arabe, aleman, ingles, hebreo, vietnamita, chino, espanol, italiano, rumano y otras lenguas romance, frances, portugues, turco, lenguas eslavas |
| Licencia | other (agregada); cada submodelo conserva su licencia original: apache-2.0 o cc-by-4.0 |
| Formato de pesos | CTranslate2 (int8); el tag incluye tambien onnx |

## Arquitectura y entrenamiento

Cada submodelo es una conversion directa de un modelo OPUS-MT de Helsinki-NLP, basados en la arquitectura MarianMT: transformer encoder-decoder con atencion multi-cabeza, disenado especificamente para traduccion automatica neuronal. Los modelos `tc-big` corresponden a variantes de mayor capacidad y cobertura multilingue dentro de la familia OPUS-MT, mientras que los pares estandar como `opus-mt-de-en` o `opus-mt-es-en` son modelos bilingues mas compactos.

No se aporta informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste por RLHF o DPO; estos datos corresponden a las model cards originales de Helsinki-NLP, no incluidas en el repositorio. La unica transformacion aplicada por el autor es la conversion a CTranslate2 con pesos int8, que reduce el tamano y acelera la inferencia en CPU sin reentrenamiento. La referencia tecnica de la familia es el articulo de Tiedemann y Thottingal, *OPUS-MT - Building open translation services for the World* (EAMT 2020).

## Capacidades

- Traduccion automatica de texto entre los pares de idiomas incluidos en el repositorio.
- Traduccion bidireccional con el ingles para la mayoria de idiomas (arabe, aleman, espanol, italiano, vietnamita, chino, hebreo, turco, lenguas eslavas, frances, portugues).
- Traduccion multilingue mediante modelos `tc-big` que cubren familias de lenguas (por ejemplo, `roa` para romance, `zle` para eslavas).
- Reconocimiento de voz a texto con Whisper Medium convertido a CTranslate2, pensado para equipos sin GPU NVIDIA.
- Inferencia eficiente en CPU gracias a la cuantizacion int8.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No es un modelo conversacional ni generativo de proposito general.

## Casos de uso

- Aplicaciones de interpretacion en tiempo real: el paquete esta disenado para la app Interpreter Assist, de modo que un desarrollador puede integrar los pares de traduccion directamente en un flujo de reconocimiento de voz seguido de traduccion.
- Traduccion en dispositivos sin GPU: al estar en CTranslate2 int8, los modelos pueden ejecutarse en portatiles y equipos de sobremesa sin tarjeta grafica, lo que encaja en herramientas de escritorio.
- Subtitulado y transcripcion multilingue: combinando Whisper Medium con los modelos de traduccion se puede transcribir audio y traducir el resultado a otro idioma en una sola tuberia.
- Atencion al cliente en varios idiomas: traduccion de mensajes entrantes y salientes en entornos donde el coste de GPU es prohibitivo, usando los pares bilingues adecuados.
- Procesamiento por lotes de documentos: traduccion de grandes volumenes de texto sin necesidad de infraestructura de inferencia GPU, aprovechando el rendimiento de CTranslate2 en CPU.
- Localizacion de contenido para comunidades: los modelos `tc-big` permiten cubrir familias de lenguas con un solo artefacto, util para organizaciones que publican material en varios idiomas europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para la mayoria de submodelos, ya que estan pensados para CPU con CTranslate2 int8; el consumo de memoria es reducido en comparacion con los pesos originales en fp32.
- GPU recomendadas: no se especifican; el repositorio esta orientado a ejecucion en CPU. Whisper Medium se incluye precisamente para equipos sin GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente si para los submodelos bilingues, pero no hay datos publicados de VRAM por submodelo.
- Opciones de despliegue: CTranslate2 como runtime principal; el tag `onnx` sugiere compatibilidad con ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Interpreter Assist language files | no disponible (varia por submodelo) | no disponible | other (agregada); apache-2.0 o cc-by-4.0 por submodelo | Hugging Face, CTranslate2 int8 |
| Helsinki-NLP/opus-mt-* (originales) | no disponible | no disponible | apache-2.0 o cc-by-4.0 segun modelo | Hugging Face, safetensors/PyTorch |
| openai/whisper-medium | 769 M (aproximado, segun la familia Whisper) | 30 s de audio | MIT | Hugging Face, multiples formatos |

La comparativa se limita a los origenes directos de los artefactos; no se dispone de datos de rendimiento para comparar calidad de traduccion frente a alternativas como NLLB o M2M-100.

## Limitaciones y advertencias

- Es un repositorio agregado, no un modelo unico: cada carpeta tiene su propia licencia (apache-2.0 o cc-by-4.0) y debe revisarse individualmente antes de uso comercial.
- La licencia global figura como "other", lo que puede complicar la redistribucion del paquete completo.
- No hay informacion sobre sesgos, calidad por par de idiomas ni evaluacion de alucinacion en la informacion disponible.
- Los modelos OPUS-MT son especializados en traduccion y no deben usarse para generacion libre, razonamiento o tareas conversacionales.
- La cuantizacion int8 puede introducir una perdida de calidad respecto a los pesos originales en fp32, no cuantificada en la documentacion.
- El repositorio no registra descargas ni validacion de la comunidad, por lo que la fiabilidad de los artefactos no esta contrastada.
- No se especifica la longitud de contexto ni el comportamiento con entradas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ItsAllGoodGames/interpreter-assist-languages
- Helsinki-NLP/opus-mt-ar-en: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Helsinki-NLP/opus-mt-de-en: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- Helsinki-NLP/opus-mt-en-de: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Helsinki-NLP/opus-mt-en-he: https://huggingface.co/Helsinki-NLP/opus-mt-en-he
- Helsinki-NLP/opus-mt-en-vi: https://huggingface.co/Helsinki-NLP/opus-mt-en-vi
- Helsinki-NLP/opus-mt-en-zh: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Helsinki-NLP/opus-mt-es-en: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Helsinki-NLP/opus-mt-it-en: https://huggingface.co/Helsinki-NLP/opus-mt-it-en
- Helsinki-NLP/opus-mt-roa-en: https://huggingface.co/Helsinki-NLP/opus-mt-roa-en
- Helsinki-NLP/opus-mt-tc-big-en-ar: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ar
- Helsinki-NLP/opus-mt-tc-big-en-es: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-es
- Helsinki-NLP/opus-mt-tc-big-en-fr: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- Helsinki-NLP/opus-mt-tc-big-en-it: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-it
- Helsinki-NLP/opus-mt-tc-big-en-pt: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Helsinki-NLP/opus-mt-tc-big-en-tr: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Helsinki-NLP/opus-mt-tc-big-en-zle: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-zle
- Helsinki-NLP/opus-mt-tc-big-fr-en: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
- Helsinki-NLP/opus-mt-tc-big-he-en: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-he-en
- Helsinki-NLP/opus-mt-tc-big-tr-en: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-tr-en
- Helsinki-NLP/opus-mt-tc-big-zle-en: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zle-en
- Helsinki-NLP/opus-mt-vi-en: https://huggingface.co/Helsinki-NLP/opus-mt-vi-en
- Helsinki-NLP/opus-mt-zh-en: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- openai/whisper-medium: https://huggingface.co/openai/whisper-medium
