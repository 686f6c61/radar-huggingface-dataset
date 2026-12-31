# lukelim123/Qwen3.5-4B

## Resumen

Qwen3.5-4B es la variante compacta de 4.000 millones de parámetros de la familia Qwen3.5, desarrollada por el equipo Qwen de Alibaba. El repositorio analizado (`lukelim123/Qwen3.5-4B`) redistribuye los pesos post-entrenados del modelo base `Qwen/Qwen3.5-4B-Base` en formato Hugging Face Transformers, con pipeline declarado `image-text-to-text` y licencia Apache 2.0.

El modelo combina una arquitectura híbrida de atención lineal (Gated Delta Networks) y atención con compuertas (Gated Attention) con un codificador de visión, lo que permite procesar entradas multimodales de texto e imagen en una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. Es relevante para desarrolladores porque ofrece capacidades de razonamiento, código y agentes con soporte de más de 200 idiomas en un tamaño que cabe en GPUs de consumo.

Al ser una redistribución de pesos oficiales, la ficha describe las características declaradas en la model card del autor del modelo original; la disponibilidad comunitaria del repositorio concreto es nula en el momento de la consulta (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida causal con codificador de visión: Gated DeltaNet (atención lineal) + Gated Attention, patrón 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 4.659.865.088 (metadatos del Hub); la model card declara 4B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (la model card no enumera cuantizaciones oficiales; los pesos se publican en safetensors) |
| Idiomas soportados | 201 idiomas y dialectos según la model card; no se detallan por repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB); compatible con Transformers, vLLM, SGLang y KTransformers |

Dimensiones adicionales declaradas: dimensión oculta de 2560, embedding de tokens de 248.320 (con padding), 32 capas, FFN con dimensión intermedia de 9216, 32 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), 16 cabezas de atención para Q y 4 para KV (dimensión de cabeza 256), RoPE con dimensión 64 y salida LM atada al embedding de tokens.

## Arquitectura y entrenamiento

El modelo sigue un esquema híbrido reemplazante de atención: cada bloque intercala tres capas Gated DeltaNet, que aplican atención lineal con estado recurrente delta, por cada capa de atención con compuertas de ventana estándar. Esta combinación busca reducir el coste computacional y de memoria de la atención cuadrática en contextos muy largos (262.144 tokens nativos) manteniendo capacidad de recuperación de información. La dimensión asimétrica de cabezas (128 en DeltaNet y 256 en Gated Attention) está diseñada para equilibrar expresividad y ancho de banda de memoria.

El entrenamiento incluye fusión temprana de tokens multimodales, es decir, las imágenes se tokenizan e integran en el flujo de entrenamiento junto con el texto. La model card menciona aprendizaje por refuerzo escalado en entornos de millones de agentes con distribuciones de tareas progresivamente complejas, además de una etapa de pre-entrenamiento y post-entrenamiento. También declara Multi-Token Prediction (MTP) entrenado con múltiples pasos, un tipo de decodificación especulativa integrada que puede acelerar la generación. No se publica el número exacto de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO de forma explícita.

## Capacidades

- Generación de texto y razonamiento de conocimiento general y STEM.
- Razonamiento visual (pipeline `image-text-to-text`) mediante codificador de visión con fusión temprana.
- Generación y comprensión de código.
- Soporte de tool calling y function calling, implícito en el pipeline conversacional y en la orientación a agentes.
- Razonamiento multi-paso y uso en entornos de agentes, con entrenamiento RL específico en scaffolds de agentes.
- Multilingüe: 201 idiomas y dialectos declarados.
- Salida en formato conversacional (chat template de Transformers).
- Multi-Token Prediction entrenado, lo que permite decodificación especulativa.

No se declara explícitamente un modo de pensamiento con etiquetas think para esta variante; la model card no lo documenta en la información disponible.

## Casos de uso

