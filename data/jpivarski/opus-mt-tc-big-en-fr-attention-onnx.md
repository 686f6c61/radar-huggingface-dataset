# jpivarski/opus-mt-tc-big-en-fr-attention-onnx

## Resumen

Este repositorio contiene una exportación a ONNX del modelo de traducción automática Helsinki-NLP/opus-mt-tc-big-en-fr, desarrollado originalmente por Jörg Tiedemann y el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki. La exportación la firma jpivarski y su particularidad es que los dos grafos ONNX (encoder y decoder) exponen como salida todos los pesos de atención, tanto la atención cruzada del decoder sobre el encoder como la autoatención del decoder. El modelo traduce exclusivamente de inglés a francés.

El interés práctico es acotado pero claro: permite ejecutar la traducción en el navegador con ONNX Runtime Web y visualizar el mecanismo de atención paso a paso, algo que los pesos estándar de Hugging Face no ofrecen directamente. Los pesos son los originales del modelo base, cuantizados a enteros de 8 bits con la cuantización dinámica de ONNX Runtime sobre las operaciones MatMul y Gather; no hay ajuste fino ni modificación de los parámetros más allá de esa cuantización.

El tamaño total del repositorio es de 0,3 GB y la arquitectura subyacente es Marian (transformer encoder-decoder), no un modelo de lenguaje generativo general. No se trata, por tanto, de un modelo conversacional ni de razonamiento: es un traductor especializado con un vocabulario compartido de 53 017 tokens. La licencia es CC-BY 4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible (repo de 0,3 GB; encoder int8 de 144 MB y decoder int8 de 198 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la longitud de entrada S es variable; no se documenta un maximo) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre MatMul y Gather); existe tambien exportacion float32 de referencia |
| Idiomas soportados | ingles (en) y frances (fr); direccion en→fr |
| Licencia | CC-BY 4.0 |
| Formato de pesos | ONNX (encoder_int8.onnx, decoder_int8.onnx) y tokenizer.json (SentencePiece unigram) |

Detalles adicionales de las entradas y salidas de los grafos:

| Grafo | Entradas | Salidas |
|---|---|---|
| encoder_int8.onnx | input_ids [1, S] | cross_k, cross_v [6, 16, S, 64] |
| decoder_int8.onnx | token [1], position [1], past_k, past_v [6, 16, t, 64], cross_k, cross_v | logits [53017], new_k, new_v [6, 16, t+1, 64], cross_att [6, 16, S], self_att [6, 16, t+1] |

Las dimensiones [6, 16, S, 64] indican 6 capas de decoder, 16 cabezas de atención y dimensión por cabeza de 64.

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer encoder-decoder clásico orientado a traducción automática, con 6 capas en el decoder y 16 cabezas de atención según las dimensiones de los tensores de atención exportados. El decoder funciona con caché de clave/valor (past_k, past_v) y decodificación greedy paso a paso: se arranca con el token 53016 (`<pad>`) en la posición 0, se realimenta el token de salida anterior en la posición siguiente y se detiene al generar `</s>` (43311). El token `<pad>` nunca se selecciona como salida.

No se dispone de información sobre el volumen de tokens de entrenamiento ni la composición del dataset en la información proporcionada; el modelo base pertenece a la familia OPUS-MT, entrenada sobre corpus paralelos del proyecto OPUS, según la citación incluida. No hay datos sobre RLHF, DPO ni ajuste por preferencias. La innovación técnica de esta exportación concreta es la exposición de todos los pesos de atención como salidas del grafo, lo que permite inspeccionar el alineamiento entre tokens de origen y destino sin instrumentar el modelo. La verificación incluida en el repositorio indica que la exportación float32 reproduce las traducciones greedy de Hugging Face Transformers en 200 de 200 frases de prueba con pesos de atención idénticos, mientras que la versión int8 coincide en 161 de 200, con diferencias mayoritariamente de tiempo verbal (por ejemplo, *traversa* frente a *traversait*).

## Capacidades

- Traducción automática de inglés a francés, exclusivamente en esa dirección.
- Exposición de la atención cruzada del decoder (cross_att) y de la autoatención del decoder (self_att) en cada paso de decodificación, por capa y por cabeza.
- Decodificación incremental con caché de clave/valor, adecuada para generación token a token en el navegador.
- Ejecución en navegador mediante ONNX Runtime Web, sin servidor.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo conversacional ni de instrucciones.
- No dispone de modo thinking, visión ni audio.
- Bilingüe en y fr únicamente; no cubre otras lenguas.

