# client-onnx-hub/opus-mt-ROMANCE-en

## Resumen

`client-onnx-hub/opus-mt-ROMANCE-en` es una exportación a ONNX del modelo de traducción `Helsinki-NLP/opus-mt-ROMANCE-en`, empaquetada para su uso con Transformers.js (`@huggingface/transformers`) en entornos de cliente (navegador o Node.js). El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer seq2seq), y traduce desde lenguas romances (conjunto "ROMANCE") hacia inglés.

El repositorio no contiene pesos en PyTorch: solo incluye artefactos de runtime ONNX y el tokenizador, con dos variantes de precisión (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU). Su relevancia radica en que permite ejecutar traducción neuronal directamente en el cliente sin servidor, con un tamaño de repositorio de 0,4 GB, lo que facilita el despliegue en aplicaciones web y entornos con recursos limitados.

El modelo base está publicado bajo licencia Apache 2.0 y se distribuye con la librería `transformers.js`. No se dispone de información detallada sobre idiomas concretos soportados, número de parámetros ni contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU y FP16 (`fp16`) para WebGPU |
| Idiomas soportados | no disponible (el nombre indica origen "ROMANCE" y destino inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder orientado a traducción automática neuronal, tal como se indica en las etiquetas del repositorio (`marian`, `text2text-generation`, `translation`). La exportación a ONNX incluye, según la model card, la fusión y deduplicación de grafos del decodificador cuando aplica, además de la cuantización para inferencia en cliente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO en la información proporcionada. El modelo base `Helsinki-NLP/opus-mt-ROMANCE-en` es el origen de los pesos; este repositorio solo replica los artefactos de runtime ONNX y los ficheros del tokenizador.

## Capacidades

- Traducción automática de texto desde lenguas romances hacia inglés (tarea `translation`).
- Generación de texto seq2seq (`text2text-generation`) mediante la arquitectura Marian.
- Ejecución en cliente con Transformers.js, tanto en CPU/WASM (variante `q8`) como en WebGPU (variante `fp16`).
- Soporte de tokenización incluida (`tokenizer.json`) para el pipeline de Transformers.js.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en navegador sin servidor: integración directa en aplicaciones web mediante Transformers.js, ejecutando la variante `q8` en WASM/CPU para traducir texto de lenguas romances a inglés sin enviar datos a un backend.
- Traducción en el borde (edge) con WebGPU: uso de la variante `fp16` en navegadores compatibles con WebGPU para obtener mayor precisión y velocidad en dispositivos cliente.
- Procesamiento de contenido multilingüe en front-end: normalización de textos de usuario en lenguas romances a inglés antes de enviarlos a un motor de búsqueda o a un sistema de análisis.
- Aplicaciones de privacidad diferencial: traducción local de documentos o mensajes sensibles que no deben salir del dispositivo del usuario.
- Prototipado rápido de pipelines de traducción: evaluación de la calidad de OPUS-MT para pares romance-inglés antes de desplegar un modelo mayor en servidor.
- Extensiones de navegador y herramientas de accesibilidad: traducción bajo demanda de fragmentos de página o subtítulos en tiempo real con un modelo de 0,4 GB de repositorio.
- Inferencia en entornos Node.js sin GPU: uso de la variante `q8` en servidores ligeros o funciones serverless con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB e incluye variantes `q8` (INT8) y `fp16`, por lo que el consumo de memoria será del orden de cientos de MB según la variante.
- GPU recomendadas: no disponible; la variante `fp16` está pensada para WebGPU y la `q8` para WASM/CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU, dado el tamaño reducido del repositorio; no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-ROMANCE-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX, Transformers.js) |
| Helsinki-NLP/opus-mt-ROMANCE-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (PyTorch, modelo base) |
| Otros OPUS-MT romance-inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible es con el modelo base `Helsinki-NLP/opus-mt-ROMANCE-en`, del que este repositorio es una exportación ONNX cuantizada para Transformers.js. No se dispone de datos de benchmarks ni de parámetros para comparar con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de traducción seq2seq, el riesgo se manifiesta como traducciones incorrectas o inventadas.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto ni la lista exacta de lenguas romances cubiertas; el nombre indica origen "ROMANCE" y destino inglés.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con atribución al repositorio upstream `Helsinki-NLP/opus-mt-ROMANCE-en`.
- Caveats para producción: este repositorio solo contiene artefactos ONNX y tokenizador; los pesos PyTorch originales están en el repositorio upstream. La cuantización `q8` puede degradar la calidad de traducción respecto a `fp16` o a los pesos originales. No se indica soporte para servidores de inferencia habituales (vLLM, TGI, llama.cpp).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-ROMANCE-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-ROMANCE-en
