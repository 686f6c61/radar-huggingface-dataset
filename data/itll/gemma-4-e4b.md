# ITLL/gemma-4-E4B

## Resumen

Gemma 4 E4B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicado en el Hub bajo el identificador ITLL/gemma-4-E4B. Es un modelo de tipo "any-to-any" que acepta texto, imagen y audio como entrada y genera texto como salida, orientado a despliegue en dispositivos locales como portatiles y moviles. Su denominacion "E4B" indica parametros efectivos: 4,5 mil millones efectivos frente a unos 8 mil millones totales contando las tablas de embeddings.

El modelo emplea una arquitectura de transformer denso con atencion hibrida que intercala ventanas deslizantes locales de 512 tokens con capas de atencion global, y aplica Proportional RoPE (p-RoPE) en las capas globales para reducir el consumo de memoria en contextos largos. Incluye modos de razonamiento configurables, soporte nativo de function calling, soporte del rol `system` y una ventana de contexto de 128K tokens.

Es relevante ahora porque representa la apuesta de Google por llevar capacidades multimodales (texto, imagen y audio) y de razonamiento a hardware de consumo mediante embeddings por capa (PLE), que aumentan la eficiencia parametrica sin anadir profundidad al modelo. El repositorio ocupa 16,0 GB y el modelo se distribuye bajo licencia Apache 2.0 segun los metadatos del Hub, aunque la model card enlaza la licencia especifica de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 7.996.156.490 (~8B con embeddings; 4,5B efectivos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible (no se detallan cuantizaciones publicadas en la informacion proporcionada) |
| Idiomas soportados | Mas de 140 idiomas segun la model card; la ficha del Hub no lista idiomas especificos |
| Licencia | Apache 2.0 (metadatos del Hub); la model card enlaza la licencia especifica de Gemma 4 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Gemma 4 E4B es un transformer denso de 42 capas con un vocabulario de 262K tokens. La atencion combina capas de ventana deslizante local de 512 tokens con capas de atencion global intercaladas, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. El modelo incorpora Per-Layer Embeddings (PLE), que asignan a cada capa del decodificador una tabla de embeddings propia por token; estas tablas son grandes pero de acceso rapido, lo que explica la diferencia entre los 4,5B de parametros efectivos y los ~8B totales.

En cuanto a multimodalidad, E4B cuenta con un codificador de vision de ~150M de parametros y un codificador de audio de ~300M, lo que le permite procesar texto, imagen (con soporte de relacion de aspecto y resolucion variables) y audio. La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa para esta variante.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Procesamiento de audio como entrada (nativo en E2B, E4B y 12B).
- Generacion de codigo con mejoras declaradas en benchmarks de programacion.
- Function calling nativo y soporte para flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Ventana de contexto de 128K tokens.

## Casos de uso

- Asistente local en portatil o movil: el modelo cabe en dispositivos de consumo gracias a sus 4,5B de parametros efectivos y a PLE, lo que permite ejecutar conversaciones multimodales sin conexion con 128K tokens de contexto.
- Transcripcion y analisis de audio en local: al incorporar un codificador de audio de ~300M, puede procesar notas de voz o reuniones y generar resumenes o respuestas textuales sin enviar datos a la nube.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (128K tokens) y usa el rol `system` para fijar politicas de respuesta de forma estructurada.
- Analisis de imagenes en movilidad: la entrada de imagen con resolucion y relacion de aspecto variables permite interpretar capturas, documentos o fotos en aplicaciones de campo.
- Agentes autonomos con herramientas: el function calling nativo y el razonamiento multi-paso lo habilitan para orquestar llamadas a APIs y tareas encadenadas en entornos con recursos limitados.
- Generacion de codigo asistida en IDE local: su tamano reducido y la mejora en benchmarks de programacion permiten autocompletado y explicacion de codigo en estaciones de trabajo sin GPU dedicada.
- Traduccion y atencion multilingue: con mas de 140 idiomas soportados, resulta adecuado para aplicaciones de traduccion en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de ~8B parametros totales en FP16 requiere del orden de 16 GB de VRAM para los pesos, cantidad que se reduce con cuantizacion aunque no se publican cuantizaciones soportadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card indica que E2B y E4B estan disenados para ejecucion local en portatiles y dispositivos moviles.
- Cabe en GPU de consumo: la model card senala que los modelos pequenos estan optimizados para ejecucion en portatiles y moviles; no se especifican modelos de GPU concretos.
- Opciones de despliegue: la libreria indicada es transformers; no se detallan otros motores (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 / licencia Gemma 4 |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 / licencia Gemma 4 |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 / licencia Gemma 4 |
| Gemma 4 26B A4B MoE | 25,2B totales, 3,8B activos | 256K | Texto, imagen | Apache 2.0 / licencia Gemma 4 |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de texto existe riesgo de afirmaciones incorrectas, especialmente en tareas de razonamiento o vision.
- Limitaciones de contexto o idioma: la ventana es de 128K tokens frente a los 256K de las variantes medias de la familia; aunque se declaran mas de 140 idiomas, no se detalla el nivel de calidad por idioma.
- Restricciones de licencia: los metadatos del Hub indican Apache 2.0, pero la model card enlaza la licencia especifica de Gemma 4; conviene verificar las condiciones aplicables antes de uso comercial en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor listado es ITLL en lugar de Google; conviene confirmar la procedencia y autenticidad de los pesos antes de desplegarlos.
- No se publican cuantizaciones, requisitos de hardware ni benchmarks en la informacion disponible, lo que limita la evaluacion previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/gemma-4-E4B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
