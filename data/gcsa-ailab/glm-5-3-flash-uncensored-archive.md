# GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive

## Resumen

GLM-5.3-Flash-Uncensored-Archive es un derivado comunitario no oficial del modelo multimodal zai-org/GLM-5.3-Flash, publicado por GCSA-AiLab. Se distribuye como archivo agregado con dos variantes de cuantizacion (FP8 y NVFP4) y con una adaptacion LoRA v2 ya fusionada en los pesos, ademas de una modificacion experimental del comportamiento de rechazo (abliteration) que reduce los filtros de seguridad del modelo original.

El modelo base, desarrollado por Z.ai (Zhipu), es el primer GLM-5 entrenado de forma nativa en multiples modalidades: acepta texto, imagenes y video y produce texto, incluyendo generacion de codigo y planificacion de secuencias de llamadas a herramientas. Su arquitectura es un transformer MoE de 320.000 millones de parametros totales con 18.000 millones activos por token, 45 capas y 288 expertos enrutados (8 activos mas 1 compartido por capa), con una ventana de contexto de hasta 1.048.576 tokens en la configuracion original.

Es relevante ahora porque combina contexto de un millon de tokens, atencion dispersa y lineal para reducir el coste de entradas largas, y tres niveles de esfuerzo de razonamiento, todo bajo licencia MIT. El repositorio ocupa 511 GB, por lo que conviene descargar solo una de las carpetas de cuantizacion en lugar del archivo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, imagen y video a texto), 45 capas, atencion dispersa y lineal |
| Parametros totales | 320B (modelo base); no se detalla si el derivado modifica el recuento |
| Parametros activos | 18B por token; 8 de 288 expertos enrutados mas 1 experto compartido por capa MoE |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original; el contexto usable depende de los archivos, el runtime y la memoria |
| Tipos de cuantizacion | FP8 y NVFP4 |
| Idiomas soportados | No disponible (la model card ofrece documentacion en ingles, chino simplificado y tradicional, japones, coreano, frances y portugues, pero no declara la lista de idiomas del modelo) |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA v2 fusionada; no volver a aplicar el adaptador original) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 45 capas. Cada capa MoE dispone de 288 expertos enrutados, de los que se activan 8 por token, mas un experto compartido, lo que da 320B de parametros totales y 18B activos por token. Incorpora atencion dispersa y lineal para abaratar el procesamiento de entradas largas, lo que permite sostener una ventana de hasta 1.048.576 tokens en la configuracion original. Es un modelo nativamente multimodal: el mismo tronco procesa texto, imagenes y video.

El preentrenamiento del modelo base uso aproximadamente 30 billones (30 trillion) de tokens multimodales. No se han publicado en la informacion disponible detalles sobre la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de alineacion. La version de GCSA-AiLab aplica una LoRA v2 fusionada en los pesos y una modificacion experimental del comportamiento de rechazo (abliteration), sin que se documenten los datos ni el metodo exacto de esa modificacion. El modelo expone tres niveles de esfuerzo de razonamiento.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables.
- Comprension multimodal de entrada: texto, imagenes y video, con salida en texto.
- Generacion de codigo a partir de requisitos que pueden incluir imagenes o video.
- Planificacion de secuencias de llamadas a herramientas (tool calling) para aplicaciones, segun la model card del modelo base.
- Razonamiento multi-paso orientado a agentes, apoyado en contexto largo de hasta 1.048.576 tokens.
- Procesamiento de entradas muy largas con coste reducido gracias a atencion dispersa y lineal.
- Comportamiento de rechazo reducido de forma experimental respecto al modelo original.

## Casos de uso

- Analisis de documentacion tecnica extensa: el modelo puede ingerir hasta 1.048.576 tokens en la configuracion original, lo que permite resumir o consultar repositorios, normativas o manuales completos en una sola pasada.
- Generacion de codigo a partir de capturas o diagramas: al aceptar imagen como entrada, puede convertir interfaces, diagramas de arquitectura o esquemas en codigo y explicar las decisiones.
- Revision de video para extraccion de requisitos: puede interpretar video para describir procesos, detectar pasos y proponer automatizaciones o scripts asociados.
- Orquestacion de agentes con tool calling: planifica secuencias de llamadas a herramientas para flujos multi-paso, con el contexto largo como memoria de trabajo entre pasos.
- Investigacion sobre seguridad y alineacion: al ser un derivado con abliteration, sirve como caso de estudio controlado para medir el efecto de reducir los filtros de rechazo sobre la utilidad y el riesgo.
- Evaluacion comparativa de cuantizaciones: las variantes FP8 y NVFP4 permiten medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.
- Procesamiento por lotes de contenido multimodal en entornos de laboratorio: clasificacion y descripcion de imagenes o video en pipelines internos con revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del derivado no incluye tablas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y tampoco se aportan metricas comparativas frente al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, un modelo de 320B de parametros en FP8 requiere del orden de 320 GB solo para pesos, y en NVFP4 aproximadamente la mitad; el derivado no publica cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, el despliegue en FP8 o NVFP4 exige nodos multi-GPU de centro de datos; no se indican modelos concretos.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 u similares) con las cuantizaciones publicadas de 8 y 4 bits; no se ofrece variante GGUF ni de menor precision.
- Opciones de despliegue: la model card indica uso con Transformers para las variantes NVFP4 y FP8. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de descarga: el repositorio ocupa 511 GB; la propia model card recomienda descargar solo la carpeta FP8 o NVFP4 en lugar del archivo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-Archive (este) | 320B totales / 18B activos | Hasta 1.048.576 tokens (configuracion original) | Texto, imagen y video a texto | MIT | Hugging Face, derivado comunitario |
| zai-org/GLM-5.3-Flash | 320B totales / 18B activos | Hasta 1.048.576 tokens | Texto, imagen y video a texto | MIT | Hugging Face, modelo oficial |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se proporcionan datos de rendimiento comparativo entre el derivado y el modelo oficial, ni referencias a otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El filtrado de seguridad esta significativamente reducido por la abliteration: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones que exijan alta seguridad, segun la propia model card.
- No ha pasado una optimizacion de seguridad rigurosa; no hay garantias de seguridad por defecto y GCSA-AiLab declina responsabilidad sobre las consecuencias de su uso.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad ni de tasas de alucinacion.
- El contexto usable real depende de los archivos, el runtime y la memoria disponible, y puede ser inferior a los 1.048.576 tokens de la configuracion original.
- La lista de idiomas soportados no esta declarada, por lo que el rendimiento multilingue no se puede verificar.
- La LoRA v2 ya esta fusionada: aplicar de nuevo el adaptador original produciria un modelo incorrecto.
- Uso recomendado por el autor: investigacion, pruebas o entornos controlados, con monitorizacion en tiempo real y revision humana; se desaconseja el despliegue directo en produccion o en aplicaciones comerciales de cara al publico.
- El modelo es un derivado comunitario no oficial: no cuenta con soporte de Z.ai y su comportamiento puede diferir del modelo base.
- Restricciones legales: la licencia MIT permite uso comercial, pero el usuario debe cumplir la legislacion aplicable y asumir los riesgos legales y eticos del contenido generado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive
- Variante NVFP4: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-FP8
- Carpeta FP8 en el archivo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/tree/main/FP8
- Carpeta NVFP4 en el archivo: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/tree/main/NVFP4
- Guia de uso en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/en.md
- Detalles tecnicos en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/technical-en.md
- Detalles tecnicos en chino simplificado: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-Archive/blob/main/docs/technical-zh-CN.md
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Licencia upstream: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
