# client-onnx-hub/opus-mt-zls-en

## Resumen

`client-onnx-hub/opus-mt-zls-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-zls-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce desde el código de idioma `zls` (que en la nomenclatura ISO 639-3 corresponde a las lenguas eslavas meridionales, como el serbocroata) hacia inglés. Esta versión concreta, publicada por el usuario `client-onnx-hub`, no aporta pesos nuevos: empaqueta los pesos originales en formato ONNX con variantes cuantizadas para su uso en el navegador y en entornos de inferencia en cliente.

La relevancia de esta ficha radica en que permite ejecutar traducción neuronal directamente en el navegador mediante `@huggingface/transformers` (Transformers.js), sin necesidad de servidor ni GPU dedicada, gracias a las variantes `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU). El repositorio ocupa aproximadamente 0,4 GB e incluye el tokenizador (`tokenizer.json`) junto con los grafos ONNX. Al tratarse de un modelo Marian de tamaño base, está pensado para traducción de frases y párrafos de forma ligera, no para tareas generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8, WASM/CPU), fp16 (WebGPU) |
| Idiomas soportados | zls (lenguas eslavas meridionales) a ingles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es un MarianMT, una arquitectura transformer encoder-decoder de tipo secuencia a secuencia diseñada específicamente para traducción automática neuronal. Marian es la evolución del framework de traducción de la Universidad de Helsinki y se entrenó originalmente sobre grandes corpus paralelos del proyecto OPUS. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; estos datos corresponden al repositorio upstream `Helsinki-NLP/opus-mt-zls-en` y no se han incluido en esta ficha.

La innovación de esta exportación concreta es puramente de despliegue: los grafos del decoder se fusionaron y deduplicaron cuando fue aplicable, y se generaron dos precisiones (INT8 y FP16) para cubrir tanto entornos CPU/WASM como aceleración WebGPU en el navegador. No se introducen cambios en la arquitectura ni en los pesos más allá de la cuantización.

## Capacidades

- Traducción automática de texto desde lenguas eslavas meridionales (`zls`) hacia inglés.
- Inferencia en cliente mediante Transformers.js, tanto en CPU (WASM, variante `q8`) como en GPU del navegador (WebGPU, variante `fp16`).
- Procesamiento de frases y párrafos; no está diseñado para documentos largos ni para mantener contexto conversacional.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al par `zls`-`en`; no se documentan otros pares en esta ficha.

## Casos de uso

- Traducción en el navegador sin backend: integrar el modelo en una aplicación web mediante Transformers.js para traducir texto introducido por el usuario directamente en el cliente, evitando enviar datos a un servidor y reduciendo costes de infraestructura.
- Procesamiento de formularios y comentarios en tiempo real: traducir reseñas, comentarios o mensajes cortos escritos en lenguas eslavas meridionales a inglés mientras el usuario escribe, aprovechando la variante `q8` para ejecución en CPU.
- Extensiones de navegador para traducción de páginas: usar la variante `fp16` con WebGPU para traducir fragmentos de páginas web de forma local, sin depender de APIs externas de traducción.
- Normalización de datos en pipelines de análisis: traducir corpus de texto en `zls` a inglés antes de alimentar modelos de clasificación o análisis de sentimiento que solo funcionan en inglés.
- Aplicaciones de escritorio Electron o Tauri: empaquetar el modelo ONNX para ofrecer traducción offline en aplicaciones de escritorio ligeras, aprovechando el tamaño reducido del repositorio (0,4 GB).
- Prototipado y demos educativas: servir como ejemplo reproducible de cómo exportar y cuantizar un modelo Marian para inferencia en cliente, útil para cursos y talleres sobre despliegue de modelos en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la variante `q8` debería caber en menos de 500 MB de memoria y la `fp16` en torno a 1 GB o menos.
- GPU recomendadas: no se especifican; al ser un modelo Marian de tamaño base, es viable en CPU y en GPU integradas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con WebGPU, así como en CPU mediante WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), runtime ONNX (onnxruntime-web, onnxruntime), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-zls-en | no disponible | no disponible | apache-2.0 | Hugging Face (ONNX, Transformers.js) |
| Helsinki-NLP/opus-mt-zls-en | no disponible | no disponible | apache-2.0 | Hugging Face (PyTorch, upstream) |
| Otros modelos MarianMT de OPUS | no disponible | no disponible | apache-2.0 (habitual) | Hugging Face |

La comparación más directa es con el modelo upstream `Helsinki-NLP/opus-mt-zls-en`, del que esta ficha es una exportación ONNX cuantizada. Frente a él, la versión de `client-onnx-hub` añade compatibilidad con Transformers.js y variantes cuantizadas, a cambio de perder la disponibilidad de pesos PyTorch en el propio repositorio (que quedan en el upstream). No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo solo cubre el par `zls`-`en`; no traduce a otros idiomas ni desde ellos.
- Al ser una exportación cuantizada, la variante `q8` puede introducir una leve pérdida de calidad frente a los pesos originales en FP32/FP16.
- No se documentan sesgos específicos en la información disponible, pero todo modelo de traducción entrenado con corpus OPUS puede heredar sesgos de los datos de origen.
- Riesgo de alucinación en traducción: como cualquier modelo seq2seq, puede generar traducciones plausibles pero incorrectas en frases ambiguas o con terminología especializada.
- La licencia `apache-2.0` permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream `Helsinki-NLP/opus-mt-zls-en`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican los idiomas exactos cubiertos por el código `zls`; conviene verificar en el repositorio upstream qué variantes eslavas meridionales están realmente soportadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-zls-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-zls-en
- Transformers.js: https://github.com/huggingface/transformers.js
- Proyecto OPUS (Universidad de Helsinki): https://opus.nlpl.eu/
