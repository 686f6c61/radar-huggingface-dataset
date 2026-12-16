# client-onnx-hub/opus-mt-uk-en

## Resumen

`client-onnx-hub/opus-mt-uk-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-uk-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traducción de ucraniano a inglés y se publica empaquetado para su uso con `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la inferencia directamente en el navegador o en Node.js sin necesidad de un backend Python.

La relevancia de esta variante radica en su orientación a inferencia en el cliente: incluye artefactos ONNX cuantizados en precisión `q8` (INT8, pensado para WASM/CPU) y `fp16` (pensado para WebGPU), junto con el `tokenizer.json`. El repositorio ocupa aproximadamente 0,4 GB y no replica los pesos originales de PyTorch, que siguen alojados en el repositorio upstream. La licencia es Apache 2.0.

Al tratarse de una exportación de un modelo Marian de traducción y no de un modelo generativo generalista, sus capacidades se limitan a la traducción de texto entre el par de idiomas indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8, WASM/CPU) y fp16 (WebGPU) |
| Idiomas soportados | ucraniano a ingles (par de traduccion) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-uk-en`, un sistema de traducción neuronal basado en la arquitectura Marian, que emplea un transformer encoder-decoder estándar con mecanismos de atención. Marian es la arquitectura utilizada por el proyecto OPUS para sus modelos de traducción multilingüe y se caracteriza por un diseño compacto orientado a la eficiencia en inferencia.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente indica que esta variante ha sido exportada a ONNX, con posibles fusiones y deduplicación de grafos del decodificador, y cuantizada para inferencia en el cliente. Los pesos originales en PyTorch permanecen en el repositorio upstream.

## Capacidades

- Traducción de texto de ucraniano a inglés.
- Ejecución en el cliente mediante Transformers.js, tanto en navegador (WASM/CPU con `q8`, WebGPU con `fp16`) como en entornos Node.js.
- Inferencia sin backend Python, al distribuirse únicamente artefactos ONNX y el tokenizador.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada al par ucraniano-inglés.

## Casos de uso

- Traducción de contenido ucraniano en aplicaciones web: el modelo puede integrarse en una aplicación frontend con Transformers.js para traducir textos introducidos por el usuario directamente en el navegador, sin enviar datos a un servidor externo y aprovechando la variante `fp16` en WebGPU o `q8` en WASM.
- Procesamiento local de documentos en Node.js: útil en pipelines de escritorio o CLI que necesiten traducir ficheros de ucraniano a inglés de forma offline, evitando dependencias de servicios en la nube.
- Traducción de titulares y metadatos en agregadores de noticias: al ser un modelo compacto (repo de 0,4 GB), puede desplegarse en entornos con recursos limitados para traducir campos cortos de forma rápida.
- Extensiones de navegador para traducción bajo demanda: la distribución en ONNX con cuantización `q8` permite empaquetar el modelo en una extensión y ejecutar la traducción localmente en el cliente.
- Prototipado de sistemas de traducción en el edge: adecuado para entornos donde no se permite el envío de texto a APIs externas por requisitos de privacidad o cumplimiento.
- Evaluación comparativa de cuantizaciones: el repositorio incluye variantes `q8` y `fp16`, lo que permite medir el impacto de la cuantización en calidad de traducción y latencia dentro de una misma aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB e incluye las variantes `q8` y `fp16`, por lo que el consumo en memoria será del orden de cientos de megabytes.
- GPU recomendadas: no se especifican; la variante `fp16` está orientada a WebGPU, por lo que puede ejecutarse en GPUs integradas o dedicadas con soporte WebGPU en el navegador.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo; la variante `q8` está pensada para CPU/WASM y la `fp16` para WebGPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; al ser artefactos ONNX, también podría ejecutarse con runtimes ONNX compatibles, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-uk-en | no disponible | no disponible | no disponible | apache-2.0 | ONNX (Transformers.js) |
| Helsinki-NLP/opus-mt-uk-en | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros modelos Marian de OPUS | no disponible | no disponible | no disponible | apache-2.0 | no disponible |

La comparativa más directa es con el modelo upstream `Helsinki-NLP/opus-mt-uk-en`, del que esta variante es una exportación ONNX cuantizada. No se dispone de datos de rendimiento para establecer comparaciones numéricas con otras alternativas.

## Limitaciones y advertencias

- El modelo está especializado únicamente en la dirección ucraniano a inglés; no traduce en sentido inverso ni entre otros pares de idiomas.
- Al ser una exportación cuantizada (`q8`, `fp16`), puede existir una degradación de calidad respecto a los pesos originales en PyTorch, aunque no se documenta su magnitud.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación cualitativa en la información proporcionada.
- La longitud de contexto no está documentada; los modelos Marian suelen tener ventanas limitadas, por lo que textos largos pueden requerir segmentación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el repositorio upstream para la atribución completa y los términos aplicables.
- El repositorio no incluye los pesos originales de PyTorch; para entrenamiento o ajuste fino habría que acudir al modelo upstream.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-uk-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-uk-en
