# balllvin/Flint-abliterated-NVFP4

## Resumen

Flint-abliterated-NVFP4 es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de RecursiveSI/flint-nvfp4-gguf y publicado por el usuario balllvin en Hugging Face. Se trata de una variante "abliterated", es decir, una version en la que se han eliminado o atenuado las direcciones de rechazo del modelo original para reducir las negativas a responder, y cuantizada en formato NVFP4 (4 bits) mediante NVIDIA ModelOpt. Con aproximadamente 39.800 millones de parametros totales y un repo de 22,9 GB, esta pensado para inferencia eficiente en hardware compatible con FP4.

El modelo se distribuye bajo licencia Apache 2.0, esta orientado a generacion de texto conversacional en ingles y requiere aceptar condiciones de acceso (gated) en Hugging Face. Su relevancia actual radica en la combinacion de arquitectura MoE con cuantizacion NVFP4, que permite reducir el peso en memoria frente a precisiones superiores, aunque la informacion publica disponible sobre su entrenamiento, contexto y rendimiento es muy limitada.

La ficha se ha elaborado exclusivamente con los metadatos disponibles en Hugging Face; muchos datos tecnicos no estan publicados y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repo; detalles no disponibles |
| Parametros totales | 39.785.287.456 (~39,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) y 8 bits (tags); el modelo base es GGUF nvfp4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); cuantizacion NVFP4 via modelopt |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) segun las etiquetas del repositorio, aunque no se detalla el numero de expertos, el enrutador ni la proporcion de parametros activos por token. Procede de RecursiveSI/flint-nvfp4-gguf, un modelo ya cuantizado en NVFP4, sobre el que se ha aplicado una tecnica de "abliteration" para reducir los comportamientos de rechazo. La cuantizacion NVFP4 se asocia a NVIDIA ModelOpt, lo que sugiere un pipeline de compresion a 4 bits optimizado para GPUs recientes de NVIDIA con soporte de FP4.

No hay informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion. Los detalles de entrenamiento del modelo base tampoco estan documentados en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (modelo de tipo instruct/chat, segun el tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Inferencia en 4 bits (NVFP4) y 8 bits, orientada a eficiencia en memoria.
- Variante "abliterated": menor tendencia a rechazar peticiones.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Generacion de texto conversacional en ingles: el modelo puede mantener dialogos multi-turno en aplicaciones de chat, aprovechando su naturaleza instruct y su licencia permisiva.
- Prototipado de asistentes sin filtros estrictos: la variante abliterated resulta util en entornos de investigacion donde se necesita estudiar respuestas sin rechazos, siempre con las cautelas eticas correspondientes.
- Despliegue con restricciones de memoria: la cuantizacion NVFP4 reduce el peso del modelo a ~22,9 GB, lo que facilita su ejecucion en GPUs con soporte FP4 frente a un modelo de 39,8 B en BF16.
- Investigacion sobre cuantizacion: sirve como caso de estudio para evaluar el impacto de NVFP4 en la calidad de un MoE abliterated.
- Generacion de contenido en ingles para pipelines internos: puede integrarse en flujos de redaccion o resumen donde la licencia Apache 2.0 sea un requisito.
- Evaluacion comparativa de tecnicas de abliteration: util para medir diferencias de comportamiento frente al modelo base RecursiveSI/flint-nvfp4-gguf.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 22,9 GB, por lo que la inferencia en NVFP4 requiere al menos ~24 GB de VRAM, mas overhead de activaciones y KV cache.
- GPU recomendadas: GPUs NVIDIA con soporte de FP4 (familia Blackwell, como B200) para aprovechar NVFP4; en GPUs sin soporte nativo de FP4 la cuantizacion puede requerir de-cuantizacion o no ser eficiente.
- Cabe en GPU consumer: posible en tarjetas con 24 GB o mas (por ejemplo RTX 4090) si el runtime soporta NVFP4; en caso contrario, se necesitarian adaptaciones.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-abliterated-NVFP4 | ~39,8 B (MoE) | no disponible | Apache 2.0 | safetensors NVFP4 | Variante abliterated, solo ingles |
| RecursiveSI/flint-nvfp4-gguf (base) | no disponible | no disponible | no disponible | GGUF NVFP4 | Modelo de origen |
| Alternativas de ~40 B MoE | no disponible | no disponible | no disponible | no disponible | Sin datos comparables publicados en la informacion |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina parcialmente los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado, sesgado o danino; requiere moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta garantizado.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- La cuantizacion NVFP4 puede degradar la calidad frente al modelo original en precision completa; no hay estudios publicados al respecto.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse tambien respecto al modelo base y a las condiciones de acceso.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Flint-abliterated-NVFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint-nvfp4-gguf
