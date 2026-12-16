# client-onnx-hub/opus-mt-hu-en

## Resumen

`client-onnx-hub/opus-mt-hu-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-hu-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de húngaro a inglés y está empaquetado específicamente para su uso con `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la inferencia directamente en el navegador o en Node.js sin necesidad de un backend Python.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue en el cliente (client-side) más que de un modelo nuevo: conserva la arquitectura Marian del original, pero redistribuye únicamente los grafos ONNX y el tokenizador, con variantes cuantizadas en INT8 (`q8`) para WASM/CPU y en `fp16` para WebGPU. El repositorio ocupa aproximadamente 0,4 GB y se publica bajo licencia Apache 2.0.

Al no incluir los pesos PyTorch originales (alojados en el repositorio upstream), esta ficha debe entenderse como una alternativa de inferencia ligera para entornos web y edge, no como un modelo con entrenamiento propio ni con datos de rendimiento publicados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (seq2seq transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`, para WASM/CPU) y FP16 (`fp16`, para WebGPU) |
| Idiomas soportados | húngaro (origen) e inglés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), más `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, la arquitectura seq2seq de tipo transformer encoder-decoder desarrollada por el grupo de Helsinki para traducción neuronal. El repositorio no documenta el número de parámetros, los datos de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros), por lo que esos datos deben consultarse en el repositorio upstream `Helsinki-NLP/opus-mt-hu-en`.

Las modificaciones introducidas en esta exportación son de carácter de despliegue: conversión a ONNX, fusión y deduplicación de grafos del decodificador cuando ha sido aplicable, y cuantización para inferencia en el cliente. No se ha realizado un reentrenamiento ni un ajuste fino adicional según la model card.

## Capacidades

- Traducción automática de húngaro a inglés, en modo texto a texto.
- Inferencia en el navegador mediante Transformers.js, sin servidor Python.
- Ejecución en CPU/WASM con la variante `q8` (INT8) y aceleración por GPU con la variante `fp16` (WebGPU).
- Tokenizador incluido (`tokenizer.json`) para el preprocesado y postprocesado en el cliente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción de contenido húngaro en aplicaciones web sin backend: el modelo puede cargarse en el navegador con Transformers.js y traducir textos introducidos por el usuario sin enviar datos a un servidor, gracias a la variante `q8` para CPU/WASM.
- Extensión de navegador para lectura de páginas en húngaro: permite traducir párrafos seleccionados al inglés localmente, con la variante `fp16` sobre WebGPU cuando el dispositivo lo soporta.
- Procesamiento de formularios y correos en húngaro en herramientas de escritorio basadas en Electron o Node.js, integrando el modelo como dependencia ligera de 0,4 GB.
- Normalización de datos multilingües en pipelines ligeros: traducción de registros húngaros a inglés antes de alimentar un índice de búsqueda o un sistema de análisis textual.
- Prototipado y demos educativas de traducción neuronal: el modelo sirve para ilustrar el funcionamiento de un sistema seq2seq Marian en entornos sin GPU dedicada.
- Traducción offline en dispositivos con recursos limitados: al no requerir Python ni un servidor de inferencia, es adecuado para entornos air-gapped o de privacidad estricta donde los datos no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 0,4 GB en disco, lo que da una cota superior aproximada del espacio de pesos.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU en navegadores compatibles.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido del artefacto, aunque no se confirma con datos oficiales.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-hu-en | no disponible | no disponible | hu→en | Apache 2.0 | ONNX (q8, fp16) |
| Helsinki-NLP/opus-mt-hu-en | no disponible | no disponible | hu→en | Apache 2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-en-hu | no disponible | no disponible | en→hu | Apache 2.0 | PyTorch (upstream) |

La comparación se limita a los artefactos del mismo proyecto OPUS; no se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos de esos datos.
- Riesgo de alucinación: propio de los modelos seq2seq de traducción; no hay métricas publicadas en este repositorio para cuantificarlo.
- Limitaciones de contexto e idioma: solo cubre la dirección húngaro→inglés; no se documenta la longitud máxima de secuencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse la atribución y los términos del repositorio upstream.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y no incluye datos de evaluación; conviene validar la calidad de traducción antes de usarlo en producción. Al ser una exportación ONNX, el comportamiento puede diferir ligeramente del modelo PyTorch original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-hu-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-hu-en
- Librería Transformers.js: https://huggingface.co/docs/transformers.js