## Casos de uso

- Demo educativa de atención en el navegador: el caso de uso principal documentado es la demo 4.2 de ai-in-5-demos, donde se traduce una frase y se visualizan los pesos de atención cruzada para mostrar qué token francés atiende a qué token inglés. Es adecuado porque los pesos de atención salen directamente del grafo, sin instrumentación adicional.
- Enseñanza de traducción automática neuronal: permite a estudiantes inspeccionar el alineamiento por capa y cabeza sobre frases controladas, con la ventaja de que todo ocurre en el cliente y no requiere infraestructura de GPU.
- Prototipado de interfaces de análisis lingüístico: un editor o herramienta de revisión puede resaltar correspondencias entre palabras origen y destino usando cross_att, útil para revisores bilingües.
- Traducción en local sin backend: al ser ONNX de 0,3 GB, puede integrarse en aplicaciones de escritorio o web que necesiten traducir en→fr sin enviar texto a un servicio externo, con la salvedad de la pérdida de calidad de la versión int8 en algunas frases.
- Investigación sobre cuantización: comparar la exportación float32 (200/200 coincidencias) con la int8 (161/200) permite estudiar el efecto de la cuantización dinámica en la calidad de traducción y en los pesos de atención.
- Generación de subtítulos o documentación bilingüe en pipelines ligeros: para volúmenes moderados de texto en→fr donde no se justifica un modelo mayor, con la limitación de que solo cubre ese par de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación documentada es la verificación de equivalencia de la exportación: coincidencia de traducciones greedy con Hugging Face Transformers en 200 de 200 frases para float32 y 161 de 200 para int8, con diferencias concentradas en tiempos verbales.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU o navegador; los dos grafos int8 suman unos 342 MB en disco y una huella en memoria del orden de cientos de MB, no disponible con precisión.
- GPU recomendadas: no se documentan; el caso de uso previsto es ONNX Runtime Web en el navegador, sin GPU dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere VRAM significativa.
- Opciones de despliegue: ONNX Runtime (Web, CPU o GPU), con los ficheros encoder_int8.onnx, decoder_int8.onnx y tokenizer.json. No se proporcionan pesos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| jpivarski/opus-mt-tc-big-en-fr-attention-onnx (este) | no disponible (repo 0,3 GB) | no disponible | en→fr | CC-BY 4.0 | ONNX int8 con atenciones |
| Helsinki-NLP/opus-mt-tc-big-en-fr (base) | no disponible | no disponible | en→fr | CC-BY 4.0 | safetensors/PyTorch |
| Otros modelos OPUS-MT en→fr | no disponible | no disponible | en→fr | CC-BY 4.0 | safetensors/PyTorch |

La diferencia frente al modelo base es el formato y la exposición de atenciones, no la calidad esperada: los pesos son los mismos salvo la cuantización int8. No se dispone de datos de rendimiento comparativo con otros traductores en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce de inglés a francés; no admite otras direcciones ni otros pares de idiomas.
- La cuantización int8 introduce divergencias en la traducción: 39 de 200 frases de prueba difieren del modelo float32, en su mayoría en tiempos verbales.
- No es un modelo de chat ni sigue instrucciones; no debe usarse como asistente general.
- No hay datos publicados sobre sesgos, alucinación o comportamiento en dominios especializados en la información disponible.
- La longitud máxima de entrada no está documentada; entradas muy largas pueden degradar la calidad o fallar según el despliegue.
- Licencia CC-BY 4.0: permite uso comercial con atribución a los autores originales (Tiedemann y el grupo de Helsinki) y al exportador; conviene revisar los términos exactos de la licencia del modelo base.
- Al ser un repositorio con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación comunitaria más allá de la verificación incluida por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jpivarski/opus-mt-tc-big-en-fr-attention-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- Repositorio de la demo: https://github.com/jpivarski-talks/ai-in-5-demos
- Citación: J. Tiedemann y S. Thottingal, "OPUS-MT — Building open translation services for the World", EAMT 2020.
- Citación: J. Tiedemann, "The Tatoeba Translation Challenge — Realistic Data Sets for Low Resource and Multilingual MT", WMT 2020.
