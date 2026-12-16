# client-onnx-hub/opus-mt-th-en

## Resumen

`client-onnx-hub/opus-mt-th-en` es una exportacion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-th-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de tailandes a ingles y esta empaquetado especificamente para su uso con `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un backend Python.

La relevancia de esta variante radica en su formato: incluye pesos en `q8` (INT8, pensado para WASM y CPU) y `fp16` (pensado para WebGPU), junto con el `tokenizer.json`, lo que facilita el despliegue de traduccion tailandes-ingles en aplicaciones web del lado del cliente. El repositorio ocupa aproximadamente 0,4 GB y se publica bajo licencia Apache 2.0, heredada del modelo base.

No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue derivado del modelo Marian de Helsinki-NLP, por lo que sus capacidades y limitaciones son las del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8) y fp16 |
| Idiomas soportados | tailandes (origen) e ingles (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/` con variantes q8 y fp16) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, la arquitectura de traduccion neuronal de codigo abierto desarrollada por el grupo de Helsinki, basada en un transformer encoder-decoder con atencion estandar. Esta pensada para traduccion secuencia a secuencia y se entrena sobre corpus paralelos del proyecto OPUS. El modelo original `Helsinki-NLP/opus-mt-th-en` fue entrenado para el par tailandes-ingles.

Esta variante concreta no ha sido reentrenada: el autor declara explicitamente que solo se han exportado los pesos a ONNX, fusionado y deduplicado grafos del decodificador donde aplicaba, y cuantizado para inferencia en cliente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles. La innovacion tecnica destacable es el empaquetado para Transformers.js con dos precisiones, permitiendo ejecucion en WASM/CPU (q8) y en WebGPU (fp16).

## Capacidades

- Traduccion de texto de tailandes a ingles, tarea unica del modelo.
- Ejecucion en navegador y en Node.js mediante Transformers.js, sin backend Python.
- Inferencia cuantizada en INT8 (q8) para entornos WASM/CPU y en fp16 para WebGPU.
- Procesamiento secuencia a secuencia con tokenizador incluido (`tokenizer.json`).
- No soporta tool calling, function calling ni modo de razonamiento.
- No soporta vision, audio ni otras modalidades.
- No es un modelo multilingue general: esta especializado en el par th-en.

## Casos de uso

- Traduccion en el navegador de contenido tailandes a ingles: integrable en una extension o aplicacion web que traduzca comentarios, formularios o textos de usuario sin enviar datos a un servidor, gracias a la variante q8 para WASM.
- Traduccion de reseñas y opiniones de usuarios tailandeses en un panel de analitica: el modelo puede procesar lotes de texto en un worker de Node.js con Transformers.js y normalizar el contenido a ingles antes de aplicar analisis de sentimiento.
- Preprocesado de datos en pipelines de NLP: traduccion de corpus tailandeses a ingles para alimentar modelos downstream (clasificacion, busqueda semantica) en un entorno ligero sin GPU dedicada.
- Traduccion de titulares y resumenes de noticias en una aplicacion de lectura: el modelo traduce frases cortas con baja latencia en WebGPU usando fp16.
- Soporte a la moderacion de contenido: traduccion de mensajes tailandeses a ingles para revisarlos con reglas o modelos de moderacion en ingles.
- Prototipado rapido de funciones de traduccion en demos web: al estar empaquetado para Transformers.js, permite validar un flujo th-en en pocas lineas de codigo antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa unos 0,4 GB; la variante q8 es adecuada para CPU/WASM sin GPU, y la variante fp16 para WebGPU.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en cualquier navegador con WebGPU para la variante fp16.
- Cabe en GPU consumer: si, aunque el modelo esta orientado a ejecucion en cliente (navegador/CPU) mas que a GPU de servidor.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; al ser ONNX, tambien podria ejecutarse con ONNX Runtime, aunque el empaquetado esta pensado para Transformers.js.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-th-en | no disponible | no disponible | Apache 2.0 | ONNX (q8, fp16) | Exportacion para Transformers.js |
| Helsinki-NLP/opus-mt-th-en | no disponible | no disponible | Apache 2.0 | PyTorch (safetensors/bin) | Modelo base original |
| Otros modelos OPUS-MT th-en | no disponible | no disponible | Apache 2.0 | PyTorch | Variantes del proyecto OPUS |

La comparativa se limita al modelo base y a otras variantes del proyecto OPUS-MT, ya que no se dispone de datos de modelos alternativos de traduccion th-en en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado unicamente en tailandes a ingles; no traduce en sentido inverso ni a otros idiomas.
- Al ser una exportacion cuantizada (q8/fp16), puede haber una ligera perdida de calidad respecto al modelo original en PyTorch.
- Riesgo de alucinacion y errores en textos largos o dominios muy tecnicos, comun en modelos de traduccion de este tamano.
- No se dispone de datos sobre sesgos especificos del par th-en en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del repositorio upstream para atribucion completa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se especifican idiomas en los metadatos del repo; el par th-en se deduce del nombre y del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-th-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-th-en
- Proyecto OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- Transformers.js: https://github.com/huggingface/transformers.js
