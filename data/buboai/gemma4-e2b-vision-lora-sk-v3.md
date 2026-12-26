# BuboAI/gemma4-e2b-vision-lora-sk-v3

## Resumen
`BuboAI/gemma4-e2b-vision-lora-sk-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI para el modelo base `google/gemma-4-E2B-it`. No es un modelo completo autónomo: se trata de un checkpoint de ajuste fino (rank 32) empaquetado para su intercambio en tiempo de ejecución en distintos runtimes, con especial atención al ecosistema Apple Silicon (MLX y CoreML con Neural Engine).

El adaptador se entrenó sobre el conjunto `BuboAI/bubo-vlm-sft-v3` y cubre cuatro frentes: llamada a herramientas mediante JSON Schema al estilo OpenAI, integración con Home Assistant (`hyb5`), citas de RAG con marcas `# KNOWLEDGE` y un estilo de respuesta breve orientado a modo voz, además de fluidez nativa en eslovaco (SK) e inglés (EN).

Su relevancia actual radica en que demuestra un patrón de despliegue híbrido poco habitual: un mismo artefacto FP16 de 96,7 MB (410 tensores en 35 capas) sirve para `mlx-swift-lm` con `LoRAContainer`, para `BuboCoreMLRunner` mediante `lora_pack` sobre IOSurface en la ANE y para `peft` de Hugging Face. El repositorio completo ocupa 0,3 GB y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32, scale 1.0000, `use_rslora=False`) sobre `google/gemma-4-E2B-it`; 410 tensores en 35 capas |
| Parametros totales | No disponible (adaptador de 96,7 MB en FP16; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP16, sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (EN) y eslovaco (SK) nativos; etiqueta de idioma `en` en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX: `adapters.safetensors` + `adapter_config.json`; PEFT: subcarpeta `lora_adapter/`; CoreML: `lora_pack` sobre IOSurface ANE) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA de rango 32 con escala 1.0000 y sin rSLoRA, entrenado sobre el modelo de vision-lenguaje Gemma 4 E2B instruct (`google/gemma-4-E2B-it`). La particion en 410 tensores repartida en 35 capas corresponde a los modulos adaptados del transformer del modelo base; no se especifica la arquitectura interna de dicho base (atencion, capas, cabeceras ni dimension del contexto).

El ajuste se realizo sobre `BuboAI/bubo-vlm-sft-v3`, un dataset orientado a instrucciones de llamada a funciones con JSON Schema, control de dispositivos Home Assistant (`hyb5`), generacion de citas RAG con marcas `# KNOWLEDGE` y respuestas concisas para modo voz. Se reporta una mejor eval loss de 1.3591 en el paso 612 y una evaluacion posterior de humo de 7/8 pruebas superadas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la estrategia de mezcla o congelado de capas.

## Capacidades
- Generacion de texto en ingles y eslovaco sobre el modelo base Gemma 4 E2B instruct, con el estilo ajustado del adaptador.
- Llamada a herramientas y funciones con esquemas JSON al estilo OpenAI.
- Control de dispositivos y automatizacion via Home Assistant (`hyb5`).
- Generacion de respuestas con citas RAG usando la marca `# KNOWLEDGE`.
- Modo voz: respuestas deliberadamente breves para aplicaciones de asistente por voz.
- Adaptacion intercambiable en tiempo de ejecucion entre runtimes MLX, CoreML ANE y PEFT sin recomprimir pesos.
- Capacidades de vision heredadas del modelo base (`gemma-4-E2B-it`); el adaptador se etiqueta como `vision-lora`.
- No se confirma en la informacion disponible soporte de agentes multi-paso, razonamiento extendido con etiquetas think, audio ni salidas multimodales adicionales.

