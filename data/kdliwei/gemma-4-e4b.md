# kdliwei/gemma-4-E4B

## Resumen

Gemma 4 E4B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicado en el Hub bajo el identificador `kdliwei/gemma-4-E4B`. Se trata de la variante "effective 4B" de la gama small, disenada para despliegue en dispositivo (portatiles, moviles y GPUs de consumo). Acepta entrada de texto, imagen y audio, y genera texto, con una ventana de contexto de 128K tokens y soporte declarado para mas de 140 idiomas.

La arquitectura combina atencion hibrida (sliding window attention local de 512 tokens intercalada con atencion global completa, con la ultima capa siempre global), un vocabulario de 262K tokens y Per-Layer Embeddings (PLE), que dotan a cada capa decodificadora de su propia tabla de embeddings por token para maximizar la eficiencia de parametros en despliegue local. El modelo suma unos 150M de parametros de encoder de vision y unos 300M de encoder de audio.

Su relevancia actual radica en que ofrece capacidades de razonamiento configurable (modos de pensamiento), function calling nativo, soporte nativo del rol `system` y multimodalidad completa (texto, imagen y audio) en un tamano que cabe en hardware de consumo, con licencia Apache 2.0. El repositorio ocupa 16.0 GB y los metadatos del Hub declaran 7.996.156.490 parametros totales (8B con embeddings, 4.5B efectivos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window local + atencion global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 4.5B efectivos / 8B con embeddings (metadatos Hub: 7.996.156.490) |
| Parametros activos | No aplica (modelo denso; la variante MoE de la familia es 26B A4B con 3.8B activos) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (segun model card); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de arquitectura: 42 capas, ventana deslizante de 512 tokens, vocabulario de 262K tokens, encoder de vision de ~150M de parametros y encoder de audio de ~300M de parametros.

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only con un mecanismo de atencion hibrida que intercala capas de sliding window attention local (512 tokens) con capas de atencion global completa, garantizando que la capa final sea siempre global. Las capas globales usan Keys y Values unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La innovacion principal de la gama E es el uso de Per-Layer Embeddings (PLE): en lugar de anadir capas o parametros al modelo, cada capa decodificadora recibe su propia tabla de embeddings por token, grande pero de solo consulta rapida, lo que explica la diferencia entre parametros efectivos (4.5B) y totales con embeddings (8B).

La multimodalidad se resuelve con encoders dedicados: uno de vision (~150M de parametros) con soporte de relacion de aspecto y resolucion variable, y uno de audio (~300M de parametros). El modelo acepta texto, imagen y audio como entrada y produce texto como salida. La model card menciona variantes pre-entrenadas e instruction-tuned, modos de pensamiento configurables y soporte nativo del rol `system`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Entrada multimodal: texto, imagen (relacion de aspecto y resolucion variable) y audio de forma nativa.
- Generacion de codigo con mejoras declaradas en benchmarks de programacion.
- Function calling nativo y soporte para flujos agenticos y razonamiento multi-paso.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Ventana de contexto de 128K tokens para tareas de contexto largo.
- Capacidades de vision: comprension de imagenes con resolucion variable.
- Capacidades de audio: comprension de audio nativa (encoder de ~300M de parametros).

## Casos de uso

- Asistente en dispositivo para portatiles y moviles: con 4.5B parametros efectivos y 128K de contexto, el modelo puede ejecutarse localmente en hardware de consumo para asistentes conversacionales sin depender de la nube.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (128K tokens) y soporte nativo del rol `system`, lo que permite mantener instrucciones de negocio persistentes y coherentes.
- Generacion de codigo en produccion: el function calling nativo permite integrarlo en pipelines de CI/CD y herramientas de desarrollo para autocompletado, revision y generacion de tests.
- Agentes autonomos: el soporte de razonamiento multi-paso y tool calling lo hace adecuado para agentes que encadenan llamadas a herramientas y APIs.
- Analisis de documentos e imagenes: la entrada de imagen con resolucion variable permite extraer informacion de capturas, formularios y documentos escaneados.
- Transcripcion y comprension de audio: el encoder de audio nativo permite procesar notas de voz, reuniones o grabaciones para resumen y extraccion de informacion.
- Clasificacion y moderacion multilingue: con mas de 140 idiomas, puede usarse para filtrar y clasificar contenido en entornos internacionales.
- Prototipado de investigacion multimodal: al ser Apache 2.0 y ejecutable en local, sirve como base para fine-tuning de tareas especificas de vision-a-texto y audio-a-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras en benchmarks de programacion y razonamiento, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16.0 GB en safetensors; en cuantizacion de 16 bits (BF16) el modelo completo con embeddings ronda los 16 GB. En cuantizaciones de 8 bits o 4 bits (no disponibles en la informacion proporcionada) el requisito se reduciria aproximadamente a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: para precision completa se requiere una GPU con 24 GB o mas de VRAM (RTX 3090/4090, A100, H100). El diseno "on-device" de la gama E sugiere que las cuantizaciones reducidas estan pensadas para portatiles y moviles.
- Cabe en GPU de consumo: si, en GPUs de consumo con 24 GB (RTX 3090, RTX 4090) en BF16, y previsiblemente en GPUs de 8-12 GB con cuantizacion (dato no confirmado en la informacion disponible).
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun tags del Hub; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | 2.3B efectivos (5.1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B MoE | 25.2B totales, 3.8B activos | 256K | Texto, imagen | Apache 2.0 |

La comparativa se limita a la propia familia Gemma 4, ya que no se dispone de datos de modelos externos en la informacion proporcionada. Frente a E2B, E4B duplica aproximadamente los parametros efectivos manteniendo el mismo contexto de 128K y las mismas modalidades. Frente a 12B Unified y 26B A4B, E4B sacrifica contexto (128K frente a 256K) a cambio de un menor coste de despliegue en dispositivo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como modelo generativo, existe riesgo de generar contenido incorrecto, especialmente en contextos largos o tareas de razonamiento.
- Limitaciones de contexto: 128K tokens, inferior a los 256K de las variantes 12B, 26B A4B y 31B.
- Limitaciones de idioma: se declaran mas de 140 idiomas, pero no se detalla el nivel de calidad por idioma ni la lista concreta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a una licencia especifica de Gemma 4 (`gemma_4_license`) que conviene revisar para confirmar terminos adicionales.
- Caveats para produccion: el modelo esta alojado en un repositorio de terceros (`kdliwei`) con 0 descargas y 0 likes en el momento de la consulta; se recomienda verificar la procedencia y la integridad de los pesos frente al repositorio oficial de Google antes de usarlo en produccion.
- La model card no detalla cuantizaciones disponibles ni requisitos de hardware verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kdliwei/gemma-4-E4B
- Coleccion oficial Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma en DeepMind: https://deepmind.google/models/gemma/
