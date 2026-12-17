# client-onnx-hub/opus-mt-en-zls

## Resumen

`client-onnx-hub/opus-mt-en-zls` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-zls`, un modelo Marian de la familia OPUS-MT desarrollado originalmente por el grupo de investigación de la Universidad de Helsinki (Language Technology). El modelo traduce texto del inglés hacia el conjunto de lenguas eslavas meridionales (código `zls`, que agrupa fundamentalmente búlgaro, macedonio y serbocroata), y está empaquetado específicamente para su ejecución en el navegador o en entornos cliente mediante la librería Transformers.js.

El problema que resuelve es la traducción automática neuronal ligera y ejecutable en dispositivos sin GPU dedicada: al ofrecer variantes cuantizadas en INT8 (`q8`) y `fp16`, el modelo puede correr vía WebAssembly o WebGPU dentro de una aplicación web, sin necesidad de servidores de inferencia. El repositorio ocupa aproximadamente 0,4 GB e incluye el layout `onnx/` junto con los ficheros de tokenizador necesarios para `@huggingface/transformers`.

Es relevante ahora porque la traducción en el cliente (on-device / in-browser) permite reducir latencia, costes de servidor y exposición de datos sensibles, y porque la familia OPUS-MT sigue siendo una referencia abierta y de licencia permisiva para pares de lenguas de bajos recursos como los eslavos meridionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `q8` (INT8, para WASM/CPU) y `fp16` (para WebGPU) |
| Idiomas soportados | inglés como origen; lenguas eslavas meridionales (`zls`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), más `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo upstream `Helsinki-NLP/opus-mt-en-zls` pertenece a la familia OPUS-MT, basada en la arquitectura Marian: un transformer encoder-decoder con mecanismos de atención estándar, diseñado originalmente para traducción automática neuronal y entrenado sobre corpus paralelos de OPUS. La exportación aquí publicada no modifica la arquitectura: se limita a convertir los pesos a ONNX, fusionar o deduplicar grafos del decodificador cuando aplica y cuantizar para inferencia en cliente.

No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta ficha no está en el entrenamiento, sino en el empaquetado: variantes `q8` y `fp16` listas para Transformers.js, lo que habilita ejecución en navegador con WebGPU o WebAssembly.

## Capacidades

- Traducción automática de texto del inglés a lenguas eslavas meridionales (búlgaro, macedonio, serbocroata).
- Generación de texto secuencial (pipeline `text2text-generation`) orientada exclusivamente a traducción.
- Ejecución en el navegador mediante Transformers.js con backend WebGPU (`fp16`) o WASM/CPU (`q8`).
- Inferencia cuantizada en INT8 para reducir huella de memoria y latencia en dispositivos cliente.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento explícito ni capacidades de visión o audio.
- Capacidad multilingüe limitada al par origen-destino indicado; no es un modelo multilingüe general.

## Casos de uso

- Traducción en el navegador de contenido web: integrar el modelo con Transformers.js para traducir artículos o formularios del inglés a lenguas eslavas meridionales sin enviar el texto a un servidor, reduciendo latencia y preservando la privacidad del usuario.
- Atención al cliente multilingüe en el cliente: traducir en tiempo real respuestas del inglés a búlgaro o serbocroata dentro de una aplicación web o extensión, sin coste de infraestructura de inferencia.
- Localización de interfaces y documentación: traducir cadenas de UI o documentación técnica en pipelines de build, aprovechando la licencia Apache 2.0 y el tamaño reducido (0,4 GB) para incluirlo en herramientas de desarrollo.
- Procesamiento de correos y mensajes en dispositivos de bajos recursos: desplegar la variante `q8` en portátiles o móviles para traducir correspondencia en inglés a lenguas eslavas meridionales de forma offline.
- Prototipado y demos educativas: usar el modelo en cuadernos o demos web para ilustrar traducción neuronal en el cliente con WebGPU, dado su bajo coste de despliegue.
- Filtrado y moderación de contenido multilingüe: traducir contenido entrante al inglés o desde el inglés para aplicar clasificadores posteriores en un pipeline de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` debería caber holgadamente en menos de 1 GB de memoria y la `fp16` en torno a 1 GB o menos.
- GPU recomendadas: no disponible; al tratarse de un modelo para Transformers.js, el objetivo principal son navegadores con WebGPU (Chrome, Edge) o CPU vía WASM.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna con WebGPU; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con backend WebGPU o WASM; también puede ejecutarse con runtime ONNX (onnxruntime) en servidor o cliente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `client-onnx-hub/opus-mt-en-zls` | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| `Helsinki-NLP/opus-mt-en-zls` (upstream) | no disponible | no disponible | Apache 2.0 | PyTorch (Hugging Face) |
| Otros OPUS-MT `en-*` (p. ej. `en-bg`, `en-mk`) | no disponible | no disponible | Apache 2.0 | PyTorch / ONNX según exportación |

La diferencia principal frente al modelo upstream es el formato: esta versión está empaquetada para inferencia en cliente con Transformers.js, mientras que el original requiere PyTorch. Frente a otras exportaciones OPUS-MT para pares eslavos, la cobertura de `zls` agrupa varias lenguas meridionales en un único modelo, lo que simplifica el despliegue pero puede ofrecer menor precisión por lengua que modelos dedicados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado con corpus OPUS, puede heredar sesgos de dominio y de calidad desigual entre lenguas.
- Riesgo de alucinación: presente en modelos de traducción neuronal, especialmente con frases largas, texto fuera de dominio o idiomas de bajos recursos.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo solo cubre el par inglés a lenguas eslavas meridionales y no debe usarse para otros pares.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; conviene revisar el repositorio upstream para los términos completos de atribución.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, por lo que su validación comunitaria es nula; conviene verificar la calidad de la cuantización `q8` frente al modelo original antes de usarlo en producción. La fecha de creación indicada (2026-12-16) debe tratarse con cautela.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-zls
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-zls
- Librería Transformers.js: https://github.com/huggingface/transformers.js
