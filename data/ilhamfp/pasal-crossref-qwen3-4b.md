# ilhamfp/Pasal-CrossRef-Qwen3-4B

## Resumen

Pasal-CrossRef-Qwen3-4B es un modelo de 4.022 millones de parámetros (4B) desarrollado por el usuario ilhamfp para el proyecto Pasal.id, una plataforma de acceso a legislación indonesia. Se trata de un ajuste fino supervisado (SFT) más DPO sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, especializado en una tarea muy concreta: leer textos legales indonesios y extraer todas las referencias cruzadas entre normas, incluyendo si cada referencia cita, modifica o deroga otra ley, junto con la cita textual de prueba.

El problema que resuelve es tangible: las reglas basadas en expresiones regulares fallan en más de la mitad de los objetivos válidos dentro de un catálogo de 226.798 regulaciones públicas, generan 165 enlaces internos rotos por cada 1.000 artículos y no detectan ningún enlace de derogación o modificación. Este modelo pasa de un 28,8% a un 85,2% de coincidencia exacta de artículo completo en leyes no vistas de 2026, con cero enlaces internos rotos.

La relevancia actual radica en su eficiencia: se entrenó en 55 minutos con una sola GPU H200 y ofrece un coste de 0,07 dólares por 1.000 artículos a 18 artículos por segundo en vLLM. Supera en precisión a modelos abiertos de 6 a 8 veces más tamaño en esta tarea específica, lo que lo convierte en un caso de estudio de especialización mediante ajuste fino frente a la escalada de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max_length=4096) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA en dos etapas. La primera etapa es un SFT con rango r=64, alpha=128, 2 épocas, learning rate 1.0e-4, scheduler coseno y max_length=4096 con empaquetado de secuencias. La segunda etapa es un DPO con sesgo cero (Zero-Skew DPO) de rango r=32, alpha=64, beta=0.1, loss_type sigmoid, 1 época y learning rate 4.0e-6. Ambos adaptadores se fusionan en pesos BF16.

El conjunto de entrenamiento (ilhamfp/PasalCrossRef-Train-ID) contiene 5.455 filas de SFT (train_v3_5k.jsonl) y 690 pares DPO balanceados 1:1, y utiliza exclusivamente leyes hasta 2024. La procedencia es destacable por su ausencia de circularidad: las anotaciones se generaron con tres familias independientes de pesos abiertos no-Qwen (Mistral-Small-3.2-24B, Gemma-4-26B-A4B y gpt-oss-20b) más compuertas deterministas de evidencia textual y reglas estatutarias, sin intervención de Gemini 4 Neon. El entrenamiento completo se ejecutó en un único trabajo de 54,7 minutos en una GPU H200 mediante la infraestructura Halo 1.3.0 y Hugging Face Jobs.

## Capacidades

- Extracción de referencias cruzadas legales: identifica cada referencia a otra norma en un texto legal, distinguiendo entre cita, modificación y derogación.
- Salida estructurada: genera JSON guiado con la referencia, la relación y la cita textual de prueba.
- Generación de texto conversacional en indonesio e inglés.
- Soporte de tool calling: las pruebas generales de herramientas alcanzan un 100% de acierto en los controles generales y frescos.
- Razonamiento multi-paso: capacidad de seguir instrucciones complejas (66,7% en el control de instrucciones generales).
- Conocimiento general: 85,0% en el control de conocimiento general.
- Matemáticas: 66,7% en modo estricto y 71,7% en modo extraído.
- Capacidad de operar sin conexión (offline) para procesar grandes volúmenes de documentos.

## Casos de uso

- Extracción masiva de referencias en repositorios legislativos: procesar los 226.798 reglamentos del catálogo de Pasal.id para construir un grafo de citas, modificaciones y derogaciones entre normas, con un coste estimado de 0,07 dólares por 1.000 artículos y cero enlaces internos rotos.
- Actualización de bases de datos legales: detectar automáticamente cuándo una ley nueva deroga o modifica artículos de leyes anteriores, algo que las expresiones regulares no detectan en absoluto.
- Verificación de citas en escritos jurídicos: comprobar que las referencias a normas en un documento legal son correctas y que la cita textual coincide con el texto original.
- Construcción de asistentes legales especializados: integrar el modelo en un pipeline de atención al ciudadano que responda consultas citando la norma exacta y el artículo concreto.
- Auditoría de cumplimiento normativo: revisar contratos o políticas internas para identificar qué regulaciones indonesias aplican y si han sido modificadas o derogadas.
- Procesamiento por lotes en infraestructura propia: desplegar en vLLM sobre una GPU H200 para procesar 18 artículos por segundo sin depender de APIs externas, útil para organismos públicos con requisitos de soberanía de datos.
- Investigación académica sobre extracción de información legal: utilizar el modelo como línea base especializada para tareas de relación entre normas en otros idiomas o jurisdicciones.

## Benchmarks y rendimiento

