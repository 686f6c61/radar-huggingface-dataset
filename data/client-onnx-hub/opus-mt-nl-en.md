# client-onnx-hub/opus-mt-nl-en

## Resumen

`client-onnx-hub/opus-mt-nl-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-nl-en`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de neerlandés a inglés y está empaquetado específicamente para su uso con `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un servidor backend.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: el repositorio solo contiene pesos en formato ONNX (variantes `q8` y `fp16`) y los ficheros del tokenizador, mientras que los pesos originales en PyTorch permanecen en el repositorio upstream. El tamaño total del repositorio es de 0,4 GB, lo que lo hace adecuado para aplicaciones cliente ligeras que necesitan traducción neerlandés-inglés de baja latencia y sin dependencia de red.

La arquitectura subyacente es Marian (transformer encoder-decoder), la misma del modelo original de Helsinki-NLP, con licencia Apache 2.0 y pipeline de `text2text-generation` / `translation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU, FP16 (`fp16`) para WebGPU |
| Idiomas soportados | neerlandés (origen) a inglés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-nl-en` emplea la arquitectura Marian, un transformer encoder-decoder diseñado para traducción automática neuronal. La exportación a ONNX mantiene la topología del modelo original, con grafos de decodificador fusionados y deduplicados cuando corresponde, y ofrece dos precisiones: `q8` (cuantización INT8, orientada a ejecución en WASM/CPU) y `fp16` (media precisión, orientada a WebGPU).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo original de Helsinki-NLP se entrenó con datos del corpus OPUS, pero esos detalles no están documentados en esta ficha. La innovación técnica destacable de este repositorio concreto es el empaquetado para Transformers.js, que permite inferencia en cliente con dos variantes de precisión según el backend de ejecución.

## Capacidades

- Traducción de texto de neerlandés a inglés (pipeline `translation` / `text2text-generation`).
- Ejecución en navegador mediante Transformers.js con backend WASM (variante `q8`) o WebGPU (variante `fp16`).
- Inferencia en cliente sin servidor, adecuada para aplicaciones web y entornos Node.js.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par neerlandés-inglés; no se indican otros idiomas soportados.

## Casos de uso

- Traducción en el navegador de contenido neerlandés a inglés: el modelo puede cargarse con Transformers.js y ejecutar la traducción localmente en el cliente, evitando enviar texto a un servidor y reduciendo la latencia de red.
- Aplicaciones web de atención al cliente en neerlandés: integración en un chat que traduzca las consultas del usuario al inglés antes de pasarlas a un sistema backend o a un modelo de razonamiento en inglés.
- Procesamiento de documentos en el cliente: traducción de formularios, correos o textos breves directamente en el navegador con la variante `q8` para entornos sin GPU.
- Extensiones de navegador para traducción de páginas: uso de la variante `fp16` con WebGPU para traducir fragmentos de texto neerlandés en tiempo real.
- Pipelines de preprocesamiento en Node.js: normalización de texto neerlandés a inglés en tareas de análisis de datos o indexación documental antes de aplicar modelos posteriores.
- Prototipado de aplicaciones multilingües sin infraestructura: permite validar flujos de traducción en entornos de desarrollo sin desplegar un servicio de inferencia dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB en disco, por lo que la variante `q8` debería caber en menos de 1 GB de memoria y la `fp16` en torno a 1 GB o menos.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, lo que incluye GPUs integradas y dedicadas compatibles con WebGPU en el navegador.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo; funciona en GPUs de consumo mediante WebGPU y en CPU mediante WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-nl-en | no disponible | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-nl-en | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| Otros modelos Marian nl-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una traducción de un modelo OPUS, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: no documentado; en traducción automática el riesgo se manifiesta como errores de fidelidad o traducciones inventadas en textos ambiguos.
- Limitaciones de contexto o idioma: solo se documenta el par neerlandés-inglés; no se indica longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto reciente o poco validado; conviene verificar la calidad de la exportación ONNX y las variantes de cuantización antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-nl-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-nl-en
