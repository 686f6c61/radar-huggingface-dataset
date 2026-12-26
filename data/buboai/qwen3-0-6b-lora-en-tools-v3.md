# BuboAI/qwen3-0.6b-lora-en-tools-v3

## Resumen

qwen3-0.6b-lora-en-tools-v3 es un adaptador LoRA en precision FP16 desarrollado por BuboAI sobre el modelo base Qwen/Qwen3-0.6B (0,6 mil millones de parametros). No se trata de un modelo completo, sino de un adaptador de rango 32 (r=32, scale=1.0000, sin RsLoRA) entrenado para especializar al modelo base en llamadas a herramientas mediante JSON Schema de estilo OpenAI, integracion con Home Assistant (esquema hyb5), citas de recuperacion aumentada (bloques KNOWLEDGE), concision en modo voz y fluidez nativa en ingles.

El adaptador se publica en un formato unificado compatible con dos runtimes de Apple Silicon: mlx-swift-lm (contenedor LoRA con adapters.safetensors y adapter_config.json) y BuboCoreMLRunner (paquete LoRA para el Neural Engine via IOSurface), ademas de la carpeta lora_adapter/ para uso con PEFT en Hugging Face. Su relevancia actual reside en que demuestra un flujo de ajuste fino y despliegue orientado a dispositivos Apple (MLX y CoreML ANE) con un peso muy reducido: 40,4 MB en FP16 repartidos en 392 tensores y 28 capas.

El entrenamiento se realizo sobre el dataset BuboAI/bubo-vlm-sft-v3, con una perdida de evaluacion minima de 0,7200 en el paso 180 y una evaluacion de humo posterior de 5/5 sondas superadas. El adaptador se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales distintas de las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, scale=1.0000, use_rslora=False) sobre transformer Qwen/Qwen3-0.6B; 392 tensores en 28 capas |
| Parametros totales | No disponible (adaptador de 40,4 MB en FP16; el modelo base tiene 0,6 mil millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (adaptador publicado en FP16; el modelo base soporta cuantizacion propia de Qwen3) |
| Idiomas soportados | Ingles (tag `en`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors, lora_adapter/), con configuracion MLX y CoreML |
| Libreria | mlx (MLX / CoreML para Apple Silicon) |
| Tamano del adaptador | 40,4 MB en FP16 |
| Runtimes compatibles | mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (ANE IOSurface), PEFT (lora_adapter/) |
| Dataset de entrenamiento | BuboAI/bubo-vlm-sft-v3 |
| Perdida de evaluacion | 0.7200 (paso 180) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) con rango r=32 y factor de escala 1.0000, sin RsLoRA, aplicada sobre el transformer denso Qwen/Qwen3-0.6B. El adaptador abarca 392 tensores distribuidos en 28 capas, lo que corresponde a los modulos de proyeccion del transformer del modelo base. Al ser un adaptador en FP16 de 40,4 MB, puede intercambiarse en tiempo de ejecucion (runtime-swappable) sin recargar el modelo base, lo que reduce drasticamente los costes de memoria y de almacenamiento en dispositivos Apple.

El entrenamiento se realizo sobre el dataset BuboAI/bubo-vlm-sft-v3, orientado a cuatro capacidades concretas: tool calling con JSON Schema de estilo OpenAI, integracion con Home Assistant mediante el esquema denominado hyb5, citas de recuperacion aumentada en bloques marcados como KNOWLEDGE (RAG), y modo voz con respuestas concisas, ademas de reforzar la fluidez nativa en ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la aplicacion de tecnicas de RLHF o DPO. El adaptador registro una perdida de evaluacion minima de 0.7200 en el paso 180 y supero 5 de 5 sondas en la evaluacion de humo posterior al entrenamiento.

## Capacidades

- Llamada a herramientas (tool calling) con generacion de argumentos estructurados segun JSON Schema de estilo OpenAI.
- Integracion con Home Assistant mediante el esquema hyb5 para control y consulta de entidades del hogar.
- Generacion de respuestas con citas de recuperacion aumentada (bloques KNOWLEDGE) para trazabilidad documental.
- Modo voz con respuestas breves y concisas, optimizado para interacciones habladas.
- Fluidez nativa en ingles como idioma principal de trabajo.
- Inferencia eficiente en hardware Apple: MLX en GPU unificada y CoreML en el Neural Engine (ANE).
- Intercambio en tiempo de ejecucion del adaptador sin recargar el modelo base.
- Compatibilidad con tres runtimes: mlx-swift-lm, BuboCoreMLRunner y PEFT en Hugging Face.
- Capacidades heredadas del modelo base Qwen3-0.6B (generacion de texto y modo de razonamiento con etiquetas think), no verificadas especificamente en el adaptador.

