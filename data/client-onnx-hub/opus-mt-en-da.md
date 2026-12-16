# client-onnx-hub/opus-mt-en-da

## Resumen

`client-onnx-hub/opus-mt-en-da` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-da`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de inglés a danés y emplea la arquitectura Marian, un transformer encoder-decoder entrenado para traducción neuronal de secuencia a secuencia. Esta versión concreta está empaquetada por el usuario `client-onnx-hub` para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en Node.js sin necesidad de un backend Python.

El modelo base pertenece a la familia de modelos de traducción de Helsinki-NLP, ampliamente utilizados por su equilibrio entre calidad y tamaño reducido (el repositorio completo ocupa aproximadamente 0,4 GB). La relevancia de esta variante radica en su formato: al incluir los pesos en ONNX junto con el tokenizador y variantes cuantizadas (`q8` en INT8 para CPU/WASM y `fp16` para WebGPU), habilita despliegues de traducción en el cliente, sin servidor y con baja latencia, algo útil para aplicaciones web multilingües que necesitan privacidad o funcionamiento offline.

Al tratarse de una exportación de un modelo preexistente, no introduce cambios en la arquitectura ni en el entrenamiento: es un espejo de artefactos de runtime ONNX y ficheros de tokenización del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU, FP16 (`fp16`) para WebGPU |
| Idiomas soportados | inglés (entrada) y danés (salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Marian, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. El encoder procesa la secuencia de entrada en inglés y el decoder genera la secuencia en danés de forma autorregresiva, con mecanismos de atención cruzada entre ambos. Marian fue desarrollado por la Universidad de Helsinki como parte del ecosistema OPUS y se entrenó sobre corpus paralelos multilingües procedentes de ese proyecto.

Esta variante de `client-onnx-hub` no aporta información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; esos detalles corresponden al modelo original `Helsinki-NLP/opus-mt-en-da` y no se reproducen en la model card de esta exportación. La única modificación documentada respecto al modelo base es la conversión a ONNX, la fusión y deduplicación de grafos del decoder cuando procede, y la cuantización para inferencia en el cliente.

## Capacidades

- Traducción de texto de inglés a danés, en modalidad texto a texto.
- Ejecución en el navegador mediante Transformers.js, sin backend Python.
- Inferencia en CPU/WASM con la variante cuantizada `q8` (INT8) y en GPU mediante WebGPU con `fp16`.
- Funcionamiento offline una vez descargados los artefactos ONNX y el tokenizador.
- No dispone de soporte documentado de tool calling, function calling ni modo agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidad multilingüe limitada a la pareja inglés-danés.

## Casos de uso

- Traducción en aplicaciones web del lado del cliente: integrar el modelo con Transformers.js para traducir contenido dinámico (comentarios, formularios, mensajes) directamente en el navegador, sin enviar datos a un servidor y con la variante `q8` para CPU o `fp16` para WebGPU.
- Procesamiento por lotes de documentos en Node.js: usar los artefactos ONNX en un pipeline de servidor ligero para traducir ficheros de texto o registros de aplicaciones de inglés a danés sin dependencias de Python.
- Herramientas de accesibilidad y localización: traducción instantánea de interfaces o textos de ayuda en tiempo real, aprovechando el bajo tamaño del repositorio (0,4 GB) y la ausencia de infraestructura de servidor.
- Extensiones de navegador: traducir fragmentos de páginas web o correos electrónicos en el propio dispositivo, manteniendo la privacidad del contenido del usuario.
- Sistemas embebidos o edge computing: desplegar traducción en dispositivos con recursos limitados usando la cuantización INT8, donde un modelo de traducción de tamaño reducido resulta viable frente a alternativas más grandes.
- Prototipado rápido de funcionalidades multilingües: validar flujos de traducción inglés-danés en entornos de desarrollo sin configurar un stack de inferencia completo, gracias a la compatibilidad directa con `@huggingface/transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta exportación no incluye métricas como BLEU, MMLU, HumanEval u otras, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la huella en memoria de las variantes cuantizadas es del orden de cientos de megabytes.
- GPU recomendadas: no se especifican modelos concretos; la variante `fp16` está pensada para WebGPU y la `q8` para WASM/CPU.
- Compatibilidad con GPU de consumo: sí, al ser un modelo de traducción de tamaño reducido; puede ejecutarse en GPUs integradas o de gama media mediante WebGPU, y en CPU mediante WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; al estar en formato ONNX, es compatible con runtimes ONNX (ONNX Runtime, ONNX Runtime Web) según el entorno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-en-da` | no disponible | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| `Helsinki-NLP/opus-mt-en-da` | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch (modelo base) |
| Otros modelos de traducción inglés-danés de la familia OPUS | no disponible | no disponible | no disponible | Apache 2.0 (según modelo) | no disponible |

La comparativa se limita a señalar que esta variante es un espejo ONNX del modelo `Helsinki-NLP/opus-mt-en-da`; no se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el comportamiento del modelo base, puede reflejar sesgos presentes en los corpus paralelos de OPUS.
- Riesgo de alucinación: en traducción automática, el riesgo se manifiesta como errores de fidelidad, omisiones o invenciones en segmentos ambiguos; no hay evaluación publicada para esta variante.
- Limitaciones de contexto o idioma: la pareja es exclusivamente inglés-danés; no se especifica la longitud máxima de contexto, por lo que textos largos pueden requerir segmentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben respetarse los términos del repositorio upstream.
- Caveats para producción: al ser una exportación de terceros con 0 descargas y 0 likes, no hay evidencia de validación comunitaria; conviene verificar la fidelidad de la cuantización `q8`/`fp16` frente al modelo original antes de desplegar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-da
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-da
- Librería Transformers.js: https://huggingface.co/docs/transformers.js
