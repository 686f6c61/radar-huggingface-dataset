# abero/gemma-4-E4B

## Resumen

Gemma 4 E4B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicada bajo licencia Apache 2.0. Se trata de la variante "effective 4B" dentro de la gama de modelos densos pequenos, disenada especificamente para ejecucion en dispositivos de borde como moviles y portatiles. El modelo procesa texto, imagen y audio como entrada, y genera texto como salida, lo que lo convierte en un modelo any-to-any en el sentido de que acepta multiples modalidades de entrada.

La arquitectura incorpora Per-Layer Embeddings (PLE), una tecnica que asigna a cada capa del decodificador su propia tabla de embeddings por token. Esto permite que el modelo tenga 4.5B parametros efectivos pero 8B parametros totales contando embeddings, maximizando la eficiencia en despliegues con memoria limitada. El modelo cuenta con 42 capas, atencion hibrida que intercala ventana deslizante local de 512 tokens con atencion global completa, y una ventana de contexto de 128K tokens.

La relevancia de este modelo radica en su capacidad de ofrecer razonamiento configurable, soporte nativo de function calling, capacidades agenticas y procesamiento multimodal (texto, imagen y audio) en un formato que cabe en hardware de consumo. La ficha que sigue se basa en la informacion disponible en el repositorio de Hugging Face y en la model card del autor; los datos no confirmados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con atencion hibrida (sliding window local + global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 7.996.156.490 (~8B, incluyendo embeddings) |
| Parametros activos | No aplica (modelo denso; 4.5B efectivos segun model card) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible (no se especifican en la informacion proporcionada) |
| Idiomas soportados | Mas de 140 idiomas segun la model card de la familia Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Gemma 4 E4B es un transformer decoder-only denso de 42 capas con un vocabulario de 262K tokens. La innovacion arquitectonica principal es el mecanismo de atencion hibrida: las capas alternan entre atencion local de ventana deslizante de 512 tokens y atencion global completa, garantizando que la capa final sea siempre global. Las capas globales utilizan claves y valores unificados junto con Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos.

El modelo incorpora Per-Layer Embeddings (PLE), que proporciona a cada capa del decodificador su propia tabla de embeddings pequena por token. Estas tablas son grandes en numero de parametros pero solo se usan para busquedas rapidas, lo que explica la diferencia entre los 4.5B parametros efectivos y los 8B totales. Para las modalidades no textuales, el modelo emplea un codificador de vision de aproximadamente 150M de parametros y un codificador de audio de aproximadamente 300M de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento configurable mediante modos de pensamiento (thinking modes).
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de audio nativo (soportado en E2B, E4B y 12B).
- Procesamiento de video como entrada multimodal.
- Generacion de codigo con mejoras notables en benchmarks de programacion segun la model card.
- Soporte nativo de function calling / tool calling.
- Capacidades agenticas para flujos de trabajo multi-paso y agentes autonomos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` en prompts, permitiendo conversaciones mas estructuradas y controlables.
- Capacidad de ejecucion en dispositivos de borde (moviles, portatiles) gracias a su diseno eficiente.

## Casos de uso

- Asistente movil multimodal: el modelo puede procesar audio e imagen directamente en el dispositivo, permitiendo asistentes de voz con comprension visual sin necesidad de conexion a la nube, gracias a sus 128K tokens de contexto y su diseno para ejecucion en moviles.
- Atencion al cliente automatizada: gestion de conversaciones multi-turno con contexto largo (128K tokens) que pueden incluir capturas de pantalla o documentos escaneados, manteniendo coherencia a lo largo de interacciones extensas.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante function calling nativo, permitiendo que el modelo invoque herramientas, consulte APIs y genere parches de codigo de forma autonoma.
- Analisis de documentos con imagenes: procesamiento de facturas, formularios o graficos combinando vision y texto en una sola pasada, adecuado para automatizacion de back-office.
- Agentes autonomos de investigacion: flujos multi-paso donde el modelo razona, consulta fuentes externas via tool calling y sintetiza resultados, aprovechando el modo de pensamiento configurable.
- Transcripcion y analisis de audio: al soportar audio de forma nativa, puede transcribir reuniones y generar resumenes estructurados o extraer acciones sin pipeline separado de ASR.
- Traduccion y atencion multilingue: cobertura de mas de 140 idiomas para aplicaciones de soporte global o localizacion de contenido.
- Prototipado en portatiles: desarrolladores pueden ejecutar el modelo localmente en equipos de consumo para experimentacion rapida sin depender de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa, un modelo de ~8B parametros en precision FP16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 4 bits podria reducirse a ~4-5 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no especificadas en la informacion disponible. Por el perfil del modelo (disenado para dispositivos de borde y portatiles), se orienta a GPUs de consumo y hardware integrado.
- Cabe en GPU de consumo: el diseno del modelo esta optimizado para ejecucion en moviles y portatiles, por lo que se espera que quepa en GPUs de consumo, aunque no se detallan modelos concretos.
- Opciones de despliegue: la libreria indicada es transformers. No se confirman otros runners (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B | ~8B (4.5B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | ~5.1B (2.3B efectivos) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 31B Dense | 30.7B | 256K | Texto, imagen | Apache 2.0 |

La comparativa se limita a la propia familia Gemma 4, ya que no se dispone de datos de benchmarks que permitan una comparacion cuantitativa con modelos de otros desarrolladores. Frente a E2B, E4B duplica los parametros efectivos manteniendo el mismo contexto y modalidades. Frente a 12B Unified y 31B Dense, E4B sacrifica ventana de contexto (128K frente a 256K) a cambio de un perfil mucho mas ligero para despliegue en borde.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo en la documentacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos; no se documentan mitigaciones especificas.
- La ventana de contexto es de 128K tokens, inferior a los 256K de las variantes medias de la familia, lo que limita tareas de contexto muy largo.
- Aunque se declara soporte de mas de 140 idiomas, no se detalla el rendimiento por idioma ni la calidad relativa en cada uno.
- La licencia es Apache 2.0, lo que permite uso comercial, pero la model card enlaza a una licencia especifica de Gemma 4 (gemma_4_license) que conviene revisar para confirmar terminos adicionales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere que es una publicacion reciente o poco validada por la comunidad.
- No se confirman opciones de cuantizacion ni formatos GGUF, lo que puede limitar el despliegue en herramientas de inferencia local habituales.
- El autor del repositorio es "abero", no Google DeepMind directamente; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abero/gemma-4-E4B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
