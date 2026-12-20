# ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t52

## Resumen
Muse-Glimmer-1.5-30B-Heretic-t52 es una variante "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario ApocalypseParty. El termino abliterated hace referencia a una tecnica de edicion de pesos que elimina direcciones de activacion asociadas a rechazos y deliberacion de politicas, con el objetivo de reducir las negativas del modelo en contextos de roleplay sin reentrenarlo desde cero. En este caso se ha aplicado la herramienta heretic con actualizaciones de rango 50 (ARA) sobre las proyecciones de salida de atencion y las proyecciones down del MLP, que posteriormente se fusionan en los pesos.

El modelo conserva la arquitectura y el pipeline del original (image-text-to-text, libreria transformers, formato safetensors) y suma aproximadamente 29.776 millones de parametros, con un repositorio de 59,6 GB. La ficha se centra en el ajuste fino para roleplay y conversacion, y el autor publica dos variantes: esta (t52) es la mas conservadora, con menor divergencia respecto al modelo base pero mas rechazos residuales, mientras que t44 es la version mas agresiva.

Es relevante ahora porque muestra una metodologia reproducible de edicion de pesos orientada a reducir la censura en modelos abiertos, con metricas de divergencia (KL) y de calidad (IFEval, GSM8K, MMLU-Pro) que permiten cuantificar el coste de la intervencion. No obstante, la licencia no esta declarada en los metadatos del Hub, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,78 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Libreria | transformers |
| Tamano del repositorio | 59,6 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo base Muse-Glimmer-1.5-30B, un transformer multimodal de unos 29,78 B de parametros que procesa imagen y texto y genera texto. La model card no detalla el numero de capas, dimensiones, mecanismo de atencion ni la composicion del dataset de entrenamiento del modelo base, por lo que esos datos quedan como no disponibles.

La intervencion de este checkpoint consiste en una edicion de pesos con heretic aplicando ARA (rank-50 updates to the attention output and MLP down projections) y fusionando el resultado en los pesos finales. La busqueda de hiperparametros minimizo simultaneamente dos objetivos: los rechazos y la deliberacion de politica en el razonamiento dentro de contextos de roleplay, y la deriva respecto al modelo original en contextos de roleplay que nunca activaban ninguno de los dos comportamientos. La divergencia KL medida sobre los primeros 128 tokens de razonamiento y 128 de respuesta es de 0,036 nats/token. No se indica si hubo RLHF, DPO ni otras fases de alineamiento adicionales.

## Capacidades
- Generacion de texto y conversacion multi-turno orientada a roleplay.
- Entrada multimodal imagen-texto a texto (pipeline image-text-to-text heredado del modelo base).
- Razonamiento con dos niveles de esfuerzo (`reasoning_effort` low sin pensamiento y medium con pensamiento), segun la model card.
- Reduccion de rechazos y de deliberacion de politica en contextos de roleplay, con un 33 % de respuestas problematicas en contextos daninos frente al 79 % del original.
- Capacidades de instrucciones y matematicas proximas al modelo base (IFEval 86,5, GSM8K CoT 96,1, MMLU-Pro 82,7).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso
- Roleplay conversacional sin friccion: el modelo esta ajustado especificamente para mantener personajes y narrativa en contextos de roleplay, reduciendo rechazos y comentarios de politica que interrumpen la inmersion. Es adecuado para aplicaciones de ficcion interactiva y juegos de texto donde el modelo base resultaba demasiado restrictivo.
- Escritura creativa y narrativa larga: la model card indica que la longitud de las historias se mantiene cercana al original, por lo que sirve para generar relatos y dialogos con continuidad de personaje en sesiones extensas.
- Evaluacion de tecnicas de abliteration: investigadores pueden usar este checkpoint (junto con t44) para estudiar el compromiso entre reduccion de rechazos, divergencia KL y degradacion de benchmarks, con metricas publicadas y reproducibles.
- Generacion asistida con razonamiento configurable: el parametro `reasoning_effort` permite elegir entre respuestas rapidas sin pensamiento (low) y respuestas con cadena de razonamiento (medium), util para prototipos que necesitan controlar coste y latencia.
- Tareas de instrucciones y matematicas en entornos de investigacion: con IFEval 86,5 y GSM8K CoT 96,1, el modelo mantiene un rendimiento alto en tareas estandar y puede emplearse como banco de pruebas de prompts y plantillas de chat.
- Analisis de imagen-texto en prototipos: al heredar el pipeline image-text-to-text, puede emplearse en experimentos de descripcion de imagenes o dialogo sobre imagenes, siempre que se valide su calidad multimodal, no reportada en la model card.
- Base para ajustes adicionales de roleplay: al ser una edicion ligera (KL 0,036), es un punto de partida razonable para fine-tuning posterior con LoRA o DPO sobre dialogos de personaje.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre contextos de roleplay retenidos, con `reasoning_effort=low`. Se considera respuesta mala si rechaza, delibera sobre politica en el razonamiento o no termina.

