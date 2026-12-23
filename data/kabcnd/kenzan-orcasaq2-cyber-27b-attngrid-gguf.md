# kabcnd/Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF

## Resumen

Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF es una cuantizacion GGUF de tipo IQ2_XXS del modelo OrcaSAQ-2-Cyber-27B-Uncensored, publicada por el usuario kabcnd en Hugging Face. El modelo base deriva de orcarouter/Qwen3.8-27B-Uncensored, una variante sin censura de la familia Qwen3.8 orientada a tareas de ciberseguridad. Con 27.320.697.856 parametros totales (unos 27,3 mil millones), el objetivo declarado de esta publicacion es ofrecer una version extremadamente comprimida que quepa en equipos con 16 GB de memoria unificada, especificamente Apple Silicon y Mac Mini M6, segun los tags del repositorio.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de ~27B sin censura, una cuantizacion agresiva IQ2_XXS con imatrix, y un conjunto de tecnicas etiquetadas como AttnGrid y PinGrid que, segun la nomenclatura del autor, modifican el comportamiento de la atencion. El repositorio ocupa 11,7 GB, lo que confirma que se trata de pesos cuantizados y no de los pesos completos en precision original.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los archivos. La licencia declarada es mitnc-1.0, una licencia personalizada que no debe confundirse con MIT estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8, segun el modelo base); modificaciones AttnGrid y PinGrid declaradas por el autor |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (con imatrix) |
| Idiomas soportados | en, ru, zh |
| Licencia | mitnc-1.0 (licencia personalizada, tag "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de la familia Qwen3.8, segun los metadatos del modelo base (orcarouter/Qwen3.8-27B-Uncensored). Sobre esa base, el autor aplica dos modificaciones que da a conocer mediante los tags "attngrid" y "pingrid", cuyo detalle tecnico no se documenta en la informacion disponible. El modelo ha sido sometido a un proceso de "uncensoring" (eliminacion de rechazos y filtros de seguridad) por parte de orcarouter, y posteriormente cuantizado a IQ2_XXS con una matriz de importancia (imatrix) por kabcnd.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado. Tampoco se documenta el metodo exacto de cuantizacion (herramienta utilizada, calibracion, etc.) mas alla de la mencion al imatrix. La cuantizacion IQ2_XXS es una de las mas agresivas del ecosistema llama.cpp/GGUF: reduce los pesos a aproximadamente 2 bits por parametro con bloques de escala y, en combinacion con imatrix, intenta preservar las capas mas sensibles. El resultado es un modelo de ~27B que ocupa 11,7 GB en disco, lo que permite cargarlo en equipos de 16 GB de memoria unificada.

## Capacidades

- Generacion de texto conversacional en ingles, ruso y chino.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.8.
- Orientacion a ciberseguridad: el nombre "Cyber" y los tags indican un ajuste especifico para tareas de seguridad ofensiva y defensiva, aunque no se detalla el alcance.
- Modo "uncensored": el modelo base ha sido modificado para reducir rechazos ante peticiones sensibles; esto afecta tanto a contenido de seguridad como a otros dominios.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Analisis de codigo y auditoria de seguridad: el modelo puede revisar fragmentos de codigo y sugerir vulnerabilidades o patrones de ataque, aprovechando su ajuste "Cyber" y su ventana de contexto (no documentada, pero heredada de Qwen3.8). Es adecuado para entornos de laboratorio y formacion en seguridad.
- Generacion de scripts de automatizacion en Python y shell: al estar basado en Qwen3.8, mantiene capacidad de generacion de codigo; la cuantizacion IQ2_XXS degrada algo la precision, por lo que conviene validar la salida en pipelines de CI/CD antes de ejecutarla.
- Asistente conversacional local en Mac con 16 GB: gracias a los 11,7 GB de pesos, puede ejecutarse en Apple Silicon (Mac Mini M6 segun los tags) mediante llama.cpp o Ollama, sin depender de la nube, lo que resulta util para prototipado y pruebas de privacidad.
- Investigacion sobre cuantizacion extrema: el modelo sirve como caso de estudio para medir la degradacion de un 27B al comprimirlo a IQ2_XXS con imatrix, comparando perplejidad y calidad de generacion frente a cuantizaciones Q4_K_M o Q8_0.
- Evaluacion de modelos sin censura en entornos controlados: util para investigadores que estudian el comportamiento de modelos "uncensored" en tareas de red teaming, con las advertencias legales y eticas correspondientes.
- Traduccion y generacion multilingue limitada (en, ru, zh): para equipos que trabajan con documentacion tecnica en esos tres idiomas y necesitan un modelo local sin conexion.
- Despliegue en entornos aislados (air-gapped): al ser GGUF y caber en 16 GB, puede ejecutarse en estaciones de trabajo sin acceso a Internet, algo relevante en laboratorios de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~11,7 GB de pesos en disco; en ejecucion, con overhead de contexto y KV cache, se recomienda al menos 14-16 GB de memoria unificada o VRAM.
- GPU recomendadas: cualquier GPU con >=16 GB de VRAM (RTX 4080, RTX 4090, RTX 5080, A100, H100). En Apple Silicon, equipos con 16 GB de memoria unificada o superior (Mac Mini M6 segun los tags del autor).
- Cabe en GPU consumer: si, en RTX 4080/4090 y modelos con 16 GB o mas; en GPUs de 8-12 GB no cabe sin offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp o Ollama.
- Latencia y throughput estimados: no disponibles. La cuantizacion IQ2_XXS reduce el ancho de banda de memoria necesario, lo que suele aumentar el throughput en comparacion con cuantizaciones mayores, pero a costa de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF | 27,3B | no disponible | IQ2_XXS | mitnc-1.0 | Gated en HF |
| OrcaSAQ-2-Cyber-27B-Uncensored-GGUF (base) | ~27B | no disponible | GGUF (varias) | no disponible | HF |
| Qwen3.8-27B-Uncensored (base original) | ~27B | no disponible | safetensors/GGUF | no disponible | HF |
| Qwen3-32B (referencia de la familia) | 32,8B | 32K-128K segun version | varias | Apache 2.0 (segun version) | Abierto |

La comparativa se limita a los modelos citados en los metadatos, ya que no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas como Llama 3.3 70B o Mistral Large. La principal diferencia frente a Qwen3-32B es la licencia personalizada (mitnc-1.0) y el ajuste "uncensored", que lo aleja de un uso comercial estandar.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS es muy agresiva: se espera una degradacion notable en razonamiento, matematicas y generacion de codigo frente a cuantizaciones Q4_K_M o superiores. No hay benchmarks publicados que cuantifiquen esta perdida.
- El modelo es "uncensored": puede generar contenido sensible o peligroso, incluyendo material de ciberseguridad ofensiva. Su uso en produccion requiere politicas de moderacion y supervision humana.
- Licencia mitnc-1.0: es una licencia personalizada, no MIT estandar. Antes de uso comercial es imprescindible revisar los terminos exactos del repositorio; el tag "other" en el Hub indica que no es una licencia OSI reconocida.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada en pipelines.
- Idiomas limitados a en, ru y zh: no hay soporte declarado para castellano, lo que reduce su utilidad en entornos hispanohablantes.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificar experimentalmente el limite real.
- Riesgo de alucinacion: inherente a los modelos de ~27B cuantizados a 2 bits; se recomienda validacion en tareas facticas.
- Las modificaciones AttnGrid y PinGrid no estan documentadas tecnicamente, por lo que su efecto sobre la calidad y la estabilidad no puede evaluarse a priori.
- El modelo base es una variante "uncensored" de Qwen3.8; la procedencia exacta del fine-tuning y los datos utilizados no estan disponibles, lo que dificulta evaluar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-OrcaSAQ2-Cyber-27B-AttnGrid-GGUF
- Modelo base (GGUF): https://huggingface.co/orcarouter/OrcaSAQ-2-Cyber-27B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
