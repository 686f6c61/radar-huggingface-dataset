# client-onnx-hub/opus-mt-bg-en

## Resumen

`client-onnx-hub/opus-mt-bg-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-bg-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de búlgaro a inglés y emplea la arquitectura Marian, un transformer encoder-decoder seq2seq optimizado para traducción neuronal.

Este repositorio no contiene pesos en PyTorch: únicamente incluye artefactos de runtime ONNX y el tokenizador, empaquetados con la disposición `onnx/` que espera `@huggingface/transformers` (Transformers.js). Se ofrecen dos variantes de precisión: `q8` (INT8, pensada para WASM/CPU) y `fp16` (para WebGPU). El objetivo es permitir inferencia de traducción directamente en el navegador o en entornos cliente sin depender de un backend Python.

El modelo es relevante para desarrolladores que necesitan traducción búlgaro-inglés de baja latencia en aplicaciones web, extensiones o herramientas offline, con un peso total del repositorio de aproximadamente 0,4 GB y licencia Apache 2.0. No dispone de métricas de descargas ni likes, lo que indica que es un artefacto derivado de reciente publicación y con adopción aún no medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) y FP16 (`fp16`) |
| Idiomas soportados | búlgaro (origen) e inglés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/` layout) más `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-bg-en`, un sistema de traducción neuronal basado en Marian, la arquitectura seq2seq de transformer con encoder y decoder separados que el proyecto OPUS utiliza para sus modelos de traducción multilingües. Marian emplea atención estándar y está diseñado para entrenamiento e inferencia eficientes en GPUs de gama media.

Los detalles concretos de entrenamiento (número de tokens, composición del corpus, uso de técnicas de alineación o destilación) no están disponibles en la información proporcionada. La model card del repositorio derivado indica que se han exportado los pesos a ONNX, se han fusionado o deduplicado grafos del decoder cuando ha sido aplicable y se ha cuantizado el modelo para inferencia en cliente. No se menciona ningún proceso de RLHF, DPO ni ajuste adicional sobre el modelo original.

## Capacidades

- Traducción automática de búlgaro a inglés, en modo texto a texto.
- Inferencia en navegador mediante Transformers.js, con soporte para ejecución en WASM/CPU (`q8`) y en WebGPU (`fp16`).
- Uso offline o en entornos cliente sin backend Python, gracias al empaquetado ONNX.
- Compatible con el pipeline `translation` de Hugging Face y con la librería `transformers.js`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par búlgaro-inglés; no hay datos sobre otros idiomas.

## Casos de uso

- Traducción en el navegador para formularios y chats: el modelo puede ejecutarse con Transformers.js en el cliente para traducir mensajes de usuarios búlgaros a inglés antes de enviarlos a un servicio backend, reduciendo la exposición de datos y la latencia de red.
- Extensiones de navegador para lectura bilingüe: integrado en una extensión, permite traducir fragmentos de páginas web en búlgaro sin enviar contenido a servidores externos, aprovechando la variante `q8` para CPU/WASM.
- Procesamiento de documentos en aplicaciones web offline: herramientas de edición o visores que necesitan traducir texto búlgaro a inglés en entornos sin conexión, usando el artefacto ONNX empaquetado localmente.
- Normalización de contenido para pipelines de datos: en un pipeline de ingesta que recibe texto búlgaro, el modelo puede traducirlo a inglés antes de pasarlo a un sistema de búsqueda, clasificación o análisis, ejecutándose en el cliente o en un worker Node.js.
- Atención al cliente en aplicaciones web: traducción en tiempo real de mensajes entrantes en búlgaro a inglés para agentes o sistemas que operan en inglés, con la ventaja de no requerir infraestructura GPU dedicada.
- Prototipado y demos educativas: ejemplos de traducción neuronal en el navegador para cursos o talleres, aprovechando que el modelo cabe en un repositorio de 0,4 GB y no necesita backend.
- Traducción de metadatos y etiquetas en aplicaciones multirregión: traducción de cadenas cortas de interfaz o catálogos de productos del búlgaro al inglés en el cliente, con la variante `fp16` para WebGPU cuando hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,4 GB, por lo que la variante `q8` debería caber en menos de 1 GB de memoria y la `fp16` en torno a 1 GB o menos, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible. Al estar orientado a Transformers.js, el objetivo principal es CPU/WASM y WebGPU, no GPUs de datacenter como A100 o H100.
- Compatibilidad con GPU de consumo: sí, en la medida en que el navegador exponga WebGPU; no se especifican modelos concretos de RTX o similares.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; el formato ONNX también permite otros runtimes ONNX, aunque no se documentan en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-bg-en` | no disponible | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| `Helsinki-NLP/opus-mt-bg-en` | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch, modelo original |
| Otros modelos Marian búlgaro-inglés de OPUS | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo original del que deriva este artefacto; no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto derivado: los pesos originales en PyTorch están en `Helsinki-NLP/opus-mt-bg-en`; este repositorio solo contiene ONNX y tokenizador.
- Solo cubre el par búlgaro-inglés; no se documentan otros idiomas.
- No hay datos de benchmarks, por lo que no se puede evaluar la calidad de traducción frente al modelo original ni frente a alternativas.
- No se especifican la longitud de contexto ni el número de parámetros, lo que dificulta planificar el uso en producción.
- Al ser un modelo de traducción, no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; conviene validar en el dominio concreto antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de adopción ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-bg-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-bg-en
