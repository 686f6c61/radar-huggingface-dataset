# client-onnx-hub/opus-mt-tc-big-en-ko

## Resumen

`client-onnx-hub/opus-mt-tc-big-en-ko` es una exportacion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-en-ko`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traduccion de texto de ingles a coreano mediante una arquitectura Marian (transformer encoder-decoder) entrenada sobre corpus paralelos de OPUS.

Este repositorio no contiene los pesos originales en PyTorch, sino artefactos listos para inferencia en el runtime ONNX, empaquetados con el diseño de directorios que espera `@huggingface/transformers` (Transformers.js). Incluye variantes cuantizadas en `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU), lo que permite ejecutar la traduccion directamente en el navegador o en entornos Node.js sin servidor de inferencia dedicado. Su relevancia radica en que habilita traduccion en cliente (edge) con un peso de repositorio de aproximadamente 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ingles y coreano (direccion en a ko) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (variantes q8 y fp16) |

## Arquitectura y entrenamiento

El modelo subyacente es un MarianMT, una arquitectura transformer encoder-decoder diseñada especificamente para traduccion automatica neuronal. La variante `tc-big` del proyecto OPUS-MT corresponde a un modelo de mayor capacidad que la familia `opus-mt` estandar, entrenado sobre corpus paralelos multilingues agregados del proyecto OPUS. El sufijo `en-ko` indica la direccion de traduccion: ingles como idioma de origen y coreano como idioma de destino.

La exportacion a ONNX realizada por `client-onnx-hub` incluye la fusion y deduplicacion de grafos del decoder cuando resulta aplicable, ademas de la cuantizacion a INT8 y FP16 para reducir el tamano y acelerar la inferencia en entornos cliente. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; estos datos deben consultarse en el repositorio original de Helsinki-NLP.

## Capacidades

- Traduccion automatica de texto de ingles a coreano.
- Inferencia en navegador mediante Transformers.js sobre ONNX Runtime Web (WASM o WebGPU).
- Ejecucion en CPU con la variante cuantizada `q8` (INT8).
- Ejecucion acelerada en GPU mediante la variante `fp16` con WebGPU.
- Procesamiento por lotes de segmentos de texto (seq2seq estandar).
- No dispone de soporte documentado para tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion en navegador sin backend: integracion en aplicaciones web que necesitan traducir contenido de ingles a coreano en el cliente, aprovechando la variante `q8` sobre WASM para evitar enviar texto a un servidor.
- Extensiones de navegador para lectura bilingue: traduccion de articulos o documentacion tecnica en ingles a coreano mientras el usuario navega, con la variante `fp16` y WebGPU para menor latencia.
- Herramientas de accesibilidad y localizacion ligera: traduccion de interfaces o mensajes de aplicaciones en tiempo real en dispositivos con recursos limitados.
- Procesamiento de contenido en entornos offline o de privacidad estricta: al ejecutarse localmente, el texto no abandona el dispositivo, lo que resulta adecuado para documentos sensibles.
- Prototipado rapido en Node.js: uso de Transformers.js para validar pipelines de traduccion sin desplegar infraestructura de inferencia.
- Preprocesado de datos multilingues en pipelines de investigacion: traduccion masiva de corpus en ingles a coreano en entornos sin GPU dedicada, apoyandose en la variante `q8`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,8 GB, por lo que la variante `q8` deberia requerir del orden de cientos de MB de memoria y la `fp16` alrededor de 1 GB, aunque estas cifras son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible; al tratarse de un modelo ONNX para Transformers.js, el objetivo principal es CPU (WASM) y GPU via WebGPU, no GPUs de datacenter.
- Compatibilidad con GPU de consumo: si, mediante WebGPU en navegadores compatibles con la variante `fp16`; en CPU mediante WASM con `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) sobre ONNX Runtime Web; tambien puede ejecutarse con ONNX Runtime en Node.js o en otros entornos que soporten el formato ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-tc-big-en-ko | no disponible | no disponible | cc-by-4.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-tc-big-en-ko | no disponible | no disponible | cc-by-4.0 | PyTorch | Hugging Face, transformers |
| Helsinki-NLP/opus-mt-en-ko | no disponible | no disponible | cc-by-4.0 | PyTorch | Hugging Face, transformers |

La diferencia principal frente a los modelos originales de Helsinki-NLP es el formato y el empaquetado: la version de `client-onnx-hub` esta lista para inferencia en cliente con cuantizacion incluida, mientras que las versiones upstream requieren conversion a ONNX o ejecucion con PyTorch. La variante `opus-mt-en-ko` (sin `tc-big`) es de menor capacidad que la version `tc-big`.

## Limitaciones y advertencias

- Solo soporta la direccion ingles a coreano; no traduce en sentido inverso ni entre otros pares de idiomas.
- No se dispone de informacion sobre la longitud maxima de contexto soportada; las traducciones de documentos largos deberan segmentarse.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados o terminologia tecnica poco representada en el corpus de entrenamiento.
- La licencia `cc-by-4.0` exige atribucion al autor original (Helsinki-NLP) y permite uso comercial con las condiciones de la licencia; debe revisarse el repositorio upstream para los terminos completos de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion ni mantenimiento continuo.
- Al ser una exportacion cuantizada, la calidad de traduccion puede diferir ligeramente respecto a los pesos originales en PyTorch.
- No se han publicado benchmarks que permitan verificar el rendimiento de la version ONNX frente al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-en-ko
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ko
- Proyecto OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT
- Transformers.js: https://github.com/huggingface/transformers.js