## Casos de uso

- Asistente de hogar inteligente con Home Assistant: el adaptador ha sido entrenado sobre el esquema hyb5, por lo que puede traducir peticiones en lenguaje natural en llamadas estructuradas a servicios y entidades de Home Assistant, ejecutables directamente en un dispositivo Apple.
- Agente de tool calling en aplicaciones macOS o iOS: al usar JSON Schema de estilo OpenAI, puede integrarse en apps nativas con mlx-swift-lm (LoRAContainer) para invocar funciones locales con argumentos validados.
- Asistente por voz en dispositivos Apple: la especializacion en modo voz con respuestas breves lo hace adecuado para interfaces habladas donde la concision reduce latencia percibida y tiempo de sintesis.
- Asistente RAG con citas verificables: la capacidad de emitir bloques KNOWLEDGE permite construir asistentes documentales que citan la fuente recuperada, util en atencion interna o soporte tecnico.
- Despliegue en Neural Engine con CoreML: mediante BuboCoreMLRunner puede ejecutarse en el ANE de dispositivos Apple con consumo energetico reducido, adecuado para apps on-device sin conexion.
- Prototipado rapido de adaptadores intercambiables: al ser un LoRA de 40,4 MB intercambiable en tiempo de ejecucion, permite mantener varios adaptadores especializados (hogar, voz, RAG) y cambiar entre ellos segun la tarea sin duplicar el modelo base.
- Investigacion sobre ajuste fino eficiente en Apple Silicon: sirve como referencia reproducible de un flujo LoRA (r=32, FP16) entrenado sobre SFT propio y evaluado con perdida 0,7200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos reportados por el autor son la perdida de evaluacion minima (0.7200 en el paso 180) y una evaluacion de humo posterior (5/5 sondas superadas). No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones especificas de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP16 ocupa 40,4 MB; el modelo base Qwen3-0.6B en FP16 ronda aproximadamente 1,2 GB de pesos (estimacion basada en 0,6 mil millones de parametros, no confirmada en la documentacion).
- GPU recomendadas: hardware Apple Silicon con memoria unificada para MLX y Neural Engine para CoreML (ANE). No hay requisitos publicados para GPUs dedicadas NVIDIA o AMD.
- Cabe en consumer GPU: si mediante el modelo base en cuantizacion de 4 u 8 bits, aunque la configuracion documentada esta orientada a Apple Silicon. No se dispone de confirmacion para GPUs de consumo concretas.
- Opciones de despliegue: mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (ANE IOSurface) y PEFT en Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables especificos (adaptadores LoRA para tool calling sobre Qwen3-0.6B orientados a Apple Silicon). Como referencia general:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-0.6b-lora-en-tools-v3 (este adaptador) | LoRA r=32 sobre 0,6B; adaptador de 40,4 MB | No disponible | Apache 2.0 | Hugging Face, MLX, CoreML |
| Qwen/Qwen3-0.6B (base) | 0,6 mil millones | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de tool calling de 0,6B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere el modelo base Qwen/Qwen3-0.6B y el runtime compatible (MLX, CoreML o PEFT) para funcionar.
- El idioma de trabajo documentado es unicamente el ingles; se desconoce su rendimiento en castellano u otros idiomas.
- La documentacion no especifica la longitud de contexto efectiva, la composicion del dataset ni el numero de tokens de entrenamiento, lo que dificulta evaluar cobertura y sesgos.
- La evaluacion reportada es minima (perdida de evaluacion y 5/5 sondas de humo), sin benchmarks publicos, por lo que el rendimiento en produccion no esta validado de forma independiente.
- Riesgo de alucinacion inherente a un modelo base de 0,6 mil millones de parametros, especialmente en dominios no cubiertos por el dataset de ajuste.
- Riesgo de sesgos heredados del modelo base y del dataset BuboAI/bubo-vlm-sft-v3; no se documentan analisis de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar tambien las condiciones del modelo base Qwen/Qwen3-0.6B.
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue a entornos Apple Silicon o PEFT.
- El autor marca el adaptador como FINAL COMPLETE, pero no se especifica mantenimiento futuro ni versionado posterior.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3-0.6b-lora-en-tools-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento citado: BuboAI/bubo-vlm-sft-v3 (no se proporciona URL directa en la informacion disponible)
