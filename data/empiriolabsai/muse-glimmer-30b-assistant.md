# empiriolabsai/Muse-Glimmer-30B-assistant

## Resumen

Muse Glimmer 30B es un modelo de lenguaje causal denso de aproximadamente 29.600 millones de parametros desarrollado por Meta Superintelligence Lab, publicado en agosto de 2026 bajo licencia Apache 2.0. El repositorio analizado, `empiriolabsai/Muse-Glimmer-30B-assistant`, es un espejo sin modificaciones del original `meta-models/Muse-Glimmer-30B-assistant`; el contenido de su model card corresponde al del modelo original. El modelo integra un encoder de percepcion de unos 1.800 millones de parametros (ViT-G/14) que le permite aceptar entradas intercaladas de texto e imagen, y esta disenado especificamente para tareas agenticas autonomas ejecutadas en hardware de consumo, sin necesidad de infraestructura en la nube.

La propuesta central es combinar razonamiento multi-paso, uso fiable de herramientas, comprension multimodal y recuperacion ante fallos en un unico modelo local. Para acelerar la generacion incorpora un modelo "drafter" basado en DFlash, un modelo de difusion por bloques que propone bloques de 16 tokens en un unico forward pass y que el modelo principal verifica en paralelo, manteniendo la misma calidad de salida que la decodificacion token a token convencional.

La relevancia actual radica en su orientacion a despliegue local: con cuantizacion a 4 bits el modelo de lenguaje ocupa menos de 20 GB, lo que permite ejecutarlo junto con la cache KV, el encoder de vision y el drafter dentro de un envelope de 24 o 32 GB de VRAM. La longitud de contexto supera los 131.072 tokens y el modelo esta entrenado con datos de mas de 100 idiomas.

Nota importante: el dato real de parametros del repositorio safetensors es de 2.555.985.152 (unos 2.560 millones), muy inferior a los aproximadamente 29.600 millones que declara la model card. Esta discrepancia no queda explicada en la informacion disponible y debe verificarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B segun model card; 2.555.985.152 segun safetensors del repo (discrepancia no resuelta) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (objetivo 32 GB VRAM), K-Quant-17GB (objetivo 24 GB VRAM); drafter tambien en versiones cuantizadas |
| Idiomas soportados | Mas de 100 idiomas (entrenamiento); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

Especificaciones adicionales de la arquitectura del language model:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 |
| Atencion con compuertas (gated attention) | Si |
| Cabeceras de atencion (Q / KV) | 32 / 2 (GQA ratio 16:1) |
| Dimension de cabecera | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto + imagen; salida: texto |
| Fecha de corte de conocimiento | 4 de enero de 2026 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 tokens y una capa global, repetido a lo largo de la red. Emplea atencion con compuertas y GQA con ratio 16:1 (32 cabeceras de query frente a 2 de key/value), FFN de tipo SwiGLU con dimension intermedia de 19.968 y RoPE con theta de 500.000 aplicado unicamente en las capas locales. A esto se suma un encoder de percepcion ViT-G/14 de unos 1.800 millones de parametros, 50 capas, anchura 1536 y patch size 14, que procesa hasta 4.096 tokens visuales por imagen.

El modelo se presenta como destilado de Muse Spark y entrenado con contenido multimodal procedente de datos publicos, datos de terceros e informacion de productos y servicios de Meta. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, y tampoco especifica si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica mas destacable es el drafter DFlash: un modelo de difusion por bloques que predice bloques de 16 tokens en un solo forward pass y cuya salida verifica el modelo principal en paralelo, aceptando los tokens correctos y corrigiendo los erroneos, lo que acelera la generacion sin alterar la calidad. El modelo tambien soporta un modo de "esfuerzo controlable" que permite ajustar la intensidad de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Comprension multimodal de entrada: interpreta capturas de pantalla, graficos y documentos junto con la conversacion.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos prolongados.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Finalizacion de tareas agenticas de extremo a extremo dentro de scaffolds como OpenClaw o Hermes Agent.
- Escritura y depuracion de codigo en el contexto de tareas de ingenieria de software.
- Capacidades multilingues derivadas de entrenamiento en mas de 100 idiomas.
- Esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Decodificacion especulativa integrada mediante drafter DFlash.
- Salida exclusivamente de texto (no genera imagenes).

## Casos de uso

