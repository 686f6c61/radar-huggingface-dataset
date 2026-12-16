# client-onnx-hub/opus-mt-en-zlw

## Resumen

`client-onnx-hub/opus-mt-en-zlw` es una exportación a ONNX del modelo de traducción `Helsinki-NLP/opus-mt-en-zlw`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). El modelo subyacente es un MarianMT entrenado por el grupo de investigación de la Universidad de Helsinki (Helsinki-NLP) para traducción automática neuronal, en este caso con el código de idioma `zlw` como destino, que en la convención de OPUS corresponde al grupo de lenguas eslavas occidentales (checo, polaco, eslovaco y lenguas relacionadas).

El problema que resuelve es la traducción automática de inglés a lenguas eslavas occidentales en entornos de cliente, sin necesidad de servidor: al incluir artefactos ONNX cuantizados (`q8` para CPU/WASM y `fp16` para WebGPU) y el `tokenizer.json`, permite ejecutar la inferencia directamente en navegador o en Node.js mediante Transformers.js. Es relevante porque los modelos Marian son ligeros y rápidos, y esta variante elimina la dependencia de Python/PyTorch para despliegues en el cliente.

El repositorio ocupa aproximadamente 0,4 GB e incluye únicamente los artefactos de runtime ONNX y los ficheros del tokenizador; los pesos originales en PyTorch permanecen en el repositorio upstream. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) y FP16 (`fp16`) |
| Idiomas soportados | Ingles como origen; grupo `zlw` (lenguas eslavas occidentales) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un MarianMT, una arquitectura transformer encoder-decoder seq2seq diseñada específicamente para traducción automática neuronal. MarianMT se caracteriza por un entrenamiento eficiente en GPU con vocabularios compartidos por familia lingüística y por su uso extensivo en el ecosistema OPUS de corpus paralelos. El código de destino `zlw` agrupa varias lenguas eslavas occidentales, por lo que el modelo está pensado para traducir desde inglés hacia ese grupo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card de esta exportación no incluye esos datos y el repositorio upstream no los detalla en la información proporcionada. La modificación realizada por `client-onnx-hub` consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decoder cuando aplica, y la cuantización para inferencia en cliente.

## Capacidades

- Traducción automática de inglés a lenguas eslavas occidentales (grupo `zlw`).
- Generación de texto seq2seq (pipeline `translation`).
- Ejecución en navegador y en Node.js mediante Transformers.js, con backend WASM/CPU (`q8`) o WebGPU (`fp16`).
- Inferencia cuantizada en INT8 para reducir huella de memoria y latencia en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al par inglés → grupo `zlw`.

## Casos de uso

- Traducción en navegador de contenido web: integrar el modelo con Transformers.js para traducir texto de inglés a checo, polaco o eslovaco directamente en el cliente, sin enviar datos a un servidor, gracias a los artefactos ONNX y al tokenizador incluidos.
- Aplicaciones de escritorio o extensiones de navegador: usar la variante `q8` para traducción offline en CPU/WASM en extensiones que necesitan funcionar sin conexión.
- Traducción de documentación técnica en pipelines de build: ejecutar el modelo en Node.js para traducir cadenas de interfaz o documentación de inglés a lenguas eslavas occidentales durante el proceso de compilación.
- Procesamiento de formularios y correos en el cliente: traducir mensajes entrantes en inglés antes de mostrarlos al usuario en una aplicación web con WebGPU (`fp16`).
- Subtitulado o transcripción traducida: combinar el modelo con un pipeline de ASR en el cliente para mostrar subtítulos traducidos en tiempo real.
- Prototipado rápido de funcionalidades de traducción: al no requerir Python ni PyTorch, permite validar la calidad de la traducción inglés → `zlw` en un entorno JavaScript antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio completo ocupa 0,4 GB, y la variante `q8` reduce aún más la huella en memoria respecto a FP16.
- GPU recomendadas: no se especifican; al ser un modelo pequeño de traducción, es adecuado para CPU y para GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte WebGPU para la variante `fp16`, y en CPU para la variante `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador (WASM/CPU o WebGPU) y en Node.js; también puede ejecutarse con runtime ONNX genérico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-zlw | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-zlw | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| Otros modelos MarianMT de Helsinki-NLP | no disponible | no disponible | Apache 2.0 | PyTorch y exportaciones ONNX comunitarias |

La comparativa directa con alternativas de la misma categoría (traducción inglés → lenguas eslavas occidentales en cliente) no está disponible en la información proporcionada. El principal punto de comparación es el propio modelo upstream `Helsinki-NLP/opus-mt-en-zlw`, del que esta exportación deriva y cuyos pesos originales en PyTorch se alojan en el repositorio upstream.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; los modelos MarianMT heredan los sesgos de los corpus OPUS utilizados en su entrenamiento.
- Riesgo de alucinación: presente en modelos seq2seq de traducción, especialmente con entradas fuera de dominio o ruidosas.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada en la información disponible.
- Limitaciones de idioma: el modelo está especializado en inglés → grupo `zlw`; no cubre otros pares ni direcciones inversas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; consultar el repositorio upstream para los términos completos.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de esta exportación concreta; se recomienda verificar la calidad de la cuantización `q8` frente a los pesos originales antes de desplegar. La fecha de creación del repositorio (2026-12-16) debe tenerse en cuenta al evaluar su mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-zlw
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-zlw
