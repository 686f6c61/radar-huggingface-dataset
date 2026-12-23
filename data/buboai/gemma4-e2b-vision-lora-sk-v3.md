# BuboAI/gemma4-e2b-vision-lora-sk-v3

## Resumen

`BuboAI/gemma4-e2b-vision-lora-sk-v3` es un adaptador LoRA de precision FP16 publicado por BuboAI sobre el modelo base `google/gemma-4-E2B-it`. No es un modelo completo, sino un conjunto de pesos diferenciales (410 tensores distribuidos en 35 capas, rango 32) que se aplican sobre el modelo base para especializarlo en tareas concretas: tool calling con JSON Schema al estilo de OpenAI, integracion con Home Assistant (perfil `hyb5`), citas de RAG mediante secciones `# KNOWLEDGE` y respuestas breves orientadas a modo voz.

El adaptador esta disenado para ser intercambiable en tiempo de ejecucion en dos runtimes de Apple Silicon: `mlx-swift-lm` (a traves de `LoRAContainer`) y `BuboCoreMLRunner` (empaquetado `lora_pack` sobre IOSurface para la Neural Engine). Tambien es compatible con la libreria `peft` de Hugging Face mediante la subcarpeta `lora_adapter/`. El checkpoint publicado se identifica como el mejor hasta el paso 240 de entrenamiento, con una perdida de evaluacion de 1,4325.

