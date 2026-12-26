# mangaba-ai/Mangaba-Qwen3.6-27B-GGUF

## Resumen

Mangaba-Qwen3.6-27B-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.6-27B, publicada por Mangaba AI (Brasil) y orientada a la inferencia local con llama.cpp, LM Studio, Ollama o el denominado Mangaba Gateway. El repositorio incluye una cuantización derivada del trabajo del equipo Unsloth, con atribución mantenida, y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

El modelo cuenta con 26.895.998.464 parámetros según los metadatos del Hub y un tamaño de repositorio de 17,6 GB, lo que indica cuantizaciones de precisión reducida (el repositorio aloja varias variantes GGUF). Está etiquetado para generación de texto conversacional en portugués (con variante pt-br) e inglés, y su foco declarado es el despliegue on-premise para empresas brasileñas.

Su relevancia reside en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantización GGUF, con integración directa en el ecosistema llama.cpp y Ollama. La información pública disponible sobre arquitectura, datos de entrenamiento y benchmarks del modelo base es limitada en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.6-27B; arquitectura no detallada en la información disponible) |
| Parametros totales | 26.895.998.464 (26,9 B) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no detalladas; el repositorio ocupa 17,6 GB) |
| Idiomas soportados | Portugués (pt, pt-br) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Qwen/Qwen3.6-27B en la información proporcionada: no se especifica si emplea transformer denso, mezcla de expertos (MoE), arquitectura híbrida o mecanismos de atención lineal. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

El único dato técnico relevante del proceso de producción es que se trata de una cuantización GGUF derivada del trabajo del equipo Unsloth, con atribución mantenida, y que la model card menciona el uso de imatrix (etiqueta del repositorio), lo que sugiere cuantización con matrices de importancia para preservar calidad en precisión reducida. Mangaba AI aporta el branding, la curaduría y la publicación del repositorio, no el entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en portugués (pt-br) e inglés.
- Inferencia local en CPU y Apple Silicon mediante llama.cpp, LM Studio, Ollama o Mangaba Gateway.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidad de razonamiento, código, matemáticas, tool calling o agentes: no documentada en la información disponible.
- Capacidades multimodales (visión, audio): no documentadas.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información proporcionada.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo está etiquetado para generación conversacional en pt-br, y su despliegue on-premise permite gestionar conversaciones de soporte con datos que no salen de la infraestructura de la empresa.
- Procesamiento de documentos internos en entornos regulados: al ejecutarse con llama.cpp en servidores propios, permite resumir y consultar documentación sensible sin enviar datos a APIs externas.
- Asistentes de escritorio y herramientas para desarrolladores en macOS: la cuantización GGUF funciona en Apple Silicon vía llama.cpp o LM Studio, lo que posibilita uso local sin GPU dedicada.
- Sustitución de API cloud por inferencia local en pymes brasileñas: el modelo base de 27B cuantizado cabe en estaciones de trabajo con GPU de consumo, reduciendo costes recurrentes de API.
- Prototipado rápido con línea de comandos: la model card documenta `llama-cli -hf mangaba-ai/Mangaba-Qwen3.6-27B-GGUF`, lo que permite pruebas inmediatas sin descargar manualmente los pesos.
- Pipelines de generación de texto bilingües pt/en: clasificación de contenido, redacción de borradores y traducción asistida entre portugués e inglés dentro de aplicaciones internas.
- Base para fine-tuning o adaptación posterior: al estar bajo Apache 2.0, el modelo puede servir de punto de partida para ajustes específicos de dominio en portugués.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas, ni tampoco métricas de perplejidad por cuantización.

## Requisitos de hardware

- VRAM estimada: un modelo de 26,9 B parámetros en GGUF cuantizado a 4 bits requiere aproximadamente 15-17 GB de memoria; en cuantizaciones de 8 bits sube a unos 28-30 GB; en fp16, unos 54 GB. El repositorio completo ocupa 17,6 GB, lo que sugiere variantes de 4-5 bits.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar cuantizaciones de 4-5 bits con contexto moderado; A100 40/80 GB, H100 o RTX A6000 para mayor contexto y precisión. En 8 bits se recomienda al menos 32 GB de VRAM.
- Hardware de consumo: sí cabe en GPU de consumo de gama alta, principalmente RTX 4090/3090 (24 GB) en cuantizaciones de 4 bits; en GPU de 12-16 GB sería necesario recurrir a offload parcial a RAM.
- CPU y Apple Silicon: uso recomendado explícito en la model card; en Apple Silicon con 32 GB de memoria unificada o más, la ejecución es viable vía llama.cpp.
- Opciones de despliegue: llama.cpp (documentado), LM Studio, Ollama, Mangaba Gateway; compatible con endpoints del Hub. vLLM y TGI no se mencionan para GGUF en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Qwen3.6-27B-GGUF | 26,9 B | no disponible | GGUF | Apache 2.0 | Hugging Face (mangaba-ai) |
| Qwen/Qwen3.6-27B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Otras cuantizaciones GGUF de Qwen3.6-27B (p. ej. Unsloth) | 26,9 B (heredados) | no disponible | GGUF | Apache 2.0 | no disponible |

La comparativa se limita a estas referencias porque la información proporcionada no incluye otros modelos comparables con datos de rendimiento. La cuantización de Mangaba se distingue principalmente por su curaduría y soporte enfocado a portugués de Brasil y al ecosistema Mangaba.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser una cuantización de un modelo base sin datos de evaluación publicados, no se puede descartar sesgo heredado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks que permitan cuantificarlo.
- Limitaciones de contexto o idioma: el etiquetado oficial cubre portugués e inglés; el comportamiento en otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la propiedad intelectual del branding y del card corresponde a Mangaba AI, mientras que los pesos base pertenecen a los autores de Qwen.
- Caveats de producción: la model card indica que Mangaba AI está en proceso de constitución (hasta la apertura del CNPJ la titularidad está a nombre del fundador, Dheiver Santos), lo que puede afectar a garantías y soporte formal.
- Cuantización: la pérdida de calidad respecto al modelo base depende de la variante GGUF elegida y no está cuantificada en la información disponible.
- Contexto: al no especificarse la longitud de contexto soportada, el despliegue en producción debe validar los límites reales antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Colección de modelos GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Sitio web: https://www.mangaba.ia.br
- Página del autor en Hugging Face: https://huggingface.co/mangaba-ai
