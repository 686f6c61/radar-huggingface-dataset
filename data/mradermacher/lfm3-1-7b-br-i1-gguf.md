# mradermacher/LFM3-1.7B-BR-i1-GGUF

## Resumen

LFM3-1.7B-BR-i1-GGUF es una colección de cuantizaciones GGUF (generadas con matrices de importancia, "imatrix") del modelo fabriciocarraro/LFM3-1.7B-BR, un ajuste fino del modelo LiquidAI LFM3 de 1.700 millones de parámetros orientado al portugués de Brasil. El trabajo de cuantización lo realiza mradermacher, un publicador habitual de versiones GGUF de modelos open source, y su objetivo es hacer que el modelo sea desplegable en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia LFM3 ("Liquid Foundation Model 3") de Liquid AI, diseñada para entornos de borde (edge) y con capacidades declaradas de tool calling y razonamiento. El ajuste fino de fabriciocarraro lo especializa para portugués brasileño, manteniendo el inglés como idioma secundario. Con 1.728.801.600 parámetros reales según los pesos en safetensors, es un modelo pequeño que prioriza eficiencia sobre capacidad bruta.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 1,7B especializado en pt-BR en CPU o GPU modesta, con cuantizaciones que van desde ~0,6 GB (IQ1_S) hasta ~1,5 GB (Q6_K), lo que permite desplegarlo en portátiles, mini-PC y dispositivos de borde sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas variantes i1 con imatrix) |
| Idiomas soportados | pt (portugués, con foco en pt-BR), en (inglés) |
| Licencia | lfm1.0 (Liquid Foundation Model License 1.0) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en formato Hugging Face/safetensors |
| Tamano del repo | 21,3 GB (incluye todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de LFM3-1.7B de Liquid AI, una familia de modelos orientada a despliegue en borde. La model card del repositorio de cuantización no detalla la arquitectura interna (tipo de atención, número de capas, dimensión oculta) ni los datos de entrenamiento del ajuste fino. Los tags indican soporte de tool calling, razonamiento y código personalizado (`custom_code`), lo que sugiere que el modelo base incorpora plantillas o módulos específicos para function calling.

El proceso de cuantización aplicado por mradermacher utiliza matrices de importancia (imatrix) ponderadas, una técnica que estima la relevancia de cada peso para preservar la calidad en tasas de compresión agresivas. Se ofrecen tanto cuantizaciones estáticas (en el repositorio hermano LFM3-1.7B-BR-GGUF) como estas variantes i1 con imatrix, que según el autor suelen ofrecer mejor calidad que las estáticas de tamaño comparable. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués brasileño e inglés.
- Razonamiento (tag `reasoning` declarado por el autor del modelo base).
- Tool calling / function calling (tag `tool-calling`).
- Soporte de código personalizado (`custom_code`), lo que implica que requiere `trust_remote_code` o módulos específicos al cargar el modelo base en transformers.
- Capacidades multilingües limitadas a pt y en según los metadatos.
- Orientado a despliegue en borde (tag `edge`).
- No se declaran capacidades de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- Asistentes conversacionales en portugués brasileño para atención al cliente: el modelo puede gestionar diálogos multi-turno en pt-BR con un footprint de memoria inferior a 1,5 GB en cuantización Q4_K_M, adecuado para desplegar en servidores modestos o incluso en el dispositivo del usuario.
- Automatización de tareas con tool calling en aplicaciones locales: gracias a su soporte de function calling, puede integrarse en agentes que invoquen APIs o funciones del sistema en entornos de escritorio o IoT, donde el tamaño reducido es crítico.
- Procesamiento de texto en dispositivos de borde (edge computing): con cuantizaciones de 0,6-1,2 GB, cabe en mini-PC, Raspberry Pi de gama alta o portátiles sin GPU dedicada, permitiendo inferencia offline en portugués.
- Generación de borradores y resúmenes en portugués: útil para redactar correos, resúmenes de documentos o respuestas en aplicaciones de productividad para usuarios brasileños, con latencia baja en CPU.
- Prototipado rápido de aplicaciones de IA en portugués: investigadores y desarrolladores pueden probar pipelines completos con llama.cpp u Ollama sin necesidad de GPUs de datacenter, acelerando la iteración.
- Filtrado y clasificación de texto en pt-BR: el modelo puede emplearse para tareas de moderación, etiquetado o extracción de información en flujos de datos en portugués, ejecutándose en paralelo en varias instancias por su bajo consumo de memoria.
- Educación y experimentación: sirve como modelo de referencia para estudiar el comportamiento de la familia LFM3 en un idioma específico y comparar el efecto de distintas cuantizaciones imatrix en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,6-0,8 GB para cuantizaciones IQ1/IQ2; 1,0-1,2 GB para IQ3/Q4; 1,3-1,5 GB para Q5/Q6. Hay que añadir memoria para el contexto KV cache, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones más pequeñas; una RTX 3060/4060 o superior ofrece margen para contexto largo y mayor throughput. Para despliegue en servidor, A100/H100 no son necesarias dado el tamaño del modelo, pero permitirían alta concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, etc.), y también en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (p. ej. llama-cpp-python). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI en algunas plataformas.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño de 1,7B, en CPU moderna se espera una generación de varios tokens por segundo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-BR (este, cuantizado) | 1,73B | no disponible | lfm1.0 | GGUF en HF | Especializado en pt-BR, tool calling |
| LFM3-1.7B (base, Liquid AI) | 1,7B | no disponible | lfm1.0 | HF | Modelo original sin especialización pt-BR |
| Qwen2.5-1.5B | 1,5B | 32K (típico en la familia) | Apache 2.0 | HF, GGUF | Multilingüe amplio; datos de contexto no verificados aquí |
| Gemma 2 2B | 2B | 8K (típico) | Gemma license | HF, GGUF | Multilingüe; licencia con restricciones de uso |

Nota: los datos de contexto y licencia de los modelos comparativos son orientativos y no provienen de la información proporcionada en esta ficha; verifíquense en sus respectivas model cards. No se dispone de benchmarks comparativos publicados para este modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste fino sobre datos de portugués brasileño, puede reflejar sesgos culturales y lingüísticos de ese corpus.
- Riesgo de alucinación: inherente a los modelos de 1,7B; la capacidad de razonamiento y precisión factual es limitada en comparación con modelos de mayor tamaño.
- Limitaciones de contexto e idioma: solo se declaran pt y en; el rendimiento fuera de portugués brasileño puede degradarse. La longitud de contexto no está especificada, lo que dificulta planificar casos de uso con documentos largos.
- Restricciones de licencia: la licencia lfm1.0 (Liquid Foundation Model License) es "other" y puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en producción.
- Caveats para producción: las cuantizaciones IQ1/IQ2 degradan notablemente la calidad (el propio autor las describe como "for the desperate"); para producción se recomienda Q4_K_M o superior. Además, el modelo base requiere `custom_code`, lo que implica confiar en código remoto al cargarlo en transformers.
- El repositorio de cuantización no incluye información sobre el proceso de entrenamiento del ajuste fino, por lo que no se puede evaluar la calidad de los datos utilizados.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/LFM3-1.7B-BR-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/LFM3-1.7B-BR-GGUF
- Modelo base: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Página de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-BR-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de cuantizaciones: https://www.nethype.de/
