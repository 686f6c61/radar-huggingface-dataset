# cjw-apps/opus-mt-tc-big-lt-en-onnx

## Resumen

`cjw-apps/opus-mt-tc-big-lt-en-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-lt-en`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del lituano al inglés y forma parte de la familia de modelos Marian de OPUS, en su variante "tc-big" (transformer con atención, tamaño grande).

El repositorio lo publica el usuario cjw-apps como artefacto de soporte para la función de traducción offline de su aplicación TTS Voice Studio para Windows. La exportación es de precisión completa (no cuantizada) y se ha generado con Hugging Face Optimum, con la tarea `text2text-generation-with-past`, lo que permite reutilizar las claves y valores de atención entre pasos de decodificación y acelerar la inferencia autorregresiva.

La relevancia de este artefacto es acotada: no introduce mejoras de calidad respecto al modelo original, sino que facilita el despliegue en entornos JavaScript mediante transformers.js y en aplicaciones de escritorio que necesitan ejecutar la traducción sin conexión. El autor declara haber verificado que los identificadores de tokens y las traducciones greedy coinciden con el modelo PyTorch original en frases de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, variante tc-big) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el export es de precision completa, no cuantizado) |
| Idiomas soportados | lituano (origen) e ingles (destino) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/encoder_model.onnx`, `onnx/decoder_model_merged.onnx`), ONNX IR 9 |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian de tipo transformer encoder-decoder en su variante grande ("big"), entrenado por el proyecto OPUS-MT de la Universidad de Helsinki para traducción automática neuronal. La model card del export no detalla el número de tokens de entrenamiento ni la composición exacta del corpus, pero el proyecto OPUS-MT se apoya en corpus paralelos multilingües de OPUS. Tampoco se documentan en esta ficha procesos de RLHF, DPO ni ajuste fino posterior más allá del entrenamiento supervisado de traducción.

La innovación técnica de este repositorio es exclusivamente de empaquetado: el encoder y el decoder se han exportado de forma separada, y el decoder se presenta "merged" con claves y valores de atención (`with past key values`), lo que permite una decodificación incremental eficiente en tiempo de ejecución. La exportación se hizo con Optimum y se validó contra el modelo PyTorch original comprobando igualdad de tokens y de salidas greedy. El tokenizer y los ficheros de configuración se copian sin cambios del modelo base.

## Capacidades

- Traducción automática de texto del lituano al inglés.
- Generación de texto seq2seq condicionada a la frase de entrada (pipeline `translation`).
- Decodificación autorregresiva con caché de atención (claves y valores) para reducir el coste por token generado.
- Ejecución offline en entornos JavaScript mediante transformers.js.
- Integración en aplicaciones de escritorio Windows (caso de uso declarado por el autor).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: el modelo puede empaquetarse dentro de una app Windows para traducir texto lituano sin depender de servicios en la nube, aprovechando que los pesos son ONNX y funcionan con transformers.js.
- Localización de contenidos lituanos: traducción de documentación, artículos o interfaces de usuario del lituano al inglés en pipelines de publicación, con la ventaja de que el modelo es pequeño y se ejecuta en CPU.
- Preprocesado de datos para investigación: conversión de corpus lituanos a inglés antes de tareas posteriores de análisis, clasificación o búsqueda semántica.
- Subtitulado y transcripción: combinado con un motor de reconocimiento de voz en lituano, el modelo puede traducir las transcripciones al inglés para generar subtítulos.
- Atención al cliente en regiones bálticas: traducción de mensajes entrantes en lituano a inglés para que un equipo anglófono los procese, con la ventaja de no requerir conexión externa.
- Prototipado rápido en navegador: gracias a transformers.js, se puede montar una demo de traducción lituano-inglés que se ejecute íntegramente en el cliente sin backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,2 GB, lo que da una idea del orden de magnitud de los pesos en precisión completa.
- VRAM estimada para inferencia: no disponible de forma exacta; al tratarse de un modelo Marian "big" en FP32, se necesita espacio suficiente para cargar encoder y decoder, del orden de varios GB en memoria.
- GPU recomendadas: no disponible. El modelo está pensado para ejecución en CPU en aplicaciones de escritorio y en el navegador.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers.js (objetivo principal), ONNX Runtime; también es posible usar el modelo PyTorch original con transformers y, si se convierte, con llama.cpp u otras herramientas ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-tc-big-lt-en-onnx | no disponible | no disponible | CC BY 4.0 | ONNX | Export para transformers.js, lituano-inglés |
| Helsinki-NLP/opus-mt-tc-big-lt-en | no disponible | no disponible | CC BY 4.0 | safetensors/PyTorch | Modelo original del que deriva este export |
| Otros modelos OPUS-MT lituano-inglés | no disponible | no disponible | CC BY 4.0 | varios | Variantes de menor tamaño dentro de la familia OPUS-MT |

## Limitaciones y advertencias

- Solo cubre la dirección lituano a inglés; no traduce en sentido inverso ni entre otros pares de idiomas.
- No se documentan métricas de calidad (BLEU, chrF) en la información disponible, por lo que el rendimiento real en dominios específicos debe validarse.
- Riesgo de alucinación y de traducciones incorrectas en frases ambiguas, terminología especializada o texto con ruido, inherente a los modelos de traducción neuronal.
- El export es de precisión completa y no cuantizado, lo que implica un tamaño mayor y más consumo de memoria que una versión cuantizada.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya adecuadamente a los autores originales (Universidad de Helsinki, proyecto OPUS-MT).
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y su publicación es reciente; no hay evidencia de uso en producción por terceros.
- No se especifican sesgos conocidos ni limitaciones de contexto más allá de las propias del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cjw-apps/opus-mt-tc-big-lt-en-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-lt-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia del proyecto OPUS-MT (paper EAMT 2020): Tiedemann, J. y Thottingal, S., "OPUS-MT — Building open translation services for the World", Proceedings of EAMT 2020, Lisboa.
