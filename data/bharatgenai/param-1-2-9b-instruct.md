# bharatgenai/Param-1-2.9B-Instruct

## Resumen

Param-1-2.9B-Instruct es un modelo de lenguaje de tipo transformer decoder-only desarrollado por BharatGen (bharatgenai), un proyecto de IA generativa soberana para la India. Se trata del ajuste fino instruccional del modelo base Param-1, con 2.860.693.504 parámetros totales (aproximadamente 2,9 mil millones), orientado a generación de texto conversacional y a tareas de instrucción en hindi e inglés. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso en Hugging Face está restringido y requiere aceptar condiciones.

La relevancia del modelo radica en su enfoque explícito hacia el multilingüismo hindi-inglés dentro del ecosistema de IA open source, un segmento con menos cobertura que el inglés o el chino en modelos de este tamaño. Al estar construido sobre un modelo base entrenado por el propio consorcio, Param-1 busca ofrecer una alternativa de soberanía tecnológica para aplicaciones en el subcontinente indio, con soporte de tool calling y despliegue en Azure según los tags del repositorio.

El modelo está pensado para desarrolladores que necesitan un LLM compacto, desplegable en hardware moderado, con capacidades conversacionales e instruccionales en dos idiomas y con pesos en safetensors compatibles con transformers. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que esta ficha marca explícitamente los datos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parámetros totales | 2.860.693.504 (~2,9B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | hindi (hi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | bharatgenai/Param-1 |
| Tipo de ajuste | instruccional (Instruct) |
| Acceso | restringido (gated) en Hugging Face |
| Librería | transformers (custom_code) |

## Arquitectura y entrenamiento

Param-1-2.9B-Instruct es un ajuste fino instruccional del modelo base Param-1, también de BharatGen. La información pública disponible confirma que se trata de un transformer decoder-only con aproximadamente 2,9 mil millones de parámetros y pesos en safetensors, pero no detalla la composición exacta de capas, dimensión oculta, número de cabezas de atención ni la longitud de contexto nativa. El repositorio incluye código personalizado (custom_code), lo que implica que la carga del modelo requiere confiar en implementaciones específicas del autor más allá del transformer estándar de la librería.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o supervisión instruccional con datos sintéticos. El ajuste está orientado a conversación e instrucciones en hindi e inglés, y el modelo se distribuye con la etiqueta arxiv:2507.13390, que apunta a un artículo técnico asociado del que no se incluyen detalles en la información proporcionada. Cualquier afirmación sobre innovaciones técnicas concretas (atención lineal, decodificación especulativa, mezcla de expertos) no está respaldada por los datos disponibles.

## Capacidades

- Generación de texto conversacional multi-turno en hindi e inglés.
- Seguimiento de instrucciones (modelo Instruct) para tareas de formato, resumen y reescritura.
- Soporte de tool calling / function calling, según los tags del repositorio.
- Capacidades multilingües limitadas a hindi e inglés (no se documentan otros idiomas).
- Integración con el ecosistema transformers y despliegue en Azure (tag deploy:azure).
- No se documentan capacidades de visión, audio, thinking mode ni razonamiento multi-paso explícito.

## Casos de uso

- Atención al cliente en hindi e inglés: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, lo que lo hace adecuado para empresas indias que atienden a usuarios en lengua local e internacional sin recurrir a modelos mucho más grandes.
- Asistentes conversacionales para aplicaciones móviles: con ~2,9B parámetros, puede ejecutarse en infraestructura moderada y servir como backend de chatbots en producción, especialmente si se confirma su compatibilidad con cuantización.
- Generación de contenido localizado: redacción de textos de marketing, correos y documentación en hindi e inglés manteniendo el registro y la terminología, aprovechando el ajuste instruccional.
- Automatización de tareas de back-office con tool calling: integración en pipelines que requieran llamar a APIs (consultas de estado, creación de tickets) usando el soporte de function calling declarado en los tags.
- Prototipado rápido en investigación: al ser un modelo compacto y con licencia Apache 2.0, sirve como base para experimentos de ajuste fino y evaluación en entornos académicos con recursos limitados.
- Despliegue en entornos Azure: el tag deploy:azure sugiere compatibilidad con Azure AI Foundry o servicios gestionados, útil para organizaciones que ya operan en la nube de Microsoft y necesitan un LLM bilingüe.
- Educación y tutoría en hindi: generación de explicaciones y material didáctico adaptado al idioma, con posibilidad de integrarse en plataformas de e-learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 5,7 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa, no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: ~2,9 GB para pesos; en 4 bits: ~1,5 GB, siempre que existan versiones cuantizadas (no confirmadas en el repositorio).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción con FP16 y concurrencia; RTX 4090 o RTX 3090 para desarrollo y pruebas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 o superiores en FP16, y en GPUs de 8 GB si se dispone de cuantización.
- Opciones de despliegue: transformers (nativo, con custom_code), vLLM y TGI si el modelo es compatible con sus kernels (no confirmado), llama.cpp/Ollama solo si se publican pesos GGUF (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Param-1-2.9B-Instruct | ~2,9B | no disponible | hi, en | Apache 2.0 | gated |
| Qwen2.5-3B-Instruct | ~3,1B | 32K (128K en variantes) | multilingüe (incl. en, zh) | Apache 2.0 | abierto |
| Llama-3.2-3B-Instruct | ~3,2B | 128K | multilingüe (incl. en) | Llama 3.2 Community | abierto |
| Gemma-2-2B-it | ~2,6B | 8K | multilingüe (incl. en) | Gemma Terms | abierto |

La comparativa se limita a parámetros, contexto, idiomas, licencia y acceso, ya que no hay benchmarks publicados de Param-1-2.9B-Instruct que permitan comparar rendimiento. La principal ventaja diferencial del modelo de BharatGen es su enfoque explícito en hindi, mientras que sus competidores ofrecen contextos documentados mucho mayores y ecosistemas de cuantización más maduros.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de pipelines.
- Falta de transparencia técnica: no se publican detalles de arquitectura interna, contexto nativo, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Código personalizado (custom_code): la carga requiere confiar en implementaciones del autor, con riesgo de incompatibilidades con versiones futuras de transformers.
- Cobertura idiomática limitada a hindi e inglés; no se documenta soporte para otras lenguas indias ni para español.
- Riesgo de alucinación inherente a modelos de ~3B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos potenciales derivados del corpus de entrenamiento (no documentado), con posible infrarrepresentación de dialectos o registros del hindi.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que conviene revisar.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/Param-1-2.9B-Instruct
- Modelo base: https://huggingface.co/bharatgenai/Param-1
- Artículo técnico referenciado (arxiv:2507.13390): https://arxiv.org/abs/2507.13390
- Organización BharatGen en Hugging Face: https://huggingface.co/bharatgenai
