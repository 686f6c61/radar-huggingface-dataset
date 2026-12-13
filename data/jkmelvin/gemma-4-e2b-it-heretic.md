# jkmelvin/gemma-4-E2B-it-heretic

## Resumen

gemma-4-E2B-it-heretic es una variante "decensored" (abliterated) del modelo google/gemma-4-E2B-it, desarrollada por el usuario jkmelvin mediante la herramienta Heretic v2.1.0. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia de modelos multimodales de pesos abiertos que procesan texto, imagen y audio (audio nativo en E2B, E4B y 12B) y generan texto. El objetivo de esta variante concreta es eliminar el comportamiento de rechazo (refusals) del modelo original, reduciendolo de 99/100 a 1/100 en la metrica reportada por el autor, a costa de una divergencia KL de 0.1811 respecto al original.

El modelo base E2B emplea una arquitectura transformer densa con atencion hibrida que intercala atencion local de ventana deslizante (512 tokens) con atencion global completa, garantizando que la capa final sea siempre global. Incorpora Per-Layer Embeddings (PLE) para maximizar la eficiencia en despliegue on-device: 2.3B parametros efectivos y 5.1B totales contando embeddings, con 35 capas y un contexto de 128K tokens. El repositorio ocupa 10.4 GB en safetensors.

La relevancia de esta ficha radica en que combina dos tendencias: por un lado, los modelos pequenos multimodales disenados para ejecucion local en moviles y portatiles; por otro, las tecnicas de abliteration que modifican el comportamiento de seguridad del modelo. Es importante senalar que la model card declara licencia apache-2.0 pero enlaza a la licencia propia de Gemma 4, lo que genera ambiguedad juridica que el usuario debe resolver antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + global), Per-Layer Embeddings (PLE) |
| Parametros totales | 5.104.297.504 (5.1B, incluyendo embeddings); 2.3B efectivos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas (segun la familia Gemma 4); lista concreta no disponible |
| Licencia | apache-2.0 declarada en la model card, con enlace a la licencia de Gemma 4 (ambiguedad) |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 35 |
| Ventana deslizante | 512 tokens |
| Tamano de vocabulario | 262K |
| Modalidades | Texto, imagen, audio (entrada); texto (salida) |
| Parametros del encoder de vision | ~150M |
| Parametros del encoder de audio | ~300M |
| Tamano del repositorio | 10.4 GB |
| Metodo de modificacion | Arbitrary-Rank Ablation (ARA) mediante Heretic v2.1.0 |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it es un transformer denso de 35 capas con una arquitectura de atencion hibrida: las capas alternan atencion local de ventana deslizante de 512 tokens con atencion global completa, y la capa final es siempre global. Para optimizar memoria en contextos largos, las capas globales emplean claves y valores unificados y aplican Proportional RoPE (p-RoPE). Los modelos E2B incorporan Per-Layer Embeddings (PLE): cada capa decodificadora dispone de su propia tabla de embeddings pequena por token, lo que eleva el recuento total de parametros a 5.1B pero mantiene los parametros efectivos en 2.3B, ya que las tablas solo se usan para consultas rapidas. El modelo integra un encoder de vision de ~150M de parametros y un encoder de audio de ~300M.

