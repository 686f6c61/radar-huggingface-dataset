# halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF es una cuantizacion en formato GGUF de un merge de modelos derivado de la familia Qwen4, concretamente de la variante MoE de 35 mil millones de parametros totales con 3 mil millones activos (sufijo A3B). Lo publica el usuario halfbit en Hugging Face y combina dos linajes: por un lado, una version "abliterated" (con las direcciones de rechazo suprimidas) sometida a un proceso denominado GSQ-RCO, y por otro un adaptador LoRA orientado a tareas de programacion y agentes (omp-v3) del usuario wolfiesch.

El modelo hereda la arquitectura MoE de Qwen4 y anade dos modificaciones de peso: la eliminacion de los mecanismos de rechazo mediante tecnicas de abliteration y la fusion de un LoRA especializado en codigo y flujos de agente. El resultado se distribuye exclusivamente en GGUF, con un tamano de repositorio de 16,1 GB, lo que sugiere cuantizaciones de 4 a 8 bits sobre los 35B totales.

Su relevancia actual reside en que ofrece un modelo MoE de contexto amplio, sin censura y afinado para programacion, ejecutable en hardware de consumo mediante llama.cpp u Ollama. No obstante, el acceso esta restringido (gated) y los datos de benchmarks, idiomas y composicion del entrenamiento no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen4 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; tamano de repo 16,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer con mezcla de expertos (MoE), en la que solo se activa una fraccion de los parametros por token (aproximadamente 3B de 35B), lo que reduce el coste computacional en inferencia manteniendo una capacidad total elevada. Sobre esta base se aplican dos transformaciones sucesivas: primero una abliteration que suprime las direcciones de activacion asociadas al rechazo de peticiones, y despues un proceso etiquetado como GSQ-RCO (cuyos detalles tecnicos no se especifican en la informacion disponible).

Sobre ese modelo abliterated se fusiona el LoRA omp-v3, orientado a tareas de programacion y de agente. La ficha no proporciona el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Los tags incluyen dos referencias arXiv (2604.18556 y 2605.00649) que probablemente documentan las tecnicas GSQ y RCO, pero su contenido no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto general en formato conversacional y de completado.
- Razonamiento multi-paso y soporte para flujos de agente (tag coding-agent).
- Generacion y asistencia en programacion, reforzada por el LoRA omp-v3.
- Comportamiento sin censura (uncensored/abliterated): responde a peticiones que un modelo alineado rechazaria.
- Capacidad MoE con activacion dispersa, que favorece el throughput en inferencia.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Asistencia de programacion en local: el modelo puede integrarse en editores o CLI para autocompletado y generacion de funciones, aprovechando el LoRA omp-v3 orientado a codigo y su formato GGUF para ejecucion en estaciones de trabajo sin GPU de datacenter.
- Pipelines de agente autonomo: su orientacion a coding-agent permite encadenar pasos de planificacion, escritura de codigo y ejecucion de herramientas en tareas de automatizacion de desarrollo.
- Procesamiento por lotes en hardware de consumo: al ser un MoE con 3B activos, ofrece un equilibrio entre calidad y velocidad adecuado para generar grandes volumenes de texto en una RTX 4090 o similar.
- Investigacion sobre alineacion y abliteration: sirve como objeto de estudio para comparar el comportamiento de un modelo con rechazo suprimido frente a su version original, en entornos controlados.
- Generacion de contenido creativo sin restricciones editoriales: util para guiones, narrativa o dialogos donde el modelo base rechazaria ciertos temas, siempre con supervision humana.
- Despliegue en entornos air-gapped: al distribuirse en GGUF y ejecutarse con llama.cpp, puede operar sin conexion en infraestructuras aisladas, algo relevante para equipos con requisitos de privacidad.
- Prototipado rapido de asistentes tecnicos: su contexto y su perfil de programacion permiten montar demos de asistente de documentacion o de refactorizacion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con un repositorio de 16,1 GB, las cuantizaciones de 4 bits rondarian los 16-20 GB de VRAM; las de 8 bits requeririan aproximadamente 35-40 GB.
- GPU recomendadas: para cuantizaciones 4-bit, una RTX 4090 (24 GB) o RTX 3090 (24 GB) serian suficientes; para 8-bit, una A100 40 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizacion 4-bit; en 16 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles; al activar solo 3B parametros por token, se espera un throughput superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Abliterated + LoRA de codigo, acceso gated |
| Modelo base Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | safetensors y otros | Version original alineada, sin abliteration |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Linaje abliterated sin el LoRA omp-v3 |
| wolfiesch/Qwen4-35B-A3B-omp-v3-lora | LoRA sobre 35B-A3B | no disponible | no disponible | LoRA | Adaptador de codigo/agente sin abliteration |

## Limitaciones y advertencias

- La abliteration suprime los rechazos de seguridad: el modelo puede generar contenido danino, ofensivo o ilegal sin filtros, lo que exige supervision y politicas de uso estrictas.
- Riesgo elevado de alucinacion, especialmente en dominios factuales, agravado por la falta de datos de entrenamiento publicados.
- No hay informacion sobre idiomas soportados ni sobre el contexto maximo real, lo que impide garantizar un rendimiento multilingue o conversaciones largas.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Aunque la licencia declarada es Apache 2.0, conviene verificar que las condiciones del modelo base y del LoRA permitan uso comercial, dado que el merge combina varios linajes.
- La ausencia de benchmarks y de documentacion tecnica detallada impide validar su calidad frente a alternativas; no se recomienda para produccion sin evaluacion propia.
- Al ser un merge de LoRA y abliteration, puede presentar degradacion en tareas de razonamiento o coherencia respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Modelo base (abliterated GSQ-RCO): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- LoRA de codigo/agente: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Paper GSQ (referencia en tags): https://arxiv.org/abs/2604.18556
- Paper RCO (referencia en tags): https://arxiv.org/abs/2605.00649
