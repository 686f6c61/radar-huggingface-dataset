# client-onnx-hub/opus-mt-tc-big-zh-ja

## Resumen

`client-onnx-hub/opus-mt-tc-big-zh-ja` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-zh-ja`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS. El modelo traduce de chino (zh) a japonés (ja) y está empaquetado específicamente para su uso con `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la inferencia en el navegador o en Node.js sin depender de Python.

La relevancia de esta ficha radica en que el artefacto publicado no contiene los pesos originales de PyTorch, sino únicamente los grafos ONNX y el tokenizador necesarios para inferencia en cliente. Se ofrecen dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU), lo que facilita el despliegue en entornos con recursos limitados. El repositorio ocupa aproximadamente 0,8 GB y se distribuye bajo licencia CC-BY-4.0.

Al tratarse de una exportación derivada, las características arquitectónicas y de entrenamiento corresponden al modelo base `Helsinki-NLP/opus-mt-tc-big-zh-ja`, no al repositorio de ONNX en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traducción automática) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8) y `fp16` |
| Idiomas soportados | chino (zh) como origen, japonés (ja) como destino |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (layout `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Marian, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. El sufijo `tc-big` de Helsinki-NLP indica que se trata de una variante de mayor tamaño dentro de la familia OPUS-MT, entrenada sobre corpus paralelos del proyecto OPUS. No se dispone en la información proporcionada de datos concretos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La contribución específica de este repositorio es la exportación a ONNX con grafos de decodificador fusionados y deduplicados cuando corresponde, además de la cuantización a INT8 y FP16 para inferencia en cliente. Esta optimización reduce el tamaño y permite ejecutar el modelo en navegadores mediante Transformers.js, con `q8` para WASM/CPU y `fp16` para WebGPU. Los pesos originales en PyTorch permanecen en el repositorio upstream de Helsinki-NLP.

## Capacidades

- Traducción automática de chino a japonés, tarea principal del modelo.
- Generación de texto secuencial condicionada (text2text-generation) mediante el pipeline `translation`.
- Ejecución en navegador y en Node.js a través de Transformers.js, sin backend Python.
- Inferencia en CPU vía WASM con la variante `q8` y en GPU vía WebGPU con la variante `fp16`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par zh-ja; no se indica soporte para otros idiomas.

## Casos de uso

- Traducción en el navegador de contenido chino a japonés: integrable en aplicaciones web mediante Transformers.js, sin enviar texto a un servidor, lo que resulta adecuado para privacidad y para reducir latencia en clientes.
- Traducción de documentación técnica y fichas de producto: el par zh-ja cubre un caso frecuente en comercio electrónico y soporte técnico entre mercados chino y japonés.
- Subtitulado o localización de contenido generado por usuarios: al ejecutarse en cliente, permite traducir comentarios o mensajes en tiempo real en aplicaciones sociales.
- Extensiones de navegador para traducción bajo demanda: la variante `q8` en WASM facilita su inclusión en extensiones con presupuesto de memoria reducido.
- Procesamiento por lotes en Node.js: uso en pipelines ligeros de traducción de registros o catálogos sin infraestructura GPU.
- Prototipado de sistemas de traducción en entornos edge: útil para validar flujos zh-ja antes de escalar a un modelo mayor o a un servicio gestionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa unos 0,8 GB; la variante `q8` reduce el peso en memoria respecto a `fp16`, aunque no se proporcionan cifras exactas de consumo en inferencia.
- GPU recomendadas: no se especifican modelos concretos; la variante `fp16` está pensada para WebGPU, lo que incluye GPUs integradas y dedicadas con soporte WebGPU en navegador.
- Compatibilidad con GPU de consumo: sí, al estar orientado a ejecución en cliente; la variante `q8` está diseñada para CPU/WASM y la `fp16` para WebGPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; no se documentan otros runtimes como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-tc-big-zh-ja` | no disponible | no disponible | Traducción zh-ja | cc-by-4.0 | ONNX para Transformers.js |
| `Helsinki-NLP/opus-mt-tc-big-zh-ja` | no disponible | no disponible | Traducción zh-ja | cc-by-4.0 | PyTorch (upstream) |
| Otros modelos de la familia OPUS-MT (p. ej. variantes `opus-mt-zh-ja`) | no disponible | no disponible | Traducción zh-ja | cc-by-4.0 (según variante) | PyTorch y exportaciones ONNX comunitarias |

La comparación principal es con el modelo upstream `Helsinki-NLP/opus-mt-tc-big-zh-ja`: misma tarea y licencia, pero con pesos en PyTorch y sin cuantización específica para cliente. Las variantes más pequeñas de OPUS-MT ofrecen menor tamaño a costa de calidad potencialmente inferior, aunque no se dispone de métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de traducción entrenado con corpus OPUS, puede heredar sesgos de los datos paralelos.
- Riesgo de alucinación: presente en modelos de traducción neuronal, especialmente en segmentos ambiguos o fuera de dominio; no se han publicado evaluaciones específicas.
- Limitaciones de contexto e idioma: el modelo está restringido al par zh-ja; no se documenta la longitud máxima de secuencia ni el comportamiento con textos largos.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución al modelo upstream y respetar los términos del repositorio original.
- Caveats para producción: este repositorio es una exportación de terceros (`client-onnx-hub`), no el repositorio oficial de Helsinki-NLP; conviene validar la fidelidad de la cuantización y los grafos ONNX frente al modelo original antes de desplegar en producción.
- No se documentan garantías de mantenimiento ni soporte del repositorio de exportación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-zh-ja
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zh-ja
- Biblioteca Transformers.js: https://github.com/huggingface/transformers.js
