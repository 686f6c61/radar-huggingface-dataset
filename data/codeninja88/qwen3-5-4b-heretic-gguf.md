# codeninja88/Qwen3.5-4B-Heretic-GGUF

## Resumen
Qwen3.5-4B-Heretic-GGUF es una distribucion cuantizada en formato GGUF (Q4_K_M) del modelo codeninja88/Qwen3.5-4B-heretic, a su vez derivado de la familia Qwen3.5-4B y Qwen3.5-4B-Base de Alibaba Qwen. La variante "heretic" es un afinado orientado a reducir negativas de respuesta ("abliterated"/decensored), con 14 negativas sobre 100 frente a las 99 sobre 100 del Qwen3.5-4B original, y una divergencia KL de 0,0207 respecto al modelo base.

La release GGUF comprime los pesos BF16 originales (unos 9,1 GB) hasta 2,74 GB, lo que permite ejecutar el modelo en CPU o en GPU de consumo con llama.cpp y entornos compatibles, sin necesidad de infraestructura de servidor. Con 4.205.751.296 parametros completos, contexto declarado en el ejemplo de uso de 4096 tokens y licencia Apache 2.0, esta pensada para experimentacion local, prototipado de asistentes conversacionales y evaluacion rapida.

Su relevancia actual reside en que ofrece una alternativa ligera y permisiva (Apache 2.0) para quienes necesitan un modelo conversacional de ~4B sin las restricciones de rechazo del modelo original, con un artefacto unico listo para descargar e integrar en pipelines locales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-4B; el autor no detalla la arquitectura) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de llama.cpp de la model card) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Qwen3.5-4B-Heretic-Q4_K_M.gguf, 2,74 GB) |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna en la informacion disponible; el modelo se describe como derivado de Qwen/Qwen3.5-4B y Qwen/Qwen3.5-4B-Base y cuantizado a GGUF. La model card no indica numero de tokens de entrenamiento, composicion del dataset ni se describe ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, etc.).

El proceso relevante documentado es el de la variante "heretic": un procedimiento de "abliteration"/decensoring que reduce la tasa de rechazos de 99/100 a 14/100, a cambio de una divergencia KL de 0,0207 respecto al modelo original, lo que cuantifica el desplazamiento de la distribucion de salida. No se mencionan fases de RLHF, DPO ni otros metodos de alineamiento en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional multi-turno, orientada a reducir negativas y respuestas evitativas.
- Conversaciones sin restricciones de rechazo (variante "uncensored"/"decensored"/"abliterated").
- Ejecucion local en CPU y GPU mediante llama.cpp, compatible con formatos GGUF.
- Uso como endpoint compatible con API de chat (tag endpoints_compatible en el Hub).
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision, audio o "thinking mode": no disponible en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local: ejecucion de un chat de 4B cuantizado en 2,74 GB permite mantener conversaciones de varios turnos en portatiles con 8 GB de RAM usando llama.cpp.
- Prototipado de aplicaciones con contexto moderado: el ejemplo de llama.cpp usa 4096 tokens de contexto, suficiente para flujos de soporte con historial corto, resumen de conversaciones o Q&A ligero.
- Investigacion sobre alineamiento y censura: la metrica de 14/100 negativas frente a 99/100 permite estudiar el efecto del abl iteration sobre el comportamiento de rechazo y la calidad de respuestas.
- Generacion en entornos sin GPU dedicada: al ser GGUF Q4_K_M, se puede desplegar en servidores CPU o portatiles, y conectarse como endpoint compatible via llama.cpp server.
- Evaluacion de licencias permisivas: al estar bajo Apache 2.0, el modelo se puede integrar en productos internos o prototipos comerciales sin obligaciones de copyleft (respetando la licencia del base).
- Benchmarking cuantitativo de cuantizaciones: comparar la perdida respecto al BF16 de 9,1 GB con una reduccion de tamano de ~3,3x, util para calibrar la cuantizacion por defecto en pipelines de despliegue.
- Base para fine-tuning ligero o adaptadores: al derivar de Qwen3.5-4B, puede servir como punto de partida para LoRA locales sobre dominios concretos, si bien la model card no documenta la receta de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de comportamiento de la variante heretic:

| Metrica | Qwen3.5-4B-heretic | Qwen/Qwen3.5-4B |
|---|---|---|
| Negativas (refusals) | 14/100 | 99/100 |
| Divergencia KL | 0,0207 | 0 (por definicion) |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3-4 GB en Q4_K_M (archivo de 2,74 GB) para GPU; en CPU dependeria del modelo de la maquina (no disponible).
- GPU recomendadas (inferencia): no disponible en la model card; por tamano, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 sin problema.
- Cabe en consumer GPU: si, dado el tamano de 2,74 GB, es viable en GPUs de 4 GB o mas en Q4_K_M (vendedores como RTX 3050 8GB, RTX 3060 6GB, RTX 4060 8GB, y similares).
- Opciones de despliegue: llama.cpp (llama-cli documentado en la model card), llama.cpp server para endpoint compatible, Ollama, vLLM via conversion a AWQ/GPTQ (no documentado), TGI (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Heretic-GGUF (este) | 4.205.751.296 (4.2B) | 4096 (ejemplo de uso) | Apache 2.0 | Hub, GGUF Q4_K_M 2,74 GB | Variante abliterated, 14/100 negativas |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | Hub | 99/100 negativas segun la model card |
| codeninja88/Qwen3.5-4B-heretic | no disponible (BF16 ~9,1 GB segun la card) | no disponible | no disponible | Hub | Base BF16 del GGUF, sin cuantizar |
| Alternativas GGUF de 4B (p.ej. Llama-3.2-3B-Instruct cuantizado) | no disponible | no disponible | no disponible | Hub | No citadas en la informacion disponible |

No se han identificado en la informacion proporcionada otras alternativas cuantizables de la misma categoria con datos comparables; indicar como "no disponible".

## Limitaciones y advertencias
- Sesgos: no se documentan en la model card; al ser una variante "decensored" y de un modelo occidentalizado, pueden aparecer sesgos del modelo original, no medidos.
- Riesgo de alucinacion: no medida; al reducir las negativas, la propension a responder sin verificar puede aumentar, por lo que se recomienda validacion externa en usos sensibles.
- Limitaciones de contexto: el ejemplo usa 4096 tokens; no se especifica si el modelo admite ventanas mayores.
- Limitaciones de idioma: los idiomas soportados no estan declarados; no se garantiza el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin copyleft, pero la model card no detalla condiciones adicionales derivadas de Qwen3.5.
- Caveats de produccion: la variante Heretic tiene divergancia KL de 0,0207 respecto al original, lo que implica degradacion de calidad potencial; el unico archivo publicado es Q4_K_M, sin opciones de mayor precision (Q6, Q8, F16); el pipeline no esta declarado en el Hub; el repo ocupa 2,7 GB y no incluye ficheros de configuracion de tokenizer/chat template; la ratings solo tienen 1 like y 616 descargas, lo que indica poca validacion comunitaria.
- Consideraciones de contenido: el tag "uncensored"/"abliterated" implica que el modelo puede generar contenido sensible sin filtrar, lo cual puede ser inapropiado en despliegues publicos sin moderacion adicional.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/codeninja88/Qwen3.5-4B-Heretic-GGUF
- Modelo base (heretic, sin cuantizar): https://huggingface.co/codeninja88/Qwen3.5-4B-heretic
- Qwen3.5-4B (referencia citada en la model card): https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.5-4B-Base (referencia citada en la model card): https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio llama.cpp (no citado explicitamente en la informacion; usado en el quickstart): no disponible como enlace en la busqueda web.