Evaluación sobre 487 artículos no vistos de 2026 (334 de test, 105 de reserva y 48 de PDF en vivo de Firecrawl), con 3 semillas (42/43/44), BF16, temperature=0.2, top_p=0.95, top_k=64 y max_new_tokens=2048:

| Sistema | Test EM (n=334) | Test F1 | Combined 487 EM | False Self (487) |
|---|---:|---:|---:|---:|
| Pasal.id prod extract_citations.py | 16,17% | 0,88% | 17,66% | 0 |
| Pasal.id prod crossref.ts | 21,86% | 13,17% | 23,41% | 91 |
| Qwen3-4B sin ajustar (zero-shot) | 28,84% | 46,43% | 30,05% | 87 |
| GPT-OSS-20B (5× mayor) | 45,81% | 37,63% | 47,64% | 2 |
| Qwen3-32B (8× mayor) | 52,69% | 68,63% | 54,21% | 49 |
| Mistral-Small-3.2-24B (6× mayor) | 67,37% | 78,73% | 69,20% | 61 |
| Gemma-4-26B-A4B (6,5× mayor) | 72,16% | 80,89% | 74,74% | 17 |
| upgraded_regex_v3 | 72,46% | 84,96% | 73,51% | 0 |
| Halo Stage-1 SFT | 83,63% | 90,19% | 85,69% | 0 |
| Pasal-CrossRef-Qwen3-4B (SFT + DPO) | 85,23% | 92,06% | 86,79% | 0 |

Intervalos de confianza bootstrap al 95% por familia de leyes (301 familias, B=5.000): frente a Qwen3-4B base, +56,39 pp [+51,06, +61,49]; frente a Stage-1 SFT, +1,60 pp [+0,40, +3,04] con p=0,0034; frente a Qwen3-32B, +32,53 pp [+27,01, +37,95]; frente a Gemma-4-26B, +13,07 pp [+8,80, +17,44]; frente a upgraded_regex_v3, +12,77 pp [+8,28, +17,37].

En la repetición offline sobre 226.798 obras del catálogo, el modelo produce 2.667,7 enlaces válidos por cada 1.000 artículos, con 0,0 enlaces internos falsos por 1.000 y un coste de 0,0694 dólares por 1.000 artículos a 18,01 artículos por segundo en vLLM sobre una H200.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 16 GB para comodidad.
- GPU recomendadas: H200 para el rendimiento medido (18,01 artículos por segundo); A100 80 GB o H100 como alternativas equivalentes en producción.
- GPU de consumo: el modelo de 4B en BF16 puede caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB); en cuantización de 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se han publicado mediciones para esas configuraciones.
- Opciones de despliegue: vLLM (medido en la evaluación), transformers con text-generation-inference, y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repositorio).
- Latencia y throughput: 18,01 artículos por segundo en vLLM sobre 1× H200; 3 segundos por artículo en la configuración de evaluación con transformers.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test EM (n=334) | Enlaces falsos (487) | Licencia |
|---|---:|---|---:|---:|---|
| Pasal-CrossRef-Qwen3-4B | 4B | no disponible | 85,23% | 0 | Apache-2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 28,84% | 87 | Apache-2.0 |
| Qwen3-32B | 32B | no disponible | 52,69% | 49 | Apache-2.0 |
| Gemma-4-26B-A4B | 26B (4B activos) | no disponible | 72,16% | 17 | no disponible |
| Mistral-Small-3.2-24B | 24B | no disponible | 67,37% | 61 | no disponible |

La comparación muestra que el ajuste fino especializado permite a un modelo de 4B superar a modelos de 24-32B en esta tarea concreta, con la ventaja adicional de cero enlaces internos falsos y un coste de inferencia mucho menor.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para extracción de referencias cruzadas en legislación indonesia; su rendimiento en otras tareas legales o en otros idiomas no está evaluado.
- Cobertura temporal: el entrenamiento usa leyes hasta 2024; aunque se evaluó en leyes de 2026 con buenos resultados, cambios en la estructura o terminología legislativa futura podrían degradar el rendimiento.
- Idiomas: solo indonesio e inglés; no se ha evaluado su comportamiento en castellano ni en otras lenguas.
- Riesgo de alucinación: aunque el modelo produce citas textuales de prueba, no se han publicado métricas específicas de fidelidad de las citas en todos los casos; se recomienda validación determinista en producción.
- Sesgos: no se han publicado análisis de sesgos; al estar entrenado con datos generados por modelos de terceros (Mistral, Gemma, gpt-oss), podría heredar sesgos de esos sistemas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que conviene revisar.
- Contexto: la longitud máxima de contexto del modelo base no se especifica en la información disponible; el entrenamiento usó 4.096 tokens, lo que puede limitar artículos legales muy largos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay un ecosistema de usuarios que haya validado el modelo de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-CrossRef-Qwen3-4B
- Demo interactiva: https://huggingface.co/spaces/ilhamfp/PasalCrossRef
- Dataset de entrenamiento: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Train-ID
- Benchmark de 2026: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Bench-2026
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Plataforma Pasal.id: https://pasal.id
