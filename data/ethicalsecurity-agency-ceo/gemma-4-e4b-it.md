# EthicalSecurity-Agency-ceo/gemma-4-E4B-it

## Resumen

Gemma 4 E4B IT es la variante instruction-tuned del modelo E4B de la familia Gemma 4 de Google DeepMind, publicada en el Hub bajo el identificador EthicalSecurity-Agency-ceo/gemma-4-E4B-it como fine-tuning del checkpoint google/gemma-4-E4B. Se trata de un modelo multimodal any-to-any que acepta texto, imagen y audio como entrada y genera texto, con una ventana de contexto de 128 000 tokens y soporte declarado de más de 140 idiomas.

El modelo pertenece a la gama pequeña de Gemma 4, diseñada para ejecución local en portátiles y dispositivos móviles. Incorpora Per-Layer Embeddings (PLE) para maximizar la eficiencia paramétrica: declara 4,5B de parámetros efectivos y unos 8B incluyendo las tablas de embeddings, lo que coincide con los 7 996 156 490 parámetros registrados en los metadatos del Hub. Emplea una atención híbrida que intercala ventanas deslizantes locales de 512 tokens con capas de atención global, más codificadores dedicados de visión (~150M) y audio (~300M).

Su relevancia actual radica en combinar razonamiento configurable, capacidades agénticas con function calling nativo y multimodalidad completa en un tamaño desplegable en hardware de consumo, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido (atención local de ventana deslizante + atención global), con Per-Layer Embeddings (PLE) y codificadores separados de visión y audio |
| Parametros totales | 7 996 156 490 (metadatos del Hub); 4,5B efectivos / ~8B con embeddings según la model card |
| Parametros activos | No aplica (variante densa; el MoE de la familia es 26B A4B) |
| Longitud de contexto | 128 000 tokens |
| Tipos de cuantizacion | No disponible (no se detallan en la información proporcionada) |
| Idiomas soportados | Más de 140 idiomas (según la model card de la familia Gemma 4) |
| Licencia | Apache 2.0 (con enlace a la licencia específica de Gemma 4) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atención híbrida: las capas alternan atención local con ventana deslizante de 512 tokens y atención global completa, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El modelo tiene 42 capas y un vocabulario de 262 000 tokens. Los modelos E2B y E4B incorporan Per-Layer Embeddings (PLE): cada capa del decoder dispone de su propia tabla de embeddings por token, de gran tamaño pero usada solo para búsquedas rápidas, lo que explica la diferencia entre parámetros efectivos y totales.

La multimodalidad se resuelve con codificadores dedicados: uno de visión de ~150M de parámetros con soporte de relación de aspecto y resolución variable, y uno de audio de ~300M. El modelo acepta texto, imagen y audio y produce texto. La model card menciona modos de razonamiento configurables (etiquetas think) y soporte nativo del rol system en las conversaciones. No se proporcionan en la información disponible detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO para este checkpoint concreto. El identificador del repositorio indica un fine-tuning sobre google/gemma-4-E4B, pero no se documentan los datos ni el procedimiento de ese ajuste.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variable.
- Comprensión de audio de forma nativa (el modelo E4B incluye codificador de audio de ~300M).
- Generación de código y matemáticas, con mejoras declaradas en benchmarks de programación respecto a generaciones anteriores.
- Function calling y tool calling nativos, orientados a flujos agénticos autónomos.
- Razonamiento multi-paso y soporte de agentes.
- Multilingüismo en más de 140 idiomas.
- Soporte nativo del rol system para conversaciones estructuradas.
- Ventana de contexto de 128 000 tokens para tareas de contexto largo.

## Casos de uso

- Asistente multimodal en dispositivo: el modelo puede recibir una foto o un clip de audio junto con una pregunta de texto y responder en local en un portátil, gracias a sus 4,5B de parámetros efectivos y a los codificadores de visión y audio integrados.
- Atención al cliente automatizada: con 128 000 tokens de contexto y soporte nativo del rol system, puede mantener conversaciones multi-turno largas con instrucciones persistentes de política comercial y recuperar información de historiales extensos.
- Agentes autónomos con herramientas: el function calling nativo permite conectar el modelo a APIs externas (calendario, bases de datos, shell) y encadenar varios pasos de razonamiento antes de emitir una acción.
- Generación de código asistida en local: puede integrarse en editores o pipelines de CI/CD para revisión de código, generación de tests y explicación de errores, ejecutándose en GPU de consumo sin depender de servicios en la nube.
- Análisis de documentos con imágenes: extracción de información de capturas, gráficos o formularios escaneados combinando el codificador de visión con el contexto largo para procesar varios documentos en una misma sesión.
- Transcripción y análisis de audio: al incluir codificador de audio, es adecuado para resumir reuniones, clasificar llamadas o extraer acciones de grabaciones, todo dentro del mismo modelo sin pipeline externo de ASR.
- Traducción y atención multilingüe: con más de 140 idiomas declarados, puede atender consultas en varios idiomas dentro de un mismo flujo de conversación.
- Prototipado de investigación: su licencia Apache 2.0 y su tamaño permiten fine-tuning y experimentación académica en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras en benchmarks de programación y capacidades agénticas de forma cualitativa, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otros) para el modelo E4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, con ~8B parámetros totales en safetensors (16 GB de repositorio), la inferencia en bf16 requeriría del orden de 16 GB de VRAM más overhead de contexto; en cuantizaciones de 8 bits o 4 bits el requisito bajaría aproximadamente a 8-10 GB y 5-6 GB respectivamente (estimación, no dato oficial).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs de consumo de gama alta (RTX 4090, RTX 3090) en bf16 y en GPUs de gama media (RTX 4070, RTX 4060 Ti 16 GB) con cuantización.
- Cabe en GPU de consumo: sí, según el diseño del modelo, orientado a portátiles y dispositivos; la model card lo sitúa en el segmento de ejecución local.
- Opciones de despliegue: transformers (librería declarada); el tag endpoints_compatible indica compatibilidad con endpoints de inferencia. No se confirman en la información disponible soporte específico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B IT (este) | 4,5B efectivos / ~8B totales | 128K | Texto, imagen, audio | Apache 2.0 | Variante instruction-tuned de la gama pequeña |
| Gemma 4 E2B | 2,3B efectivos / 5,1B totales | 128K | Texto, imagen, audio | Apache 2.0 | Mismo diseño, menor tamaño, 35 capas |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Arquitectura sin codificadores separados |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 | Variante MoE, 8 expertos activos de 128 |

No se dispone de datos de benchmarks para comparar el rendimiento numérico frente a estos u otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como todo modelo entrenado con datos web, es previsible que herede sesgos de esos datos.
- Riesgo de alucinación: no se cuantifica; en tareas de razonamiento y generación abierta conviene validar las salidas.
- Limitaciones de contexto o idioma: el contexto es de 128K tokens, inferior a los 256K de las variantes medias de la familia; el soporte de 140 idiomas es una declaración de la model card de la familia y no se detalla el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia específica de Gemma 4, que conviene revisar para confirmar términos adicionales.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en el mismo instante (16 de diciembre de 2026), lo que sugiere una publicación reciente o no validada por la comunidad; el autor del Hub (EthicalSecurity-Agency-ceo) no es Google DeepMind, por lo que la procedencia y calidad del fine-tuning no están verificadas. No se documentan los datos de ese ajuste ni resultados de evaluación.
- No se especifican tipos de cuantización soportados ni opciones de despliegue confirmadas más allá de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E4B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
