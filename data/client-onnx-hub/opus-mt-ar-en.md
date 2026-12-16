# client-onnx-hub/opus-mt-ar-en

## Resumen

`client-onnx-hub/opus-mt-ar-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-ar-en`, desarrollado originalmente por el grupo de investigación del Language Technology Group de la Universidad de Helsinki dentro del proyecto OPUS. Se trata de un modelo Marian de tipo encoder-decoder especializado en traducción de árabe a inglés, empaquetado específicamente para su uso con `@huggingface/transformers` (Transformers.js), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un backend Python.

El repositorio no contiene los pesos originales en PyTorch, sino únicamente los artefactos de runtime ONNX y los ficheros del tokenizador. Se incluyen dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB, lo que lo hace viable para despliegues en cliente con recursos limitados.

Su relevancia radica en que facilita la traducción árabe-inglés en aplicaciones web y edge computing sin depender de servicios en la nube, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q8 (INT8), fp16 |
| Idiomas soportados | árabe (origen) e inglés (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |
| Librería | transformers.js |
| Tamaño del repositorio | 0,4 GB |
| Modelo base | Helsinki-NLP/opus-mt-ar-en |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, una arquitectura transformer de tipo encoder-decoder diseñada específicamente para traducción automática neuronal. Marian fue desarrollada por el grupo de Microsoft Research y la Universidad de Helsinki como una alternativa eficiente a los transformers genéricos para tareas de traducción, con un vocabulario y una configuración optimizados para pares de idiomas concretos.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de técnicas como destilación o fine-tuning) no están disponibles en la información proporcionada. El modelo original `Helsinki-NLP/opus-mt-ar-en` forma parte de la colección OPUS-MT, entrenada sobre corpus paralelos del proyecto OPUS. La exportación a ONNX incluye, según la model card, la fusión y deduplicación de grafos del decoder cuando resulta aplicable, además de la cuantización para inferencia en cliente.

## Capacidades

- Traducción de texto de árabe a inglés.
- Ejecución en navegador mediante Transformers.js (WASM/CPU con `q8` y WebGPU con `fp16`).
- Inferencia en entornos Node.js sin backend Python.
- Procesamiento por lotes de segmentos de texto (comportamiento estándar de Marian).
- No dispone de soporte documentado de tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al par árabe-inglés.

## Casos de uso

- Traducción en aplicaciones web del lado del cliente: integrar el modelo con Transformers.js para traducir contenido árabe a inglés directamente en el navegador, sin enviar datos a servidores externos, lo que reduce la latencia y mejora la privacidad.
- Procesamiento de documentos en edge computing: desplegar el modelo en dispositivos con recursos limitados (Raspberry Pi, navegadores, entornos Node.js) para traducir textos árabes en pipelines locales.
- Moderación de contenido multilingüe: traducir comentarios o publicaciones en árabe a inglés antes de pasarlos por un clasificador o filtro entrenado en inglés.
- Extracción de información de fuentes árabes: traducir titulares, descripciones o metadatos de corpus árabes a inglés para su indexación en motores de búsqueda o sistemas de recuperación.
- Traducción de soporte técnico: en aplicaciones de atención al cliente que reciben mensajes en árabe, traducirlos a inglés para que un agente o un sistema automatizado pueda responder.
- Prototipado y demos interactivas: incluir traducción árabe-inglés en demos web sin infraestructura de servidor, aprovechando la variante `q8` para CPU y `fp16` para WebGPU.
- Pipeline de anonimización o preprocesado: traducir texto árabe a inglés como paso previo a tareas de análisis de sentimiento o clasificación en modelos entrenados en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la variante `q8` debería requerir menos de 0,5 GB de memoria y la `fp16` alrededor de 0,4-0,5 GB.
- GPU recomendadas: no disponible. Al estar orientado a Transformers.js, el objetivo principal son CPU (WASM) y WebGPU en navegador.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo; debería ejecutarse en cualquier GPU con soporte WebGPU o en CPU moderna.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-ar-en | Marian (ONNX, q8/fp16) | no disponible | apache-2.0 | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-ar-en | Marian (PyTorch) | no disponible | apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT árabe-inglés | Marian | no disponible | variable | Hugging Face |

La diferencia principal frente al modelo original es el formato: este repositorio ofrece artefactos ONNX cuantizados listos para inferencia en cliente, mientras que el upstream requiere PyTorch o conversión adicional. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación de un modelo especializado en un único par de idiomas (árabe a inglés); no soporta otros pares ni direcciones inversas.
- No se documentan sesgos específicos, pero al ser un modelo de traducción entrenado sobre corpus OPUS puede heredar sesgos de los datos paralelos de origen.
- Riesgo de alucinación en traducción: como todo modelo generativo, puede producir traducciones incorrectas o inventar contenido en segmentos ambiguos o ruidosos.
- La longitud de contexto no está documentada; los modelos Marian suelen tener límites de secuencia relativamente cortos, por lo que textos largos deben segmentarse.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución del modelo upstream.
- Al ser un repositorio con 0 descargas y 0 likes, no hay evidencia comunitaria de validación en producción.
- El repositorio solo contiene artefactos ONNX y tokenizador; no incluye los pesos PyTorch originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-ar-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
