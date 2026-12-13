# cjw-apps/opus-mt-en-sk-onnx

## Resumen

El modelo `cjw-apps/opus-mt-en-sk-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-sk`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del inglés al eslovaco y está pensado para su uso en aplicaciones de traducción offline, en concreto en la aplicación TTS Voice Studio de CJW Apps para Windows.

La exportación la firma el usuario cjw-apps y mantiene intactos los pesos originales: solo cambia el formato de los ficheros para permitir la inferencia con ONNX Runtime a través de Transformers.js. Se distribuye en precisión completa, sin cuantizar, con los ficheros `encoder_model.onnx` y `decoder_model_merged.onnx` (con valores de clave y valor pasados) generados con Hugging Face Optimum bajo la tarea `text2text-generation-with-past` y ONNX IR 9.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una mejora sobre el original, sino de un artefacto de despliegue que facilita ejecutar un traductor inglés-eslovaco en entornos JavaScript sin depender de PyTorch. Su utilidad práctica depende del ecosistema Transformers.js y de la aplicación concreta que lo integra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion en precision completa, sin cuantizar) |
| Idiomas soportados | ingles y eslovaco (par de traduccion en-sk) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder_model.onnx, decoder_model_merged.onnx) |

## Arquitectura y entrenamiento

El modelo subyacente es un MarianMT, la arquitectura de traduccion neuronal desarrollada por Microsoft Research y adoptada por el proyecto OPUS-MT de la Universidad de Helsinki. Se trata de un transformer encoder-decoder entrenado especificamente para la direccion ingles-eslovaco, con tokenizador y ficheros de configuracion copiados sin cambios del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO. El proyecto OPUS-MT se caracteriza por entrenar sobre corpus paralelos de alta calidad recopilados en el ecosistema OPUS, pero la model card de esta exportacion no detalla esos datos. La unica innovacion tecnica documentada es la propia conversion a ONNX con Optimum, que preserva los valores de clave y valor pasados para decodificacion autorregresiva eficiente y fue validada contra el modelo PyTorch original comparando identificadores de token y traducciones greedy en frases de prueba.

## Capacidades

- Traduccion automatica de texto del ingles al eslovaco.
- Generacion de texto condicionada a la tarea de traduccion (text2text-generation).
- Inferencia offline en entornos JavaScript mediante Transformers.js y ONNX Runtime.
- Decodificacion autorregresiva con cache de claves y valores (past key values).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- El soporte multilingue se limita al par ingles-eslovaco; no hay evidencia de otras direcciones.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: la exportacion ONNX permite integrar el traductor en TTS Voice Studio sin conexion a internet ni dependencia de servidores, que es precisamente el proposito declarado por el autor.
- Localizacion de contenido en eslovaco: traduccion de cadenas de interfaz, documentacion o textos de marketing del ingles al eslovaco dentro de un pipeline de localizacion automatizado.
- Procesamiento por lotes de documentos: al ejecutarse con ONNX Runtime en JavaScript, puede integrarse en scripts de Node.js para traducir volumenes de texto sin levantar un stack de Python.
- Preprocesamiento para sintesis de voz: en el contexto de TTS Voice Studio, traducir el texto de entrada antes de la sintesis para producir audio en eslovaco.
- Prototipado rapido en el navegador: Transformers.js permite ejecutar el modelo en el cliente, util para demos o herramientas internas de traduccion sin backend.
- Traduccion de subtitulos o transcripciones: el modelo puede procesar segmentos cortos de texto de forma secuencial, adecuado para flujos de postproduccion que requieran version eslovaca.
- Evaluacion comparativa de exportaciones ONNX: sirve como referencia para medir la fidelidad de la conversion frente al modelo PyTorch original en tareas de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una validacion cualitativa: la exportacion produce los mismos identificadores de token y las mismas traducciones greedy que el modelo PyTorch original en frases de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,4 GB, lo que sugiere un modelo pequeno que puede ejecutarse en CPU sin problema.
- GPU recomendadas: no disponible; al ser una exportacion ONNX para Transformers.js, el caso de uso previsto es CPU o GPU integrada en un equipo de escritorio.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido del repositorio, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: ONNX Runtime y Transformers.js son las vias documentadas; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-en-sk-onnx | no disponible | no disponible | CC BY 4.0 | ONNX | Hugging Face, 0 descargas |
| Helsinki-NLP/opus-mt-en-sk | no disponible | no disponible | CC BY 4.0 | PyTorch (safetensors/bin) | Hugging Face, modelo original |
| Otros modelos OPUS-MT en-sk | no disponible | no disponible | CC BY 4.0 | PyTorch / ONNX | Hugging Face |

La comparacion mas directa es con el modelo original del que deriva: misma arquitectura, mismos pesos y misma licencia, con la unica diferencia del formato de pesos y del ecosistema de ejecucion. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Solo traduce del ingles al eslovaco; no soporta la direccion inversa ni otros pares de idiomas.
- No hay informacion sobre sesgos del corpus de entrenamiento ni sobre su comportamiento en dominios especializados.
- Riesgo de alucinacion inherente a los modelos de traduccion neuronal, especialmente en frases ambiguas o terminologia tecnica.
- La licencia CC BY 4.0 exige atribucion al proyecto OPUS-MT y a la Universidad de Helsinki en cualquier uso, incluido el comercial.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha; no hay evidencia de uso o mantenimiento por parte de la comunidad.
- La exportacion no esta cuantizada, por lo que el tamano es mayor que el de una version cuantizada equivalente, aunque el repositorio completo ocupa solo 0,4 GB.
- No se documentan limites de longitud de contexto ni de secuencia de entrada.
- El autor declara que el modelo se hizo para una aplicacion concreta (TTS Voice Studio), lo que puede implicar que no se haya probado en otros escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-en-sk-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-sk
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Proyecto OPUS-MT: https://opus.nlpl.eu/opus-mt.php
- Paper de referencia (Tiedemann y Thottingal, EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Hugging Face Optimum: https://huggingface.co/docs/optimum
- Transformers.js: https://huggingface.co/docs/transformers.js
