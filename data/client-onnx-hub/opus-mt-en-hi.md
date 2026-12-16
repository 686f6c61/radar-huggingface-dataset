# client-onnx-hub/opus-mt-en-hi

## Resumen

`client-onnx-hub/opus-mt-en-hi` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-hi`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traducción de inglés a hindi mediante una arquitectura Marian transformer encoder-decoder entrenada sobre corpus paralelos multilingües.

La relevancia de esta variante concreta radica en su empaquetado para inferencia en el navegador y en el cliente mediante Transformers.js (`@huggingface/transformers`), con pesos cuantizados en INT8 (`q8`) para ejecución en WASM/CPU y en FP16 para WebGPU. El repositorio ocupa aproximadamente 0,4 GB e incluye el layout `onnx/` junto con el `tokenizer.json` necesario para la tokenización en el runtime de JavaScript. No se trata de un modelo nuevo: es un espejo de artefactos de runtime ONNX, mientras que los pesos originales en PyTorch permanecen en el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer encoder-decoder (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU y FP16 para WebGPU |
| Idiomas soportados | ingles e hindi (direccion en-hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian transformer, la arquitectura seq2seq encoder-decoder desarrollada por el proyecto OPUS de la Universidad de Helsinki para traducción neuronal. El repositorio exporta los grafos a ONNX, con fusión y deduplicación de grafos del decodificador cuando corresponde, y genera dos variantes de precisión: `q8` (INT8, orientada a ejecución en WASM/CPU) y `fp16` (media precisión, orientada a WebGPU).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset paralelo, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo original de Helsinki-NLP se entrenó sobre corpus paralelos del proyecto OPUS, pero esta ficha no puede confirmar cifras concretas de entrenamiento.

## Capacidades

- Traducción automática de inglés a hindi, en modo texto a texto.
- Inferencia en el navegador mediante Transformers.js, con soporte para WebGPU (variante `fp16`) y WASM/CPU (variante `q8`).
- Ejecución en el cliente sin necesidad de servidor, adecuada para aplicaciones web y extensiones.
- Tokenización incluida en el repositorio (`tokenizer.json`), lo que permite uso directo con `@huggingface/transformers`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al par inglés-hindi en la dirección indicada.

## Casos de uso

- Traducción en aplicaciones web sin backend: el modelo puede cargarse directamente en el navegador con Transformers.js y traducir texto introducido por el usuario en tiempo real, evitando el envío de datos a un servidor.
- Extensiones de navegador para lectura: una extensión puede traducir párrafos seleccionados de inglés a hindi de forma local, con la variante `q8` ejecutándose en WASM.
- Procesamiento de formularios y mensajes en el cliente: aplicaciones de atención al usuario pueden ofrecer traducción instantánea de inglés a hindi antes de enviar la información, reduciendo la dependencia de APIs externas.
- Prototipado y demos educativas: el reducido tamaño del repositorio (0,4 GB) y el soporte nativo en Transformers.js facilitan demostraciones de traducción neuronal en entornos docentes o de investigación.
- Traducción de contenido en aplicaciones offline o de baja conectividad: al ejecutarse en el dispositivo, el modelo es útil en escenarios donde no hay acceso a servicios en la nube.
- Integración en pipelines de preprocesado de texto multilingüe: el modelo puede normalizar contenido en inglés a hindi antes de otras etapas de análisis, siempre que se ejecute en un entorno con soporte ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,4 GB, por lo que la huella de memoria es reducida, pero no se detalla por variante.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU, lo que implica GPUs integradas o dedicadas con soporte WebGPU en el navegador; la variante `q8` está orientada a CPU/WASM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU, dado el tamaño del repositorio, aunque no se especifican modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; ONNX Runtime para entornos con soporte ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-hi | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-hi | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) |
| Otros modelos de traducción en-hi | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo upstream `Helsinki-NLP/opus-mt-en-hi`, del que esta variante es una exportación ONNX cuantizada. No se dispone de datos de rendimiento comparativo ni de otros modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo de traducción entrenado sobre corpus paralelos, puede heredar sesgos de esos datos.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como traducciones inexactas o inventadas, especialmente en frases ambiguas o dominios especializados.
- Limitaciones de contexto o idioma: solo cubre la dirección inglés-hindi; no se especifica la longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto reciente o poco validado; conviene verificar la calidad de las variantes cuantizadas antes de usarlo en producción.
- No se proporcionan métricas de calidad (BLEU, chrF u otras) en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-hi
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-hi
