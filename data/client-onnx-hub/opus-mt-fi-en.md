# client-onnx-hub/opus-mt-fi-en

## Resumen

`client-onnx-hub/opus-mt-fi-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-fi-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP) y empaquetado por el repositorio `client-onnx-hub` para su uso con Transformers.js (`@huggingface/transformers`). El modelo traduce texto de finés a inglés.

Se trata de un modelo Marian (transformer encoder-decoder de traducción neuronal) con pesos cuantizados en dos precisiones: `q8` (INT8, orientado a WASM/CPU) y `fp16` (para WebGPU). El repositorio no incluye los pesos originales en PyTorch, sino únicamente los artefactos ONNX y el tokenizador, con un tamaño total de 0,4 GB.

Su relevancia radica en que permite ejecutar traducción finés-inglés completamente en el cliente (navegador o Node.js) sin backend, gracias al formato ONNX y a las variantes cuantizadas incluidas. Está pensado para aplicaciones web que necesitan traducción local con baja latencia y sin enviar datos a un servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | finés (origen) e inglés (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-fi-en`, un modelo Marian de traducción neuronal basado en la arquitectura transformer encoder-decoder. Marian es la arquitectura empleada por el proyecto OPUS-MT de Helsinki-NLP para traducción automática multilingüe, entrenada sobre corpus paralelos del proyecto OPUS.

Esta ficha corresponde a una exportación a ONNX del modelo original: se han convertido los pesos a formato ONNX, se han fusionado y deduplicado los grafos del decodificador cuando ha sido aplicable, y se han generado dos variantes cuantizadas (`q8` y `fp16`) para inferencia en el cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO en la información proporcionada.

## Capacidades

- Traducción automática de finés a inglés.
- Generación de texto secuencial (text2text-generation) mediante el pipeline `translation`.
- Inferencia en el cliente con Transformers.js, tanto en CPU/WASM (variante `q8`) como en WebGPU (variante `fp16`).
- Ejecución sin backend: los artefactos ONNX y el tokenizador se cargan directamente en el entorno del usuario.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de contenido finlandés en el navegador: una aplicación web puede traducir textos introducidos por el usuario de finés a inglés sin enviar los datos a un servidor, usando la variante `q8` en WASM o `fp16` en WebGPU.
- Localización de interfaces y documentación: integración en pipelines de build que traduzcan cadenas de recursos en finés a inglés de forma local y reproducible.
- Procesamiento de formularios y correos en finés: extracción y traducción de campos de texto en aplicaciones cliente antes de enviarlos a un backend en inglés.
- Moderación y análisis de contenido multilingüe: normalización a inglés de textos en finés para alimentar clasificadores o sistemas de búsqueda que operan en inglés.
- Herramientas de accesibilidad: traducción bajo demanda en extensiones de navegador o lectores que necesiten convertir contenido finlandés a inglés sin conexión.
- Prototipado y demos sin infraestructura: pruebas de concepto de traducción neuronal en entornos serverless o estáticos donde no se quiere desplegar un servicio de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB en total, por lo que la variante `q8` es la más ligera y la `fp16` la de mayor tamaño.
- GPU recomendadas: no disponible. Al estar orientado a Transformers.js, el objetivo principal es CPU/WASM (variante `q8`) y WebGPU (variante `fp16`).
- Cabe en GPU de consumo: sí, en principio cualquier GPU con soporte WebGPU para la variante `fp16`; la variante `q8` está pensada para CPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; al ser ONNX, también puede ejecutarse con runtime ONNX en otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-fi-en | Marian | no disponible | fi→en | apache-2.0 | ONNX (q8, fp16) |
| Helsinki-NLP/opus-mt-fi-en | Marian | no disponible | fi→en | apache-2.0 | PyTorch |
| Helsinki-NLP/opus-mt-en-fi | Marian | no disponible | en→fi | apache-2.0 | PyTorch |

La diferencia principal frente al modelo original es el formato: esta versión está empaquetada para Transformers.js con variantes cuantizadas, mientras que el original se distribuye en PyTorch para uso con la librería `transformers`.

## Limitaciones y advertencias

- Solo cubre la dirección finés a inglés; no traduce en sentido inverso ni entre otros pares de idiomas.
- No se dispone de información sobre sesgos, tasas de alucinación ni calidad medida en benchmarks.
- La longitud de contexto no está documentada en la información proporcionada.
- Es una exportación de terceros: la calidad y el comportamiento dependen del modelo original `Helsinki-NLP/opus-mt-fi-en` y del proceso de conversión a ONNX y cuantización.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar el repositorio original para la atribución completa.
- Al ser un modelo de traducción, no debe usarse como generador de texto general ni para tareas de razonamiento.

## Enlaces

- https://huggingface.co/client-onnx-hub/opus-mt-fi-en
- https://huggingface.co/Helsinki-NLP/opus-mt-fi-en
