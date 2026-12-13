# cjw-apps/opus-mt-en-el-onnx

## Resumen

`cjw-apps/opus-mt-en-el-onnx` es una exportacion a formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-el`, desarrollado originalmente por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del ingles al griego y se distribuye aqui en formato ONNX de precision completa, pensado para su uso con transformers.js y para la funcionalidad de traduccion offline de la aplicacion TTS Voice Studio de CJW Apps en Windows.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una variante con mejoras de rendimiento, sino de una conversion de formato que preserva los pesos originales. Su interes practico reside en que permite ejecutar traduccion ingles-griego en entornos JavaScript y sin conexion, sin depender de PyTorch ni de servicios en la nube. La arquitectura subyacente es Marian, un transformer encoder-decoder de traduccion, con un tamano de repo de 0,4 GB que corresponde al par de ficheros ONNX (encoder y decoder con past key values) mas el tokenizer y los ficheros de configuracion.

Al estar orientado a transformers.js y a una aplicacion de escritorio concreta, el modelo no incluye documentacion sobre volumen de entrenamiento, composicion del corpus ni evaluaciones propias. Toda la informacion tecnica disponible proviene de la model card del exportador y del modelo base de Helsinki-NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el export se distribuye en precision completa (no cuantizado) |
| Idiomas soportados | ingles y griego (par en-el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/encoder_model.onnx`, `onnx/decoder_model_merged.onnx` con past key values), IR 9 |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-el` es un sistema de traduccion neuronal basado en Marian, la arquitectura encoder-decoder tipo transformer empleada por el proyecto OPUS-MT. El exportador no aporta detalles sobre el numero de parametros, el volumen de tokens de entrenamiento ni la composicion exacta del corpus; esa informacion corresponde al modelo original de Helsinki-NLP y no se incluye en la model card de esta version ONNX.

La innovacion tecnica de esta publicacion es exclusivamente de formato: los pesos se exportaron con Hugging Face Optimum bajo la tarea `text2text-generation-with-past`, de modo que el decoder ONNX incluye las past key values necesarias para una decodificacion autoregresiva eficiente. El autor indica que verifico el export comparando los identificadores de token y las traducciones greedy sobre frases de prueba contra el modelo PyTorch original, obteniendo resultados identicos. El tokenizer y los ficheros de configuracion se copiaron sin cambios. No se documenta ningun proceso de RLHF, DPO ni ajuste adicional sobre el modelo base.

## Capacidades

- Traduccion de texto del ingles al griego.
- Generacion de texto seq2seq mediante decodificacion autoregresiva con past key values.
- Ejecucion en navegador y en entornos JavaScript a traves de transformers.js.
- Inferencia offline, sin llamadas a servicios externos.
- Compatibilidad con el pipeline `translation` de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo esta pensado para la funcionalidad de traduccion de TTS Voice Studio, de modo que el usuario puede traducir texto del ingles al griego sin conexion a internet.
- Traduccion en el navegador con transformers.js: al ser un export ONNX, puede cargarse en una pagina web y ejecutar la traduccion en el cliente, evitando enviar el texto a un servidor.
- Preprocesado multilingue en pipelines de TTS: integrado en una cadena de sintesis de voz, permite convertir texto fuente en ingles a griego antes de la generacion de audio.
- Prototipado rapido de sistemas de traduccion: sirve como referencia ligera para validar flujos de traduccion en-el en entornos JavaScript antes de escalar a modelos mayores.
- Traduccion de contenido editorial de volumen moderado: adecuado para articulos, documentacion o interfases de usuario donde la calidad de un modelo OPUS-MT dedicado al par en-el es suficiente.
- Herramientas de accesibilidad y localizacion: permite ofrecer versiones en griego de contenidos en ingles dentro de aplicaciones de escritorio o web sin dependencia de APIs externas.
- Entornos con restricciones de privacidad: al ejecutarse localmente, el texto no sale del dispositivo, lo que resulta util para documentos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una comprobacion de equivalencia funcional con el modelo PyTorch original (mismos token ids y mismas traducciones greedy en frases de prueba), sin metricas BLEU, METEOR ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo completo ocupa 0,4 GB y el export es de precision completa, por lo que la huella en memoria es moderada y compatible con equipos de gama media.
- GPU recomendadas: no disponible; al ser un modelo pequeno de traduccion, no requiere GPU de datacenter y puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con suficiente memoria para un modelo de este tamano; no se especifican modelos concretos.
- Opciones de despliegue: transformers.js (objetivo principal), ONNX Runtime y Hugging Face Optimum; compatible con el pipeline `translation` de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-en-el-onnx | no disponible | no disponible | en-el | CC BY 4.0 | ONNX |
| Helsinki-NLP/opus-mt-en-el | no disponible | no disponible | en-el | CC BY 4.0 | PyTorch (safetensors/bin) |
| Otros modelos OPUS-MT por par de idiomas | no disponible | no disponible | pares especificos | CC BY 4.0 | PyTorch |

La comparacion mas directa es con el modelo base `Helsinki-NLP/opus-mt-en-el`, del que este export deriva y con el que comparte pesos, licencia e idiomas; la diferencia estriba en el formato (ONNX frente a PyTorch) y en la orientacion a transformers.js. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo traduce del ingles al griego; no soporta la direccion inversa ni otros pares de idiomas.
- No hay informacion publicada sobre sesgos, calidad por dominio ni tasas de alucinacion; como todo sistema de traduccion neuronal, puede producir traducciones fluidas pero incorrectas en terminos de significado.
- La longitud de contexto no esta documentada, lo que dificulta planificar el truncado de entradas largas.
- El export es de precision completa y no cuantizado; no se ofrecen variantes cuantizadas en este repositorio.
- La licencia CC BY 4.0 permite uso comercial siempre que se atribuya adecuadamente a los autores originales (Universidad de Helsinki, OPUS-MT), tal como indica la model card.
- El modelo esta pensado para una aplicacion concreta (TTS Voice Studio); no se documenta su validacion en otros entornos de produccion.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe emplearse como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-en-el-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-el
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia del proyecto OPUS-MT (paper EAMT 2020): Tiedemann, J. y Thottingal, S., "OPUS-MT — Building open translation services for the World", Proceedings of the 22nd Annual Conference of the European Association for Machine Translation (EAMT), Lisboa, 2020.
