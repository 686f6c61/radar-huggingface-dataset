# client-onnx-hub/opus-mt-fr-es

## Resumen

`client-onnx-hub/opus-mt-fr-es` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-fr-es`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS. El modelo resuelve la tarea de traducción de francés a español mediante una arquitectura Marian de tipo encoder-decoder con atención, entrenada sobre corpus paralelos multilingües del proyecto OPUS.

La relevancia de esta variante concreta radica en su empaquetado para inferencia en el cliente: incluye los grafos ONNX en precisión `q8` (INT8, pensado para WASM/CPU) y `fp16` (para WebGPU), junto con el `tokenizer.json`, de modo que puede ejecutarse directamente en navegador o en Node.js a través de `@huggingface/transformers` (Transformers.js) sin necesidad de servidor. El repositorio ocupa aproximadamente 0,5 GB y no replica los pesos PyTorch originales, que permanecen en el repositorio upstream.

Se trata, por tanto, de un artefacto de despliegue más que de un modelo nuevo: no añade entrenamiento ni capacidades respecto al original, pero facilita la integración de traducción fr→es en aplicaciones web con requisitos de privacidad o de funcionamiento sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder con atención) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | francés (entrada) y español (salida); el campo `language` no está declarado en el repositorio |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` con variantes q8 y fp16) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-fr-es`, un Marian NMT de tipo secuencia a secuencia con encoder y decoder transformer y mecanismo de atención. Marian es la arquitectura desarrollada por el equipo de Microsoft Research para traducción neuronal, y la familia OPUS-MT de Helsinki-NLP la emplea para modelos de traducción por pares de idiomas entrenados sobre corpus paralelos de OPUS.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las propias de Marian. La modificación introducida en este repositorio consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decoder cuando aplica, y la cuantización para inferencia en cliente.

## Capacidades

- Traducción automática de texto de francés a español, tarea principal del pipeline `translation`.
- Generación de texto secuencia a secuencia con el tokenizador incluido (`tokenizer.json`).
- Ejecución en navegador y en Node.js mediante Transformers.js, con backend WASM/CPU (variante `q8`) o WebGPU (variante `fp16`).
- Inferencia local sin servidor, lo que permite procesar texto sin enviarlo a infraestructura externa.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.
- El soporte multilingüe se limita al par fr→es; no hay evidencia en la información disponible de otras direcciones o idiomas.

## Casos de uso

- Traducción de contenido en aplicaciones web: integrar el modelo con Transformers.js para traducir artículos, comentarios o formularios de francés a español directamente en el navegador, aprovechando la variante `q8` en WASM o `fp16` en WebGPU y evitando enviar texto a un servidor.
- Atención al cliente en tiempo real: traducir mensajes entrantes en francés a español en una interfaz de chat, con la ventaja de que el procesamiento ocurre en el cliente y se reduce la latencia de red.
- Extensiones de navegador: añadir traducción fr→es a páginas o selecciones de texto sin depender de APIs externas, útil en entornos con restricciones de privacidad o conectividad.
- Procesamiento por lotes en el edge: traducir documentos o registros en un dispositivo con Node.js y Transformers.js, sin necesidad de desplegar un servidor de inferencia.
- Prototipado y demos: evaluar rápidamente la calidad de la traducción fr→es en un cuaderno o página de demostración con un único artefacto de 0,5 GB, sin configurar un entorno PyTorch.
- Aplicaciones offline: traducir contenido en dispositivos sin conexión permanente, por ejemplo en herramientas de campo o aplicaciones de escritorio empaquetadas con Electron.
- Pipelines de datos multilingües: normalizar texto francés a español antes de alimentar un índice de búsqueda o un sistema de análisis, ejecutando el modelo en el propio entorno de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa aproximadamente 0,5 GB, por lo que la huella en memoria es reducida en comparación con modelos de miles de millones de parámetros.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU, lo que incluye GPUs integradas y dedicadas compatibles con WebGPU en el navegador; la variante `q8` está orientada a WASM/CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU para la variante `fp16`, y en CPU para la variante `q8`, dado el tamaño del artefacto.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; el formato ONNX también permite su uso con runtimes ONNX en otros entornos, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-fr-es | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-fr-es | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face, pesos PyTorch |
| Otros modelos OPUS-MT fr→es | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo upstream `Helsinki-NLP/opus-mt-fr-es`, del que esta ficha es una exportación ONNX cuantizada. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al tratarse de un modelo entrenado sobre corpus OPUS, cabe esperar los sesgos propios de esos datos, pero no se documentan.
- Riesgo de alucinación: no disponible; en traducción automática el riesgo se manifiesta como errores de fidelidad o traducciones inventadas, sin datos específicos para este modelo.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada y el modelo solo cubre el par fr→es según la información disponible.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribución; debe consultarse el repositorio upstream para los términos completos.
- Caveats para producción: el repositorio no incluye los pesos PyTorch originales y depende del upstream; las variantes `q8` y `fp16` introducen pérdida de precisión respecto a los pesos originales; el campo de idiomas no está declarado en el repositorio; el número de descargas y likes es cero, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-fr-es
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-fr-es
- Transformers.js: https://github.com/huggingface/transformers.js
- Proyecto OPUS: https://opus.nlpl.eu/
