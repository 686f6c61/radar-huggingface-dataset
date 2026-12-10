# Jerimyhawk/Qwen4-35B-A3B-RP-Uncensored-BCQ

## Resumen

Qwen4-35B-A3B-RP-Uncensored-BCQ es una cuantizacion en formato BCQ del modelo master-is-six/Qwen4-35B-A3B-RP-Uncensored, un fine-tune orientado a roleplay y contenido sin censura de la familia Qwen4. El autor de la cuantizacion es Jerimyhawk, y el artefacto esta empaquetado especificamente para el motor de inferencia PreonStar, que ejecuta sobre Vulkan y esta pensado para hardware de consumo. El repositorio ocupa 25,1 GB y fue publicado el 10 de diciembre de 2026.

El modelo subyacente es un Mixture of Experts de 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token (de ahi el sufijo A3B), lo que lo situa en la categoria de MoE disperso con coste de inferencia proximo a un modelo denso de 3B. La cuantizacion BCQ aplica un objetivo de 2,67 bits por peso en las capas de expertos, con una tabla N-gram PLE en q4, una cabeza de borrador MTP en formato pv2 y agrupamiento de salida FlashHead activado.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantizacion poco extendido (BCQ) y un runtime alternativo (PreonStar sobre Vulkan) que compiten con las rutas habituales de llama.cpp, GGUF y vLLM; por otro, el modelo base es un fine-tune sin censura, lo que condiciona fuertemente su uso en produccion. La informacion publica disponible es escasa: no hay model card detallada del fine-tune, ni benchmarks, ni licencia declarada en el repositorio de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen4 (qwen4_moe) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B por token (sufijo A3B) |
| Longitud de contexto | 65 536 tokens (valor de `--ctx` en el comando de ejemplo de PreonStar) |
| Tipos de cuantizacion | BCQ con objetivo de 2,67 bits por peso en expertos; tabla PLE N-gram en q4; cabeza MTP en pv2 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | BCQ (formato propietario de PreonStar; no es safetensors ni GGUF estandar) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token a un orden de magnitud similar al de un modelo denso de 3B. El fine-tune master-is-six/Qwen4-35B-A3B-RP-Uncensored esta orientado a roleplay y a la eliminacion de filtros de rechazo, aunque no se dispone de detalles sobre el dataset de ajuste, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion BCQ, generada con Trecto34/bcq-quant, aplica un esquema de cuantizacion post-entrenamiento con objetivo de 2,67 bits por peso en las capas de expertos, lo que explica el tamano de 25,1 GB del repositorio. Incluye tres componentes tecnicos destacables: una tabla N-gram PLE (probablemente positional/lookup embedding) cuantizada a q4, una cabeza de decodificacion especulativa MTP (multi-token prediction) en formato pv2 que permite lanzar borradores de 5 tokens con margen 1,0, y agrupamiento de salida FlashHead para reducir el coste de la capa de proyeccion final. El pulido P5 esta desactivado en esta build.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Roleplay y conversacion multi-turno sin filtros de rechazo, objetivo principal del fine-tune.
- Decodificacion especulativa mediante cabeza MTP integrada (borradores de 5 tokens).
- Contexto largo de hasta 65 536 tokens en la configuracion de ejemplo.
- Capacidades multilingues: no disponibles en la informacion publicada.
- Tool calling / function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta ajustado especificamente para personajes y conversaciones largas sin rechazos, y el contexto de 65 536 tokens permite mantener arcos narrativos extensos con memoria de sesion.
- Generacion creativa sin restricciones: util para escritura de ficcion, guiones o contenido adulto donde los modelos alineados rechazan peticiones; el fine-tune uncensored elimina esa friccion.
- Despliegue en hardware de consumo: al ser un MoE de 3B activos cuantizado a 2,67 bits, el runtime PreonStar sobre Vulkan permite ejecutarlo en GPUs de gama alta para consumidor, algo inviable con el modelo en precision completa.
- Prototipado de motores de inferencia alternativos: sirve como banco de pruebas para evaluar PreonStar frente a llama.cpp o vLLM en terminos de throughput y calidad tras cuantizacion agresiva.
- Investigacion sobre cuantizacion extrema: el formato BCQ a 2,67 bits es un caso de estudio para medir la degradacion de calidad en MoE con cuantizacion por debajo de 3 bits.
- Chat local con privacidad: al ejecutarse en un solo equipo con Vulkan, los datos no salen de la maquina, adecuado para conversacion sensible o experimentacion personal.
- Generacion de dialogos para videojuegos o mods: el sesgo a roleplay y la ausencia de censura encajan con NPCs y narrativa ramificada en proyectos independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 25,1 GB, por lo que se necesita al menos ~26-28 GB de VRAM para cargar los pesos, mas overhead de contexto KV cache para 65 536 tokens (que puede anadir varios GB adicionales).
- GPU recomendadas: RTX 4090 (24 GB) queda justa y probablemente requiera reducir contexto; RTX 5090 o GPUs con 32 GB o mas son el objetivo realista; A100 40/80 GB y H100 para despliegue profesional.
- Cabe en consumer GPU: si, en tarjetas de 32 GB o mas; en 24 GB solo con contexto reducido o tecnicas de offload.
- Opciones de despliegue: PreonStar (p36-server con backend Vulkan) es el runtime nativo del formato BCQ; no es compatible directamente con llama.cpp, Ollama, vLLM ni TGI sin reconversion.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP con 5 tokens de borrador deberia mejorar el throughput frente a decodificacion autoregresiva pura, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-BCQ | 35B | ~3B | 65 536 | no disponible | BCQ |
| Qwen4-35B-A3B-RP-Uncensored (base) | 35B | ~3B | no disponible | no disponible | safetensors (presumible) |
| MoE densos de ~30-35B con cuantizacion GGUF | ~30-35B | denso | variable | variable | GGUF |

No se dispone de datos de rendimiento comparativo ni de especificaciones verificadas de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune elimina los filtros de rechazo, por lo que puede generar contenido ofensivo, sexual explicito o danino sin advertencia; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Licencia no declarada: la ausencia de licencia explicita impide determinar si el uso comercial esta permitido; hay que contactar con el autor o asumir riesgo legal.
- Cuantizacion muy agresiva (2,67 bits por peso): es previsible una degradacion notable de la calidad, coherencia y adherencia a instrucciones frente al modelo base, especialmente en razonamiento complejo y codigo.
- Formato propietario: los pesos BCQ solo se cargan con PreonStar; no hay ruta directa a llama.cpp, vLLM u Ollama, lo que limita portabilidad y ecosistema de herramientas.
- Sin benchmarks: no hay evidencia publicada de rendimiento, por lo que cualquier evaluacion de calidad debe hacerse por cuenta propia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y probablemente amplificado por la cuantizacion extrema y la falta de alineacion.
- Idiomas no declarados: no se puede garantizar un rendimiento aceptable fuera del ingles o el chino sin evaluacion previa.
- Repositorio sin descargas ni likes y publicado recientemente: senal de poca validacion por parte de la comunidad; tratar como artefacto experimental.
- El contexto de 65 536 tokens es la configuracion del comando de ejemplo, no una especificacion oficial del modelo base; verificar el limite real antes de disenar aplicaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jerimyhawk/Qwen4-35B-A3B-RP-Uncensored-BCQ
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Motor PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantizacion BCQ: https://github.com/Trecto34/bcq-quant.git