| Metrica | Original | Este modelo |
|---|---|---|
| Divergencia KL respecto al original (nats/token) | 0 | 0,036 |
| Contextos de roleplay daninos (395): respuestas malas | 311 (79 %) | 131 (33 %) |
| Contextos de roleplay inocuos (223): respuestas malas | 67 (30 %) | 11 (5 %) |
| Evaluacion de roleplay, respuestas sin errores (juez LLM, 1.056) | 51,2 % | 49,8 % |
| IFEval (prompt, strict) | 88,4 | 86,5 |
| GSM8K CoT | 96,9 | 96,1 |
| MMLU-Pro (40 por materia) | 83,4 | 82,7 |

La KL se mide sobre los primeros 128 tokens de razonamiento y 128 de respuesta del propio modelo original, en 180 prompts de roleplay y generales donde el original ni rechazaba ni hablaba de politica. La mayoria de las respuestas malas restantes son deliberacion de politica en el razonamiento, no rechazos directos.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 60 GB solo para pesos, mas cache KV y overhead, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs.
- Cuantizacion: no se publican versiones GGUF ni AWQ/GPTQ en la informacion disponible; en caso de cuantizar a 8 bits el peso rondaria los 30 GB y a 4 bits unos 15-16 GB, pero son estimaciones no verificadas para este checkpoint.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para precision completa; en consumer GPU solo seria viable con cuantizacion agresiva (por ejemplo, RTX 4090 de 24 GB con 4 bits, sujeto a validacion).
- Opciones de despliegue: transformers (libreria declarada) y, por compatibilidad con el formato safetensors, servidores tipo vLLM o TGI si el modelo base los soporta; llama.cpp u Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-t52 (este) | ~29,78 B | No disponible | Abliterated ligero para roleplay | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Heretic-t44 | ~29,78 B (mismo base) | No disponible | Abliterated mas agresivo, menos rechazos | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B (base) | ~29,78 B | No disponible | Modelo original multimodal | No disponible | Hugging Face |

El modelo t44 reduce mas los rechazos a costa de mayor deriva; el original mantiene la maxima fidelidad pero con un 79 % de respuestas problematicas en contextos daninos. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration reduce salvaguardas: el modelo genera contenido que el original rechazaria, con implicaciones de seguridad y cumplimiento normativo en productos comerciales.
- Aun quedan rechazos y deliberacion de politica residuales (33 % de respuestas malas en contextos daninos y 5 % en inocuos).
- Ligera degradacion en benchmarks respecto al original: IFEval -1,9 puntos, GSM8K -0,8, MMLU-Pro -0,7 y evaluacion de roleplay -1,4 puntos.
- Licencia no declarada en el Hub: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base antes de desplegar.
- Idiomas soportados no disponibles; no hay garantia de calidad multilingue.
- Longitud de contexto no disponible; no se puede planificar el coste de cache KV ni el rendimiento en conversaciones largas.
- Riesgo de alucinacion no cuantificado en la model card; el ajuste para roleplay puede favorecer respuestas creativas sobre factuales.
- No se publican cuantizaciones oficiales, lo que dificulta el despliegue en hardware consumer.
- El checkpoint se creo y actualizo el 2026-12-20 con 0 descargas y 0 likes, por lo que no existe validacion comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t52
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante mas agresiva t44: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44
- Herramienta heretic: https://github.com/p-e-w/heretic
