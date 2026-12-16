# client-onnx-hub/opus-mt-en-de

## Resumen

`client-onnx-hub/opus-mt-en-de` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-de`, empaquetada específicamente para su uso con la librería Transformers.js (`@huggingface/transformers`). El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder) entrenada para traducción neuronal inglés-alemán.

El repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: es un espejo de artefactos de runtime ONNX y ficheros de tokenizador derivados del modelo upstream, con variantes cuantizadas en `q8` (INT8, pensada para WASM/CPU) y `fp16` (pensada para WebGPU). Su relevancia radica en que permite ejecutar traducción inglés-alemán directamente en el navegador o en entornos cliente sin backend de inferencia, algo útil para aplicaciones web con requisitos de privacidad o de despliegue sin servidor.

El tamaño total del repositorio es de aproximadamente 0,4 GB. La licencia declarada es `cc-by-4.0`, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8), `fp16` |
| Idiomas soportados | ingles y aleman (tarea en-de); lista oficial de idiomas no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (variantes `q8` y `fp16`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-de`, un sistema de traducción neuronal de la familia OPUS-MT construido sobre la arquitectura Marian, un transformer encoder-decoder con atención estándar. La familia OPUS-MT se entrena con datos paralelos multilingües del corpus OPUS y se distribuye como modelos por par de idiomas.

Este repositorio concreto no documenta el proceso de entrenamiento (número de tokens, composición del dataset, uso de técnicas como destilación o ajuste fino) ni innovaciones técnicas adicionales. La única modificación respecto al upstream que declara la model card es la exportación a ONNX, la fusión y deduplicación de grafos del decodificador cuando aplica, y la cuantización para inferencia en cliente. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Traducción automática de texto de inglés a alemán (tarea `translation`, pipeline `text2text-generation`).
- Ejecución en navegador y en entornos cliente mediante Transformers.js, con backend WASM/CPU (variante `q8`) o WebGPU (variante `fp16`).
- Inferencia sin servidor: no requiere API remota ni backend de GPU para funcionar.
- Soporte de cuantización INT8 y FP16 para reducir huella de memoria y latencia en dispositivos cliente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en el navegador: integrar el modelo en una aplicación web con Transformers.js para traducir texto inglés-alemán localmente, sin enviar datos a un servidor, útil en contextos con requisitos de privacidad.
- Extensión de navegador para traducción de páginas o selecciones de texto: la variante `q8` permite ejecutar el modelo en CPU/WASM con un tamaño de repositorio de 0,4 GB, adecuado para carga bajo demanda.
- Formularios y comunicación multilingüe en cliente: traducir mensajes de usuario en tiempo real en aplicaciones web antes de enviarlos a un backend.
- Prototipado y demos sin infraestructura: validar un flujo de traducción en-de en un entorno de desarrollo local o en una demo estática sin desplegar servicios de inferencia.
- Preprocesado de datos en pipelines ligeros: traducir lotes pequeños de texto en-de en scripts o herramientas de escritorio con ONNX Runtime, aprovechando la variante `fp16` en GPU.
- Aplicaciones offline o de borde: desplegar traducción en-de en dispositivos con recursos limitados donde no es viable cargar un modelo de mayor tamaño ni depender de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es del orden de cientos de MB según la variante (`q8` menor que `fp16`).
- GPU recomendadas: no se especifican; la variante `fp16` está orientada a WebGPU y la `q8` a WASM/CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU o en CPU, dado el tamaño del repositorio; no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-de | no disponible | no disponible | cc-by-4.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-en-de | no disponible | no disponible | cc-by-4.0 | PyTorch (upstream) |
| Otros modelos OPUS-MT en-de | no disponible | no disponible | cc-by-4.0 | PyTorch / ONNX según repositorio |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas. La diferencia principal frente al upstream es el formato (ONNX frente a PyTorch) y la inclusión de variantes cuantizadas para cliente.

## Limitaciones y advertencias

- Solo cubre la dirección inglés-alemán; no es un modelo multilingüe general.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al ser un modelo de traducción, el riesgo principal es la traducción incorrecta o la omisión de contenido.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas.
- Licencia `cc-by-4.0`: permite uso comercial con atribución; es necesario revisar los términos completos del repositorio upstream para cumplir la atribución.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-16; no hay evidencia de mantenimiento ni de validación comunitaria.
- Es un espejo de artefactos ONNX: la calidad y el comportamiento dependen del modelo upstream `Helsinki-NLP/opus-mt-en-de`.
- No se documentan garantías de precisión de la cuantización `q8` frente a los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-de
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