Su relevancia radica en el enfoque: en lugar de distribuir un modelo afinado completo, se publica un adaptador ligero de 96,7 MB que puede cargarse y descargarse dinamicamente sobre el modelo base en dispositivos Apple, lo que facilita el despliegue de asistentes locales con capacidades de vision y llamadas a herramientas sin duplicar el peso del modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer `google/gemma-4-E2B-it` |
| Parametros totales | no disponible (adaptador de 410 tensores en 35 capas; rango r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (adaptador); el modelo base admite las cuantizaciones propias de Gemma 4, no detalladas en la informacion disponible |
| Idiomas soportados | ingles (EN) y eslovaco (SK), segun la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapters.safetensors`, `adapter_config.json`, subcarpeta `lora_adapter/`); empaquetado CoreML `lora_pack` |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango `r=32`, escala `1.0000` y `use_rslora=False`, aplicado sobre el modelo base `google/gemma-4-E2B-it`. El conjunto de pesos ocupa 96,7 MB en FP16 y comprende 410 tensores repartidos en 35 capas. Al ser un adaptador, la arquitectura efectiva en inferencia es la del modelo base (transformer multimodal de la familia Gemma 4, variante E2B); la informacion disponible no detalla la configuracion interna de atencion ni el mecanismo de vision del modelo base.

El entrenamiento se realizo sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro competencias: tool calling con esquemas JSON de estilo OpenAI, integracion con Home Assistant (perfil `hyb5`), citas de RAG mediante bloques `# KNOWLEDGE` y concision para modo voz. El checkpoint publicado corresponde al paso 240, con perdida de evaluacion de 1,4325, marcado como el mejor hasta ese punto. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Gemma 4 E2B.
- Capacidades de vision heredadas del modelo base (`gemma-4-E2B-it`), segun el nombre del adaptador y la referencia a `bubo-vlm-sft-v3`.
- Tool calling / function calling con esquemas JSON al estilo de OpenAI.
- Integracion con Home Assistant mediante el perfil `hyb5`.
- Generacion de citas de RAG a partir de secciones `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Fluidez nativa en ingles y eslovaco (SK, EN).
- Ejecucion en Apple Silicon mediante MLX y CoreML (Neural Engine).
- Intercambio en tiempo de ejecucion del adaptador sobre el modelo base.

## Casos de uso

- Asistente de domotica local: el adaptador esta afinado para el perfil `hyb5` de Home Assistant, de modo que puede interpretar ordenes del usuario y traducirlas en llamadas a servicios del ecosistema Home Assistant sin salir del dispositivo.
- Agente con tool calling en aplicaciones de escritorio para macOS: al soportar esquemas JSON de estilo OpenAI y ejecutarse en `mlx-swift-lm`, permite construir agentes que invocan funciones locales (calendario, ficheros, APIs) con el adaptador cargado dinamicamente.
- Sistema de preguntas y respuestas con citas sobre documentacion propia: la capacidad de generar bloques `# KNOWLEDGE` con citas permite construir un asistente RAG que muestre la fuente de cada afirmacion, util en entornos corporativos con requisitos de trazabilidad.
- Interfaz de voz para dispositivos Apple: el entrenamiento en modo voz con respuestas breves reduce la latencia percibida y evita respuestas largas incomodas en interaccion hablada, aprovechando la ejecucion en Neural Engine via CoreML.
- Atencion al cliente en eslovaco e ingles: el adaptador mantiene fluidez nativa en ambos idiomas, lo que permite desplegar un asistente bilingue local para mercados centroeuropeos sin depender de la nube.
- Prototipado rapido de asistentes multimodales en Apple Silicon: al ser un adaptador de 96,7 MB intercambiable, un equipo puede mantener un unico modelo base Gemma 4 E2B y cargar distintos adaptadores segun la tarea (domotica, RAG, voz) sin duplicar el peso del modelo.
- Evaluacion de tecnicas LoRA en produccion: el repositorio sirve como referencia para equipos que quieran comparar el rendimiento de un adaptador LoRA frente al modelo base en tareas de tool calling y RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de evaluacion del adaptador: 1,4325 en el paso 240 de entrenamiento.

## Requisitos de hardware

- El adaptador en si ocupa 96,7 MB en FP16; el requisito real de VRAM/RAM viene determinado por el modelo base `google/gemma-4-E2B-it`, cuyos requisitos no se detallan en la informacion disponible.
- Disenado especificamente para Apple Silicon: ejecucion via MLX (`mlx-swift-lm`) y CoreML (`BuboCoreMLRunner` con `lora_pack` sobre IOSurface para la Neural Engine).
- Compatible con `peft` de Hugging Face, lo que permite cargarlo en entornos Python con GPU NVIDIA o CPU, siempre que se disponga del modelo base.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.
- Opciones de despliegue documentadas: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` y `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/gemma4-e2b-vision-lora-sk-v3 | Adaptador LoRA sobre Gemma 4 E2B | Adaptador de 96,7 MB (r=32) | no disponible | apache-2.0 | Hugging Face, MLX, CoreML |
| google/gemma-4-E2B-it | Modelo base multimodal | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| BuboAI/bubo-vlm-sft-v3 | Dataset de entrenamiento del adaptador | no aplica | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros adaptadores LoRA comparables en la misma categoria (tool calling + RAG + voz sobre Gemma 4) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base `google/gemma-4-E2B-it` para funcionar.
- Los idiomas cubiertos explicitamente son ingles y eslovaco; el rendimiento en castellano u otros idiomas no esta documentado.
- La perdida de evaluacion de 1,4325 corresponde al paso 240; no se proporcionan curvas de entrenamiento ni evaluaciones en tareas especificas, por lo que el riesgo de sobreajuste al dataset `bubo-vlm-sft-v3` no puede descartarse.
- No se detallan sesgos conocidos, tasas de alucinacion ni limites de contexto en la informacion disponible.
- La licencia del adaptador es Apache 2.0, pero el uso comercial esta sujeto tambien a la licencia del modelo base Gemma 4, cuyos terminos no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del checkpoint.
- La fecha de creacion del repositorio (2026-12-23) y la referencia a un modelo base Gemma 4 E2B indican que se trata de un artefacto reciente; conviene verificar la disponibilidad y estabilidad del modelo base antes de integrarlo en produccion.
- El despliegue documentado se centra en Apple Silicon; en otros entornos solo se garantiza la compatibilidad via `peft`, sin datos de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/BuboAI/bubo-vlm-sft-v3
