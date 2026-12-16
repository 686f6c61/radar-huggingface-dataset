# EthicalSecurity-Agency-ceo/gemma-4-E2B-it

## Resumen

Gemma 4 E2B-it es la variante instruction-tuned del modelo E2B de la familia Gemma 4, desarrollada por Google DeepMind y redistribuida en el Hub por el usuario EthicalSecurity-Agency-ceo. Se trata de un modelo multimodal de tipo any-to-any que acepta texto, imagen y audio como entrada y genera texto como salida, con un total de 5.123.178.051 parámetros en pesos (2.3B efectivos, 5.1B contando embeddings) gracias al uso de Per-Layer Embeddings (PLE).

La arquitectura es un transformer decoder-only con atención híbrida que intercala atención local de ventana deslizante (512 tokens) con atención global completa, con p-RoPE y claves/valores unificados en las capas globales para reducir el coste de memoria en contextos largos. El modelo soporta una ventana de contexto de 128K tokens y más de 140 idiomas, e incorpora modos de razonamiento configurables, soporte nativo de system prompt y function calling.

Su relevancia radica en que ofrece capacidades multimodales y de razonamiento en un tamaño pensado para ejecución local en portátiles y dispositivos móviles, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (sliding window local de 512 tokens + atención global), p-RoPE y claves/valores unificados en capas globales; Per-Layer Embeddings (PLE) |
| Parametros totales | 5.123.178.051 (2.3B efectivos; 5.1B con embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 140 idiomas (según la model card de la familia Gemma 4) |
| Licencia | Apache 2.0 (license_link: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors |

Datos adicionales de la ficha: 35 capas, vocabulario de 262K tokens, encoder de visión de ~150M de parámetros y encoder de audio de ~300M de parámetros. Tamaño del repositorio en el Hub: 10.3 GB. Pipeline declarado: any-to-any.

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only con un mecanismo de atención híbrido: las capas alternan atención local con ventana deslizante de 512 tokens y atención global completa, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. La eficiencia de parámetros en el rango E2B se consigue mediante Per-Layer Embeddings (PLE): cada capa del decoder dispone de su propia tabla de embeddings pequeña por token, que se consulta rápidamente, de modo que el recuento efectivo (2.3B) es mucho menor que el total (5.1B).

El procesamiento multimodal se realiza con encoders dedicados: uno de visión de ~150M de parámetros y uno de audio de ~300M de parámetros, que proyectan las entradas al espacio de embeddings del LLM. La model card de la familia indica que los modelos se publican en variantes pre-entrenadas e instruction-tuned, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta variante concreta. Tampoco se especifica el proceso de fine-tuning que separa esta ficha de su modelo base google/gemma-4-E2B.

## Capacidades

- Generación de texto con modos de razonamiento configurables (thinking modes).
- Procesamiento multimodal de entrada: texto, imagen con soporte de relación de aspecto y resolución variables, y audio (el audio está soportado nativamente en E2B, E4B y 12B).
- Capacidades de código y razonamiento, con mejoras declaradas en benchmarks de programación respecto a generaciones anteriores.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y de razonamiento multi-paso orientadas a agentes autónomos.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones más estructuradas y controlables.
- Salida exclusivamente de texto (pipeline any-to-any con entrada texto/imagen/audio).

## Casos de uso

- Asistentes de voz en dispositivo: el modelo acepta audio de entrada de forma nativa y genera texto, por lo que puede integrarse en aplicaciones móviles o de escritorio para transcripción y respuesta conversacional sin depender de la nube, aprovechando sus 2.3B parámetros efectivos.
- Atención al cliente automatizada: con 128K tokens de contexto y soporte nativo de system prompt, puede mantener conversaciones multi-turno largas con instrucciones de negocio persistentes y recuperar información de historiales extensos.
- Análisis de documentos con imágenes: la entrada de imagen con relación de aspecto y resolución variables permite procesar capturas, formularios, facturas o gráficos y extraer texto estructurado en un único pipeline multimodal.
- Agentes con tool calling: el soporte nativo de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten búsquedas o encadenen herramientas en flujos de automatización.
- Asistencia a la programación en local: las mejoras declaradas en benchmarks de código y el tamaño reducido lo hacen apto para autocompletado, explicación de código y generación de tests en entornos de desarrollo sin GPU de gama alta.
- Traducción y procesamiento multilingüe: con más de 140 idiomas, puede usarse para traducción, clasificación y resumen de contenido en flujos de trabajo internacionales.
- Razonamiento con modo thinking en tareas analíticas: los modos de razonamiento configurables permiten activar cadenas de pensamiento más largas para problemas matemáticos o de planificación cuando la latencia no es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, los pesos completos en safetensors ocupan 10.3 GB en el repositorio; el recuento efectivo de 2.3B parámetros sugiere que las cuantizaciones de 4 y 8 bits reducirían sustancialmente el requisito, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. La model card de la familia indica que E2B y E4B están diseñados para ejecución en portátiles y dispositivos móviles, y que los modelos medianos (12B, 26B A4B, 31B) apuntan a GPU de consumo y workstations.
- Cabe en GPU de consumo: sí, según el posicionamiento oficial de la familia para dispositivos de borde; no se especifican modelos concretos de GPU.
- Opciones de despliegue: transformers (librería declarada en el Hub); no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (esta ficha) | 2.3B efectivos / 5.1B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face (repo de terceros) |
| Gemma 4 E4B | 4.5B efectivos / 8B con embeddings | 128K | Texto, imagen, audio | Apache 2.0 | Familia Gemma 4 de Google DeepMind |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | Familia Gemma 4 de Google DeepMind |
| Gemma 4 26B A4B MoE | 25.2B totales / 3.8B activos | 256K | Texto, imagen | Apache 2.0 | Familia Gemma 4 de Google DeepMind |

La comparativa se limita a los miembros de la propia familia Gemma 4 documentados en la model card; no se dispone de datos de benchmarks ni de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La ficha corresponde a un repositorio de terceros (EthicalSecurity-Agency-ceo) con 0 descargas y 0 likes, creado y actualizado el 2026-12-16; no hay evidencia en la información disponible de validación independiente de esta variante concreta.
- No se documenta el proceso de fine-tuning aplicado sobre google/gemma-4-E2B, ni los datos utilizados, lo que impide evaluar posibles sesgos introducidos en la variante instruction-tuned.
- La model card no detalla sesgos conocidos ni tasas de alucinación; al ser un modelo de 2.3B parámetros efectivos, cabe esperar mayor propensión a errores factuales que en modelos de mayor tamaño, aunque no hay datos publicados que lo cuantifiquen.
- El contexto de 128K tokens es inferior al de los modelos medianos de la familia (256K); además, la ventana deslizante local es de 512 tokens, lo que puede afectar a la recuperación de detalles finos en pasajes muy largos.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la página de licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial antes de desplegar en producción.
- No se especifican tipos de cuantización soportados ni requisitos de hardware oficiales para esta variante.
- El pipeline any-to-any con entrada de audio solo está soportado nativamente en E2B, E4B y 12B según la model card; esta variante E2B sí lo incluye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Technical Report (arXiv): https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
