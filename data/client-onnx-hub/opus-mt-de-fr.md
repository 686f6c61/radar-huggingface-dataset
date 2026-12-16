# client-onnx-hub/opus-mt-de-fr

## Resumen
`client-onnx-hub/opus-mt-de-fr` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-de-fr`, un transformer Marian entrenado para traducir de alemán a francés. El repositorio no contiene los pesos originales en PyTorch, sino los artefactos de inferencia para el runtime de ONNX y los ficheros del tokenizador, empaquetados con el layout `onnx/` que espera Transformers.js (`@huggingface/transformers`).

El objetivo es facilitar la ejecución de la traducción de forma local en navegador o en cliente mediante Transformers.js, con variantes cuantizadas (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU). Es relevante para desarrolladores que quieren integrar traducción alemán-francés sin depender de una API externa y con un tamaño de repositorio reducido (0,4 GB). La licencia es Apache 2.0 y el modelo base es `Helsinki-NLP/opus-mt-de-fr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (según etiqueta `marian` de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8 para WASM/CPU) y `fp16` (WebGPU) |
| Idiomas soportados | alemán a francés (dirección de traducción del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json`; los pesos originales en PyTorch están en el repositorio upstream |

## Arquitectura y entrenamiento
El modelo subyacente es un Marian de traducción automática neuronal, una arquitectura transformer encoder-decoder pensada para tareas de traducción. La model card de esta exportación no detalla el número de capas, dimensiones de los estados ocultos, cabezas de atención ni el volumen o composición del corpus de entrenamiento. Tampoco indica si hubo fases de ajuste fino con RLHF o DPO.

La contribución de este repositorio es de despliegue: exportación a ONNX, fusión y deduplicación de grafos del decodificador cuando aplica, y cuantización para inferencia en cliente. Se ofrecen dos precisiones: `q8`, orientada a ejecución en CPU/WASM, y `fp16`, orientada a WebGPU. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Traducción automática de alemán a francés (text2text-generation).
- Ejecución en cliente mediante Transformers.js, con soporte de WebGPU (`fp16`) y CPU/WASM (`q8`).
- Inferencia local sin llamadas a API externa.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- El soporte multilingüe se limita a la dirección alemán-francés del modelo base; no hay datos de otros pares.

## Casos de uso
- Traducción de contenido web en el navegador: integrar el modelo con Transformers.js para traducir textos de alemán a francés en el cliente, evitando enviar datos a un servidor.
- Procesamiento de documentos internos en aplicaciones de escritorio: traducir informes o correos en alemán a francés de forma local con la variante `q8` en CPU.
- Traducción de interfaces y textos de producto: generar versiones en francés de cadenas en alemán dentro de un pipeline de localización, con la ventaja de no requerir conectividad.
- Prototipado de asistentes multilingües: usar el modelo como componente de traducción en una aplicación que ya consuma Transformers.js y necesite un par de idiomas concreto.
- Traducción de registros o formularios en entornos con requisitos de privacidad: al ejecutarse en el dispositivo, los textos no salen del cliente.
- Evaluación comparativa de exportaciones ONNX: servir como referencia para medir latencia y calidad de la cuantización `q8` frente a `fp16` en WebGPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella de inferencia con `q8` debería ser inferior a ese tamaño.
- GPU recomendadas: no especificadas; la variante `fp16` está pensada para WebGPU y la `q8` para WASM/CPU.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con soporte WebGPU, aunque no hay cifras publicadas.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con runtime ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-de-fr | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-de-fr | no disponible | no disponible | Apache 2.0 | Pesos PyTorch upstream |
| Otros modelos Marian de traducción | no disponible | no disponible | variable | no disponible |

La comparación directa se limita al modelo base upstream, del que esta exportación deriva. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo cubre la dirección alemán a francés; no traduce en sentido inverso ni otros pares.
- No hay información sobre sesgos, dominio de entrenamiento ni calidad por tipo de texto.
- Riesgo de alucinación y errores de traducción no cuantificado en la documentación disponible.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas.
- Aunque la licencia es Apache 2.0, conviene revisar el repositorio upstream para atribución y términos completos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- No se documentan pruebas de producción ni métricas de latencia.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-de-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-de-fr
