# client-onnx-hub/opus-mt-en-iir

## Resumen

`client-onnx-hub/opus-mt-en-iir` es una exportación a ONNX del modelo de traducción `Helsinki-NLP/opus-mt-en-iir`, desarrollado originalmente por el grupo NLP de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto del inglés a las lenguas indo-iranias (código ISO 639-5 `iir`), un grupo que incluye hindi, urdu, persa, bengalí, punyabí y otras lenguas emparentadas. Se trata de un modelo Marian de tipo encoder-decoder, la arquitectura estándar de la familia OPUS-MT, pensada para traducción automática neuronal de alta calidad con un coste computacional reducido.

La versión publicada por `client-onnx-hub` no modifica los pesos originales: replica los artefactos de inferencia en formato ONNX junto con el `tokenizer.json` para su uso directo con `@huggingface/transformers` (Transformers.js). Incluye dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU), lo que permite ejecutar la traducción íntegramente en el navegador o en entornos cliente sin depender de un servidor. Es relevante ahora porque facilita el despliegue de traducción multilingüe en aplicaciones web y dispositivos con recursos limitados, sin necesidad de infraestructura GPU.

El repositorio ocupa aproximadamente 0,4 GB y se distribuye bajo licencia Apache 2.0. La model card no especifica el número de parámetros, la longitud de contexto ni los idiomas concretos cubiertos, por lo que esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (`q8`) y FP16 (`fp16`) |
| Idiomas soportados | inglés a lenguas indo-iranias (`iir`); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-iir` pertenece a la familia OPUS-MT, basada en la arquitectura Marian: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado para traducción automática neuronal. Marian es conocida por su eficiencia en entrenamiento e inferencia en comparación con transformers de mayor tamaño, lo que la hace adecuada para despliegues con presupuesto computacional limitado.

La exportación a ONNX realizada por `client-onnx-hub` mantiene la topología del modelo original, con grafos de decoder fusionados o deduplicados cuando corresponde, y añade cuantización para inferencia en cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; estos datos no están disponibles en la información proporcionada. La innovación destacable de esta ficha es el empaquetado para Transformers.js con variantes `q8` y `fp16`, que habilita ejecución en navegador vía WASM o WebGPU.

## Capacidades

- Traducción automática de inglés a lenguas indo-iranias (hindi, urdu, persa, bengalí, punyabí y otras del grupo `iir`).
- Generación de texto condicionada a la tarea de traducción (text2text-generation).
- Inferencia en cliente mediante Transformers.js, con soporte para WASM/CPU (`q8`) y WebGPU (`fp16`).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se ha documentado soporte de visión, audio ni otras modalidades.
- Capacidades multilingües limitadas al par inglés → indo-iranio; no se especifican los idiomas concretos incluidos.

## Casos de uso

- Traducción de contenido web en el navegador: el modelo puede ejecutarse íntegramente en cliente con Transformers.js y la variante `q8`, traduciendo textos de inglés a hindi o persa sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Localización de interfaces de usuario: integrado en aplicaciones web para traducir cadenas de UI y mensajes de ayuda al vuelo, aprovechando el tamaño reducido del repositorio (0,4 GB) y la ausencia de dependencia de GPU en servidor.
- Traducción de documentación técnica y artículos: el modelo Marian está optimizado para traducción de frases y párrafos, por lo que resulta adecuado para procesar documentación en inglés hacia lenguas indo-iranias en pipelines por lotes.
- Asistencia a la comunicación en atención al cliente: traducción de mensajes de soporte en inglés a hindi o urdu en tiempo real dentro de una aplicación de chat, con la variante `fp16` sobre WebGPU para mayor velocidad.
- Procesamiento de contenido en dispositivos con recursos limitados: despliegue en entornos edge o navegadores sin acceso a GPU dedicada, usando la cuantización INT8 para minimizar el consumo de memoria.
- Pipelines de moderación y análisis multilingüe: normalización de texto en inglés hacia lenguas indo-iranias para alimentar sistemas de búsqueda o clasificación que operan sobre esos idiomas.
- Prototipado rápido de aplicaciones de traducción: gracias al formato ONNX y a Transformers.js, se puede integrar en demos y prototipos sin configurar infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida y compatible con entornos sin GPU dedicada.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, y la `q8` para WASM/CPU.
- Compatibilidad con GPU de consumo: sí, el modelo está diseñado para ejecutarse en cliente, incluyendo navegadores y equipos sin GPU dedicada.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), con soporte ONNX Runtime para WASM y WebGPU. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-en-iir` | no disponible | no disponible | Apache 2.0 | ONNX + tokenizer.json | Hugging Face (Transformers.js) |
| `Helsinki-NLP/opus-mt-en-iir` | no disponible | no disponible | Apache 2.0 | PyTorch (safetensors/bin) | Hugging Face |
| Otros modelos OPUS-MT en→indo-iranio | no disponible | no disponible | Apache 2.0 | PyTorch / ONNX | Hugging Face |

La diferencia principal frente al modelo original es el formato: la versión de `client-onnx-hub` está empaquetada para inferencia en cliente con Transformers.js y cuantización INT8/FP16, mientras que el modelo upstream se distribuye en pesos PyTorch para servidor. No se dispone de datos comparativos de rendimiento entre ambas versiones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo de traducción entrenado con datos OPUS, puede heredar sesgos de los corpus utilizados.
- Riesgo de alucinación: inherente a los modelos de traducción neuronal; pueden producirse traducciones inexactas o inventadas en frases ambiguas o fuera de dominio.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto ni la lista exacta de lenguas indo-iranias cubiertas; el modelo está limitado al par inglés → indo-iranio y no soporta la dirección inversa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben respetarse los términos del repositorio upstream.
- Caveats para producción: la versión ONNX está pensada para inferencia en cliente; para cargas de trabajo de alto rendimiento en servidor conviene evaluar el modelo upstream en PyTorch o convertir a un runtime optimizado. No se han publicado métricas de calidad (BLEU, chrF) en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-iir
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-iir
- Transformers.js: https://github.com/huggingface/transformers.js
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
