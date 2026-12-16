# client-onnx-hub/opus-mt-en-bnt

## Resumen

`client-onnx-hub/opus-mt-en-bnt` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-bnt`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de inglés a bnt, un identificador de grupo lingüístico que en la nomenclatura de OPUS-MT corresponde a lenguas bantúes; la model card no detalla qué lenguas concretas incluye ese grupo.

La relevancia de esta ficha no está en el modelo en sí, sino en su empaquetado: el repositorio `client-onnx-hub` distribuye únicamente los artefactos de runtime ONNX (layout `onnx/` más `tokenizer.json`) con variantes de precisión `q8` (INT8, para WASM/CPU) y `fp16` (para WebGPU), pensadas para ejecutarse en el navegador o en el cliente mediante `@huggingface/transformers` / Transformers.js. Los pesos originales en PyTorch permanecen en el repositorio upstream.

Se trata de un modelo Marian de tipo encoder-decoder, de tamaño pequeño (el repositorio completo ocupa 0,4 GB), orientado a traducción de frases con latencia baja en entornos sin GPU dedicada. La licencia es Apache 2.0, lo que facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8, WASM/CPU) y fp16 (WebGPU) |
| Idiomas soportados | ingles a bnt (grupo linguistico bantue segun nomenclatura OPUS); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`) mas `tokenizer.json`; los pesos PyTorch originales estan en el repo upstream |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-bnt` emplea la arquitectura Marian, un transformer encoder-decoder estándar con atención completa, diseñado específicamente para traducción automática neuronal. Marian es la arquitectura sobre la que se construyó la familia OPUS-MT, entrenada con corpus paralelos de OPUS y con vocabulario compartido mediante SentencePiece.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco habitual en modelos de traducción de esta familia). La modificación introducida por `client-onnx-hub` consiste en la exportación a ONNX, la fusión y deduplicación de grafos del decoder cuando aplica, y la cuantización para inferencia en cliente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de inglés a lenguas del grupo bnt (bantú), en modalidad texto a texto.
- Generación de texto secuencial mediante decoding autoregresivo estándar del decoder Marian.
- Ejecución en navegador y en entornos cliente vía Transformers.js, con backend WASM/CPU (variante `q8`) o WebGPU (variante `fp16`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del par inglés-bnt.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Traducción en el navegador sin servidor: el modelo puede cargarse con Transformers.js y ejecutarse íntegramente en el cliente usando la variante `q8` sobre WASM, lo que permite ofrecer traducción inglés-bnt en aplicaciones web sin enviar texto a un backend.
- Procesamiento de contenido en el borde (edge): integración en extensiones de navegador o aplicaciones Electron para traducir textos de interfaz o formularios localmente, con la variante `fp16` sobre WebGPU cuando hay GPU disponible.
- Traducción por lotes de documentos pequeños en pipelines offline: al ser un modelo Marian compacto, puede procesar lotes de frases con latencia baja en CPU, adecuado para normalizar corpus o preprocesar datos antes de otras etapas.
- Aplicaciones de privacidad estricta: al no requerir envío de datos a un servidor, encaja en escenarios donde el texto no puede salir del dispositivo del usuario.
- Prototipado rápido de funcionalidades de traducción: el empaquetado ONNX y la disponibilidad de `tokenizer.json` simplifican la integración en demos y pruebas de concepto con `@huggingface/transformers`.
- Traducción asistida en herramientas de documentación: inserción en editores o visores que necesitan traducir fragmentos de inglés a lenguas bantúes bajo demanda sin depender de una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la huella en memoria de las variantes cuantizadas es del orden de cientos de MB.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, ejecutable en GPUs integradas o dedicadas de navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU; la variante `q8` está diseñada para CPU/WASM sin GPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con runtime ONNX; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-bnt | no disponible | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-bnt | no disponible | no disponible | no disponible | apache-2.0 | PyTorch en Hugging Face |
| Otros OPUS-MT en-bnt | no disponible | no disponible | no disponible | apache-2.0 | no disponible |

La comparativa se limita al modelo upstream, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos de traducción de OPUS-MT pueden reflejar sesgos de los corpus paralelos de entrenamiento.
- Riesgo de alucinación: no cuantificado; en traducción seq2seq el riesgo se manifiesta como omisiones o inserciones en la salida, especialmente en frases largas o fuera de dominio.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; el modelo cubre únicamente el par inglés-bnt y no se especifica la lista concreta de lenguas bantúes incluidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; los pesos originales se alojan en el repositorio upstream y deben respetarse sus términos.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un empaquetado reciente o poco validado; conviene verificar la calidad de la cuantización `q8` frente a `fp16` antes de desplegar. La model card indica que solo se replican artefactos de runtime ONNX y el tokenizer, sin los pesos PyTorch originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-bnt
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-bnt
