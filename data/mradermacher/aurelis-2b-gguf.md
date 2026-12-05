# mradermacher/Aurelis-2B-GGUF

## Resumen

Aurelis-2B-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo Leptos-ai/Aurelis-decide, realizada por mradermacher. Se trata de un modelo de decisión ("decision-model", "system-one", "decision-index") de 2.516.756.480 parámetros (aproximadamente 2,5 mil millones), pensado para tareas de clasificación y toma de decisiones rápidas en lugar de generación de texto abierta. La versión original está publicada bajo licencia Apache 2.0 y solo declara soporte para inglés.

La relevancia de esta ficha reside en que el repositorio original no incluye model card técnica detallada: la información disponible se limita a los metadatos de Hugging Face y a la model card del cuantizador, que documenta los 12 ficheros GGUF ofrecidos (desde Q2_K de 1,1 GB hasta f16 de 5,1 GB). No se han publicado datos sobre arquitectura interna, contexto, dataset de entrenamiento ni benchmarks.

Al ser una cuantización GGUF, el modelo está orientado a despliegue local con llama.cpp, Ollama y herramientas compatibles, y hereda las limitaciones y capacidades del modelo base Leptos-ai/Aurelis-decide, del que no se dispone de documentación adicional en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se etiqueta como "decision-model" / "system-one"; no se detalla la arquitectura interna) |
| Parametros totales | 2.516.756.480 (2,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en formato transformers/safetensors |
| Tamano del repo | 22,8 GB (incluye todos los cuantos) |
| Etiquetas | transformers, gguf, decision-model, system-one, decision-index, ollama, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Leptos-ai/Aurelis-decide. Las etiquetas "decision-model", "system-one" y "decision-index" sugieren un modelo especializado en tareas de decisión o clasificación de una sola pasada (system-one, en contraposición a razonamiento deliberativo system-two), pero no se detalla si emplea un transformer estándar, una variante MoE u otra arquitectura. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La única información técnica concreta procede del proceso de cuantización: mradermacher indica que se usó convert_type "hf" y quantize_version 2, con cuantizaciones estáticas (no ponderadas ni con imatrix). No se han publicado cuantizaciones ponderadas/imatrix en el momento de la consulta, y el autor señala que podrían no estar planificadas.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" y la librería transformers indican que el modelo puede mantener diálogos, aunque su especialización declarada es la toma de decisiones.
- Modelo de decisión: orientado a tareas de clasificación, selección entre opciones o indexación de decisiones ("decision-index"), no a generación creativa extensa.
- Razonamiento de una sola pasada (system-one): diseñado para respuestas rápidas sin cadena de pensamiento explícita.
- Soporte multilingüe: limitado a inglés según los metadatos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y enrutamiento de consultas: dado su carácter de "decision-model", puede emplearse para decidir a qué cola, departamento o modelo especializado derivar una consulta entrante en un sistema de atención al cliente, con latencia baja gracias a su tamaño de 2,5 B.
- Filtrado y triaje en pipelines de datos: usar el modelo para decidir si un documento o mensaje cumple ciertos criterios (spam, relevancia, categoría) antes de pasarlo a un modelo mayor, reduciendo coste computacional.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_S (1,6 GB) y Q4_K_M (1,7 GB) permiten ejecutar el modelo en CPU o GPUs de consumo modestas mediante llama.cpp u Ollama, útil para prototipos y pruebas offline.
- Sistemas de decisión embebidos: en aplicaciones de escritorio o edge donde se requiere una decisión binaria o multiclase rápida sin conexión a la nube.
- Enrutamiento en arquitecturas multi-modelo: actuar como "portero" que decide qué modelo grande invocar según la intención del usuario, aprovechando su bajo coste de inferencia.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantización, lo que permite medir el impacto de la compresión en la calidad de decisión para un caso concreto antes de fijar una versión en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): desde ~1,1 GB (Q2_K) hasta ~5,1 GB (f16); las variantes recomendadas Q4_K_S y Q4_K_M ocupan 1,6-1,7 GB.
- GPU recomendadas: al tratarse de un modelo de 2,5 B, cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y en GPUs profesionales A100/H100 sin problema de memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-3 GB de VRAM libre para las cuantizaciones Q4; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta "ollama" presente), y herramientas compatibles con GGUF; el modelo base en transformers/safetensors puede servirse con vLLM o TGI, aunque no se documenta compatibilidad explícita.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, se puede comparar con otras cuantizaciones GGUF de tamaño similar, pero sin datos de benchmarks no es posible establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aurelis-2B-GGUF | 2,5 B | no disponible | Apache 2.0 | GGUF | Modelo de decisión, solo inglés |
| Alternativas de 2-3 B | no disponible | no disponible | no disponible | no disponible | No se dispone de información para comparar |

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Especialización estrecha: las etiquetas indican un modelo de decisión, no un modelo generalista de generación; usarlo para tareas conversacionales abiertas puede dar resultados pobres.
- Falta de documentación: no hay model card técnica del modelo base, ni datos de entrenamiento, contexto o benchmarks, lo que dificulta evaluar su fiabilidad en producción.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks ni evaluación publicada, no se puede estimar la tasa de errores.
- Sesgos: no documentados; al no conocerse la composición del dataset de entrenamiento, no es posible evaluar sesgos de género, raza u otros.
- Licencia: Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo base, conviene verificar la licencia del modelo original (Leptos-ai/Aurelis-decide), que también se declara Apache 2.0 en los metadatos.
- Cuantizaciones estáticas sin imatrix: el autor advierte que las cuantizaciones ponderadas/imatrix no están disponibles, lo que puede afectar a la calidad de las variantes de baja precisión (Q2_K, Q3_K).
- Fecha de creación futura en los metadatos (2026-10-18): conviene verificar la vigencia y el estado real del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Aurelis-2B-GGUF
- Modelo base: https://huggingface.co/Leptos-ai/Aurelis-decide
- Página de resumen del cuantizador: https://hf.tst.eu/model#Aurelis-2B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