## Casos de uso
- Asistentes de voz locales en Apple Silicon: el ajuste prioriza respuestas breves, lo que reduce la latencia percibida y el coste de sintesis de voz en dispositivos de escritorio y moviles Apple.
- Automatizacion domotica con Home Assistant: el adaptador cubre el formato `hyb5` y la llamada a funciones, por lo que puede emitir acciones sobre entidades e introducirlas en automatizaciones existentes.
- Agentes RAG con trazabilidad: permite generar respuestas que citen las fuentes recuperadas mediante `# KNOWLEDGE`, util en bases de conocimiento internas donde se exige atribucion.
- Integracion en aplicaciones Swift iOS/macOS mediante `mlx-swift-lm` o `BuboCoreMLRunner`, cargando y descargando el adaptador en caliente para alternar entre perfiles (por ejemplo, asistente domestico frente a consulta documental).
- Analisis de imagenes con instrucciones en eslovaco o ingles gracias a la capacidad de vision heredada del base, aplicable a clasificacion o descripcion asistida en aplicaciones de campo.
- Prototipado de agentes con PEFT en Python: permite validar el comportamiento del adaptador con herramientas estandar antes de exportarlo a rutas CoreML/ANE.
- Evaluacion de estrategias de adaptacion multimodelo: un unico artefacto de 96,7 MB sirve para tres runtimes, lo que simplifica pipelines de despliegue y pruebas A/B de adaptadores sobre un mismo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Unicamente se reportan metricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| Mejor eval loss | 1.3591 (paso 612) |
| Pruebas de humo post-entrenamiento | 7/8 superadas |
| Tamano del adaptador FP16 | 96,7 MB (410 tensores, 35 capas) |

## Requisitos de hardware
- El adaptador FP16 ocupa 96,7 MB; el repositorio completo, 0,3 GB. El consumo real de VRAM lo determina el modelo base Gemma 4 E2B, cuya huella no se detalla en la informacion disponible.
- Rutas soportadas por el autor: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` sobre IOSurface ANE) y PEFT en Python.
- En Apple Silicon, la ruta CoreML puede ejecutar las capas adaptadas en la Neural Engine, lo que permite inferencia sin depender exclusivamente de la GPU.
- No se proporcionan datos de latencia, throughput, GPU compatibles (A100, H100, RTX 4090) ni guias de cuantizacion para este adaptador.
- Para despliegue con vLLM, llama.cpp u Ollama no hay instrucciones en la informacion disponible; esos servidores no consumen de forma nativa un LoRA desconectado sin una fusion previa con el base.

## Comparativa con modelos similares
No disponible. La informacion proporcionada solo describe este adaptador y su base `google/gemma-4-E2B-it`; no incluye alternativas comparables de la misma categoria (LoRA multimodales con soporte Apple Silicon) ni sus metricas.

## Limitaciones y advertencias
- Requiere obligatoriamente `google/gemma-4-E2B-it`; no funciona de forma autonoma.
- La eval loss reportada (1.3591) es una metrica interna de validacion; no acredita rendimiento en tareas abiertas.
- Evaluacion de humo limitada: 7/8 pruebas superadas; una prueba fallo y no se documenta cual.
- Riesgo de alucinacion heredado del modelo base, atenuado solo parcialmente por las citas `# KNOWLEDGE` cuando el dataset y la recuperacion las alimentan correctamente.
- Soporte linguistico limitado a ingles y eslovaco; no verificado en castellano.
- Riesgo de generalizacion limitada: el adaptador se entreno para dominios concretos (Home Assistant, RAG anotado, modo voz) y puede degradar capacidades generales del base.
- No se documentan longitudes de contexto efectivas tras el ajuste; hay que validar el comportamiento con prompts largos.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial final puede verse condicionado por los terminos del modelo base y del dataset `BuboAI/bubo-vlm-sft-v3`.
- El autor marca el estado como `FINAL COMPLETE`; no hay registro de mantenimiento ni versionado futuro.
- Compatibilidad dependiente de versiones concretas de `mlx-swift-lm` y `BuboCoreMLRunner` (API `LoRAContainer`, `lora_pack`).

## Enlaces
- Repositorio Hugging Face del modelo: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-sk-v3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de ajuste: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
- no disponible (no se han encontrado papers, blogs, repos de runtime ni demos en la informacion proporcionada)
