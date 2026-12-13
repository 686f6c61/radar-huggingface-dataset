# cjw-apps/opus-mt-en-zls-onnx

## Resumen

`cjw-apps/opus-mt-en-zls-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-zls`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce texto del inglés a las lenguas eslavas meridionales (código `zls` en ISO 639-5), un grupo que incluye el búlgaro, el macedonio, el serbio, el croata, el bosnio y el esloveno. La exportación la firma el desarrollador cjw-apps y está pensada para su integración en la aplicación de escritorio TTS Voice Studio, con traducción totalmente offline en Windows.

Técnicamente se trata de un transformer encoder-decoder de tipo Marian, la arquitectura que el proyecto OPUS-MT usa de forma sistemática para sus más de mil pares de lenguas. El repositorio incluye dos grafos ONNX separados, un encoder y un decoder fusionado con valores de clave-valor del pasado (`decoder_model_merged.onnx`), lo que permite decodificación autorregresiva eficiente con caché. Los pesos se exportaron en precisión completa, sin cuantizar, mediante Hugging Face Optimum.

La relevancia de esta ficha es doble: por un lado documenta un modelo de traducción pequeño y ligero, apto para ejecución en CPU y en el navegador mediante transformers.js; por otro, sirve como ejemplo de cadena de exportación ONNX reproducible a partir de un modelo Marian de OPUS-MT, con verificación de equivalencia frente al modelo PyTorch original. El tamaño total del repositorio es de 0,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parámetros totales | no disponible (modelo base Marian de OPUS-MT, tamaño no declarado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ninguna; exportación en precisión completa (no cuantizada) |
| Idiomas soportados | inglés (origen) y lenguas eslavas meridionales `zls` (destino); lista exacta no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (ONNX IR 9); `onnx/encoder_model.onnx` y `onnx/decoder_model_merged.onnx`; tokenizer y configuración en formato original |

## Arquitectura y entrenamiento

El modelo base es un Marian, la arquitectura de traducción neuronal desarrollada por Microsoft Research y adoptada por el proyecto OPUS-MT para entrenar sistemas de traducción con datos paralelos de OPUS. Se compone de un encoder y un decoder transformer con atención multi-cabeza, entrenado de forma supervisada sobre corpus paralelos inglés-`zls`. No hay información en la model card sobre el número de tokens de entrenamiento, la composición exacta del dataset ni sobre si se aplicaron etapas de ajuste fino con RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

La contribución de esta ficha no está en el entrenamiento sino en el empaquetado: la exportación se realizó con Hugging Face Optimum bajo la tarea `text2text-generation-with-past`, generando un encoder independiente y un decoder fusionado que incorpora los valores de clave-valor del pasado para acelerar la generación. Los archivos de tokenizer y configuración se copiaron sin modificar del modelo original. El autor declara haber verificado la equivalencia funcional frente al modelo PyTorch: mismos identificadores de token y mismas traducciones con decodificación greedy en frases de prueba.

## Capacidades

- Traducción automática de texto del inglés a lenguas eslavas meridionales (`zls`).
- Generación de texto condicionada a la tarea de traducción (`text2text-generation`).
- Decodificación autorregresiva con caché de clave-valor del pasado, gracias al decoder fusionado.
- Ejecución offline: no requiere conexión a red ni servicios externos.
- Compatible con transformers.js, lo que permite ejecución en navegador o en entornos JavaScript/Node.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: el modelo se integra en TTS Voice Studio para traducir guiones o textos del inglés a lenguas eslavas meridionales sin depender de la nube, lo que encaja con su tamaño reducido y su formato ONNX.
- Traducción en el navegador con transformers.js: al estar exportado para esta librería, puede cargarse en una aplicación web y ejecutar la traducción en el cliente, evitando enviar texto a servidores externos.
- Preprocesado multilingüe de contenidos: traducción de documentación técnica, artículos o notas del inglés a búlgaro, croata, serbio o esloveno antes de su publicación o revisión humana.
- Subtitulado y localización de vídeo: traducción por segmentos de subtítulos en inglés a lenguas `zls` dentro de un pipeline de localización, con revisión posterior por un traductor.
- Prototipado de sistemas de traducción: base ligera para experimentar con pipelines de traducción neuronal, evaluación de calidad o comparación de estrategias de decodificación sin necesidad de GPU.
- Generación de datos sintéticos multilingües: traducción masiva de corpus en inglés a lenguas eslavas meridionales para aumentar datasets de entrenamiento o evaluación de otros modelos.
- Integración en herramientas de accesibilidad: traducción de interfaces, mensajes del sistema o contenido de ayuda en aplicaciones que necesitan funcionar sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo Marian pequeño exportado en precisión completa y con un repositorio de 0,4 GB, es esperable que quepa en GPUs de consumo, aunque no se documenta el consumo exacto.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecución en CPU y en navegador, por lo que una GPU dedicada no es un requisito.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; la información no especifica un mínimo.
- Opciones de despliegue: ONNX Runtime (directo o mediante transformers.js), Hugging Face Optimum, y cualquier runtime compatible con ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| cjw-apps/opus-mt-en-zls-onnx | Marian transformer, ONNX | no disponible | en → zls | CC BY 4.0 | ONNX | Hugging Face |
| Helsinki-NLP/opus-mt-en-zls | Marian transformer, PyTorch | no disponible | en → zls | CC BY 4.0 | safetensors/PyTorch | Hugging Face |
| Otros modelos OPUS-MT en pares en→eslavo | Marian transformer | no disponible | según par | CC BY 4.0 | PyTorch/ONNX | Hugging Face |

La comparación más directa es con el modelo original `Helsinki-NLP/opus-mt-en-zls`, del que esta exportación es una conversión de formato: mismos pesos, mismos idiomas y misma licencia, con la diferencia de que el original se distribuye en formato PyTorch y esta versión en ONNX para transformers.js. Frente a otros modelos OPUS-MT de pares en→eslavo, las diferencias están en el par de lenguas concreto y en el empaquetado; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de traducción especializado: no es un modelo de propósito general y no debe usarse para generación libre, razonamiento o código.
- Cobertura lingüística limitada al inglés como origen y al grupo `zls` como destino; no se documenta la lista exacta de lenguas cubiertas ni el rendimiento por lengua.
- Riesgo de alucinación y de traducciones incorrectas, especialmente en dominios técnicos, terminología especializada o frases ambiguas; se recomienda revisión humana en producción.
- Sesgos potenciales heredados de los corpus paralelos de OPUS, que pueden reflejar desequilibrios de dominio, género o registro.
- No se documentan la longitud máxima de contexto ni el comportamiento en textos largos; conviene segmentar entradas extensas.
- La licencia CC BY 4.0 permite uso comercial y modificación siempre que se atribuya la autoría al grupo OPUS-MT de la Universidad de Helsinki; es necesario incluir la cita correspondiente.
- La exportación no está cuantizada, por lo que el tamaño en disco y en memoria es mayor que el de una versión cuantizada equivalente.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción por terceros.
- No se documentan garantías de mantenimiento ni actualizaciones por parte del autor de la exportación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cjw-apps/opus-mt-en-zls-onnx
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-zls
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Publicación OPUS-MT (EAMT 2020): Tiedemann, J. y Thottingal, S., «OPUS-MT — Building open translation services for the World», Proceedings of the 22nd Annual Conference of the European Association for Machine Translation (EAMT), Lisboa, Portugal, 2020.
- Hugging Face Optimum: https://huggingface.co/docs/optimum
- transformers.js: https://huggingface.co/docs/transformers.js
