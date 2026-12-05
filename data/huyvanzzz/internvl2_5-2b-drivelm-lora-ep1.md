# huyvanzzz/internvl2_5-2b-drivelm-lora-ep1

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base OpenGVLab/InternVL2_5-2B, un modelo vision-language de la familia InternVL 2.5 desarrollada por OpenGVLab (Shanghai AI Laboratory). El adaptador ha sido publicado por el usuario huyvanzzz y, por el nombre del identificador (drivelm-lora-ep1), apunta a un ajuste fino orientado a tareas de conduccion autonoma sobre el dataset DriveLM, aunque la model card no lo confirma explicitamente. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo.

La relevancia de esta publicacion es limitada: se trata de un artefacto de experimentacion personal sin documentacion tecnica, sin licencia declarada y sin resultados de evaluacion. No debe confundirse con el modelo InternVL2.5-2B original, que si cuenta con model card completa, paper y benchmarks publicados. Para cualquier uso en produccion conviene partir del modelo base oficial y, en su caso, reproducir el ajuste LoRA con datos propios.

Dado que la model card esta practicamente vacia (plantilla generica de Hugging Face sin rellenar), la mayor parte de los datos tecnicos de esta ficha proceden del modelo base InternVL2.5-2B y se indican como tales. Cualquier dato especifico del adaptador que no figure en la informacion disponible se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre InternVL2.5-2B (transformer vision-language con vision encoder y LLM decoder) |
| Parametros totales | No disponible para el adaptador; el modelo base InternVL2.5-2B tiene aproximadamente 2.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; el modelo base InternVL2.5-2B soporta contextos multimodales de hasta 32K tokens segun la documentacion oficial de InternVL 2.5 |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA, la cuantizacion depende del modelo base con el que se combine (el base admite bf16/fp16 y cuantizaciones de la comunidad) |
| Idiomas soportados | No disponible en la model card; el modelo base InternVL2.5-2B es principalmente ingles y chino, con soporte limitado de otros idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente un adaptador LoRA entrenado con la libreria PEFT 0.13.2 sobre OpenGVLab/InternVL2_5-2B. InternVL2.5-2B es un modelo vision-language que combina un vision encoder tipo InternViT con un decoder de lenguaje, y procesa imagenes mediante un esquema de tiles dinamicos que permite resoluciones variables. El adaptador modula las capas del modelo base sin modificarlas, de modo que para su uso es imprescindible cargar primero el modelo base y aplicar despues los pesos LoRA.

No hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, hiperparametros, regimen de precision ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El identificador del repositorio sugiere un ajuste sobre DriveLM (dataset de question answering sobre escenas de conduccion) durante una epoca (ep1), pero esto es una inferencia a partir del nombre y no un dato confirmado por el autor. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto y razonamiento multimodal heredados del modelo base InternVL2.5-2B: descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre escenas.
- Comprension de imagenes de alta resolucion mediante tiles dinamicos del vision encoder del modelo base.
- Capacidad potencial de question answering sobre escenas de conduccion, si el ajuste LoRA se ha realizado efectivamente sobre DriveLM (no confirmado).
- Soporte multilingue limitado, heredado del modelo base (principalmente ingles y chino).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico en el adaptador.
- No se documenta modo de razonamiento explicito (thinking) ni capacidades de audio.

## Casos de uso

- Experimentacion academica en conduccion autonoma: el adaptador puede emplearse para reproducir o comparar ajustes LoRA sobre InternVL2.5-2B en tareas de VQA de escenas de trafico, siempre que se valide su calidad con un conjunto de evaluacion propio.
- Prototipado de asistentes de percepcion vehicular: combinado con el modelo base, permite probar respuestas a preguntas del tipo "que hay delante del coche" sobre imagenes de camara, aunque sin garantias de robustez en produccion.
- Investigacion en eficiencia de ajuste fino: sirve como ejemplo practico de adaptador LoRA de bajo rango (0,1 GB) sobre un VLM de 2B, util para estudiar el impacto del ajuste parametro-eficiente en tareas de dominio especifico.
- Base para comparativas de metodos PEFT: al estar publicado con PEFT 0.13.2, puede integrarse en estudios que comparen LoRA frente a otros esquemas de adaptacion sobre el mismo modelo base.
- Docencia y talleres: util como material didactico para mostrar el flujo completo de carga de un modelo base mas adaptador en Hugging Face.
- Evaluacion de riesgos de artefactos no documentados: caso de estudio sobre por que no conviene desplegar adaptadores sin model card, licencia ni benchmarks en entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del adaptador no incluye ninguna tabla de evaluacion, y no se dispone de datos que permitan atribuir al ajuste LoRA mejoras o degradaciones medibles respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base InternVL2.5-2B en bf16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits puede bajar de 2 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para el modelo base en precision completa; GPUs consumer con 8 GB o mas son suficientes para el base en bf16.
- Cabe en GPU consumer: si, el modelo base de 2B es apto para tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: transformers con PEFT para cargar base mas adaptador; vLLM y TGI para servir el modelo base fusionado; llama.cpp/Ollama solo si se dispone de una conversion GGUF del base, no del adaptador.
- Latencia y throughput estimados: no disponibles para este adaptador; dependeran del hardware y del backend elegido para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| huyvanzzz/internvl2_5-2b-drivelm-lora-ep1 | Adaptador sobre 2B | No disponible | No disponible | Hugging Face, 0 descargas | Sin documentacion ni benchmarks |
| OpenGVLab/InternVL2_5-2B | ~2B | Hasta 32K (multimodal) | Licencia del proyecto InternVL (uso academico y comercial con condiciones) | Hugging Face, ampliamente usado | Modelo base oficial con paper y evaluaciones |
| Qwen2-VL-2B | ~2B | 32K nativo, extensible | Apache 2.0 | Hugging Face | Alternativa VLM de tamano similar con licencia permisiva |
| SmolVLM-2B | ~2B | 8K | Apache 2.0 | Hugging Face | VLM ligero orientado a despliegue en dispositivos |

## Limitaciones y advertencias

- La model card esta sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide validar la calidad del adaptador.
- No se declara licencia, por lo que el uso comercial es juridicamente incierto y depende de la licencia del modelo base InternVL2.5-2B.
- Riesgo elevado de alucinacion y de respuestas incorrectas en escenas de conduccion, dado que no hay benchmarks que respalden el ajuste.
- El adaptador solo funciona junto al modelo base OpenGVLab/InternVL2_5-2B; no es un modelo autonomo.
- Posible sobreajuste al dataset DriveLM en una sola epoca, con degradacion de capacidades generales del modelo base (no verificado).
- Idiomas: el base esta orientado a ingles y chino; el rendimiento en castellano no esta documentado.
- No apto para produccion sin una evaluacion independiente, una revision de licencia y una prueba de robustez frente a casos adversos.
- El identificador del repositorio sugiere la tarea (DriveLM), pero el autor no lo confirma; conviene tratar esa atribucion como no verificada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/huyvanzzz/internvl2_5-2b-drivelm-lora-ep1
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2_5-2B
- Repositorio oficial de InternVL: https://github.com/OpenGVLab/InternVL
- Paper de InternVL 2.5: https://arxiv.org/abs/2412.05271
- Dataset DriveLM: https://github.com/OpenDriveLab/DriveLM
- Libreria PEFT: https://github.com/huggingface/peft
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
