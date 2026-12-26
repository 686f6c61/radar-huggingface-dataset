# BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3

## Resumen
`qwen3.5-0.8b-vision-lora-en-tools-v3` es un adaptador LoRA de precisión FP16 desarrollado por BuboAI sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a entornos de ejecución en Apple Silicon (MLX y CoreML ANE). El adaptador se ha entrenado sobre el conjunto `BuboAI/bubo-vlm-sft-v3` con el objetivo de dotar al modelo base de capacidades de tool calling conforme a JSON-Schema de OpenAI, integración con Home Assistant (`hyb5`), generación de citas RAG mediante secciones `# KNOWLEDGE`, concisión en modo voz y fluidez nativa en inglés.

El repositorio contiene únicamente el adaptador (0,1 GB en total, 43,3 MB en FP16, 372 tensores distribuidos en 24 capas), no el modelo completo. El adaptador es intercambiable en tiempo de ejecución (`r=32`, `scale=1.0000`, `use_rslora=False`) y puede cargarse tanto en `mlx-swift-lm` (LoRAContainer) como en `BuboCoreMLRunner` sobre Neural Engine o mediante `peft` en Hugging Face.

Su relevancia radica en el soporte triple (MLX, CoreML y PEFT) con un único artefacto de pesos, lo que facilita el despliegue de funcionalidades de agente y tool calling en dispositivos con chip de Apple sin necesidad de exportaciones separadas. La versión publicada se marca como `FINAL COMPLETE`, con una pérdida de evaluación de 0,5478 en el paso 180 y 6/6 pruebas de humo superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3.5-0.8B (rango 32, scale 1.0000, sin rsLoRA) |
| Parametros totales | No disponible (el adaptador FP16 ocupa 43,3 MB; parámetros del modelo base no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 en el adaptador; cuantizaciones del base no disponibles |
| Idiomas soportados | Inglés (etiqueta `en`); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json); compatible con MLX, CoreML ANE y PEFT |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 32 (`use_rslora=False`, `scale=1.0000`) en FP16 que se aplica sobre el modelo base Qwen/Qwen3.5-0.8B. El conjunto de tensores abarca 372 matrices repartidas en 24 capas del transformer, según indica la model card. La arquitectura subyacente del modelo base (atención, FFN, posición, si incorpora módulos de visión nativos o multimodales) no se describe explícitamente en la información disponible, aunque el nombre y la etiqueta del dataset (`bubo-vlm-sft-v3`) sugieren uso con datos de tipo visión-lenguaje.

El entrenamiento se realizó sobre el dataset `BuboAI/bubo-vlm-sft-v3`, que combina ejemplos de tool calling con JSON-Schema estilo OpenAI, integración con el componente `hyb5` de Home Assistant, citas RAG bajo secciones `# KNOWLEDGE`, salidas concisas para modo voz y refuerzo de fluidez en inglés. La pérdida de evaluación mínima registrada fue 0,5478 en el paso 180. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF/DPO. Tras el entrenamiento se ejecutó una evaluación de humo con 6/6 pruebas superadas.

## Capacidades
- Generación de texto y conversación en inglés con estilización concisa (modo voz).
- Tool calling / function calling conforme a JSON-Schema de OpenAI.
- Integración con Home Assistant mediante el componente `hyb5`.
- Generación de citas RAG bajo secciones `# KNOWLEDGE`.
- Uso en modo agente de un solo turno o multi-turno cuando el modelo base lo permita (no documentado explícitamente en el adaptador).
- Compatibilidad con Vision-Language Models derivada del nombre del dataset de entrenamiento (no confirmada en la model card).
- Despliegue multiplataforma: MLX (mlx-swift-lm), CoreML ANE y PEFT.
- No se documentan capacidades de matemáticas, código general, audio u otras.

## Casos de uso
- Asistente domótico en Home Assistant: el adaptador está entrenado específicamente con el componente `hyb5`, por lo que puede invocar servicios y turnos de control de entidades a partir de peticiones en lenguaje natural.
- Generación de llamadas a funciones JSON-Schema en flujos de agentes ligeros: útil cuando se necesita tool calling compatible con OpenAI en un dispositivo local de 0,8B.
- Respuestas RAG con citas: el adaptador incorpora formato `# KNOWLEDGE` para devolver fragmentos citados, adecuado en buscadores personales o asistentes sobre documentos locales.
- Modo voz sobre iPhone, iPad o Mac: la concisión entrenada reduce la longitud de las respuestas, lo que beneficia a pipelines de texto-a-voz (TTS) en tiempo real.
- Ejecución en Apple Silicon con Neural Engine: gracias al paquete de 43,3 MB en FP16 es viable incrustar el adaptador en apps nativas con CoreML o Swift MLX.
- Prototipado de asistentes en inglés sobre un modelo de 0,8B: permite iterar rápidamente con peft en Hugging Face y reutilizar el mismo adaptador en el runtime de producción (mlx-swift-lm).
- Evaluación comparativa de adaptadores LoRA pequeños: su tamaño reducido (372 tensores, 24 capas) facilita pruebas de alineación con tool calling en hardware con memoria limitada.

## Benchmarks y rendimiento
Únicamente se ha publicado un valor de pérdida de evaluación y el resultado de pruebas de humo:

| Métrica | Valor |
|---|---|
| Pérdida de evaluación (best) | 0,5478 (paso 180) |
| Pruebas de humo post-entrenamiento | 6/6 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Adaptador: 43,3 MB en FP16, carga trivial en memoria.
- El peso real recae sobre el modelo base Qwen/Qwen3.5-0.8B, para el cual no se publican requisitos en la model card; como referencia típica de modelos 0,8B en FP16 serían necesarios aproximadamente 1,6 GB de pesos más overhead de KV cache, aunque este dato no está confirmado por el autor.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por el soporte MLX y CoreML ANE.
- Cabe en GPU de consumo (RTX 30/40/50, Apple Silicon, incluso iGPU), aunque no está verificado por el autor.
- Runtimes compatibles: `mlx-swift-lm` (LoRAContainer), `BuboCoreMLRunner` (ANE IOSurface) y PEFT en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no se han encontrado adaptadores o modelos comparables de la misma categoría (LoRA tool calling para Qwen3.5-0.8B en Apple Silicon) en la información proporcionada.

## Limitaciones y advertencias
- El repositorio contiene solo el adaptador; sin cargar Qwen/Qwen3.5-0.8B y el runtime adecuado no es ejecutable.
- El idioma declarado es exclusivamente inglés (`en`); el comportamiento fuera del inglés no está documentado.
- La licencia Apache-2.0 del adaptador se hereda del base sin garantías adicionales; se recomienda revisar la licencia y términos del modelo base antes de uso comercial.
- No se documentan sesgos, tasas de alucinación ni evaluación qualitativa más allá de las 6 pruebas de humo.
- El soporte multimodal (visión) se infiere del nombre del adaptador y del dataset, pero no está formalmente detallado en la model card.
- Longitud de contexto no disponible; no se garantiza coherencia en conversaciones largas.
- El artefacto está orientado a Apple Silicon (MLX/CoreML). Su uso en otros entornos depende de PEFT y del comportamiento estándar de LoRA.

## Enlaces
- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/BuboAI/bubo-vlm-sft-v3
