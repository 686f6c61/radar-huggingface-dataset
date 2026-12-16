# client-onnx-hub/opus-mt-vi-en

## Resumen

`client-onnx-hub/opus-mt-vi-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-vi-en`, empaquetada específicamente para su uso con `@huggingface/transformers` (Transformers.js). El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder) y entrenada para traducción neuronal de vietnamita a inglés.

El repositorio no contiene pesos PyTorch originales, sino únicamente artefactos de runtime ONNX y ficheros de tokenización, con dos variantes de precisión: `q8` (INT8, pensada para WASM/CPU) y `fp16` (para WebGPU). Esto permite ejecutar traducción vi→en directamente en el navegador o en entornos cliente sin backend de GPU dedicado, lo que resulta relevante para aplicaciones web que necesitan traducción on-device con baja latencia y sin enviar texto a servidores externos.

El tamaño total del repositorio es de aproximadamente 0,4 GB y la licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | vietnamita → inglés (par de traduccion del modelo upstream) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`, con `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-vi-en`, un modelo de traducción neuronal de la familia OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki. La arquitectura es Marian, un transformer encoder-decoder con atención estándar, diseñado específicamente para tareas de traducción automática. Los modelos OPUS-MT se entrenan sobre corpus paralelos multilingües agregados del proyecto OPUS, aunque la model card de este repositorio no detalla el número de tokens, la composición exacta del dataset ni si hubo fases de ajuste fino con RLHF o DPO.

La aportación de este repositorio concreto es de ingeniería de despliegue: exportación a ONNX, fusión y deduplicación de grafos del decoder cuando aplica, y cuantización para inferencia en cliente. Se ofrecen dos variantes de precisión: `q8` en INT8 para ejecución en WASM/CPU y `fp16` para WebGPU. No se documentan innovaciones algorítmicas adicionales más allá de la exportación y cuantización.

## Capacidades

- Traducción automática de vietnamita a inglés (texto a texto).
- Ejecución en navegador mediante Transformers.js, sin necesidad de backend.
- Inferencia en CPU vía WASM con la variante `q8` y en GPU vía WebGPU con `fp16`.
- Procesamiento por lotes de frases o párrafos (comportamiento estándar de Marian).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al par vi→en; no traduce otros idiomas.

## Casos de uso

- Traducción on-device en aplicaciones web: integrar el modelo con Transformers.js para traducir texto vietnamita a inglés directamente en el navegador del usuario, evitando enviar contenido sensible a un servidor.
- Procesamiento de formularios y soporte en cliente: traducir mensajes o tickets de usuarios vietnamitas antes de mostrarlos en una interfaz en inglés, con la ventaja de que la inferencia ocurre localmente.
- Extensiones de navegador: añadir traducción vi→en a páginas o selecciones de texto sin depender de APIs externas de traducción.
- Preprocesado en pipelines de datos: normalizar contenido vietnamita a inglés en flujos ETL ejecutados en entornos sin GPU, aprovechando la variante `q8` en CPU.
- Aplicaciones de escritorio o Electron: empaquetar el modelo ONNX para traducción offline en herramientas de productividad.
- Prototipado y demos educativas: mostrar traducción neuronal en el navegador con un modelo ligero y licencia permisiva, útil en cursos y talleres sobre IA en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB en disco, por lo que la huella en memoria es del orden de cientos de MB según la variante (`q8` menor que `fp16`).
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU en navegadores modernos.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte WebGPU (por ejemplo, integradas modernas o dedicadas de gama media), y en CPU mediante WASM con `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), runtime ONNX en navegador o Node.js. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-vi-en | no disponible | no disponible | Apache 2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-vi-en | no disponible | no disponible | Apache 2.0 | PyTorch (safetensors/bin) | Hugging Face, transformers |
| Otros OPUS-MT vi-en (p. ej. variantes comunitarias) | no disponible | no disponible | Apache 2.0 | variable | Hugging Face |

La diferencia principal frente al modelo upstream es el formato y la orientación al despliegue en cliente (ONNX + cuantización + tokenizer.json), no la calidad de traducción, que debería ser equivalente a la del modelo original.

## Limitaciones y advertencias

- Solo traduce vietnamita a inglés; no es un modelo multilingüe general.
- No hay datos publicados de benchmarks ni de calidad de traducción en este repositorio; conviene validar con un conjunto propio antes de usarlo en producción.
- Riesgo de alucinación y errores de traducción inherente a modelos Marian de tamaño moderado, especialmente en frases largas, dominios técnicos o texto con jerga.
- Longitud de contexto no documentada; los modelos Marian suelen tener ventanas limitadas, por lo que textos largos deben segmentarse.
- Licencia Apache 2.0 permisiva para uso comercial, pero se recomienda revisar la atribución del modelo upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin señales de mantenimiento comunitario.
- Al ser una exportación de terceros (`client-onnx-hub`), la fidelidad de la cuantización `q8` frente al modelo original no está verificada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-vi-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-vi-en
- Transformers.js: https://github.com/huggingface/transformers.js
