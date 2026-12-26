# BuboAI/qwen3.5-4b-vision-lora-sk-v3

## Resumen

BuboAI/qwen3.5-4b-vision-lora-sk-v3 es un adaptador LoRA de precision FP16 publicado por BuboAI sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo, sino un adaptador de rango r=32 con escala 1.0000 (sin rsLoRA) que se puede intercambiar en tiempo de ejecucion y que se ha afinado sobre el dataset BuboAI/bubo-vlm-sft-v3, orientado a tool calling con JSON Schema de OpenAI, integracion con Home Assistant (hyb5), citas RAG mediante la cabecera KNOWLEDGE y brevedad para modo voz.

El adaptador ocupa 129,9 MB con 496 tensores distribuidos en 32 capas, y el repositorio completo pesa 0,4 GB. Su relevancia radica en que esta disenado para ejecutarse en Apple Silicon tanto con mlx-swift-lm (contenedor LoRA con adapters.safetensors y adapter_config.json) como con BuboCoreMLRunner mediante ane IOSurface en la Neural Engine, ademas de ser compatible con la libreria peft de Hugging Face a traves de la subcarpeta lora_adapter/. La ficha se redacta a partir de la informacion disponible en la model card y los metadatos de Hugging Face; no hay publicados datos de pipeline, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, scale=1.0000, use_rslora=False) sobre el modelo base Qwen/Qwen3.5-4B; 496 tensores en 32 capas |
| Parametros totales | No disponible (adaptador de 129,9 MB en FP16; parametros del modelo base no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en FP16; no se listan variantes cuantizadas) |
| Idiomas soportados | SK y EN (la model card declara fluidez nativa en eslovaco e ingles); etiqueta de idioma 'en' en los tags |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors, adapter_config.json, subcarpeta lora_adapter/); empaquetado lora_pack para CoreML ANE |

## Arquitectura y entrenamiento

El elemento publicado es un adaptador LoRA de tipo runtime-swappable en FP16 con rango r=32 y escala 1.0000, sin rsLoRA, aplicado sobre el modelo base Qwen/Qwen3.5-4B. El adaptador consta de 496 tensores repartidos en 32 capas y un total de 129,9 MB en FP16. No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, etc.) ni sobre el numero de tokens de entrenamiento o la composicion del dataset.

El afinado se realizo sobre BuboAI/bubo-vlm-sft-v3, con objetivos orientados a tool calling con JSON Schema de OpenAI, integracion con Home Assistant (hyb5), citas RAG mediante la cabecera KNOWLEDGE, brevedad para modo voz y fluidez nativa en eslovaco e ingles. La model card reporta una mejor perdida de evaluacion de 0.9904 en el paso 360 y una evaluacion smoke posterior al entrenamiento con 8/8 sondas superadas. El estado del adaptador se declara como FINAL COMPLETE.

## Capacidades

- Generacion de texto en eslovaco e ingles con fluidez nativa declarada.
- Tool calling y function calling con JSON Schema de OpenAI.
- Integracion con Home Assistant (hyb5) para automatizaciones del hogar.
- Citas RAG mediante la cabecera KNOWLEDGE, orientadas a respuestas con referencias.
- Modo voz con respuestas breves.
- Soporte de vision heredado del modelo base Qwen3.5-4B (etiqueta vision en el nombre del adaptador).
- Despliegue multiplataforma: mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (ANE IOSurface) y peft de Hugging Face.
- Intercambio en tiempo de ejecucion del adaptador (runtime-swappable).

## Casos de uso

- Automatizacion del hogar con Home Assistant: el adaptador esta afinado especificamente para hyb5, de modo que puede generar llamadas a servicios y entidades del hogar en formato estructurado.
- Asistentes por voz en eslovaco e ingles: el entrenamiento incluye brevedad para modo voz y fluidez nativa en SK y EN, adecuado para respuestas cortas en dispositivos con pantalla limitada.
- Agentes con tool calling: la salida en JSON Schema de OpenAI permite integrarlo en pipelines de function calling sin postprocesado manual.
- Sistemas RAG con citas: la cabecera KNOWLEDGE esta disenada para insertar referencias en las respuestas, util en asistentes documentales que exigen trazabilidad.
- Despliegue en Apple Silicon: los formatos mlx-swift-lm y CoreML ANE permiten ejecutar inferencia local en Mac, iPhone o iPad sin depender de la nube.
- Intercambio de adaptadores en produccion: al ser runtime-swappable, un mismo modelo base puede alternar entre adaptadores especializados segun la tarea sin recargar los pesos completos.
- Prototipado con peft: la subcarpeta lora_adapter/ permite cargar el adaptador en flujos estandar de Hugging Face para evaluacion o ajuste posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de evaluacion del adaptador (0.9904 en el paso 360) y una evaluacion smoke de 8/8 sondas superadas, sin comparativas numericas frente a otros modelos.

## Requisitos de hardware

- El adaptador en FP16 ocupa 129,9 MB; el requisito de VRAM o memoria unificada depende del modelo base Qwen/Qwen3.5-4B, cuyo peso en FP16 no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles; el diseno apunta a Apple Silicon (MLX y Neural Engine via CoreML), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no hay datos especificos para GPU NVIDIA o AMD; en Apple Silicon el adaptador esta pensado para ejecutarse en la Neural Engine (ANE) o en MLX.
- Opciones de despliegue: mlx-swift-lm (LoRAContainer con adapters.safetensors y adapter_config.json), BuboCoreMLRunner (lora_pack ANE IOSurface) y peft de Hugging Face (subcarpeta lora_adapter/).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-4b-vision-lora-sk-v3 | Adaptador LoRA sobre Qwen3.5-4B | Adaptador 129,9 MB FP16 (base no especificada) | No disponible | Apache 2.0 | Hugging Face, MLX, CoreML |
| Qwen/Qwen3.5-4B | Modelo base | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| BuboAI/bubo-vlm-sft-v3 | Dataset de afinado | No aplica | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base Qwen/Qwen3.5-4B para funcionar.
- No se han publicado resultados de benchmarks ni evaluaciones independientes; el unico dato de rendimiento es la perdida de evaluacion (0.9904) y una prueba smoke de 8/8 sondas.
- La longitud de contexto, los tipos de cuantizacion y los parametros del modelo base no estan disponibles en la informacion proporcionada.
- Los idiomas declarados son eslovaco e ingles; no hay evidencia de soporte para castellano ni otros idiomas.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-23, por lo que no existe validacion comunitaria.
- El pipeline no esta declarado en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-4b-vision-lora-sk-v3
- Dataset de afinado: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
