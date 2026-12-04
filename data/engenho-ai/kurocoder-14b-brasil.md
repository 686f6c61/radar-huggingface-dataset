# engenho-ai/KuroCoder-14B-Brasil

## Resumen

KuroCoder-14B-Brasil es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-14B-Instruct desarrollado por Engenho AI dentro de su linea denominada "Linha Kuro". El modelo se presenta como un especialista en ingenieria de software, arquitectura de sistemas, auditoria criptografica y sistemas embarcados, con enfasis en lenguajes como Rust, Python y C/C++ y en plataformas como ESP32. Está publicado bajo licencia Apache 2.0 y soporta los idiomas portugués e inglés.

Con 14.770.033.664 parametros totales (aproximadamente 14,77 mil millones), se posiciona en la gama media de modelos de codigo, lo que permite desplegarlo en hardware relativamente modesto si se recurre a cuantizacion. El autor distribuye versiones GGUF oficiales pensadas para GPUs de 8 GB de VRAM,incluida la AMD Radeon RX 580, lo que lo hace atractivo para entornos de desarrollo local con recursos limitados.

Su relevancia actual radica en la combinacion de un modelo base solido para generacion de codigo con un enfoque declarado en ciberseguridad y sistemas embebidos, ademas de un esfuerzo explicito por ofrecer artefactos cuantizados listos para usar en herramientas como llama.cpp, LM Studio, KoboldCpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-14B-Instruct) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q3_K_S (6,20 GB), Q3_K_M (6,84 GB), Q4_K_M (~7,4 GB); safetensors en el repo |
| Idiomas soportados | pt, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de la familia Qwen2.5, por lo que hereda su arquitectura de atencion estandar y su tokenizador. La model card no detalla el proceso de ajuste fino llevado a cabo por Engenho AI: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

Lo unico documentado a nivel de entrenamiento es el modelo base del que parte y el enfasis tematico del ajuste: ingenieria de software, arquitectura de sistemas, auditoria criptografica y sistemas embarcados. La ausencia de detalles sobre el dataset y el procedimiento de entrenamiento limita la capacidad de evaluar la calidad y el alcance real del fine-tune.

## Capacidades

- Generacion de texto y codigo en Rust, Python, C y C++.
- Razonamiento sobre arquitectura de sistemas y diseno de software.
- Soporte declarado para tareas de auditoria criptografica.
- Trabajo con sistemas embebidos, mencionando ESP32 de forma explicita.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Capacidades multilingues limitadas a portugues e ingles.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia en desarrollo de firmware para ESP32: el modelo puede generar y revisar codigo C/C++ orientado a microcontroladores, aprovechando su especializacion declarada en sistemas embebidos.
- Revision de codigo en Rust y Python: adecuado para tareas de refactorizacion y deteccion de patrones problematicos en proyectos de ambos lenguajes.
- Auditoria de implementaciones criptograficas: el modelo esta orientado a revisar el uso de primitivas criptograficas y detectar malas practicas en el codigo, aunque sus resultados deben validarse manualmente.
- Desarrollo local en equipos con GPU de 8 GB: gracias a las cuantizaciones GGUF Q3 y Q4, puede ejecutarse en una RX 580 o GPUs consumer equivalentes mediante llama.cpp con backend Vulkan.
- Documentacion tecnica bilingue portugues-ingles: util para equipos lusofonos que necesitan generar documentacion o comentarios de codigo en ambos idiomas.
- Integracion en asistentes de IDE o entornos como LM Studio, KoboldCpp u Ollama: el formato GGUF y su tamano permiten desplegarlo como asistente de programacion local sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como MMLU, HumanEval o GSM8K, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q3_K_S ~6,6 GB, Q3_K_M ~7,3 GB, Q4_K_M ~7,4 GB (cifras aportadas por el autor).
- GPU recomendadas por el autor: AMD Radeon RX 580 8 GB (backend Vulkan). Para el modelo en precision completa o semi-precision se requeriria hardware de mayor capacidad (no especificado).
- Cabe en GPU consumer de 8 GB de VRAM con las cuantizaciones Q3 y Q4 indicadas.
- Opciones de despliegue: llama.cpp (recomendado con `-ngl 99` y Vulkan en AMD Polaris), LM Studio, KoboldCpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KuroCoder-14B-Brasil | 14,77 B | no disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-Coder-14B-Instruct (base) | ~14,7 B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparacion se limita al modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni referencias a otros modelos comparables.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Qwen2.5-Coder, puede heredar los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de auditoria criptografica donde una recomendacion incorrecta puede tener consecuencias de seguridad.
- Idiomas soportados limitados a portugues e ingles; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar su uso en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen2.5-Coder-14B-Instruct antes de un uso comercial.
- No hay benchmarks publicados que respalden las capacidades declaradas; el rendimiento real en ciberseguridad y sistemas embebidos no esta cuantificado.
- El modelo tiene muy pocas interacciones en Hugging Face (1 like, 1202 descargas), lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/engenho-ai/KuroCoder-14B-Brasil
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
