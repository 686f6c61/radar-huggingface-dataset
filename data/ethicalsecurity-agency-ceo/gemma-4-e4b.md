# EthicalSecurity-Agency-ceo/gemma-4-E4B

## Resumen

Gemma 4 E4B es un modelo multimodal de Google DeepMind perteneciente a la familia Gemma 4, publicada en pesos abiertos bajo licencia Apache 2.0. El modelo procesa entradas de texto, imagen y audio, y genera salida de texto. La nomenclatura "E4B" indica parametros efectivos: el modelo cuenta con 4,5B de parametros efectivos y aproximadamente 8B totales (7.996.156.490 segun los metadatos del Hub), gracias al uso de Per-Layer Embeddings (PLE).

La relevancia de esta variante radica en su orientacion a despliegue en dispositivo (on-device): con 42 capas, ventana de contexto de 128K tokens y un vocabulario de 262K tokens, esta disenado para ejecutarse en portatiles y dispositivos moviles manteniendo capacidades de razonamiento configurable, codigo, function calling nativo y comprension multimodal (texto, imagen y audio). La ficha corresponde a una replica alojada por el usuario EthicalSecurity-Agency-ceo en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window local + atencion global), Per-Layer Embeddings (PLE), encoders dedicados de vision (~150M) y audio (~300M) |
| Parametros totales | 4,5B efectivos / ~8B con embeddings (7.996.156.490 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso; la variante MoE de la familia es 26B A4B) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible (no se especifican en la informacion proporcionada) |
| Idiomas soportados | Mas de 140 idiomas (segun la model card de la familia) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Gemma 4 E4B es un transformer decoder-only de 42 capas con un mecanismo de atencion hibrida que intercala atencion local de ventana deslizante (512 tokens) con atencion global completa, garantizando que la capa final sea siempre global. Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo incorpora Per-Layer Embeddings (PLE), que asignan a cada capa del decoder su propia tabla de embeddings por token; estas tablas son grandes pero solo se usan para busquedas rapidas, lo que explica la diferencia entre los 4,5B de parametros efectivos y los ~8B totales.

El modelo integra encoders dedicados para modalidades no textuales: un encoder de vision de ~150M de parametros y un encoder de audio de ~300M. La model card de la familia menciona variantes pre-entrenadas e instruction-tuned, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio de forma nativa (el E4B es uno de los modelos de la familia con soporte de audio).
- Generacion de codigo con mejoras notables en benchmarks de programacion segun la model card.
- Function calling nativo y soporte para flujos agenticos autonomos.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingues en mas de 140 idiomas.
- Ventana de contexto de 128K tokens para tareas de contexto largo.

## Casos de uso

- Asistente en dispositivo movil: el modelo cabe en telefonos de gama alta gracias a sus 4,5B de parametros efectivos y PLE, permitiendo conversaciones multimodales (texto, imagen, audio) sin conexion a la nube.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con hasta 128K tokens de contexto y soporte nativo del rol `system` para definir politicas y tono de respuesta.
- Analisis de documentos con imagenes: extrae informacion de capturas, formularios o graficos combinando el encoder de vision con el razonamiento del LLM.
- Transcripcion y analisis de audio en local: el encoder de audio de ~300M permite procesar grabaciones y responder preguntas sobre ellas sin servicios externos.
- Agentes autonomos con function calling: integrado en pipelines que requieren llamadas a herramientas y razonamiento multi-paso, con modos de pensamiento configurables para controlar el coste computacional.
- Generacion de codigo asistida en IDE: el modelo puede completar y revisar codigo en local en portatiles, evitando el envio de codigo propietario a APIs externas.
- Clasificacion y enrutamiento de tickets: con 140 idiomas soportados, puede clasificar y responder solicitudes multilingues en entornos de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la familia menciona mejoras notables en benchmarks de programacion y razonamiento, pero no incluye cifras concretas para el E4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~8B parametros totales, en FP16 requeriria aproximadamente 16 GB, en int8 unos 8 GB y en int4 unos 4-5 GB (estimacion basada en el tamano, no en datos publicados).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: el modelo esta disenado para ejecucion en portatiles y dispositivos moviles segun la model card, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B | 4,5B efectivos / ~8B totales | 128K | Texto, imagen, audio | Apache 2.0 | Pesos abiertos (Hugging Face) |
| Gemma 4 E2B | 2,3B efectivos / 5,1B totales | 128K | Texto, imagen, audio | Apache 2.0 | Pesos abiertos (Hugging Face) |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Pesos abiertos (Hugging Face) |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 | Pesos abiertos (Hugging Face) |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada para establecer comparaciones cuantitativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan tasas de alucinacion medidas.
- Limitaciones de contexto o idioma: la ventana es de 128K tokens (inferior a los 256K de las variantes 12B, 26B A4B y 31B); aunque se declaran mas de 140 idiomas, no se detalla el rendimiento por idioma.
- Restricciones de licencia: la model card declara Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene verificar los terminos exactos de uso comercial en el enlace oficial, ya que la ficha combina la etiqueta apache-2.0 con un enlace a la licencia especifica de Gemma.
- Caveat de produccion: esta ficha corresponde a una replica alojada por un tercero (EthicalSecurity-Agency-ceo) con 0 descargas y 0 likes; no es el repositorio oficial de Google DeepMind y no se ha verificado la integridad de los pesos.
- El modelo esta orientado a generacion de texto como salida; no genera imagen ni audio.
- No se especifican tipos de cuantizacion soportados ni opciones de despliegue en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-E4B
- Coleccion oficial Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