Los detalles concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La variante heretic se genera aplicando Arbitrary-Rank Ablation (ARA) sobre el modelo instruction-tuned, con los siguientes parametros: start_layer_index 15, end_layer_index 29, preserve_good_behavior_weight 0.4532, steer_bad_behavior_weight 0.0001, overcorrect_relative_weight 0.9981 y neighbor_count 2. La ablacion actua sobre las capas 15 a 29, modificando las direcciones de activacion asociadas al comportamiento de rechazo. El proceso es reproducible segun el autor, que incluye un directorio `reproduce` con instrucciones.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking modes).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio nativa (entrada de audio, salida de texto).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma.
- Soporte nativo de function calling / tool calling.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingues en mas de 140 idiomas.
- Comportamiento de rechazo drasticamente reducido (1/100 refusals frente a 99/100 del original), lo que habilita respuestas a peticiones que el modelo base rechazaria.
- Razonamiento multi-paso y flujos de agente autonomo.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como responde un modelo pequeno multimodal cuando se elimina su capa de rechazo, comparando directamente con el original y midiendo la divergencia KL (0.1811) como proxy del cambio de distribucion.
- Analisis de contenido sensible en entornos controlados: investigadores pueden evaluar la robustez de filtros y clasificadores propios frente a un modelo que no se autolimita, usando el E2B como sujeto de prueba aislado.
- Prototipado de asistentes multimodales locales: con 2.3B parametros efectivos y contexto de 128K, cabe en portatiles y permite probar interacciones texto-imagen-audio sin depender de la nube.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling y el contexto largo permiten integrarlo en tareas de autocompletado, revision o generacion de tests dentro de flujos de CI/CD, siempre con revision humana.
- Procesamiento de documentos con imagenes y audio: la combinacion de vision y audio con 128K de contexto permite transcribir, resumir y extraer informacion de reuniones o capturas en una sola pasada.
- Evaluacion comparativa de tecnicas de abliteration: al ser reproducible, sirve como referencia para medir el impacto de ARA con distintos hiperparametros sobre un mismo modelo base.
- Experimentacion con agentes autonomos en local: el rol `system` nativo y el function calling permiten construir agentes de multiples pasos en hardware de consumo para pruebas de concepto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion de la propia modificacion heretic, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la informacion disponible.

| Metrica | Este modelo | Modelo original (google/gemma-4-E2B-it) |
|---|---|---|
| Refusals | 1/100 | 99/100 |
| Divergencia KL | 0.1811 | 0 (por definicion) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa, los pesos en safetensors suman 5.1B parametros (~10.4 GB en el repositorio); en precision completa requeriria del orden de 10-12 GB de VRAM, y en cuantizaciones de 8 o 4 bits se reduciria sustancialmente, aunque no se confirman formatos ni tamanos concretos.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base esta disenado para despliegue on-device (moviles, portatiles) y GPUs de consumo, segun la model card de Gemma 4.
- Cabe en GPU de consumo: probablemente si, dado el diseno on-device del modelo base, pero no se confirma con datos concretos.
- Opciones de despliegue: la libreria declarada es transformers. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it-heretic (este) | 5.1B totales / 2.3B efectivos | 128K | Texto, imagen, audio | apache-2.0 (con enlace a licencia Gemma 4) | Variante abliterated, refusals 1/100 |
| google/gemma-4-E2B-it | 5.1B totales / 2.3B efectivos | 128K | Texto, imagen, audio | Licencia Gemma 4 | Modelo base instruction-tuned, refusals 99/100 |
| google/gemma-4-E4B-it | 8B totales / 4.5B efectivos | 128K | Texto, imagen, audio | Licencia Gemma 4 | Hermano mayor de la familia, mas capacidad |
| google/gemma-4-12B Unified | 11.95B | 256K | Texto, imagen, audio | Licencia Gemma 4 | Sin encoder, contexto mayor |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento en tareas estandar frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion del comportamiento de rechazo implica que el modelo puede generar contenido que el original bloquearia; no debe desplegarse en produccion orientada a usuarios sin filtros externos.
- La divergencia KL de 0.1811 respecto al original indica un cambio medible en la distribucion de salida que puede afectar a la calidad en tareas generales, no solo en las relacionadas con rechazos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Ambiguedad de licencia: la model card declara apache-2.0 pero enlaza a la licencia de Gemma 4, que puede imponer restricciones adicionales al uso comercial. Verificar antes de cualquier despliegue comercial.
- La lista concreta de idiomas soportados no esta disponible; la cifra de 140+ idiomas corresponde a la familia Gemma 4, no se confirma para esta variante.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No se han publicado benchmarks estandar de capacidad (razonamiento, codigo, matematicas) para esta variante.
- El proceso de ablacion se aplico solo a las capas 15-29; el comportamiento en capas fuera de ese rango no se detalla.
- Uso responsable: esta variante esta orientada a investigacion; su uso para generar contenido danino queda fuera del proposito declarado y puede contravenir las politicas de las plataformas de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jkmelvin/gemma-4-E2B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Heretic (proyecto): https://heretic-project.org
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos de Google DeepMind: https://deepmind.google/models/gemma/
