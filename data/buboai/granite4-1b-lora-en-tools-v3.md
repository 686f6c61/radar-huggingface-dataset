# BuboAI/granite4-1b-lora-en-tools-v3

## Resumen

`BuboAI/granite4-1b-lora-en-tools-v3` es un adaptador LoRA en FP16 publicado por BuboAI sobre el modelo base `ibm-granite/granite-4.0-1b` de IBM. No es un modelo completo, sino un conjunto de pesos de ajuste fino (r=32, scale=1.0000, sin rsLoRA) pensado para intercambiarse en tiempo de ejecución en runtimes concretos: `mlx-swift-lm` mediante `LoRAContainer`, `BuboCoreMLRunner` sobre el Neural Engine de Apple Silicon y la librería `peft` de Hugging Face.

El adaptador se entrenó sobre el dataset `BuboAI/bubo-vlm-sft-v3` con el objetivo de dotar al modelo base de capacidades de tool calling con JSON-Schema de OpenAI, integración con Home Assistant (`hyb5`), citas RAG mediante la etiqueta `# KNOWLEDGE`, brevedad propia de modo voz y fluidez nativa en inglés. El checkpoint publicado corresponde al paso 150, con una eval loss de 0.4909, y ocupa 81,3 MB repartidos en 560 tensores a lo largo de 40 capas.

Su relevancia radica en el enfoque de despliegue: un adaptador pequeño y portable que permite especializar un modelo de 1B en tareas de agentes y herramientas sin necesidad de reentrenar ni redistribuir el modelo base, con soporte explícito para aceleración en Apple Silicon. La licencia es Apache 2.0 y el repositorio pesa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer `ibm-granite/granite-4.0-1b`; r=32, scale=1.0000, use_rslora=False |
| Parametros totales | No disponible (adaptador de 81,3 MB en FP16, 560 tensores en 40 capas; el modelo base es de 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador publicado en FP16) |
| Idiomas soportados | Ingles (tag `en`); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors` en la raiz, `lora_adapter/` para PEFT); compatible con MLX y CoreML |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y escala 1.0000, sin rsLoRA, almacenado en FP16 y distribuido en 560 tensores que cubren 40 capas del modelo base `ibm-granite/granite-4.0-1b`. El entrenamiento se realizó sobre el dataset `BuboAI/bubo-vlm-sft-v3`, orientado a cuatro competencias concretas: tool calling con esquemas JSON de OpenAI, integración con Home Assistant mediante `hyb5`, generación de citas RAG con la marca `# KNOWLEDGE` y respuestas concisas para modo voz en inglés.

El checkpoint seleccionado es el paso 150, marcado como "LIVE BEST", con una eval loss de 0.4909. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es operativa: el adaptador es intercambiable en tiempo de ejecución y está empaquetado para tres runtimes distintos (MLX Swift, CoreML ANE y PEFT), lo que permite desplegarlo en dispositivos Apple Silicon aprovechando el Neural Engine.

## Capacidades

- Tool calling con esquemas JSON de OpenAI, según el dataset de ajuste fino.
- Integración con Home Assistant mediante el formato `hyb5`.
- Generación de citas RAG usando la etiqueta `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Fluidez nativa en inglés (tag `en`).
- Compatibilidad con `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (ANE IOSurface) y `peft`.
- Capacidades de razonamiento, código o matemáticas heredadas del modelo base: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Asistente doméstico con Home Assistant: el adaptador está entrenado específicamente con el formato `hyb5`, por lo que puede interpretar y emitir comandos de control de dispositivos dentro de un flujo de conversación con el modelo base de 1B.
- Agente de tool calling en aplicaciones locales: al soportar JSON-Schema de OpenAI, se integra en pipelines que requieren llamadas a funciones estructuradas sin depender de un modelo mayor.
- Respuestas RAG con trazabilidad: la etiqueta `# KNOWLEDGE` permite marcar explícitamente el contenido recuperado de una base documental, facilitando la verificación de citas en asistentes de consulta.
- Interfaz de voz en dispositivos Apple: el modo voz breve y el empaquetado CoreML para Neural Engine lo hacen adecuado para asistentes por voz en iPhone, iPad o Mac con baja latencia.
- Despliegue en macOS/iOS con MLX Swift: `LoRAContainer` permite cargar el adaptador sobre el modelo base en aplicaciones nativas de Apple Silicon sin infraestructura de servidor.
- Personalización ligera en producción: al ser un LoRA de 81,3 MB, se puede versionar y sustituir por caso de uso (por ejemplo, distintos adaptadores para distintos dominios) manteniendo un único modelo base en memoria.
- Prototipado de agentes multi-paso en inglés: el modelo base de 1B más el adaptador de herramientas sirve para validar flujos de agente en local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la eval loss de 0.4909 en el paso 150 del ajuste fino.

## Requisitos de hardware

- VRAM estimada: el adaptador en FP16 ocupa 81,3 MB; el modelo base de 1B en FP16 requiere aproximadamente 2 GB de memoria, y en cuantización de 4 bits alrededor de 0,7-1 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: Apple Silicon (M1 y posteriores) con Neural Engine para el runtime CoreML; el runtime MLX Swift funciona en la misma familia de chips.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el modelo base de 1B también es viable en GPUs de consumo con 4-8 GB de VRAM mediante PEFT.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (ANE IOSurface) y Hugging Face `peft` cargando la subcarpeta `lora_adapter/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BuboAI/granite4-1b-lora-en-tools-v3 | Adaptador LoRA de 81,3 MB sobre base de 1B | No disponible | Apache 2.0 | Hugging Face, MLX, CoreML, PEFT |
| ibm-granite/granite-4.0-1b (modelo base) | 1B | No disponible | Apache 2.0 | Hugging Face |
| BuboAI/bubo-vlm-sft-v3 (dataset de ajuste) | No aplica (dataset) | No aplica | No disponible | Hugging Face |

No se dispone de información sobre otros adaptadores LoRA comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `ibm-granite/granite-4.0-1b` para funcionar.
- El ajuste fino está orientado al inglés (tag `en`); el rendimiento en otros idiomas no está documentado.
- El checkpoint corresponde al paso 150 con eval loss de 0.4909; no se reportan métricas de evaluación en tareas reales (tool calling, RAG, Home Assistant) que confirmen su calidad en producción.
- No se especifica la longitud de contexto soportada ni el comportamiento con contextos largos.
- El dataset de entrenamiento (`BuboAI/bubo-vlm-sft-v3`) no tiene licencia ni composición documentadas en la información disponible, lo que limita la evaluación de riesgos de sesgo y de procedencia de datos.
- Riesgo de alucinación inherente a un modelo base de 1B; el adaptador no lo elimina.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base y el dataset de ajuste compartan condiciones compatibles.
- El repositorio no tiene descargas ni likes registrados en el momento de la ficha, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/granite4-1b-lora-en-tools-v3
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset de ajuste: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
