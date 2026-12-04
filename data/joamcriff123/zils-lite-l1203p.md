# joamCriff123/zils-lite-l1203p

## Resumen

zils-lite-l1203p es un modelo de decisión ("decision body") de la familia d3-lite, construido por el autor joamCriff123 a partir del modelo base Qwen/Qwen3.5-0.8B mediante fine-tuning. Está pensado para el pool lite de la subred 127 de Zils, un contexto de despliegue que no se detalla en la información disponible. El repositorio se publica bajo licencia Apache-2.0 y con la librería transformers.

El modelo cuenta con 852.985.920 parámetros reales según los pesos en safetensors, lo que lo sitúa en la franja de los 0,85 mil millones de parámetros, coherente con su base Qwen3.5-0.8B. El pipeline declarado en Hugging Face es feature-extraction, aunque las etiquetas incluyen también decision-model, lo que sugiere un uso orientado a producir representaciones o decisiones más que a la generación de texto abierta.

La relevancia del modelo es limitada por el momento: no registra descargas ni likes, no declara idiomas soportados y la model card es mínima, sin datos de entrenamiento, benchmarks ni instrucciones de uso. Se trata, por tanto, de un artefacto recién publicado y escasamente documentado, útil solo para quien conozca el ecosistema Zils y su subred 127.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivada de Qwen3.5 (etiqueta qwen3_5, custom_code) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline declarado | feature-extraction |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se construye sobre Qwen/Qwen3.5-0.8B mediante fine-tuning (etiqueta base_model:finetune). La arquitectura subyacente es la de la familia Qwen3.5, un transformer, aunque el repositorio incluye custom_code, lo que implica que la implementación exacta requiere el código personalizado del autor y no basta con la clase estándar de transformers.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del fine-tuning. Tampoco se documenta qué objetivo de entrenamiento produce el comportamiento de "decision body" ni cómo se integra en el pool lite de la subred 127 de Zils. Toda esta información figura como no disponible.

## Capacidades

- Extracción de características (feature-extraction), según el pipeline declarado en Hugging Face.
- Modelo de decisión ("decision-model") orientado al pool lite de la subred 127 de Zils, según la model card.
- Generación de texto: no confirmada en la información disponible.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de representaciones para clasificación o scoring: al declararse como feature-extraction, el modelo puede emplearse para obtener embeddings de entrada que alimenten cabeceras de decisión posteriores.
- Componente de decisión en el pool lite de Zils: su propósito declarado es actuar como "decision body" dentro de la subred 127, por lo que su uso natural es integrarse en ese pipeline concreto.
- Filtrado o enrutamiento de peticiones: un modelo de 0,85 mil millones de parámetros es viable para tareas de clasificación y enrutamiento de bajo coste en CPU o GPU modesta, siempre que se valide su calidad.
- Prototipado de pipelines de decisión: sirve para experimentar con la familia d3-lite antes de escalar a variantes mayores, dado su reducido tamaño.
- Investigación sobre fine-tuning de Qwen3.5-0.8B: el repositorio permite estudiar cómo se adapta el modelo base a una tarea de decisión concreta.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parámetros, cabe en hardware de gama baja, aunque no se documentan requisitos ni latencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (852.985.920 parámetros), en fp16 rondaría 1,7 GB de pesos y en cuantizaciones de 8 o 4 bits sería inferior, pero no se confirma ningún formato de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño, pero no confirmada.
- Opciones de despliegue: transformers con custom_code (requiere cargar el código del repositorio); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-l1203p | 852.985.920 | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks ni sobre otros modelos de decisión comparables dentro del ecosistema Zils, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, evaluación ni uso previsto más allá de una línea.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-0.8B, podría heredar sesgos del modelo base, pero no se confirma.
- Riesgo de alucinación: no evaluado; el pipeline declarado es feature-extraction, no generación, pero la etiqueta decision-model no aclara el comportamiento exacto.
- Idiomas: no se declaran idiomas soportados, por lo que no puede asumirse cobertura multilingüe.
- Licencia: Apache-2.0 permite uso comercial, pero la model card remite a LICENSE y NOTICE para atribuciones del upstream, que deben revisarse.
- Dependencia de custom_code: la carga requiere el código personalizado del autor, lo que añade riesgo de seguridad y de compatibilidad con versiones de transformers.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de calidad.
- Fecha de creación futura (2026-12-02) en los metadatos, lo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/joamCriff123/zils-lite-l1203p
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
