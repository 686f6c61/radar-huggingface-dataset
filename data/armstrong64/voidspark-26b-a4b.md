# armstrong64/Voidspark-26B-A4B

## Resumen
Voidspark-26B-A4B es un modelo de lenguaje multimodal (texto e imagen) de tipo Gemma 4, con 26.000 millones de parametros totales y 4.000 millones activos, creado por el usuario de Hugging Face armstrong64 mediante un merge de cinco modelos de la misma familia. Concretamente, fusiona Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, TheDrummer/Orion-26B-A4B-v1.1, ReadyArt/Wicked-Stuff-26B-A4B-Final, SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP y Vortex5/Fenrir-X-26B-A4B, por lo que hereda de todos ellos la arquitectura de mezcla de expertos (MoE) propia de Gemma 4 y su torre de vision.

El objetivo declarado del autor es equilibrar la fidelidad de personaje (character grounding), una prosa vivida, la naturalidad conversacional y la logica solida, combinando voces creativas mas desinhibidas con modelos mas disciplinados. Para ello emplea el metodo de merge Karcher Mean sobre la hiperesfera unitaria, con pesos iguales del 20 % por modelo, y aplica un injerto residual alineado para conservar la cabeza de salida no atada (untied) del modelo Irrlicht.

Es relevante ahora porque muestra una practica de merge sofisticada en modelos MoE: diagnostico de embeddings (deteccion de desplazamientos en el espacio de embeddings entre padres), preservacion selectiva de la cabeza de salida y publicacion de cuantizaciones GGUF especificamente calibradas para escritura creativa. El modelo esta orientado a roleplay, escritura creativa y conversacion general, no a tareas agente o de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) tipo Gemma 4, con torre de vision, based en base_model de la familia 26B-A4B |
| Parametros totales | 26.000 millones (segun el identificador 26B; el alcance del recuento no esta verificado) |
| Parametros activos | 4.000 millones (segun el identificador A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: cuantizacion personalizada de 4K "DKL-18G" (~18,24 GB) y una linea completa de cuantizaciones imatrix en todos los tamanos de Bartowski |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) y GGUF |

## Arquitectura y entrenamiento
El modelo es un merge de peso, no un entrenamiento desde cero. Los cinco modelos padre comparten la arquitectura Gemma 4 de tipo MoE (26B totales, 4B activos) con torre de vision, y se fusionaron en FP32 con el metodo Karcher Mean sobre la hiperesfera unitaria con pesos iguales del 20 %, para despues convertirse a bfloat16. Capas implicadas: atencion, routers, MLP densos compartidos, expertos MoE, normas, torre de vision y embeddings de entrada.

No se conoce el proceso de entrenamiento de los modelos base (numero de tokens, composicion del dataset, RLHF/DPO), pues la informacion disponible solo describe el merge. La innovacion tecnica destacada es la preservacion de la cabeza de salida no atada: solo Irrlicht tiene un `lm_head.weight` entrenado por separado; los otros cuatro padres usan embeddings atados (tie_word_embeddings: true). El autor comprobo que cuatro de los cinco modelos comparten embeddings de entrada bit a bit (L2 diff = 0.0) mientras que Kitchoon-V5.1-Clean desplaza la tabla de embeddings (L2 diff = 9.0048), lo que mueve el marco de embeddings del merge cinco vias en L2 = 1.8385 respecto a Irrlicht. Para no diluir la cabeza no atada al 20 % ni introducir un desajuste de marcos de coordenadas, extrajo el residuo no atado puro de Irrlicht (delta = lm_head_irrlicht - embed_tokens_irrlicht) y lo injerto con una fuerza del 85 % sobre el promedio cinco vias.

Ajustes de muestreo recomendados: temperatura 0.8-1.0, Min-P 0.05 y Top-K 64.

## Capacidades
- Generacion de texto conversacional y escritura creativa: prosa vivida, naturalidad de chat y espontaneidad, segun la descripcion del autor.
- Roleplay con fidelidad de personaje: la cabeza no atada conservada al 85 % ayuda a que los personajes mantengan su personalidad, incluida la friccion o el tono negativo.
- Entrada de imagen y texto (pipeline image-text-to-text): la torre de vision se incluye en el merge.
- Razonamiento y logica: incorpora senales de Orion y Fenrir-X, descritos como fonde de logica y precision en detalles.
- Salida tipo "unhinged" y alta carga (high-heat): heredada de Wicked-Stuff, atenuada por el resto del mix.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se menciona.
- Capacidades multilingues: no disponibles.
- Modo thinking etiquetas think: no disponible; no se menciona.

