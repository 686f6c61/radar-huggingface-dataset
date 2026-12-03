# king1111/gemma-4-E4B-it

## Resumen

Gemma 4 E4B-it es un modelo multimodal de Google DeepMind, publicado en el ecosistema de pesos abiertos de la familia Gemma 4. Este repositorio concreto (`king1111/gemma-4-E4B-it`) es un fine-tune del modelo base `google/gemma-4-E4B`, distribuido bajo licencia Apache 2.0 y orientado a tareas any-to-any (entrada de texto, imagen y audio; salida de texto). El modelo pertenece a la gama de tamano pequeno de la familia, disenada para ejecucion en dispositivo (portatiles y moviles).

La arquitectura es un transformer decoder-only con atencion hibrida que intercala ventanas deslizantes locales con atencion global completa, y emplea Per-Layer Embeddings (PLE) para maximizar la eficiencia de parametros en despliegues on-device. El modelo declara 4.5B parametros efectivos (8B contando embeddings) y una ventana de contexto de 128K tokens, con soporte de mas de 140 idiomas.

Su relevancia actual radica en que combina razonamiento configurable (modo thinking), capacidades multimodales nativas (texto, imagen y audio) y function calling en un tamano que cabe en hardware de consumo, lo que lo hace atractivo para prototipado rapido, agentes locales y aplicaciones de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion hibrida (sliding window local + atencion global), Per-Layer Embeddings (PLE) |
| Parametros totales | 7.996.156.490 (~8B con embeddings); 4.5B efectivos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (segun model card de la familia); lista concreta no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia oficial de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Gemma 4 en su variante E4B: 42 capas, ventana deslizante de 512 tokens, vocabulario de 262K tokens y atencion hibrida que combina atencion local de ventana deslizante con atencion global completa, garantizando que la capa final sea siempre global. Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar memoria en contextos largos. Incorpora Per-Layer Embeddings (PLE), que asignan a cada capa del decoder su propia tabla de embeddings por token; estas tablas son grandes pero solo se usan para lookups rapidos, de ahi que el conteo efectivo de parametros (4.5B) sea muy inferior al total (~8B).

El modelo integra encoders dedicados para vision (~150M parametros) y audio (~300M parametros), que proyectan las modalidades al espacio de embeddings del LLM. La model card de la familia indica que los modelos estan disenados como razonadores con modos de thinking configurables, soporte nativo del rol `system` y mejoras en codigo y capacidades agenticas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO para este fine-tune concreto.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (etiquetas think).
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variable.
- Procesamiento de audio nativo (soportado en E2B, E4B y 12B).
- Entrada de video segun la model card de la familia.
- Generacion de codigo y matematicas con mejoras declaradas en benchmarks de coding.
- Function calling nativo y soporte para flujos agenticos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- Pipeline any-to-any (entrada multimodal, salida de texto).

## Casos de uso

- Asistentes locales en portatil: con 4.5B parametros efectivos y contexto de 128K, el modelo puede ejecutarse en GPU de consumo o incluso CPU para asistentes personales que procesan documentos largos y conversaciones multi-turno.
- Transcripcion y analisis de audio en el dispositivo: al incorporar encoder de audio nativo, permite resumir reuniones o extraer acciones de grabaciones sin enviar datos a la nube.
- Analisis de imagenes y documentos escaneados: el encoder de vision con soporte de resolucion variable facilita tareas de extraccion de informacion de facturas, capturas o diagramas.
- Agentes autonomos con function calling: su soporte nativo de tool calling y razonamiento multi-paso lo hace adecuado para orquestar APIs en pipelines de automatizacion.
- Generacion de codigo asistida en IDE: el modelo puede integrarse en editores o pipelines de CI/CD para sugerencias, revisiones y generacion de tests, aprovechando el contexto largo para incluir repos completos.
- Atencion al cliente multilingue: con mas de 140 idiomas y contexto de 128K, puede gestionar historiales largos de conversacion en varios idiomas con un unico modelo.
- Procesamiento de video para resumenes o moderacion de contenido: la entrada de video permite indexar y resumir material audiovisual en flujos de trabajo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; como referencia, ~8B parametros en fp16 requieren aproximadamente 16 GB, en int8 ~8 GB y en int4 ~4-5 GB, mas overhead de contexto y encoders.
- GPU recomendadas: no especificadas en la informacion; por tamano, una RTX 4090 (24 GB) o A100/H100 son adecuadas para fp16, mientras que GPUs de 8-12 GB pueden servir con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060 (12/8 GB) con cuantizacion y en RTX 4090 sin ella.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B-it (este fine-tune) | ~8B totales / 4.5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | ~5.1B totales / 2.3B efectivos | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B MoE | 25.2B totales / 3.8B activos | 256K | Texto, imagen | Apache 2.0 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un fine-tune de terceros (`king1111`) con solo 21 descargas y 1 like; no hay garantias de calidad ni validacion independiente.
- No se documentan datos de entrenamiento del fine-tune, por lo que pueden existir sesgos inheritos al proceso de ajuste.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para este checkpoint.
- La lista concreta de idiomas soportados no esta disponible; el soporte de 140 idiomas proviene de la model card de la familia, no de este fine-tune.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia oficial de Gemma 4; conviene verificar los terminos exactos antes de uso comercial.
- No se especifican tipos de cuantizacion oficiales ni formatos GGUF, lo que limita el despliegue inmediato en herramientas como llama.cpp u Ollama.
- El contexto de 128K puede degradar la calidad en tareas de recuperacion precisa si no se gestiona adecuadamente.

## Enlaces

- Hugging Face: https://huggingface.co/king1111/gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
