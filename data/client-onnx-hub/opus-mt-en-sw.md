# client-onnx-hub/opus-mt-en-sw

## Resumen

`client-onnx-hub/opus-mt-en-sw` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-sw`, desarrollado originalmente por el grupo de investigación Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS. El modelo realiza traducción de inglés a suajili (en→sw) y pertenece a la familia MarianMT, una arquitectura transformer encoder-decoder de tipo seq2seq entrenada específicamente para tareas de traducción neuronal.

Este repositorio concreto no aporta pesos nuevos: su valor está en empaquetar los pesos originales en formato ONNX con variantes cuantizadas (`q8` y `fp16`) y un `tokenizer.json` listo para `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la traducción directamente en el navegador o en entornos Node.js sin necesidad de un servidor Python. El tamaño total del repositorio es de aproximadamente 0,4 GB.

Es relevante para desarrolladores que necesitan traducción inglés-suajili de baja latencia en el cliente (extensiones, aplicaciones web, edge computing) sin depender de APIs externas, y para quienes trabajan con lenguas de bajos recursos donde los modelos multilingües grandes no siempre están optimizados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT / Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU, FP16 (`fp16`) para WebGPU |
| Idiomas soportados | inglés y suajili (en→sw) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (estructura `onnx/`), más `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-en-sw`, un MarianMT de tipo transformer encoder-decoder entrenado con datos del corpus OPUS para la dirección inglés→suajili. MarianMT es una familia de modelos de traducción neuronal desarrollada por el grupo de investigación de la Universidad de Helsinki, caracterizada por ser compacta y entrenada de forma específica para pares de idiomas concretos, lo que suele ofrecer mejor calidad que modelos multilingües genéricos en lenguas de bajos recursos como el suajili.

La contribución de este repositorio es exclusivamente de empaquetado: exportación a ONNX, fusión y deduplicación de grafos del decoder cuando aplica, y cuantización para inferencia en cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo upstream y no están incluidos en la información proporcionada.

## Capacidades

- Traducción automática de inglés a suajili (texto a texto).
- Ejecución en navegador y en Node.js mediante Transformers.js, sin backend Python.
- Inferencia en CPU/WASM con la variante `q8` (INT8) y en GPU vía WebGPU con la variante `fp16`.
- Compatible con el pipeline `translation` de la librería `transformers.js`.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par inglés-suajili.

## Casos de uso

- Traducción en el navegador para aplicaciones web: integrar el modelo con Transformers.js permite traducir texto inglés a suajili en el cliente sin enviar datos a un servidor, útil en escenarios de privacidad o conectividad intermitente.
- Extensiones de navegador para lectura asistida: un usuario que navega por contenido en inglés puede obtener traducciones al suajili bajo demanda con la variante `q8` en WASM.
- Formularios y atención al usuario en kioscos o aplicaciones offline: despliegue en dispositivos con recursos limitados donde no hay acceso a APIs en la nube.
- Procesamiento por lotes en Node.js: traducción de catálogos, documentación o mensajes en pipelines ligeros usando ONNX Runtime.
- Prototipado de sistemas de traducción para lenguas de bajos recursos: base compacta para experimentar con fine-tuning o comparar calidad frente a modelos multilingües grandes.
- Educación y aprendizaje de suajili: generación de glosas o traducciones de apoyo en materiales didácticos en inglés.
- Evaluación de despliegue edge: referencia para medir latencia y consumo de memoria de MarianMT cuantizado en WebGPU frente a WASM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa unos 0,4 GB; la variante `q8` reduce el peso en memoria respecto a `fp16`, pero no se proporcionan cifras exactas de consumo en inferencia.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en cliente, por lo que WebGPU (navegadores modernos con soporte WebGPU) es la vía de aceleración documentada para `fp16`.
- Compatibilidad con GPU de consumo: sí, en principio cualquier GPU con soporte WebGPU puede ejecutar la variante `fp16`; en CPU se usa `q8` vía WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; ONNX Runtime para otros entornos. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son el objetivo de este empaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-en-sw` | no disponible | no disponible | en→sw | Apache 2.0 | ONNX (q8, fp16) |
| `Helsinki-NLP/opus-mt-en-sw` (upstream) | no disponible | no disponible | en→sw | Apache 2.0 | PyTorch/safetensors |
| `Helsinki-NLP/opus-mt-mul-en` | no disponible | no disponible | multilingüe→en | Apache 2.0 | PyTorch |
| `facebook/nllb-200-distilled-600M` | 600M | no disponible | 200 idiomas | CC-BY-NC 4.0 | PyTorch/safetensors |

La diferencia clave frente al modelo upstream es el formato y la cuantización para cliente; frente a NLLB-200, este modelo es específico del par en→sw y con licencia Apache 2.0 (permite uso comercial), mientras que NLLB-200 distilled usa CC-BY-NC 4.0.

## Limitaciones y advertencias

- Solo traduce en la dirección inglés→suajili; no soporta la dirección inversa ni otros pares.
- No se han publicado métricas de calidad (BLEU, chrF) en la información disponible; la calidad real debe validarse con datos propios.
- Riesgo de alucinación y errores en terminología técnica o nombres propios, habitual en modelos de traducción de tamaño compacto.
- La longitud máxima de secuencia no está documentada en la información proporcionada; secuencias largas pueden truncarse.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución al modelo upstream y respetar sus términos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Al ser una exportación de terceros (`client-onnx-hub`), la fidelidad numérica respecto al modelo original depende del proceso de exportación y cuantización, que no está detallado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-sw
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-sw
- Librería Transformers.js: https://github.com/huggingface/transformers.js