## Casos de uso
- Escritura creativa asistida: novela, relato y fanfic. El modelo esta calibrado por el autor (cuantizacion DKL-18G de 4K y ajustes de muestreo ini-P/Top-K) para fidelidad de prosa y cohesion en contexto largo, lo que lo hace adecuado para continuaciones narrativas con voz consistente.
- Roleplay y chatbots de personaje: la preservacion al 85 % de la cabeza no atada del modelo Irrlicht refuerza la coherencia de personalidad, incluso en respuestas con friccion o desacuerdo, algo valioso en asistentes de acompanamiento.
- Generacion de dialogos para videojuegos: la combinacion de espontaneidad (Kitchoon) y logica (Fenrir-X) permite NPCs con voces distintas y respuestas no formulaicas.
- Analisis de imagenes con descripcion narrativa: el pipeline image-text-to-text permite, por ejemplo, comentar ilustraciones o generar captions estilizados en un flujo creativo.
- Brainstorming y generacion de ideas de guion: la mezcla de cinco estilos distintos amplia la diversidad de salidas y reduce la monotonía de respuesta tipica de modelos base.
- Revision editorial asistida de tono y coherencia: util para comprobar si un personaje mantiene su voz a lo largo de un texto, gracias a la sensibilidad al personaje heredada de Irrlicht.
- Despliegue en hardware de consumo: las cuantizaciones GGUF (18,24 GB personalizada y linea de Bartowski) permiten ejecutar el modelo en GPU de 24 GB con llama.cpp o interfaces compatibles, lo que viabiliza prototipos locales de escritura y chat.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; la cuantizacion personalizada DKL-18G ocupa ~18,24 GB en disco. Para el repo completo en safetensors (53,1 GB) harian falta aproximadamente 53 GB o mas de memoria/almacenamiento, dependiendo del formato.
- GPU recomendadas: no disponible en la informacion.
- GPU de consumo: con la cuantizacion de ~18 GB cabe previsiblemente en GPUs de 24 GB, aunque el autor no lo indica explicitamente; no hay confirmacion para tarjetas menores.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante los GGUF de armstrong64 y bartowski; vLLM y TGI no mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voidspark-26B-A4B | 26B totales / 4B activos | no disponible | sin benchmarks | no disponible | HF (112 descargas, 5 likes) |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B / 4B | no disponible | sin benchmarks | no disponible | HF |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B / 4B | no disponible | sin benchmarks | no disponible | HF |
| ReadyArt/Wicked-Stuff-26B-A4B-Final | 26B / 4B | no disponible | sin benchmarks | no disponible | HF |

Los padres del merge son los modelos mas directamente comparables; no hay datos cuantitativos publicados para establecer diferencias de rendimiento.

## Limitaciones y advertencias
- Modelo de merge de cinco padres: las capacidades son emergentes y no se han medido con benchmarks, por lo que el rendimiento real en tareas concretas es incierto.
- Alucinacion: el propio autor senala que uno de los padres (Kitchoon) es mas propenso a alucinar detalles y fallar en logica; aunque el merge busca compensarlo, el riesgo persiste.
- Sesgos: no hay informacion disponible.
- Contexto e idiomas: no disponibles; el modelo parece orientado a ingles por la documentacion y los modelos padre, pero no se confirma.
- Licencia no disponible: impide verificar si el uso comercial esta permitido; conviene consultar las licencias de los cinco modelos padre antes de desplegar en produccion.
- Tono: hereda material "unhinged" de Wicked-Stuff, lo que puede ser inapropiado para audiencias generales o entornos corporativos sin filtrado previo.
- Cabeza no atada injertada: el proceso de injerto residual al 85 % es experimental y no hay evaluacion publicada de su efecto.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- GGUF personalizado DKL-18G: https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- GGUF adicionales de Bartowski: https://huggingface.co/bartowski/armstrong64_Voidspark-26B-A4B-GGUF
- Paper del metodo Karcher Mean: https://arxiv.org/abs/2603.04972
- Repositorio mergekit: https://github.com/arcee-ai/mergekit
- Modelo base Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Modelo base TheDrummer/Orion-26B-A4B-v1.1: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo base ReadyArt/Wicked-Stuff-26B-A4B-Final: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-Final
- Modelo base SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP: https://huggingface.co/SubMaroon/Kitchoon-V5.1-Clean-26B-A4B-EXP
- Modelo base Vortex5/Fenrir-X-26B-A4B: https://huggingface.co/Vortex5/Fenrir-X-26B-A4B
