# client-onnx-hub/opus-mt-en-dra

## Resumen

`client-onnx-hub/opus-mt-en-dra` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-dra`, desarrollado originalmente por el grupo de investigación de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS. El modelo traduce de inglés (`en`) a dravidiano (`dra`), una categoría macro de las lenguas drávidas que incluye tamil, telugu, kannada y malayalam. La arquitectura subyacente es MarianMT, un transformer encoder-decoder de tipo sequence-to-sequence entrenado específicamente para traducción neuronal.

La relevancia de esta ficha radica en su empaquetado para `@huggingface/transformers` (Transformers.js): el repositorio incluye artefactos ONNX en precisión `q8` (INT8, orientado a WASM/CPU) y `fp16` (orientado a WebGPU), junto con el `tokenizer.json`, lo que permite ejecutar traducción en navegador o en entornos cliente sin depender de PyTorch. El tamaño total del repositorio es de 0,4 GB y la licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder sequence-to-sequence) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ingles (en) y lenguas dravidianas (dra); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |
| Libreria | transformers.js |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un MarianMT, una arquitectura transformer encoder-decoder diseñada por el equipo de Helsinki-NLP para traducción automática neuronal. El modelo original `Helsinki-NLP/opus-mt-en-dra` fue entrenado sobre datos del proyecto OPUS, un corpus multilingüe de textos paralelos. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del repositorio upstream.

La modificación principal de esta versión es la exportación a ONNX con variantes de precisión `q8` y `fp16`, además de la fusión y deduplicación de grafos del decoder cuando corresponde. Esta conversión permite la inferencia en runtime ONNX, eliminando la dependencia de PyTorch y facilitando el despliegue en navegador mediante Transformers.js con backend WASM (para `q8`) o WebGPU (para `fp16`).

## Capacidades

- Traducción automática de inglés a lenguas drávidas (tamil, telugu, kannada, malayalam, entre otras de la familia).
- Generación de texto secuencia a secuencia (pipeline `text2text-generation`).
- Ejecución en navegador mediante Transformers.js con backend WASM (q8) o WebGPU (fp16).
- Inferencia en CPU sin GPU gracias a la cuantización INT8.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas al par inglés → drávida; no disponible información sobre otros pares.

## Casos de uso

- Traducción en navegador sin servidor: integración directa en aplicaciones web mediante Transformers.js, usando el artefacto `q8` para WASM/CPU o `fp16` para WebGPU, sin enviar texto a un backend externo.
- Traducción de contenido editorial y documentación técnica del inglés a tamil, telugu, kannada o malayalam en pipelines de publicación.
- Localización de interfaces de usuario en aplicaciones cliente que necesitan traducción offline o de baja latencia.
- Procesamiento de formularios y textos cortos en dispositivos con recursos limitados (edge computing) gracias a la cuantización INT8.
- Traducción por lotes de corpus paralelos para investigación lingüística en lenguas drávidas.
- Prototipado rápido de sistemas de traducción en entornos sin GPU, usando el runtime ONNX en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas BLEU, METEOR ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la inferencia en `q8` debería caber holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el artefacto `fp16` está pensado para WebGPU, y el `q8` para WASM/CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte WebGPU; no hay datos de VRAM mínima confirmados.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), runtime ONNX (ONNX Runtime Web, ONNX Runtime), y potencialmente llama.cpp no aplica por ser un modelo seq2seq no generativo de LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-dra | no disponible | no disponible | apache-2.0 | Hugging Face (ONNX) | Exportación ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-dra | no disponible | no disponible | apache-2.0 | Hugging Face (PyTorch) | Modelo upstream original |
| Otros modelos OPUS-MT en→lenguas índicas | no disponible | no disponible | apache-2.0 | Hugging Face | Familia MarianMT; comparativa concreta no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo entrenado sobre corpus OPUS, puede heredar sesgos de los datos de origen.
- Riesgo de alucinación: presente en modelos de traducción neuronal, especialmente en segmentos largos o poco representados en el corpus de entrenamiento.
- Limitaciones de contexto: la longitud máxima de secuencia no está documentada en esta ficha; debe consultarse en el repositorio upstream.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución del modelo upstream.
- Caveats para producción: el modelo traduce únicamente de inglés a la macro-lengua drávida; la calidad por idioma concreto (tamil, telugu, etc.) no está desglosada. El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación comunitaria. La fecha de creación indicada (2026-12-16) debe verificarse, ya que puede ser un artefacto de los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-dra
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-dra
- Librería Transformers.js: https://github.com/huggingface/transformers.js
