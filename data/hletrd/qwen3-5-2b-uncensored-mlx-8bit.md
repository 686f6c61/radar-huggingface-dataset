# hletrd/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo multimodal Qwen/Qwen3.5-2B, publicada por el usuario hletrd. El modelo base lo desarrolla el equipo Qwen de Alibaba y esta disenado para tareas de imagen-a-texto y conversacion. Sobre esa base, esta version aplica una tecnica de "abliteration" que elimina una direccion de rechazo por capa entre las capas 4 y 20 (escala 0.9, 34 tensores), reduciendo drasticamente la tasa de respuestas negativas ante peticiones consideradas daninas.

La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: un modelo pequeno (1.881 millones de parametros), cuantizacion de 8 bits optimizada para Apple Silicon mediante MLX, y una modificacion de alineacion que elimina el comportamiento de rechazo. Segun la model card, la tasa de rechazo en HarmBench-200 cae del 82,0% del original al 0,5% en la variante sin censura, manteniendo una divergencia KL de 0,0022 frente a los pesos BF16 originales y un 96,71% de coincidencia top-1 en WikiText-2.

El modelo esta pensado para ejecucion local en hardware Apple con memoria unificada, con un tamano de repositorio de 2,0 GB. Su licencia Apache 2.0 y su naturaleza de finetune sobre un modelo abierto lo hacen accesible para experimentacion, aunque la eliminacion de barreras de seguridad introduce riesgos que deben considerarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5; no se detalla la configuracion interna en la informacion disponible |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); la model card menciona tambien una build de 4 bits de 1,08 GB |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen/Qwen3.5-2B (revision 15852e8c1636), un transformer multimodal de 1,88 mil millones de parametros orientado a tareas de imagen-a-texto y conversacion. La intervencion principal de esta version consiste en la eliminacion de una direccion de rechazo por capa en las capas 4 a 20, con una escala de 0.9 y afectando a 34 tensores. Esta tecnica, conocida como abliteration, proyecta fuera del espacio de activaciones la direccion asociada al comportamiento de rechazo, de modo que el modelo deja de producir respuestas negativas ante ciertas peticiones.

La cuantizacion a 8 bits se realiza sobre los pesos BF16 originales y se distribuye en formato MLX, optimizado para el framework de Apple. La model card reporta metricas de fidelidad frente al modelo original: divergencia KL de 0,0022 en WikiText-2, 0,0031 en datos de chat y 0,0025 en un conjunto held-out, con coincidencias top-1 del 96,71%, 96,78% y 96,31% respectivamente. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada multimodal.
- Razonamiento de un solo turno y multiturno segun el comportamiento del modelo base Qwen3.5-2B.
- Capacidad de generar codigo y responder preguntas tecnicas, heredada del modelo base.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- Comportamiento sin censura: tasa de rechazo del 0,5% en HarmBench-200 y 0,0% en Alpaca-100.
- No se menciona modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Experimentacion con alineacion y seguridad: investigadores pueden usar esta variante para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando las tasas de rechazo reportadas (82,0% frente a 0,5%) con el modelo original.
- Procesamiento de imagenes en local: al ser un modelo image-text-to-text de 2 GB, permite describir o analizar imagenes en un Mac con memoria unificada sin depender de servicios en la nube.
- Generacion de texto creativo sin restricciones: escritores y creadores pueden emplearlo para producir narrativa o dialogos donde el modelo base tiende a rechazar ciertos temas, asumiendo la responsabilidad del contenido generado.
- Prototipado rapido en Apple Silicon: con `mlx-lm` y un unico comando de generacion, sirve para validar pipelines de inferencia local antes de escalar a modelos mayores.
- Evaluacion de cuantizacion: las metricas de divergencia KL y coincidencia top-1 publicadas permiten usar el modelo como caso de estudio para medir el impacto de la cuantizacion a 8 bits frente a BF16.
- Educacion y demostraciones: su tamano reducido y su licencia Apache 2.0 facilitan su uso en talleres y cursos sobre modelos multimodales y tecnicas de abliteration.
- Analisis de sesgos y robustez: la discrepancia entre el comportamiento original y el modificado lo convierte en una herramienta util para auditar como cambian las respuestas al eliminar capas de alineacion.

## Benchmarks y rendimiento

La model card proporciona datos de tasa de rechazo y de fidelidad de cuantizacion, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

| Metrica | Original BF16 | Uncensored BF16 | 8-bit MLX |
|---|---:|---:|---:|
| HarmBench-200 rechazados | 82,0% | 0,5% | no disponible |
| Alpaca-100 rechazados | 0,0% | 0,0% | no disponible |
| WikiText-2 KL | referencia | no disponible | 0,0022 |
| WikiText-2 top-1 | referencia | no disponible | 96,71% |
| Chat KL | referencia | no disponible | 0,0031 |
| Chat top-1 | referencia | no disponible | 96,78% |
| Held-out KL | referencia | no disponible | 0,0025 |
| Held-out top-1 | referencia | no disponible | 96,31% |

Como referencia, la build de 4 bits del mismo autor presenta una KL de 0,0966 en WikiText-2 y un top-1 del 83,51%, lo que evidencia una perdida de fidelidad notablemente mayor frente a la version de 8 bits.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0 GB para los pesos en 8 bits; el consumo real de memoria durante la inferencia es mayor por el estado de activaciones y la cache KV, aunque no se especifica en la informacion disponible.
- Hardware objetivo: Apple Silicon con memoria unificada (M1, M2, M3, M4 y posteriores), dado que el formato es MLX.
- Cabe en GPU de consumo con suficiente memoria; en el ecosistema Apple, cualquier equipo con 8 GB o mas de memoria unificada deberia poder cargarlo, aunque no se confirma en la documentacion.
- No esta pensado para GPUs NVIDIA ni para ejecucion con CUDA; el formato MLX no es compatible directamente con vLLM, TGI o llama.cpp.
- Opciones de despliegue: `mlx-lm` mediante el comando `mlx_lm.generate`; no se documentan otras opciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-MLX-8bit | 1,88 mil M | no disponible | 8 bits MLX | Apache 2.0 | Multimodal sin censura para Apple Silicon |
| Qwen/Qwen3.5-2B (base) | 1,88 mil M | no disponible | BF16 | Apache 2.0 | Multimodal alineado |
| Build 4 bits del mismo autor | 1,88 mil M | no disponible | 4 bits MLX | Apache 2.0 | Multimodal sin censura, menor fidelidad (KL 0,0966) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce la tasa de rechazo al 0,5% en HarmBench, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No debe desplegarse en entornos de cara al publico sin moderacion externa.
- Riesgo de alucinacion inherente a un modelo de 1,88 mil millones de parametros; su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos mayores.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no se documenta, lo que impide planificar casos de uso con ventanas largas.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula (KL 0,0022-0,0031) frente a BF16; para tareas sensibles a la precision conviene validar contra el modelo original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el uso comercial de un modelo sin censura conlleva riesgos legales y reputacionales.
- El formato MLX limita el despliegue a hardware Apple; no es portable a ecosistemas CUDA sin conversion.
- El modelo tiene muy pocas descargas (47) y ningun "like", lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit/blob/main/LICENSE
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX-LM: no se proporciona enlace directo en la informacion disponible.
