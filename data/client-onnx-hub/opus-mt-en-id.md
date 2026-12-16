# client-onnx-hub/opus-mt-en-id

## Resumen

`client-onnx-hub/opus-mt-en-id` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-id`, desarrollado originalmente por el grupo de investigación Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS. El modelo realiza traducción neuronal de inglés a indonesio mediante la arquitectura Marian, un transformer encoder-decoder entrenado sobre corpus paralelos multilingües del proyecto OPUS.

El repositorio no contiene pesos nuevos: replica los artefactos de inferencia ONNX del modelo original junto con el tokenizador, empaquetados específicamente para su uso con Transformers.js (`@huggingface/transformers`). Incluye dos variantes de precisión (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU), lo que permite ejecutar la traducción directamente en el navegador o en entornos Node.js sin infraestructura de servidor.

Su relevancia radica en que facilita la inferencia en cliente de un modelo de traducción consolidado, con una huella de 0,4 GB en el repositorio y licencia Apache 2.0, lo que simplifica su integración en aplicaciones web con requisitos de privacidad o funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8, WASM/CPU), fp16 (WebGPU) |
| Idiomas soportados | inglés (origen) e indonesio (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-id` emplea la arquitectura Marian, un transformer encoder-decoder orientado a traducción automática neuronal. El repositorio aquí publicado no incluye información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; tampoco documenta innovaciones técnicas propias más allá de la exportación a ONNX.

Las modificaciones realizadas por `client-onnx-hub` consisten en la exportación a ONNX de los pesos, la fusión y deduplicación de grafos del decoder cuando corresponde, y la cuantización a q8 y fp16 para inferencia en cliente. Los pesos originales en PyTorch permanecen alojados en el repositorio upstream de Helsinki-NLP.

## Capacidades

- Traducción automática de inglés a indonesio.
- Inferencia en navegador y en Node.js mediante Transformers.js.
- Ejecución con cuantización INT8 (WASM/CPU) y fp16 (WebGPU).
- Funcionamiento offline una vez cargados los artefactos.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Traducción en aplicaciones web sin backend: el modelo puede cargarse con Transformers.js y ejecutar la traducción íntegramente en el navegador del usuario, evitando enviar texto a servidores externos.
- Procesamiento de contenido sensible con privacidad: al ejecutarse en cliente, resulta adecuado para traducir documentos o mensajes que no deben salir del dispositivo.
- Funcionalidad offline en aplicaciones PWA: una vez descargados los artefactos ONNX, la traducción funciona sin conexión, útil en entornos con conectividad intermitente.
- Traducción por lotes en scripts Node.js: la variante q8 permite procesar ficheros de texto en CPU sin GPU dedicada.
- Prototipado rápido de pipelines de traducción: la integración con `@huggingface/transformers` reduce el código necesario para incorporar traducción a una demo o prueba de concepto.
- Traducción de interfaces y contenidos de usuario: el modelo puede traducir cadenas cortas de UI a indonesio en tiempo de ejecución, con latencia reducida gracias a la cuantización q8.
- Preprocesado en pipelines de NLP: como paso previo a tareas posteriores (análisis, clasificación) en aplicaciones que reciben texto en inglés y necesitan normalizarlo a indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB; la variante q8 (INT8) reduce el consumo respecto a fp16, aunque no se especifican cifras exactas de memoria en inferencia.
- GPU recomendadas: no disponible; la variante fp16 está pensada para WebGPU y la q8 para WASM/CPU.
- Compatibilidad con GPU de consumo: sí, al tratarse de un modelo pequeño orientado a ejecución en cliente; no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), runtime ONNX en navegador (WebGPU/WASM) y Node.js.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-id | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-id | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-en-* (otros pares) | no disponible | no disponible | Apache 2.0 | PyTorch / ONNX según exportación |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre el par inglés-indonesio; no traduce en sentido inverso ni a otros idiomas.
- No se documentan sesgos específicos, pero al provenir de corpus OPUS puede heredar sesgos de dominio y de composición del dataset.
- Riesgo de alucinación en traducciones de textos ambiguos o fuera de dominio; no se han publicado métricas que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución al modelo upstream.
- El repositorio no incluye los pesos originales en PyTorch; para entrenamiento o fine-tuning debe acudirse a `Helsinki-NLP/opus-mt-en-id`.
- No se especifican la longitud máxima de secuencia ni límites de contexto; conviene validar el comportamiento con entradas largas antes de usarlo en producción.
- Las variantes cuantizadas (q8, fp16) pueden degradar ligeramente la calidad respecto a los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-id
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-id
- Librería Transformers.js: https://github.com/huggingface/transformers.js
