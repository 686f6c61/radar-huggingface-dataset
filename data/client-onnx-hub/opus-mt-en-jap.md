# client-onnx-hub/opus-mt-en-jap

## Resumen

`client-onnx-hub/opus-mt-en-jap` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-jap`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de inglés a japonés y está empaquetado específicamente para su uso con `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un servidor con GPU.

La relevancia de esta ficha radica en que ofrece una alternativa de traducción neuronal ligera y ejecutable en cliente (WASM o WebGPU) con cuantización INT8 y FP16, lo que facilita integrar traducción inglés-japonés en aplicaciones web sin depender de APIs externas. El repositorio ocupa aproximadamente 0,4 GB e incluye las variantes de precisión `q8` y `fp16`, junto con el `tokenizer.json` necesario para el pipeline de Transformers.js.

Al tratarse de un espejo de artefactos ONNX, los pesos originales en PyTorch residen en el repositorio upstream de Helsinki-NLP. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ingles y japones (direccion en-jap) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` para Transformers.js) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-jap`, un modelo de traducción neuronal basado en la arquitectura Marian, que es un transformer encoder-decoder diseñado para traducción automática. La exportación a ONNX mantiene la topología del modelo original, con grafos de decodificador fusionados o deduplicados cuando corresponde, y se ofrecen dos variantes de precisión: `q8` (INT8, orientada a WASM y CPU) y `fp16` (orientada a WebGPU).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El entrenamiento original corresponde al proyecto OPUS de la Universidad de Helsinki, que entrena modelos Marian sobre corpus paralelos multilingües, pero los detalles concretos de este par de idiomas no están disponibles en la ficha.

## Capacidades

- Traducción automática de texto de inglés a japonés.
- Ejecución en cliente mediante Transformers.js, tanto en WASM/CPU (variante `q8`) como en WebGPU (variante `fp16`).
- Integración en pipelines de navegador y Node.js sin servidor dedicado.
- Procesamiento de texto plano; no se documentan capacidades de visión, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al par inglés-japonés en la dirección indicada.

## Casos de uso

- Traducción en aplicaciones web del navegador: el modelo puede cargarse con Transformers.js y ejecutar la traducción inglés-japonés localmente en el cliente, evitando el envío de texto a un servidor y reduciendo la latencia de red.
- Subtitulado o traducción de contenido generado por usuarios: integrable en editores o formularios web para traducir comentarios o descripciones de inglés a japonés en tiempo real.
- Prototipado de funcionalidades de traducción sin infraestructura: adecuado para demos y pruebas de concepto donde no se quiere desplegar un servicio de inferencia con GPU.
- Traducción offline en aplicaciones de escritorio basadas en Electron o en extensiones de navegador, aprovechando la variante `q8` para CPU.
- Preprocesado de datos en pipelines de NLP: traducción masiva de textos ingleses a japonés en entornos sin GPU, usando la variante `q8` en CPU.
- Integración en herramientas de documentación o soporte: traducción de cadenas de interfaz o mensajes de ayuda de inglés a japonés dentro de una aplicación web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` debería caber en memoria de CPU y la `fp16` en GPU integradas o dedicadas de gama baja.
- GPU recomendadas: no disponible; la variante `fp16` está pensada para WebGPU, por lo que cualquier GPU con soporte WebGPU podría ejecutarla.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se documentan requisitos mínimos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-jap | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (ONNX) |
| Helsinki-NLP/opus-mt-en-jap | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (PyTorch) |
| Otros modelos Marian en-jap | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream en PyTorch, que comparte arquitectura y licencia pero no está empaquetado para Transformers.js. No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo Marian entrenado sobre corpus OPUS, puede heredar sesgos de los datos de entrenamiento.
- Riesgo de alucinación: no documentado; en traducción automática el riesgo se manifiesta como traducciones incorrectas o inventadas en textos ambiguos.
- Limitaciones de contexto o idioma: solo se documenta la dirección inglés-japonés; no se especifica la longitud máxima de secuencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; consultar el repositorio upstream para los términos completos.
- Caveat para producción: es un espejo de artefactos ONNX; los pesos originales y la responsabilidad de mantenimiento residen en el repositorio upstream. La cuantización `q8` puede degradar la calidad de traducción frente a `fp16` o a los pesos originales.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-jap
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-jap
