# mradermacher/Liberation-Qwen3.5-9B-i1-GGUF

## Resumen

Liberation-Qwen3.5-9B-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo TeskesLab/Liberation-Qwen3.5-9B, publicada por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una distribución de pesos comprimidos pensada para inferencia local eficiente con llama.cpp y herramientas compatibles. El modelo base tiene 9.197.093.888 parámetros (aproximadamente 9,2 mil millones), lo que lo sitúa en la gama media de modelos densos para ejecución en hardware de consumo.

La relevancia de esta ficha radica en que permite evaluar rápidamente qué se puede esperar de una cuantización GGUF de un modelo de 9B con etiquetas de conversación y compatibilidad con endpoints. La información disponible es escasa: la model card del autor solo enumera los tipos de cuantización generados y remite al repositorio del modelo original. No se han publicado datos sobre arquitectura interna, dataset de entrenamiento, licencia ni idiomas soportados en la información proporcionada.

El repositorio ocupa 38,3 GB y contiene 24 variantes de cuantización, desde IQ1_S hasta Q6_K, generadas con método imatrix (importance matrix). Esto lo convierte en una opción práctica para desplegar el modelo en distintos niveles de VRAM, aunque la falta de documentación sobre el modelo base limita la evaluación rigurosa de sus capacidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B, detalles no publicados en la informacion disponible) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no aplica (modelo denso, no MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base TeskesLab/Liberation-Qwen3.5-9B en los datos proporcionados. Por el nombre y el tamaño (9,2B parámetros), se infiere que deriva de la familia Qwen3.5, pero no se confirma si emplea atención estándar, atención lineal u otra variante. Tampoco se conocen el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: mradermacher ha generado las variantes GGUF con cuantización ponderada mediante imatrix (importance matrix), una técnica que asigna precisión de forma no uniforme según la importancia de cada tensor, mejorando la calidad frente a cuantizaciones uniformes del mismo tamaño. El repositorio incluye 24 variantes que cubren desde IQ1_S (la más agresiva) hasta Q6_K (la de mayor fidelidad), lo que permite ajustar el equilibrio entre tamaño y calidad.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" en el repositorio indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con el formato de endpoints de Hugging Face.
- Razonamiento y código: no confirmado en la información disponible; depende de las capacidades heredadas del modelo base Qwen3.5-9B, que no se detallan.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: usar la cuantización Q4_K_M o IQ4_XS para ejecutar el modelo en una GPU de consumo con 8-12 GB de VRAM, aprovechando el formato GGUF con llama.cpp u Ollama para prototipos de chat.
- Servicio de conversación en CPU: las variantes IQ2_M o Q2_K permiten ejecutar el modelo en servidores sin GPU, con latencia mayor pero sin coste de acelerador, adecuado para entornos de prueba o demostraciones internas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir empíricamente la degradación de calidad entre IQ1_S y Q6_K en tareas concretas antes de fijar una versión para producción.
- Integración en pipelines de generación aumentada (RAG): servir el modelo con un endpoint compatible y conectar un recuperador documental para asistentes de documentación técnica, siempre que se valide la ventana de contexto del modelo base.
- Fine-tuning ligero sobre GGUF: usar las variantes de mayor precisión (Q6_K, Q5_K_M) como referencia para comparar contra adaptadores LoRA entrenados sobre el modelo base en safetensors.
- Chatbot de soporte interno: desplegar la variante Q4_K_S en una instancia con GPU modesta para responder consultas de empleados sobre políticas internas, con logs y revisión humana dado el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 9,2B parámetros):
  - IQ1_S / IQ2_XXS: aproximadamente 2,5-3,5 GB.
  - Q2_K / IQ2_M: aproximadamente 3,5-4,5 GB.
  - Q3_K_M / IQ3_M: aproximadamente 4,5-5,5 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 5,5-6,5 GB.
  - Q5_K_M: aproximadamente 6,5-7,5 GB.
  - Q6_K: aproximadamente 7,5-8,5 GB.
  - Estas cifras son estimaciones basadas en el tamaño típico de cada cuantización para 9,2B parámetros; no están confirmadas en la información proporcionada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para las variantes de mayor precisión y mayor throughput.
- Cabe en GPU de consumo: sí, las variantes Q4_K_M e inferiores caben en GPUs con 8 GB o más; las variantes Q5 y Q6 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con endpoints GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habría que convertir a safetensors para esos motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Liberation-Qwen3.5-9B-i1-GGUF (este) | 9,2B | no disponible | no disponible | GGUF (24 variantes) | Hugging Face |
| Qwen3-8B (referencia de familia) | ~8B | no disponible en esta ficha | no disponible | safetensors, GGUF | Hugging Face |
| Llama 3.1 8B | 8B | 128K (segun documentacion publica del modelo) | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, Ollama |
| Mistral 7B v0.3 | 7,2B | 32K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparación con Qwen3-8B es la más directa por familia, pero no se dispone de datos de benchmarks del modelo Liberation para establecer diferencias de rendimiento. Frente a Llama 3.1 8B y Mistral 7B, la ventaja de este repositorio es la amplitud de cuantizaciones disponibles; la desventaja es la ausencia de documentación sobre licencia y contexto, que sí están publicadas en los modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser una cuantización de un modelo base sin model card detallada, no se puede evaluar el filtrado de sesgos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 9B; sin benchmarks ni evaluación publicada, no se puede cuantificar. En producción se recomienda verificación humana en dominios sensibles.
- Limitaciones de contexto e idioma: se desconocen la ventana de contexto y los idiomas soportados; no se debe asumir soporte multilingüe sin validación empírica.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada. Antes de uso comercial, es imprescindible consultar la licencia del modelo base TeskesLab/Liberation-Qwen3.5-9B y la del repositorio de cuantizaciones.
- Caveat de producción: las cuantizaciones de baja precisión (IQ1_S, IQ2_XXS) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior y validar con un conjunto de evaluación propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; conviene tratar la calidad de las cuantizaciones como no verificada por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Liberation-Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Qwen3.5-9B
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
- Ejemplo de cuantizaciones del autor (Qwen3-30B-A3B-abliterated): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Directorio de modelos del autor en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
