# exalandru/Stylus-4B-oQ4e

## Resumen

Stylus 4B oQ4e es una cuantización de 4 bits del modelo Stylus 4B, desarrollado por el usuario exalandru, empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base es un rewriter de prompts especializado: recibe una idea escrita en cualquier idioma junto con el nombre de un modelo generativo objetivo (imagen, vídeo, música o canción) y devuelve únicamente el prompt final en el formato exacto que ese modelo espera, sin preámbulo ni explicaciones.

La propuesta es relevante porque resuelve un problema concreto de los pipelines de generación: la traducción entre la intención del usuario y las convenciones de prompting de 34 modelos objetivo distintos, cada uno con sus reglas de formato (párrafo descriptivo, listas de tags, captions estructurados o JSON). Al tratarse de un modelo de 4B parámetros cuantizado a 4 bits (4,48 GB en disco), puede ejecutarse en local en un portátil con chip de Apple, lo que evita depender de APIs externas para esta tarea auxiliar.

El modelo está etiquetado como `gemma4` en sus tags, lo que sugiere que el base model deriva de la familia Gemma, aunque la model card no detalla la arquitectura subyacente. Se distribuye bajo licencia Apache 2.0 y está integrado en las aplicaciones Quantum Image Studio y Quantum Music Composer como rewriter de prompts.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (tag `gemma4` sugiere base Gemma; no confirmado en la model card) |
| Parámetros totales | 4B (según nombre del modelo y highlights de la model card) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits, esquema oQ4e (4,801 bits por peso) |
| Idiomas soportados | No disponible (la model card afirma "any input language") |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`), 4,48 GB en disco |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base Stylus 4B (número de capas, dimensiones, mecanismo de atención, tipo de transformer o híbrido). El tag `gemma4` sugiere que se construye sobre la familia Gemma de Google, pero no hay confirmación explícita en la documentación disponible. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal del modelo no es arquitectónica sino funcional: un ajuste específico para la tarea de reescritura de prompts con 34 objetivos distintos, cada uno con su formato de salida y sus reglas. La cuantización oQ4e (4,801 bits por peso) es una técnica de cuantización propia del ecosistema exa-quants orientada a MLX y Apple Silicon. El chat template tiene el modo de razonamiento (etiquetas think) deshabilitado de forma fija, de modo que activarlo en un cliente no tiene efecto.

## Capacidades

- Reescritura de prompts para 34 modelos objetivo de imagen, vídeo, canción y música, cada uno con su formato específico (párrafo descriptivo, tags, caption estructurado o JSON).
- Acepta la idea de entrada en cualquier idioma y produce el prompt en el formato que espera el modelo objetivo.
- Salida estricta: devuelve solo el prompt, sin preámbulo, explicación ni advertencias.
- Conversación de un solo turno por petición mediante el system prompt fijo de Stylus.
- Sin `Target:` en la petición, responde preguntas sobre sí mismo y sobre la Quantum Suite.
- No genera parámetros de generación (aspect ratio, duración, seed); estos deben pasarse directamente al modelo objetivo.
- Modo de razonamiento deshabilitado en el chat template.
- No se documentan capacidades de tool calling, function calling, agentes ni visión.

## Casos de uso

- Generación de prompts para modelos de imagen: el usuario escribe una idea en su idioma y el modelo la convierte en un párrafo descriptivo o una lista de tags adaptada al modelo objetivo (por ejemplo, krea-2), lista para pegar directamente.
- Prompts para vídeo: con el objetivo `ltx` y opciones como duración, Stylus produce el prompt en el formato que el modelo de vídeo espera, con un presupuesto de 1.100 tokens.
- Prompts para música y canciones: los targets de música y canción reciben prompts en su formato específico con un presupuesto de hasta 1.400 tokens.
- Targets con salida JSON: para los modelos que esperan captions estructurados o JSON, Stylus genera la estructura con un presupuesto de hasta 1.800 tokens.
- Integración en aplicaciones de escritorio: se usa como rewriter integrado en Quantum Image Studio y Quantum Music Composer, descargándose desde la hoja de Models de la app.
- Servicio local con API compatible con OpenAI: se puede servir con oMLX u otro servidor compatible y consumir desde cualquier plataforma mediante el SDK de OpenAI, lo que permite integrarlo en pipelines de generación existentes.
- Uso en portátil con Apple Silicon: al ser un modelo de 4B cuantizado a 4 bits (4,48 GB), puede ejecutarse en local sin GPU dedicada, útil para prototipado y flujos de trabajo offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 4,48 GB en disco en cuantización oQ4e (4,801 bits por peso), por lo que la memoria necesaria para inferencia será del orden de esa cifra más el overhead de contexto.
- GPU recomendadas: no se especifican; el modelo está orientado a Apple Silicon (tag `apple-silicon`) y a la librería MLX.
- Cabe en consumer GPU: no se indica; el formato MLX está pensado para chips de Apple, no para GPUs NVIDIA.
- Opciones de despliegue: mlx-lm (Python), oMLX u otro servidor con API compatible con OpenAI, y las aplicaciones Quantum Image Studio y Quantum Music Composer.
- Latencia y throughput: no disponibles.
- Parámetros de muestreo recomendados: temperature 0.2, top_p 0.95, top_k 64 (por defecto en `generation_config.json`); temperature 0 para salida determinista. Presupuesto de tokens: 700 para prosa y tags de imagen, 1.800 para JSON, 1.100 para vídeo, 1.400 para música y canciones. Para el target `anima`, añadir repetition penalty de 1.1 sobre los últimos 64 tokens.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (rewriters de prompts especializados en modelos generativos).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de alucinación; al ser un modelo de reescritura, puede inventar detalles si se usan temperaturas altas (la propia card advierte que con temperature 1 "empieza a inventar detalles").
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas.
- El modo de razonamiento está deshabilitado en el chat template; activarlo en un cliente no tiene efecto.
- Stylus no escribe parámetros de generación (aspect ratio, duración, seed) en el prompt; deben pasarse al modelo objetivo por separado.
- El formato MLX limita el despliegue a entornos Apple Silicon o a servidores que soporten MLX; no hay pesos GGUF ni safetensors estándar para vLLM o llama.cpp en la información disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El recuento de parámetros no está verificado según la información de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card no detalla el proceso de entrenamiento ni la composición del dataset, lo que limita la evaluación de riesgos de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Stylus-4B-oQ4e
- Modelo base: https://huggingface.co/exalandru/Stylus-4B
- Repositorio de cuantización referenciado en la model card: https://huggingface.co/exa-quants/Stylus-4B-oQ4e
- Página del proyecto: https://exalandru.com/stylus-4b
