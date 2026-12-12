# EldritchLabs/MultiFusion-Prototype-26B-A4B

## Resumen

MultiFusion-Prototype-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) obtenido mediante fusión de pesos de ocho modelos derivados de la familia Gemma 4. Lo publica EldritchLabs, un autor independiente centrado en modelos de escritura creativa y roleplay, y emplea la herramienta mergekit-exp con el método propietario Multi Fusion v4 (Multi-Donor Monte Carlo Pareto MoE/Dense Telemetry Engine). El resultado es un modelo especializado en generación de ficción, narrativa, roleplay y escritura vívida, sin censura y orientado a géneros como terror, suspense, romance y ciencia ficción.

El modelo parte de una arquitectura de 26 000 millones de parámetros totales con aproximadamente 4 000 millones activos por token (la nomenclatura A4B lo indica), y se distribuye en safetensors de precisión bfloat16 con un tamaño de repositorio de 39,1 GB. Su ventana de contexto, según la configuración de fusión, apunta a 131 072 tokens (128K), aunque no se confirma explícitamente en la model card. Está pensado para inglés y su licencia es Apache 2.0.

Es relevante ahora porque ejemplifica una tendencia creciente: la fusión experimental de modelos como vía de bajo coste para obtener capacidades especializadas (escritura creativa, personajes, continuidad narrativa) sin entrenamiento adicional. El propio autor lo describe como un prototipo descartado frente a su modelo Erebus RP Engine, con más rechazos que la variante della, y advierte que el flag is_moe se desactivó por error durante la fusión, lo que añade incertidumbre sobre su comportamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE basado en Gemma 4 (config YAML declara MistralForCausalLM, probablemente por compatibilidad de mergekit) |
| Parametros totales | 26B (aproximado, segun nomenclatura) |
| Parametros activos | ~4B (aproximado, segun nomenclatura A4B) |
| Longitud de contexto | 131 072 tokens (segun power_of_two_scale de la configuracion; no confirmado en model card) |
| Tipos de cuantizacion | El repo contiene safetensors en bfloat16; no se publican GGUF ni otras cuantizaciones propias (uno de los donantes era GGUF Q8_0) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Tamano del repositorio | 39,1 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. Se construye con mergekit-exp aplicando el método Multi Fusion v4, que combina ocho donantes (Erebus RP Engine, Goetia v1.7, Kitchoon V3, Gemma4-Writer, Gemma-4-Vain, gemma4-26b-fiction, Wicked-Stuff v3.0 y Gemory-SOMPOA) sobre una base Erebus-RP-Engine-26B-A4B_karcher. La configuración usa optimización Monte Carlo con 64 ensayos Dirichlet, métrica de importancia pareto_auto, un tukey_fence de 1,5 para descartar valores atípicos, inversión de conflictos de signo (sce_inversion_mode) y blend_experts para alinear expertos correspondientes entre donantes. El dtype de entrada es float32 y la salida bfloat16.

La arquitectura subyacente es la de Gemma 4 en configuración MoE, con enrutamiento por métrica (router_strategy: metric, router_metric: pareto_auto). No obstante, el autor indica que el flag is_moe se estableció a false por error, lo que puede haber alterado el tratamiento de las matrices de enrutamiento y, por tanto, el comportamiento final del modelo. No hay información sobre datos de entrenamiento, número de tokens, RLHF o DPO, ya que al ser una fusión hereda las capacidades de los donantes sin un pipeline de alineamiento propio documentado.

## Capacidades

- Generación de texto narrativo y ficción en inglés: relatos, novelas, escenas, subtramas y continuaciones.
- Roleplay y conversación multi-turno con personajes, incluyendo estilos oscuros, romance, suspense y ciencia ficción.
- Escritura vívida y prosa descriptiva (vivid prosing, vivid writing), según los tags del autor.
- Generación de tramas y subtramas (plot generation, sub-plot generation).
- Modo sin censura (uncensored) con lenguaje explícito y blasfemias (swearing).
- Capacidad multimodal heredada del pipeline image-text-to-text de Gemma 4 (entrada de imagen y texto), aunque no se detalla su alcance.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades matemáticas y de código: no documentadas específicamente; heredadas de los donantes sin garantía.