- Agentes autonomos locales: el modelo puede ejecutar tareas de varios pasos con llamadas a herramientas y recuperacion ante errores sin conexion a la nube, lo que encaja en entornos con requisitos de privacidad o sin red.
- Automatizacion de ingenieria de software: con soporte de tool calling y evaluacion en SWE-Bench, puede integrarse en pipelines para escribir parches, depurar codigo y resolver issues multi-turno dentro de un scaffold.
- Interpretacion de interfaces y documentos: gracias al encoder de percepcion, puede analizar capturas de pantalla, graficos y documentos para responder preguntas o extraer datos en flujos de trabajo de escritorio.
- Atencion al cliente multi-turno: su contexto de mas de 131.000 tokens permite mantener conversaciones largas con historial extenso y documentacion adjunta.
- Busqueda profunda y sintesis de informacion: evaluado en DeepSearch QA, puede orquestar busquedas, leer resultados y componer respuestas razonadas en tareas de investigacion.
- Asistentes personales en hardware de consumo: con cuantizacion K-Quant-17GB cabe en GPUs de 24 GB, lo que permite desplegarlo en estaciones de trabajo locales para asistencia diaria sin coste de API.
- Orquestacion de herramientas MCP: evaluado en MCP-Atlas, puede invocar servidores y herramientas del Model Context Protocol con esquemas estrictos en flujos largos.
- Procesamiento multilingue: al estar entrenado en mas de 100 idiomas, sirve para tareas de traduccion, resumen o generacion en entornos internacionales.

## Benchmarks y rendimiento

La model card menciona evaluaciones en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no publica los valores numericos obtenidos en la informacion disponible.

Datos de degradacion por cuantizacion (media de precision sobre 15 benchmarks comunes):

| Configuracion | Precision completa | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion | - | 0,2% | 1,0% |
| Hardware objetivo | 64 GB VRAM | 32 GB VRAM | 24 GB VRAM |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 20 GB para el language model en 4 bits; el envelope completo (modelo, cache KV, encoder de vision y drafter) requiere 24 GB o 32 GB de VRAM.
- Precision completa: orientado a 64 GB de VRAM.
- K-Quant-Dynamic: orientado a 32 GB de VRAM (degradacion del 0,2%).
- K-Quant-17GB: orientado a 24 GB de VRAM (degradacion del 1,0%).
- Cabe en GPUs de consumo de gama alta con 24 GB (por ejemplo, RTX 4090) en la configuracion K-Quant-17GB; para 32 GB se requieren modelos como RTX 5090 o GPUs profesionales.
- GPUs profesionales: A100 y H100 quedan sobradamente cubiertas para precision completa segun el objetivo de 64 GB.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas; la model card afirma que la decodificacion especulativa con DFlash acelera significativamente la generacion frente a la decodificacion token a token.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas plausibles de la misma categoria (modelos densos de ~30B orientados a agentes y despliegue local), marcando como no disponible lo que no se conoce con certeza.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Muse Glimmer 30B | ~29,6B (dato de safetensors del repo: ~2,56B) | 131.072+ | Apache 2.0 | Agentes locales, multimodal, decodificacion especulativa DFlash |
| Alternativas densas de ~30B con licencia permisiva | ~30B | Variable | Apache 2.0 o similar | No disponible |
| Modelos MoE de activacion reducida para local | Variable | Variable | Variable | No disponible |

No se han publicado comparativas de rendimiento con modelos concretos en la informacion disponible.

## Limitaciones y advertencias

- Discrepancia critica de parametros: la model card declara ~29,6B pero el safetensors del repositorio suma 2.555.985.152 parametros. Verificar la integridad del repositorio antes de usarlo.
- El repositorio es un espejo no oficial de `meta-models/Muse-Glimmer-30B-assistant`; la autoria y el mantenimiento corresponden al creador original.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de recuperacion de informacion y razonamiento largo.
- Sesgos conocidos: no se detallan en la informacion disponible; al entrenarse con datos publicos y de productos de Meta, puede heredar sesgos de esas fuentes.
- La lista concreta de idiomas soportados no esta disponible, solo la afirmacion de mas de 100 idiomas.
- La cuantizacion K-Quant-17GB introduce una degradacion media del 1,0% en 15 benchmarks; evaluar el impacto en la tarea concreta antes de desplegar en 24 GB.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento y de los componentes de terceros.
- El corte de conocimiento es el 4 de enero de 2026; el modelo no conoce hechos posteriores.
- No se documentan resultados numericos de benchmarks ni latencias, lo que dificulta la comparacion objetiva con alternativas.
- El tag `feature-extraction` y el pipeline `image-text-to-text` aparecen en los metadatos; la salida del modelo es solo texto.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/empiriolabsai/Muse-Glimmer-30B-assistant
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
