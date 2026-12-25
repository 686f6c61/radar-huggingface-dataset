# meltingfeet/Backup2026-12-22-Lffyfx-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Backup2026-12-22-Lffyfx-35B-A3B-Uncensored-Genesis-BF16-Safetensors es una publicacion de respaldo (backup) en Hugging Face del modelo HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen4 y ajustado para eliminar filtros de contenido ("uncensored"). Lo distribuye el usuario meltingfeet bajo una licencia personalizada apache-2.0-with-hauhaucs-attribution, con acceso restringido mediante aceptacion de condiciones en la plataforma.

El modelo combina arquitectura Mixture-of-Experts (etiqueta qwen4_moe) con una nomenclatura de 35B-A3B, es decir, aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque los metadatos del Hub declaran 56.823.261.843 parametros en los pesos completos, lo que apunta a un conjunto multimodal con torre de vision y proyecciones adicionales. Incorpora soporte declarado para vision, prediccion multi-token (mtp), agentes, generacion de codigo y conversacion orientada a rol (roleplay).

Su relevancia radica en ser una variante sin censura de un modelo Qwen4 multimodal con ventana de contexto amplia y pensada para despliegue en vLLM, y en que su publicacion se asocia a un paper arXiv (2605.29843) listado en las etiquetas. No obstante, al tratarse de un backup con 0 descargas y 0 likes, la trazabilidad y el mantenimiento no estan garantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (tag qwen4_moe) con vision y prediccion multi-token (mtp) |
| Parametros totales | 56.823.261.843 segun metadatos del Hub; la nomenclatura del modelo indica ~35B |
| Parametros activos | ~3B (según nomenclatura A3B; no disponible en metadatos detallados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo (pesos safetensors en BF16); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (tag license:other), acceso restringido (gated) |
| Formato de pesos | safetensors (BF16), 113.7 GB en el repositorio |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo Qwen4 con arquitectura MoE multimodal: procesa imagenes y texto (pipeline image-text-to-text) mediante una torre de vision y proyecciones hacia un nucleo de expertos dispersos. La etiqueta "mtp" sugiere la inclusion de modulos de prediccion multi-token, una tecnica habitual para acelerar la decodificacion especulativa en modelos generativos. La nomenclatura 35B-A3B define unos 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque los metadatos del Hub elevan la cuenta a 56.823.261.843, probablemente por la inclusion de la torre de vision y otros componentes.

El modelo es un finetune de HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16, una variante ajustada para reducir negativas y rechazos ("Agressive"). No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO; el ajuste "uncensored" suele realizarse mediante fine-tuning supervisado o preferencias sobre datasets que evitan respuestas de rechazo, pero la informacion concreta no esta publicada en la ficha disponible. La publicacion enlaza con el paper arXiv:2605.29843 en sus etiquetas.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte declarado para roleplay y RP.
- Procesamiento multimodal image-text-to-text: entrada de imagenes combinada con texto.
- Generacion y asistencia de codigo.
- Uso en flujos agenticos (tag "agentic") y razonamiento de multiples pasos.
- Prediccion multi-token (mtp) para acelerar la generacion.
- Soporte multilingue con enfasis en ingles y chino.
- Variante "uncensored" disenada para reducir rechazos en prompts sensibles o de rol.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con vLLM (tag vllm).
- Capacidades especificas de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste "Agressive" y la naturaleza "uncensored" permiten mantener personajes y tramas sin rechazos por contenido sensible, lo que encaja con generacion de ficcion y juegos de rol conversacionales.
- Asistencia de codigo en entornos experimentales: su soporte de codigo y arquitectura MoE con ~3B activos lo hacen viable para autocompletado y explicacion de codigo en pipelines locales de desarrollo.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite integrar el modelo en herramientas que extraen descripciones, resumenes o etiquetas de imagenes, combinando entrada visual con instrucciones en lenguaje natural.
- Agentes conversacionales de multiples pasos: el tag "agentic" y la ventana de contexto (no disponible) apuntan a su uso en orquestadores de agentes que requieran descomposicion de tareas, siempre que se verifique el soporte real de tool calling.
- Investigacion sobre alineacion y filtros de seguridad: al ser una variante "uncensored" de un modelo base, resulta util para estudiar el efecto del fine-tuning en la tasa de rechazos y en la utilidad percibida por usuarios, comparando contra el modelo base Qwen4.
- Generacion de contenido creativo multilingue (ingles/chino): para equipos que necesiten redaccion creativa en ambos idiomas sin restricciones fuertes, manteniendo el soporte multilingue declarado.
- Prototipado en vLLM para despliegue de modelos MoE multimodales: permite probar servicios de inferencia con tensor parallelism en BF16 antes de decidir cuantizacion a 8 o 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113 GB de pesos, por lo que se necesita al menos un conjunto de GPUs con ~120 GB agregados (por ejemplo, 2x A100 80GB o 2x H100 80GB) para inferencia completa en BF16.
- Para cuantizacion a 8 bits o 4 bits no hay pesos publicados en este repo, pero se estimaria aproximadamente 35-60 GB (8 bits) y 18-30 GB (4 bits) segun arquitectura MoE, lo que permitiria un solo A100 80GB o H100 en 8 bits y posiciones cercanas a una RTX 4090 24GB solo en 4 bits con descarga de expertos.
- GPU recomendadas: A100 80GB (x2), H100 80GB (x2), H200/L40S para despliegues multiusuario; consumer GPU solo con cuantizacion agresiva y soporte MoE en vLLM o llama.cpp.
- Opciones de despliegue: vLLM (etiqueta vllm), Hugging Face Inference Endpoints (etiqueta endpoints_compatible), transformers con cuantizacion y llama.cpp/ollama solo si existen conversion a GGUF (no disponibles aqui).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Descarga del repositorio: ~113.7 GB, conviene almacenamiento NVMe y buena interconexion (NVLink) para tensor parallelism.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Backup2026-12-22-Lffyfx-35B-A3B-Uncensored-Genesis-BF16 | 56.8B totales (metadatos Hub), ~3B activos | no disponible | Si (image-text-to-text) | apache-2.0-with-hauhaucs-attribution, gated | Hugging Face (gated) |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | ~35B totales segun nombre, MoE | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| Familia Qwen4 base | no disponible | no disponible | no disponible | segun modelo Qwen4 original | Hugging Face / repositorios Alibaba |
| Variantes Qwen3/Qwen2.5 MoE de gran tamano (~30B-A3B) | ~30B totales, ~3B activos | 32k-128k segun variante (no verificado para este modelo) | no | Apache 2.0 en versiones base | Hugging Face |

Nota: las filas comparativas sobre Qwen4 base y Qwen3 MoE se indican solo como referencia de categoria; no se dispone de datos verificados en la informacion proporcionada para esos modelos concretos.

## Limitaciones y advertencias

- Licencia personalizada "apache-2.0-with-hauhaucs-attribution": es necesario revisar los terminos de atribucion exigidos por HauhauCS antes de uso comercial o redistribucion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en pipelines de CI.
- Publicacion de respaldo ("Backup") con 0 descargas y 0 likes: se desconoce si es un snapshot oficial del modelo base o una replica no mantenida; no hay garantias de integridad ni de actualizaciones.
- Variante "uncensored"/"Agressive": puede producir contenido sensible, sesgado o inapropiado; el riesgo de alucinacion y de respuestas ofensivas es elevado en produccion sin capas de filtrado adicionales.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero al derivar de un modelo entrenado en gran parte en ingles y chino, cabe esperar sesgos linguisticos y culturales.
- Cobertura de idiomas: ingles y chino como principales; el soporte multilingue para espanol y otras lenguas no esta verificado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin medicion empirica.
- No hay resultados de benchmark publicados: la comparacion de rendimiento frente a modelos similares requiere evaluacion propia.
- El tamano de 113.7 GB en safetensors BF16 exige infraestructura de GPU dedicada; no es apto para consumer hardware en formato nativo.
- El repo no publica cuantizaciones alternativas (GGUF, AWQ, GPTQ), lo que limita su despliegue directo en llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-22-Lffyfx-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base declarado: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Paper arXiv: https://arxiv.org/abs/2605.29843
- Repositorio de referencia vLLM: https://github.com/vllm-project/vllm
- Documentacion de transformers: https://huggingface.co/docs/transformers/index
