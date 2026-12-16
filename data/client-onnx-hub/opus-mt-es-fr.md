# client-onnx-hub/opus-mt-es-fr

## Resumen

`client-onnx-hub/opus-mt-es-fr` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-es-fr`, desarrollado originalmente por el grupo de investigación Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS. El modelo resuelve la tarea de traducción de texto de español a francés mediante una arquitectura Marian (transformer encoder-decoder) entrenada sobre corpus paralelos multilingües.

El repositorio, mantenido por `client-onnx-hub`, no contiene pesos en PyTorch sino únicamente artefactos de runtime ONNX y ficheros de tokenizador, empaquetados específicamente para su uso con `@huggingface/transformers` (Transformers.js) en entornos cliente como navegadores o Node.js. Incluye dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU).

Su relevancia radica en que permite ejecutar traducción neuronal de forma local y sin servidor en aplicaciones web, con un tamaño de repositorio de aproximadamente 0,5 GB y licencia Apache 2.0, lo que facilita la integración en productos que necesitan privacidad de datos o funcionamiento offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8 (INT8) y fp16 |
| Idiomas soportados | español (origen) y francés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/` con `tokenizer.json`) |
| Librería de destino | Transformers.js (`@huggingface/transformers`) |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | Helsinki-NLP/opus-mt-es-fr |

## Arquitectura y entrenamiento

El modelo subyacente es un MarianMT, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. El repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; esa información debe consultarse en la model card del modelo base `Helsinki-NLP/opus-mt-es-fr`.

La modificación principal respecto al modelo original consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decodificador cuando corresponde, y la cuantización para inferencia en cliente. La variante `q8` reduce los pesos a INT8 para ejecución en WASM/CPU, mientras que `fp16` mantiene media precisión para aprovechar aceleración WebGPU. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de texto de español a francés.
- Generación de texto condicionada a la tarea de traducción (pipeline `translation`).
- Ejecución en navegador y en Node.js mediante Transformers.js.
- Inferencia en CPU/WASM (variante q8) y en GPU vía WebGPU (variante fp16).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada al par es-fr.

## Casos de uso

- Traducción en aplicaciones web sin backend: el modelo puede cargarse en el navegador con Transformers.js y traducir texto introducido por el usuario sin enviar datos a un servidor, lo que resulta adecuado para formularios, chats o documentos con requisitos de privacidad.
- Localización de interfaces y contenido dinámico: integrado en una SPA, permite traducir cadenas o contenido generado por el usuario de español a francés en tiempo de ejecución, evitando mantener traducciones precalculadas.
- Procesamiento de documentos confidenciales en cliente: al ejecutarse localmente, es apto para traducir contratos, informes o comunicaciones internas que no deben salir del dispositivo del usuario.
- Asistencia a la comunicación en tiempo real: en una aplicación de mensajería o soporte, puede traducir mensajes entrantes en español a francés antes de mostrarlos al operador.
- Traducción offline en aplicaciones de escritorio o PWA: la variante q8 permite funcionar sin conexión en equipos con CPU, útil en entornos con conectividad limitada.
- Preprocesado en pipelines de datos: puede emplearse en Node.js para traducir lotes de textos antes de indexarlos o analizarlos, siempre que el volumen y la latencia lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,5 GB; la variante q8 (INT8) reduce el peso en memoria respecto a fp16, aunque no se detallan cifras exactas por variante.
- GPU recomendadas: no disponible; la variante fp16 está pensada para WebGPU, por lo que cualquier GPU con soporte WebGPU en navegador es candidata.
- Ejecución en GPU de consumo: no se especifican modelos concretos (RTX 4090, etc.); el diseño está orientado a cliente, no a servidores con A100/H100.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-es-fr | no disponible | no disponible | Apache 2.0 | ONNX (q8, fp16) | Hugging Face |
| Helsinki-NLP/opus-mt-es-fr | no disponible | no disponible | Apache 2.0 | PyTorch | Hugging Face |
| Otros modelos es-fr de OPUS | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al modelo base es el formato (ONNX frente a PyTorch) y la orientación a inferencia en cliente con Transformers.js. No se dispone de datos de rendimiento para comparar calidad de traducción.

## Limitaciones y advertencias

- Solo traduce del par español-francés; no admite otros idiomas ni direcciones inversas.
- No se han publicado métricas de calidad (BLEU, chrF) en la información disponible, por lo que no es posible evaluar su rendimiento frente a alternativas.
- Riesgo de alucinación y errores en textos largos o dominios especializados inherente a los modelos Marian de este tamaño; no hay datos específicos.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de documentos extensos.
- El modelo es una exportación de terceros: la licencia Apache 2.0 se hereda del upstream, pero conviene verificar la atribución y los términos en el repositorio original.
- Al ejecutarse en navegador, el rendimiento depende del soporte de WASM/WebGPU del dispositivo del usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado ampliamente por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-es-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-fr
