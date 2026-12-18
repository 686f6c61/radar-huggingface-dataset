# mkd-ai/Keural-Cortex-8B-v1.0

## Resumen

Keural Cortex 8B v1.0 es un modelo de generacion de texto de 8.190.735.360 parametros desarrollado por mkd-ai, orientado a tareas conversacionales y de generacion en coreano e ingles. Se trata de un transformer decoder-only con 36 capas, tamano oculto de 4.096 y un vocabulario de 151.936 tokens, derivado de Qwen3-8B-Base y publicado bajo licencia Apache-2.0.

El modelo se distribuye en formato BF16 SafeTensors con un tamano de repositorio de aproximadamente 16,4 GB, lo que lo situa en la categoria de modelos de 8B que requieren al menos una GPU de gama alta para inferencia en precision completa. Su relevancia radica en ser un ajuste especifico para el par de idiomas coreano-ingles con soporte nativo en transformers y compatibilidad con text-generation-inference y endpoints, lo que facilita su despliegue en infraestructura estandar.

La model card es escasa: no detalla el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks, por lo que las evaluaciones de rendimiento deben considerarse no disponibles en la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en BF16; cuantizaciones derivadas como GGUF o AWQ no estan documentadas) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (BF16) |
| Capas / tamano oculto | 36 / 4.096 |
| Tamano de vocabulario | 151.936 |
| Tamano del repositorio | ~16,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con 36 capas y dimension oculta de 4.096, con un vocabulario de 151.936 tokens. Esta configuracion es coherente con un modelo de ~8B parametros en precision BF16. La model card indica explicitamente que el modelo esta basado en Qwen3-8B-Base, lo que implica que hereda la arquitectura y el tokenizador de la familia Qwen3, aunque no se documentan los detalles del proceso de ajuste posterior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica referencia al proceso de desarrollo es el agradecimiento a Busan Metropolitan City y a la Busan IT Industry Promotion Agency (BIPA) por el soporte de computacion en la nube (GPU) dentro del programa 2026 Busan High-Performance Computing Support Program.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo: capacidades heredadas de la base Qwen3-8B-Base, aunque no se documentan evaluaciones especificas.
- Soporte multilingue limitado al par ingles-coreano segun los metadatos de la model card.
- Compatibilidad con text-generation-inference y endpoints, lo que permite su uso en APIs de inferencia estandar.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta longitud de contexto soportada, por lo que no es posible confirmar capacidades de contexto largo.

## Casos de uso

- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno en ambos idiomas, aprovechando su vocabulario de 151.936 tokens disenado para cubrir coreano con eficiencia. Es adecuado para empresas que operan en el mercado coreano y necesitan atencion bilingue.
- Generacion de contenido editorial en coreano: redaccion de articulos, resumenes y descripciones de producto en coreano con calidad nativa, dado que el modelo esta ajustado especificamente para este idioma.
- Traduccion asistida ingles-coreano: el modelo puede utilizarse como base para pipelines de traduccion automatica o post-edicion, aunque sin benchmarks publicados conviene validar la calidad en el dominio concreto.
- Chatbots de soporte tecnico bilingues: integracion via vLLM o text-generation-inference para servir respuestas en tiempo real a usuarios coreanos e internacionales.
- Generacion de codigo con comentarios en coreano: util para equipos de desarrollo coreanos que documentan en su idioma, aprovechando las capacidades de codigo heredadas de Qwen3-8B-Base.
- Prototipado de asistentes conversacionales: gracias a su compatibilidad con transformers y endpoints, sirve para experimentar rapidamente con aplicaciones conversacionales antes de escalar a modelos mayores.
- Fine-tuning especifico de dominio: al estar bajo Apache-2.0 y basado en Qwen3-8B-Base, puede ajustarse para tareas verticales (legal, medico, e-commerce) en coreano con coste de computo moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 24 GB de VRAM para contexto moderado.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 9-10 GB; con cuantizacion a 4 bits: aproximadamente 5-6 GB (estimaciones derivadas del tamano de pesos, no documentadas por el autor).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con contexto moderado, o en GPUs de 12-16 GB si se aplica cuantizacion.
- Opciones de despliegue: vLLM (comando documentado en la model card: `vllm serve mkd-ai/Keural-Cortex-8B-v1.0`), text-generation-inference, transformers, y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no documentadas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keural Cortex 8B v1.0 | 8,19B | no disponible | en, ko | Apache-2.0 | Hugging Face (mkd-ai) |
| Qwen3-8B-Base | ~8B | no disponible en esta ficha | multilingue | Apache-2.0 | Hugging Face (Qwen) |
| Llama 3.1 8B | 8,03B | 128K | multilingue | Llama 3.1 Community License | Hugging Face (Meta) |
| Mistral 7B v0.3 | 7,24B | 32K | en (principalmente) | Apache-2.0 | Hugging Face (Mistral AI) |

Keural Cortex 8B v1.0 se posiciona como un ajuste de Qwen3-8B-Base especializado en coreano-ingles, con licencia permisiva Apache-2.0. Frente a Llama 3.1 8B, ofrece una licencia mas permisiva pero carece de documentacion sobre contexto y benchmarks. Frente a Mistral 7B v0.3, anade soporte nativo de coreano. La comparativa de rendimiento no puede establecerse por ausencia de datos publicados.

## Limitaciones y advertencias

- La model card advierte explicitamente de que las salidas pueden ser inexactas y que debe verificarse la informacion importante.
- No se publican benchmarks, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas es desconocido.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones que requieran ventanas largas.
- El soporte multilingue se limita a ingles y coreano segun los metadatos; no hay evidencia de capacidades en castellano u otros idiomas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.
- Al estar basado en Qwen3-8B-Base, hereda los sesgos y limitaciones de la base, aunque no se detallan en la model card.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse los avisos de atribucion de Qwen3-8B-Base y del propio modelo.
- El modelo tiene muy pocas descargas (29) y ningun like en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion comunitaria.
- No se documenta el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar riesgos de contaminacion o sesgos especificos.

## Enlaces

- Hugging Face: https://huggingface.co/mkd-ai/Keural-Cortex-8B-v1.0
- Modelo base (Qwen3-8B-Base): no se proporciona enlace directo en la model card; referencia implicita a la familia Qwen3 de Qwen en Hugging Face.
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
