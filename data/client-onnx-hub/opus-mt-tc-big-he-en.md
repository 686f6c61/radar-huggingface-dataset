# client-onnx-hub/opus-mt-tc-big-he-en

## Resumen

`client-onnx-hub/opus-mt-tc-big-he-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-he-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la traducción de hebreo a inglés mediante una arquitectura Marian transformer encoder-decoder, y esta variante concreta está empaquetada para su uso con `@huggingface/transformers` (Transformers.js) en entornos de inferencia en el cliente.

La relevancia de esta ficha radica en que permite ejecutar traducción neuronal directamente en navegador o en Node.js sin necesidad de servidor Python, gracias a los artefactos ONNX cuantizados incluidos (`q8` para WASM/CPU y `fp16` para WebGPU). El repositorio ocupa 1,1 GB e incluye el tokenizador (`tokenizer.json`) y las variantes de precisión necesarias para el runtime de Transformers.js.

Se trata de un modelo de tamaño "big" dentro de la familia OPUS-MT, orientado a pares de idiomas de recursos medios como el hebreo, con licencia CC-BY-4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer encoder-decoder (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`), FP16 (`fp16`) |
| Idiomas soportados | Hebreo (origen) e ingles (destino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-tc-big-he-en`, un transformer encoder-decoder de la familia Marian, la arquitectura desarrollada por Microsoft Research y adoptada por el proyecto OPUS para traducción automática neuronal. La variante "tc-big" corresponde a un modelo de mayor capacidad entrenado sobre corpus paralelos multilingües del proyecto OPUS, con un preprocesado específico para pares de idiomas de recursos medios.

Esta versión concreta no ha sido reentrenada: es una exportación a ONNX del modelo original, con los grafos del decodificador fusionados y deduplicados donde ha sido aplicable, y cuantizada para inferencia en el cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el modelo original de Marian no emplea típicamente estos métodos, sino entrenamiento supervisado sobre corpus paralelos.

## Capacidades

- Traducción de texto de hebreo a inglés en modalidad texto a texto.
- Generación de secuencias autoregresivas mediante el decodificador del transformer.
- Inferencia en navegador mediante Transformers.js (WASM/CPU con `q8`, WebGPU con `fp16`).
- Ejecución en Node.js con `@huggingface/transformers`.
- Soporte de cuantización INT8 para reducir el tamaño y acelerar la inferencia en CPU.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de pensamiento extendido.
- Capacidad multilingüe limitada estrictamente al par hebreo-inglés.

## Casos de uso

- Traducción de documentos hebreos en el navegador: el modelo puede integrarse en una aplicación web que traduzca texto pegado por el usuario sin enviar datos a un servidor, gracias a la variante `q8` ejecutable en WASM.
- Localización de contenido en tiempo real: útil para traducir interfaces, correos o mensajes en hebreo a inglés dentro de una extensión de navegador o plugin de escritorio, con la variante `fp16` sobre WebGPU para menor latencia.
- Procesamiento de corpus en pipelines de NLP: integración en un flujo de preprocesado en Node.js que traduzca reseñas, titulares o comentarios hebreos antes de aplicar análisis de sentimiento o clasificación.
- Traducción de soporte técnico: en un chatbot o sistema de tickets, el modelo puede normalizar mensajes en hebreo a inglés para que un LLM o un sistema de enrutamiento posterior los procese.
- Extracción de información de fuentes hebreas: traducción previa de artículos o registros para alimentar un motor de búsqueda o un pipeline de RAG donde el resto del stack opera en inglés.
- Aplicaciones offline o de privacidad: escenarios donde no se permite enviar texto a servicios en la nube, como entornos sanitarios o jurídicos, y se requiere traducción local en el dispositivo del usuario.
- Prototipado rápido de funcionalidades de traducción: gracias a la integración directa con Transformers.js, permite validar un flujo de traducción hebreo-inglés en una demo web sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,1 GB e incluye las variantes `q8` y `fp16`. La variante `q8` reduce el peso aproximadamente a la mitad respecto a FP16, aunque el tamaño exacto por variante no está detallado.
- GPU recomendadas: no disponible. Al ser un modelo pequeño de traducción, es apto para GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con WebGPU habilitado (la variante `fp16` está pensada para WebGPU) y en CPU mediante WASM con `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; el formato ONNX también es compatible con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-tc-big-he-en | no disponible | no disponible | he -> en | CC-BY-4.0 | ONNX (q8, fp16) |
| Helsinki-NLP/opus-mt-tc-big-he-en | no disponible | no disponible | he -> en | CC-BY-4.0 | PyTorch (safetensors/bin) |
| Helsinki-NLP/opus-mt-he-en | no disponible | no disponible | he -> en | CC-BY-4.0 | PyTorch |

La diferencia principal frente al modelo original de Helsinki-NLP es el formato: esta variante está optimizada para inferencia en cliente con Transformers.js, mientras que el original requiere PyTorch. No se dispone de datos comparativos de rendimiento entre variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; los modelos de traducción OPUS-MT pueden reflejar sesgos presentes en los corpus paralelos de entrenamiento.
- Riesgo de alucinación: en traducción automática, el riesgo se manifiesta como traducciones inventadas o desviadas en textos ambiguos, con nombres propios o con jerga técnica; no se han publicado evaluaciones específicas para esta variante.
- Limitaciones de contexto o idioma: el modelo solo cubre el par hebreo-inglés; no traduce a otros idiomas ni desde otros idiomas. La longitud máxima de contexto no está documentada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial, pero exige atribución al modelo original y a los autores; conviene revisar los términos completos del repositorio upstream.
- Caveats para producción: esta variante es una exportación comunitaria (`client-onnx-hub`) con 0 descargas y 0 likes en el momento de la ficha; no ha sido validada por el equipo de Helsinki-NLP. Se recomienda verificar la calidad de la cuantización `q8` frente a `fp16` antes de usarla en producción.
- El modelo no incluye detección de idioma ni segmentación de oraciones; el pipeline de traducción debe gestionar estos pasos externamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-he-en
- Modelo original upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-he-en
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Proyecto OPUS (corpus y modelos): https://opus.nlpl.eu/