## Casos de uso

- Escritura de ficción por capítulos: el modelo puede continuar escenas y mantener coherencia de personajes y trama gracias a su ventana de contexto de hasta 128K tokens, adecuada para manuscritos largos.
- Roleplay conversacional: sirve para construir chatbots de personajes con personalidad definida, útil en plataformas de ocio interactivo y juegos de rol por texto.
- Generación de tramas y subtramas para guionistas: permite explorar variantes argumentales y arcos secundarios a partir de un brief, aprovechando su especialización en narrativa.
- Contenido de terror y suspense: su entrenamiento orientado a dark writing y horror lo hace apto para relatos de género y experiencias inmersivas.
- Asistencia a escritores en fase de borrador: puede producir prosa vívida y descripciones sensoriales que el autor luego edita, reduciendo el bloqueo creativo.
- Prototipado de videojuegos narrativos: integrable vía transformers para generar diálogos y descripciones de escenas en motores de aventura conversacional.
- Investigación sobre fusión de modelos: útil como caso de estudio de mergekit-exp y del método Multi Fusion v4 para analizar el impacto de configuraciones erróneas (is_moe: false).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 52 GB solo para pesos (26B × 2 bytes), más overhead de activaciones y KV cache; no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× RTX 4090/A6000 con tensor parallelism).
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; requeriría cuantización a 4-8 bits no publicada por el autor, o bien convertir los pesos con herramientas externas.
- Despliegue: transformers (librería declarada), potencialmente vLLM o TGI si la arquitectura MoE de Gemma 4 está soportada; llama.cpp/Ollama requerirían conversión a GGUF no incluida en el repo.
- Latencia y throughput: no disponibles; al ser MoE con ~4B activos, el coste por token debería ser inferior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultiFusion-Prototype-26B-A4B | 26B totales / ~4B activos | 128K (no confirmado) | Ficción, roleplay, sin censura | Apache 2.0 | Hugging Face, safetensors |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B / ~4B | no disponible | Roleplay, ficción | no disponible | Hugging Face |
| Naphula/Goetia-26B-A4B-v1.7 | 26B / ~4B | no disponible | Roleplay, escritura | no disponible | Hugging Face |
| ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final | 26B / ~4B | no disponible | Escritura creativa | no disponible | Hugging Face |

Los tres comparables son donantes directos del propio modelo, por lo que comparten base arquitectónica y especialización; la diferencia principal es que MultiFusion combina sus capacidades, aunque el autor señala que Erebus presenta menos rechazos.

## Limitaciones y advertencias

- El flag is_moe se desactivó por error durante la fusión, lo que puede degradar el enrutamiento de expertos y el rendimiento real frente a lo esperado.
- El autor lo describe como un prototipo descartado con más rechazos que la variante della, por lo que su fiabilidad conversacional es inferior a la de modelos de referencia.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación y de incoherencia narrativa en contextos muy largos, sin benchmarks que lo cuantifiquen.
- Modelo sin censura: puede generar contenido explícito, violento o blasfemo, inadecuado para aplicaciones de producción sin filtros adicionales.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de múltiples donantes conviene verificar las licencias de cada uno de ellos antes de desplegar.
- Tamaño de 39,1 GB en bf16 y ausencia de cuantizaciones oficiales dificultan el despliegue en hardware de consumo.
- La configuración declara MistralForCausalLM pese a ser Gemma 4, lo que puede causar incompatibilidades al cargar con transformers.
- Sin datos de benchmarks, evaluación de sesgos ni pruebas de seguridad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EldritchLabs/MultiFusion-Prototype-26B-A4B
- Herramienta de fusión mergekit-exp: https://github.com/EldritchLabs/mergekit-exp
- Modelo donante Erebus RP Engine: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Referencia del método Multi Fusion v4 (Slimaki-Tavern): https://huggingface.co/Naphula/Slimaki-Tavern-24B-v1.3
