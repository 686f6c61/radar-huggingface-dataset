# AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF

## Resumen

Inkling-2-Mini-Uncensored-BF16-GGUF es una cuantizacion GGUF publicada por AMAImedia sobre el modelo multimodal Inkling 2 Mini de Thinking Machines Lab. El modelo original es un transformer autoregresivo con arquitectura "looped" y capas feed-forward de mezcla de expertos (MoE) dispersa: 24 capas de pesos en las que las 12 intermedias se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token. Acepta entradas de texto e imagen y genera texto, y esta pensado para uso conversacional, agentes, tool use y asistentes de codigo.

El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamano aproximado de 20 GB, lo que permite inferencia local en hardware de consumo alto o en estaciones de trabajo. Esta variante concreta anade el calificativo "Uncensored" y las etiquetas "abliterated", derivadas de la variante nokeepai/Inkling-2-Mini-Unbound, que elimina total o parcialmente los mecanismos de rechazo del modelo base. Conviene tenerlo en cuenta: no es un ajuste oficial de Thinking Machines Lab.

La relevancia de esta ficha radica en que combina tres factores poco habituales: licencia Apache 2.0, tamano contenido (26.388.646.440 parametros totales segun safetensors) y capacidades multimodales con soporte de tool calling. El repositorio pesa 59,0 GB e incluye pesos en safetensors y GGUF, con 10.458 descargas acumuladas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas "looped" (24 capas de pesos, 12 centrales reutilizadas 3 veces = 48 aplicaciones por token) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible (el modelo enruta cada token a 8 de 128 expertos por capa, pero no se publica el computo activo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (incluye variantes cuantizadas), NVFP4 y MXFP8 en el checkpoint original; etiqueta 8-bit y modelopt |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con capas feed-forward de tipo Mixture-of-Experts dispersa. La innovacion estructural principal es el bucle de capas: las 12 capas centrales se ejecutan tres veces compartiendo pesos, de modo que cada token atraviesa 48 aplicaciones de capa efectivas a partir de solo 24 conjuntos de pesos. En cada capa, el router asigna cada token a 8 de 128 expertos. La atencion es hibrida, combinando capas locales y globales, un patron habitual para reducir coste computacional en contextos largos sin renunciar a dependencias de largo alcance.

El modelo original lo desarrolla Thinking Machines Lab y se publico el 20 de noviembre de 2026 con pesos abiertos bajo Apache 2.0. El checkpoint oficial se distribuye en precisiones mixtas NVFP4 y MXFP8 con un peso aproximado de 20 GB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La variante aqui descrita parte de nokeepai/Inkling-2-Mini-Unbound, una modificacion de tipo "abliterated" que suprime los comportamientos de rechazo del modelo base; AMAImedia publica ademas la cuantizacion GGUF. El autor declara que el trabajo de cuantizacion se realiza con hardware local limitado (RTX 3060 Laptop de 6 GB y 64 GB de DDR5) y que los modelos de mas de 9B y las busquedas asociadas requieren GPUs alquiladas tipo H200/Blackwell.

## Capacidades

- Generacion de texto conversacional multi-turno con instrucciones en lenguaje natural.
- Procesamiento de imagenes como entrada (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y tareas que combinan texto e imagen.
- Razonamiento y resolucion de problemas de varios pasos.
- Generacion y asistencia de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling para integracion en sistemas de agentes.
- Uso en sistemas agenticos con razonamiento encadenado.
- Capacidades multilingues generales, con ingles como idioma principal.
- Uso en pipelines de recuperacion aumentada (RAG) por su naturaleza conversacional.
- Al ser una variante "uncensored"/"abliterated", reduce los rechazos ante peticiones que el modelo base declinaria; esto es una capacidad declarada por el autor de la variante, no una garantia tecnica verificada.
- Etiquetas think: la model card no las menciona de forma explicita para esta variante.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con instrucciones complejas y, gracias al soporte de tool calling, consultar sistemas internos (estado de pedidos, bases de conocimiento) dentro del mismo flujo conversacional. La naturaleza multimodal permite ademas procesar capturas o fotos enviadas por el usuario.
- Asistentes de codigo en produccion: integrable en pipelines de CI/CD y en editores mediante function calling para leer archivos, ejecutar tests o consultar documentacion; su tamano contenido facilita el despliegue en infraestructura propia sin depender de APIs externas.
- Agentes autonomos de varios pasos: la arquitectura con razonamiento encadenado y tool use lo hace adecuado para tareas de investigacion, extraccion de datos y automatizacion de flujos donde el agente debe decidir que herramienta invocar en cada paso.
- Procesamiento de documentos con imagenes: facturas, formularios escaneados o capturas de pantalla pueden enviarse como imagen y el modelo devuelve texto estructurado o respuestas, lo que simplifica pipelines de digitalizacion sin OCR separado.
- Generacion de contenido sin restricciones de rechazo: para equipos que necesitan redaccion creativa, guiones o material editorial donde los filtros del modelo base resultan un obstaculo; la variante abliterated reduce las negativas, aunque exige revision humana por los riesgos asociados.
- Despliegue local y prototipado rapido: con un checkpoint de aproximadamente 20 GB en el original y variantes GGUF, es viable ejecutarlo en una estacion de trabajo con 32 GB de VRAM o en Apple Silicon con 32 GB o mas, lo que permite experimentar sin coste de API.
- Investigacion y fine-tuning: al publicarse con licencia Apache 2.0 y pesos abiertos, sirve como base para ajuste fino con plataformas como Tinker, Miles o SkyRL en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint original ocupa aproximadamente 20 GB en precisiones mixtas NVFP4/MXFP8; se recomienda un minimo de 32 GB de VRAM para inferencia comoda. Las variantes GGUF cuantizadas reducen el requisito, aunque no se detalla el tamano exacto de cada una en la informacion disponible.
- GPU recomendadas: 1x NVIDIA DGX Spark segun el autor original; otras GPUs con 32 GB o mas de VRAM. Para el trabajo de cuantizacion de esta variante, el autor menciona el uso de H200/Blackwell alquiladas.
- Apple Silicon: dispositivos con 32 GB o mas de memoria unificada (MacBook, Mac mini, Mac Studio).
- GPU de consumo: cabe en tarjetas de gama alta con 24-32 GB (por ejemplo RTX 4090 con 24 GB en cuantizaciones agresivas, aunque el margen es ajustado); en GPUs de 6-12 GB solo serian viables cuantizaciones muy reducidas, no confirmadas en la informacion disponible.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs (estos dos ultimos en Apple silicon).
- Post-entrenamiento: Miles y SkyRL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (esta ficha) | 26.388.646.440 | no disponible | Texto + imagen | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Inkling-2-Mini (original, Thinking Machines Lab) | mismo tamano base | no disponible | Texto + imagen | Apache 2.0 | Hugging Face, Tinker |
| Inkling-2-Mini-Unbound (nokeepai) | mismo tamano base | no disponible | Texto + imagen | no disponible en esta ficha | Hugging Face |
| Inkling-2-Mini-Ora-GGUF (oracomputing) | mismo tamano base | no disponible | Texto + imagen | no disponible en esta ficha | Hugging Face (GGUF) |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada. La diferencia principal entre ellas es el grado de moderacion (el original mantiene los rechazos; Unbound y esta variante los reducen) y el formato de distribucion (pesos completos frente a GGUF cuantizado).

## Limitaciones y advertencias

- La variante es "uncensored" y "abliterated": reduce los rechazos del modelo base, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o danino. No se recomienda su uso en produccion orientada al publico sin filtros adicionales y supervision humana.
- No es un modelo oficial de Thinking Machines Lab; es una modificacion de terceros. La calidad y la fidelidad respecto al original no estan garantizadas por el desarrollador original.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de benchmarks publicados que permitan calibrar su fiabilidad.
- La model card solo declara ingles y soporte multilingue general; el rendimiento en castellano no esta documentado y puede ser inferior al del ingles.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar casos de uso con documentos largos.
- El repositorio ocupa 59,0 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene seleccionar solo los archivos GGUF necesarios.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la naturaleza "uncensored" puede implicar obligaciones adicionales de moderacion segun la jurisdiccion y el sector (por ejemplo, servicios dirigidos a menores).
- La variante se publica como cuantizacion de un modelo derivado; los errores de cuantizacion pueden degradar la calidad respecto al checkpoint original en BF16.
- El autor declara que parte del trabajo se realizo con hardware local limitado y GPUs alquiladas, sin detallar el proceso de validacion de las cuantizaciones.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- GitHub de Thinking Machines (Tinker Cookbook): https://github.com/thinking-machines-lab/tinker-cookbook
- Blog de Hugging Face sobre Inkling 2 Mini: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Documentacion de Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Documentacion de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentacion de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Sitio de AMAImedia: https://www.amaimedia.com