- Asistente multimodal de atención al cliente: preguntas de usuarios con capturas de pantalla o documentos escaneados, gestionando conversaciones multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento documental: extracción de información de contratos, facturas o informes con imágenes y texto largos, usando la ventana extensible hasta un millón de tokens para dossiers completos.
- Generación de código en producción: completación y revisión de código con tool calling integrado en pipelines de CI/CD.
- Agentes autónomos de tareas largas: el entrenamiento en entornos multi-agente y el contexto extenso lo hacen adecuado para ejecutar planes de varios pasos con memoria persistente.
- Asistencia técnica sobre imagen (soporte de campo): identificación de componentes o errores a partir de fotos y consulta de manuales en texto.
- Despliegue multilingüe sin modelos por idioma: 201 idiomas y dialectos permiten atender mercados regionales con un único modelo de 4B.
- Análisis de código y bases de código extensas: revisión de repositorios completos, gracias a la ventana de contexto ampliada.

## Benchmarks y rendimiento

Resultados declarados en la model card para Qwen3.5-4B frente a modelos comparables:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | 91.4 | no disponible |

La model card incluye además una imagen de resultados de benchmarks (lenguaje y multimodal) no transcrita en texto; no se han publicado en la información disponible los valores concretos de HumanEval, GSM8K ni benchmarks de visión.

## Requisitos de hardware

- VRAM estimada: con 4,66 mil millones de parámetros, en bf16 se necesita aproximadamente 9,3 GB de pesos más overhead de activaciones y KV cache; en cuantización 8 bits, unos 5 GB; en 4 bits, alrededor de 2,5-3 GB. La KV cache escala con el contexto: a 262.144 tokens las necesidades de memoria de estado pueden ser significativas y dependen del runtime.
- GPU recomendadas para producción: H100, H200, A100 80 GB para mayor longitud de contexto y concurrencia; L40S o A10G para despliegues de contexto moderado.
- GPU de consumo: cabe en tarjetas de 12 GB (RTX 3060, RTX 4070) en bf16 con contexto moderado; en 8 bits cabe en 8 GB; en 4 bits puede ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers, todas mencionadas como compatibles en la model card. No se declara soporte oficial de llama.cpp ni de Ollama, aunque el formato safetensors requeriría conversión para estos entornos.
- Latencia y throughput: no disponibles. La arquitectura híbrida con atención lineal y MTP está orientada a alto throughput y baja latencia, pero la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | ~4,66B | 262K (extensible a 1,01M) | 79,1 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3.5-9B | ~9B (no confirmado en la información disponible) | no disponible | 82,5 | Apache 2.0 (según repositorio oficial) | Pesos abiertos |
| GPT-OSS-20B | ~20B | no disponible | 74,8 | no disponible | Pesos abiertos |
| GPT-OSS-120B | ~120B | no disponible | 80,8 | no disponible | Pesos abiertos |
| Qwen3-Next-80B-A3B-Thinking | ~80B totales / ~3B activos | no disponible | 82,7 | no disponible | Pesos abiertos |

Qwen3.5-4B es el modelo más pequeño de la comparativa ofrecida y, aun así, supera a GPT-OSS-20B en MMLU-Pro (79,1 frente a 74,8) y queda a 1,7 puntos de GPT-OSS-120B. Frente a Qwen3.5-9B, pierde 3,4 puntos a cambio de menos de la mitad de parámetros.

## Limitaciones y advertencias

- El repositorio `lukelim123/Qwen3.5-4B` es una redistribución comunitaria con 0 descargas y 0 likes en el momento de la consulta; para producción se recomienda verificar la integridad de los pesos y, preferiblemente, usar el repositorio oficial de Qwen.
- Los pesos se declaran como post-entrenados sobre `Qwen/Qwen3.5-4B-Base`; no se documentan ajustes adicionales del redistribuidor.
- Riesgo de alucinación: como modelo de lenguaje generativo no se han publicado tasas de alucinación; en tareas factuales y de visión conviene validar las salidas.
- Sesgos: no hay documentación de evaluación de sesgos en la información disponible.
- Cobertura de idiomas: se declaran 201 idiomas y dialectos, pero no se especifica el rendimiento por idioma; el español está cubierto con alta probabilidad, pero la calidad relativa no está medida.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia.
- La extensión de contexto hasta 1.010.000 tokens requiere métodos de escalado no detallados en la model card; el rendimiento efectivo a longitudes extremas puede degradarse.
- Las cuantizaciones no están oficialmente publicadas; usar versiones GGUF u otras conversiones comunitarias implica verificar la fidelidad de la conversión, especialmente en el componente de visión y en el patrón híbrido DeltaNet.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lukelim123/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia oficial: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
