# BuboAI/minicpm5-2b-lora-sk-v3

## Resumen

`BuboAI/minicpm5-2b-lora-sk-v3` es un adaptador LoRA en precision FP16 desarrollado por BuboAI sobre el modelo base `openbmb/MiniCPM5-2B`. No es un modelo completo, sino un conjunto de pesos de ajuste fino (rango 32, sin RsLoRA) que se aplica en tiempo de ejecucion sobre el modelo base para especializarlo en llamadas a herramientas mediante JSON Schema de OpenAI, integracion con Home Assistant (entidad `hyb5`), citas de RAG bajo la etiqueta `# KNOWLEDGE`, concision en modo voz y fluidez nativa en eslovaco (SK) e ingles (EN).

El adaptador ocupa 100,5 MB en FP16 (588 tensores distribuidos en 42 capas) y se distribuye en formatos compatibles con MLX y CoreML para Apple Silicon, lo que permite intercambiarlo en caliente en entornos de inferencia locales sobre macOS. El checkpoint publicado corresponde al paso 120 de entrenamiento, con una perdida de evaluacion de 1,5255.

Su relevancia radica en que demuestra un flujo de especializacion ligero y portable: en lugar de reentrenar o redistribuir un modelo de 2.000 millones de parametros, se publica un adaptador de ~100 MB que anade capacidades concretas de agente y tool calling sobre el modelo base con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base MiniCPM5-2B); rango r=32, scale=1.0000, use_rslora=False |
| Parametros totales | No disponible (adaptador de 100,5 MB en FP16; 588 tensores en 42 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptador); cuantizacion del modelo base no disponible |
| Idiomas soportados | Ingles (EN) y eslovaco (SK) segun la model card; campo `language` no declarado en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX: `adapters.safetensors` + `adapter_config.json`; PEFT: subcarpeta `lora_adapter/`; CoreML: `lora_pack` para ANE) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 32 aplicado sobre el transformer `openbmb/MiniCPM5-2B`, con factor de escala 1,0 y sin RsLoRA. El adaptador consta de 588 tensores repartidos en 42 capas y se exporta en tres formatos de runtime: MLX (`mlx-swift-lm` con `LoRAContainer`), CoreML (`BuboCoreMLRunner` mediante `lora_pack` sobre IOSurface para la Neural Engine de Apple Silicon) y PEFT de Hugging Face.

El ajuste se realizo sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro capacidades: tool calling con JSON Schema de OpenAI, integracion con Home Assistant (entidad `hyb5`), citas de RAG mediante la etiqueta `# KNOWLEDGE` y brevedad en modo voz, ademas de fluidez en eslovaco e ingles. El mejor checkpoint publicado es el paso 120, con una perdida de evaluacion de 1,5255. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y eslovaco con fluidez nativa declarada por el autor.
- Tool calling y function calling mediante JSON Schema compatible con la especificacion de OpenAI.
- Integracion con Home Assistant a traves de la entidad `hyb5` para control de dispositivos y automatizaciones.
- Generacion de respuestas con citas de RAG marcadas con la etiqueta `# KNOWLEDGE`.
- Modo voz con respuestas concisas (Voice Mode brevity).
- Ejecucion local en Apple Silicon mediante MLX y CoreML (Neural Engine).
- Intercambio en caliente del adaptador en tiempo de ejecucion (`runtime-swappable`).
- Razonamiento multi-paso y comportamiento de agente: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de vision: el dataset de ajuste se denomina `bubo-vlm-sft-v3`, pero no se confirma en la ficha que el adaptador anada capacidad multimodal.

## Casos de uso

- Control de domotica con Home Assistant: el adaptador esta ajustado especificamente para la entidad `hyb5`, de modo que un asistente local puede traducir ordenes en lenguaje natural a llamadas de servicio de Home Assistant sin entrenar un modelo completo.
- Asistentes de voz en local: la especializacion en brevedad de modo voz reduce la longitud de las respuestas, lo que disminuye la latencia percibida en pipelines de texto a voz sobre Apple Silicon.
- Agentes con tool calling en aplicaciones de escritorio macOS: al exportarse como `lora_pack` para CoreML, el adaptador puede cargarse en la Neural Engine de un Mac y ejecutar llamadas a funciones con JSON Schema de OpenAI sin depender de la nube.
- Sistemas de preguntas y respuestas con trazabilidad: la capacidad de emitir citas `# KNOWLEDGE` permite construir un asistente RAG que marque las fuentes recuperadas en cada respuesta.
- Atencion al cliente en eslovaco e ingles: el ajuste bilingue permite desplegar un chatbot local para usuarios de ambos idiomas sin un modelo multilingue de mayor tamano.
- Prototipado rapido de adaptadores: al ser un LoRA de 100,5 MB intercambiable en caliente con MLX, permite comparar variantes de ajuste (por ejemplo, distintos pasos de entrenamiento) en la misma sesion de inferencia.
- Despliegue en entornos con requisitos de privacidad: la ejecucion local sobre Apple Silicon evita enviar conversaciones de domotica o datos de cliente a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de evaluacion del adaptador: 1,5255 en el paso 120 de entrenamiento.

## Requisitos de hardware

- El adaptador en FP16 ocupa 100,5 MB; el modelo base `openbmb/MiniCPM5-2B` debe cargarse adicionalmente y su huella en memoria no se detalla en la informacion disponible.
- Hardware objetivo declarado: Apple Silicon (MLX y CoreML con Neural Engine).
- GPU recomendadas: no disponibles para CUDA; el adaptador esta orientado a chips de Apple.
- Compatibilidad con GPU consumer (RTX 4090, etc.): no disponible en la informacion proporcionada.
- Runtimes soportados: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (`lora_pack` sobre IOSurface) y PEFT de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/minicpm5-2b-lora-sk-v3 | Adaptador LoRA (100,5 MB FP16) sobre MiniCPM5-2B | No disponible | Tool calling, Home Assistant, RAG, voz, SK/EN | Apache 2.0 | Hugging Face, MLX, CoreML, PEFT |
| openbmb/MiniCPM5-2B | 2B (modelo base) | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Adoptadores LoRA genericos sobre modelos de 2B | Variable | Depende del base | Ajuste generico | Depende del base | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar `openbmb/MiniCPM5-2B` para funcionar.
- El campo `language` no esta declarado en los metadatos de Hugging Face, aunque la model card indica soporte de ingles y eslovaco; no hay evaluacion publicada de calidad por idioma.
- La especializacion en Home Assistant (`hyb5`) y en el formato de citas `# KNOWLEDGE` puede degradar el comportamiento generalista del modelo base fuera de esos dominios.
- El checkpoint publicado corresponde al paso 120 con perdida 1,5255; no se documenta la curva de entrenamiento ni la estabilidad en pasos posteriores.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo base.
- Riesgo de alucinacion en tool calling: no se documentan tasas de llamadas invalidas ni validacion de esquemas en produccion.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia y las condiciones del modelo base `openbmb/MiniCPM5-2B`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion del repositorio (2026-12-23) es posterior a la fecha habitual de consulta; conviene verificar la vigencia y procedencia del artefacto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/minicpm5-2b-lora-sk-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de ajuste citado: `BuboAI/bubo-vlm-sft-v3` (no se proporciona URL en la informacion disponible)
- Runtimes citados: `mlx-swift-lm` (`LoRAContainer`) y `BuboCoreMLRunner` (no se proporcionan URL en la informacion disponible)
