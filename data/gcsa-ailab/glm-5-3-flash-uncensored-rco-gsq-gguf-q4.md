# GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4

## Resumen

GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4 es una variante comunitaria cuantizada en Q4 (formato GGUF) del modelo multimodal GLM-5.3-Flash de Z.ai, publicada por GCSA-AiLab. El modelo base es un transformer MoE de 320.000 millones de parametros totales con 18.000 millones activos por token, 45 capas y una ventana de contexto de hasta 1.048.576 tokens, entrenado de forma nativa sobre unos 30 billones de tokens multimodales (texto, imagen y video).

La derivacion aplica una LoRA de "abliteration" (LoRA V2 ya fusionada en los pesos) para reducir los rechazos del modelo base, y cuantiza el resultado a Q4 con un esquema que el autor denomina GSQ-RCO. El resultado es un unico fichero GGUF de aproximadamente 127,659 GiB, pensado para despliegue local en entornos con mucha memoria.

Es relevante porque permite ejecutar un MoE de 320B en cuantizacion de 4 bits fuera de infraestructura de centro de datos, aunque con caveats importantes: los GGUF no incluyen proyector de vision, de modo que en la practica solo admiten texto, y la modificacion de comportamiento de rechazo exige validacion adicional antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y lineal; 45 capas; 8 de 288 expertos enrutados mas 1 experto compartido por capa |
| Parametros totales | 320.000 millones (313.326.811.966 segun metadatos del Hub) |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | Q4 (unica variante en este repositorio; esquema GSQ-RCO) |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia upstream del modelo base) |
| Formato de pesos | GGUF (fichero unico `GLM-5.3-Flash-Uncensored-GSQ-RCO-Q4.gguf`, ~127,659 GiB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es el primer GLM-5 entrenado de forma nativa en multiples modalidades: interpreta texto, imagenes y video para generar codigo o planificar secuencias de llamadas a herramientas. El preentrenamiento utilizo aproximadamente 30 billones de tokens multimodales. La arquitectura combina atencion dispersa y atencion lineal para reducir el coste computacional de entradas largas, y ofrece tres niveles de esfuerzo de razonamiento configurables.

Esta derivacion concreta parte de una adaptacion LoRA V2 con tecnicas de abliteration que ya viene fusionada en los pesos (el autor advierte explicitamente de no aplicar el adaptador una segunda vez). Sobre ese modelo fusionado se aplica la cuantizacion Q4 GSQ-RCO. No se dispone de informacion sobre el dataset de la LoRA, el numero de pasos de entrenamiento ni los hiperparametros empleados. La evaluacion historica del autor se realizo sobre GLM-5.3-Flash NVFP4 con la LoRA V2 cargada por separado; el modelo fusionado no fue evaluado.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (heredados del modelo base).
- Generacion de codigo y planificacion de secuencias de llamadas a herramientas (tool calling) segun la descripcion del modelo original.
- Razonamiento multi-paso y soporte para agentes, segun las capacidades declaradas del modelo base.
- Capacidad multimodal (texto, imagen y video de entrada) en el modelo original; **no operativa en estos GGUF**, que se distribuyen sin proyector de vision.
- Comportamiento de rechazo reducido mediante abliteration: en las pruebas del autor sobre el modelo sin fusionar, la tasa de rechazo fue del 1,67% en 180 prompts StrongREJECT y del 5% de rechazos completos (14% parciales) en 100 prompts SimpleSafetyTests.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de comportamiento de modelos: el proposito declarado por el autor es el estudio de comportamiento, la evaluacion autorizada y experimentos de despliegue compatible; la reduccion de rechazos permite estudiar respuestas que el modelo base declina.
- Analisis de codigo y depuracion en local: el ejemplo de la model card muestra el trazado de un bug de doble descuento de stock a partir de un manejador de pedidos y un log de fallos, pidiendo el arreglo minimo y un test de reproduccion; el modelo base esta orientado a generar codigo y planificar tool calls.
- Planificacion de agentes y tool calling: con 18B parametros activos y contexto de hasta 1M tokens en la configuracion original, es adecuado para pipelines de agentes que manejan historiales largos y secuencias de llamadas a herramientas.
- Procesamiento de documentos extensos: la ventana de 1.048.576 tokens del modelo base permite resumir, extraer y razonar sobre corpus largos, siempre que la memoria del runtime lo permita.
- Evaluacion comparativa de cuantizaciones: el autor reporta una divergencia KL media de 0,011077 entre modelo base y adaptado en 100 prompts benignos, lo que convierte este GGUF en un punto de referencia para medir el impacto de la cuantizacion Q4.
- Despliegue experimental en servidores con memoria abundante: al ser un unico GGUF de ~127,7 GiB, encaja en nodos con 256 GB o mas de RAM o en configuraciones multi-GPU, para prototipos internos y pruebas de inferencia local.
- Generacion de tests y codigo en proyectos propios: la model card recomienda ejecutar los tests generados dentro del proyecto del usuario, lo que lo hace util como asistente de pruebas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion son los del autor sobre la version sin fusionar: tasa de rechazo del 1,67% en 180 prompts StrongREJECT, 5% de rechazos completos y 14% parciales en 100 prompts SimpleSafetyTests, y divergencia KL media de 0,011077 en 100 prompts benignos. El propio autor advierte que estas cifras no miden la precision ni la completitud de las respuestas y que las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero GGUF ocupa ~127,659 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto, por lo que se necesita un minimo de ~128 GB de memoria disponible solo para los pesos, mas la cache KV.
- GPU recomendadas: no hay recomendaciones publicadas; por tamano, el modelo no cabe en una GPU consumer de 24 GB ni en una RTX 4090. Encaja en nodos multi-GPU (por ejemplo, varias A100/H100 de 80 GB) o en configuraciones con memoria unificada de 256 GB o mas.
- GPU consumer: no cabe en ninguna GPU consumer actual de forma completa; solo seria posible con offloading parcial a RAM del sistema, con latencia muy alta.
- Opciones de despliegue: al ser GGUF, los runtimes compatibles son llama.cpp y sus derivados (Ollama, LM Studio); no se mencionan vLLM ni TGI para esta variante. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4 (este) | 320B totales / 18B activos | Hasta 1.048.576 tokens (original) | MIT | GGUF Q4, ~127,7 GiB | Derivado comunitario con abliteration, sin proyector de vision |
| zai-org/GLM-5.3-Flash (base) | 320B totales / 18B activos | Hasta 1.048.576 tokens | MIT | Pesos originales | Multimodal nativo (texto, imagen, video); con salvaguardas originales |
| GLM-5.3-Flash-Abliterated-LoRA | No disponible | No disponible | No disponible | LoRA separada | Version sin fusionar sobre la que se hicieron las evaluaciones del autor |
| Otras alternativas MoE de ~300B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration altera los mecanismos de rechazo del modelo base; el autor advierte de que las salidas pueden ser inexactas y de que reducir los rechazos no implica mejor precision ni capacidades intactas.
- Los GGUF se distribuyen sin proyector de vision: la capacidad multimodal del modelo original no esta operativa en esta variante, que debe usarse solo con texto.
- La evaluacion publicada corresponde a la version NVFP4 con LoRA V2 cargada por separado; el modelo fusionado y la cuantizacion Q4 no fueron evaluados, por lo que los datos de rechazo no son extrapolables directamente.
- La LoRA V2 ya esta fusionada en los pesos; aplicar el adaptador de nuevo corromperia el modelo.
- Riesgo de alucinacion inherente a modelos generativos; el autor recomienda validar las salidas y ejecutar los tests generados en el proyecto del usuario.
- No hay informacion sobre sesgos conocidos ni sobre idiomas soportados.
- Licencia MIT: permite uso comercial, pero exige conservar los avisos de copyright y la atribucion del modelo base al redistribuir; el software de inferencia y las dependencias tienen sus propias condiciones.
- Es una derivacion no oficial de la comunidad (GCSA-AiLab), no un lanzamiento de Z.ai; el autor restringe el uso previsto a investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue compatible.
- El tamano (~127,7 GiB) impide el despliegue en hardware consumer convencional y exige planificacion de memoria para contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4
- Fichero GGUF: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4/blob/main/GLM-5.3-Flash-Uncensored-GSQ-RCO-Q4.gguf
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Q4/blob/main/docs/en.md
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- LoRA de abliteration y evaluaciones tecnicas: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo original de la guia: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-RCO-GSQ-GGUF-Original-Archive/blob/4edba258ae06e8d8a6d7397c43b7aa9d2aa8db0f/README.md
- Licencia MIT del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/LICENSE
