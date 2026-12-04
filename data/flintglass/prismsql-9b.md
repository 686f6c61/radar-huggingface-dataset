# flintglass/PrismSQL-9B

## Resumen

PrismSQL-9B es un modelo multimodal de tipo imagen-texto-a-texto publicado por el usuario flintglass en Hugging Face, construido como un ajuste fino del modelo base Qwen/Qwen3.5-9B-Base. A pesar del nombre, que sugiere una especialización en SQL, la model card del repositorio reproduce integramente la documentación oficial de Qwen3.5-9B sin aportar detalles sobre el proceso de ajuste, el dataset utilizado ni la tarea concreta para la que fue adaptado. El modelo cuenta con 9.653.104.368 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 20 GB.

La arquitectura subyacente es la de Qwen3.5-9B: un transformer causal con codificador de visión, que combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention) en un esquema híbrido, y que incorpora un mecanismo de predicción multi-token (MTP) entrenado con varios pasos. El contexto nativo es de 262.144 tokens, extensible hasta 1.010.000 tokens según la documentación del modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un modelo derivado de una familia reciente con arquitectura híbrida eficiente; por otro, advierte de que la información disponible sobre el ajuste específico es prácticamente nula, lo que limita seriamente su evaluación para uso en producción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Gated Attention; FFN con dimensión intermedia 12288; MTP multi-paso |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se declara configuración MoE en la información del repositorio; la model card del base menciona MoE disperso de forma genérica, pero no se aportan cifras de parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en el repositorio; la model card del base declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida poco habitual: 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) seguidos de 1 × (Gated Attention → FFN). Las capas Gated DeltaNet usan 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de RoPE de 64. La dimensión oculta es 4096 y el vocabulario tiene 248.320 entradas (con padding). El modelo incorpora además un módulo MTP entrenado con múltiples pasos, orientado a decodificación especulativa y a mejorar el throughput.

Según la model card del base, el entrenamiento combina preentrenamiento y postentrenamiento, con fusión temprana de tokens multimodales, aprendizaje por refuerzo escalado en entornos multiagente y una infraestructura de entrenamiento que declara cerca del 100 % de eficiencia multimodal respecto al entrenamiento solo de texto. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si el ajuste fino de PrismSQL-9B empleó RLHF, DPO o supervisión directa; toda esa información relativa al ajuste específico está ausente del repositorio.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto y genera respuestas textuales (pipeline image-text-to-text).
- Comprensión visual: al heredar el codificador de visión del base, puede describir imágenes, responder preguntas sobre ellas y extraer información visual.
- Razonamiento, código y matemáticas: la model card del base declara paridad con Qwen3 y superioridad frente a Qwen3-VL en benchmarks de razonamiento, programación, agentes y comprensión visual.
- Soporte multilingüe: el base declara 201 idiomas y dialectos, aunque el repositorio derivado no confirma qué idiomas conserva tras el ajuste.
- Compatibilidad con tool calling y function calling: no confirmada explícitamente para este ajuste; el ecosistema del base (transformers, vLLM, SGLang, KTransformers) la hace plausible, pero no está documentada.
- Capacidades de agente y razonamiento multi-paso: el base fue entrenado con RL en entornos multiagente; no hay evidencia de que el ajuste las preserve.
- Modo de razonamiento extendido (etiquetas think): presente en la familia Qwen3.5 según la documentación del base; no verificado en este repositorio.

## Casos de uso

- Extracción de datos estructurados a partir de capturas de pantalla o documentos escaneados: el pipeline image-text-to-text permite enviar una imagen de una tabla o formulario y obtener texto estructurado, aprovechando el codificador de visión y el contexto largo para concatenar múltiples páginas.
- Asistente de consultas sobre bases de datos con contexto documental extenso: con 262.144 tokens nativos, se puede inyectar un esquema completo de base de datos junto con documentación y ejemplos de consultas en un único prompt, aunque la calidad específica en SQL de este ajuste no está documentada.
- Análisis de documentación técnica con imágenes: manuales, diagramas de arquitectura y capturas de paneles de monitorización pueden procesarse conjuntamente con texto gracias al contexto largo y a la entrada multimodal.
- Prototipado de agentes multimodales: la compatibilidad declarada con vLLM y SGLang facilita desplegar el modelo como backend de un agente que reciba imágenes y texto, siempre que se valide previamente el comportamiento del ajuste.
- Generación asistida de informes a partir de gráficos: el modelo puede recibir una gráfica y un conjunto de instrucciones textuales para redactar un resumen, aprovechando la ventana de contexto para incluir el histórico de conversación.
- Investigación sobre ajustes finos de la familia Qwen3.5: al ser un derivado con licencia Apache 2.0 y pesos safetensors, sirve como caso de estudio para comparar el comportamiento del base frente al ajuste, aunque la ausencia de documentación del proceso limita las conclusiones.

## Benchmarks y rendimiento

La model card incluida en el repositorio reproduce la tabla de benchmarks del modelo base Qwen3.5-9B frente a GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507. Los datos corresponden al base, no al ajuste PrismSQL-9B, y no hay benchmarks publicados específicos de este último.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B (base) | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks del ajuste PrismSQL-9B en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16): aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 24 GB.
- Cuantización a 8 bits: alrededor de 10 GB de pesos, viable en GPUs de 16-24 GB.
- Cuantización a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de consumo como RTX 4060 Ti 16 GB o RTX 4070 en adelante, siempre que existan pesos cuantizados publicados (no confirmado en el repositorio).
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en BF16; GPUs de 16 GB o menos requieren cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers según la model card del base; llama.cpp y Ollama no están confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles; la arquitectura híbrida con atención lineal y MTP está diseñada para alto throughput, pero no se aportan cifras medidas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PrismSQL-9B | 9,65 B | 262.144 (extensible a 1,01 M) | Apache 2.0 | Hugging Face, 22 descargas | Ajuste sin documentación de proceso ni benchmarks propios |
| Qwen3.5-9B (base) | 9 B | 262.144 (extensible a 1,01 M) | Apache 2.0 | Hugging Face, oficial | Modelo de referencia con benchmarks publicados |
| Qwen3.5-4B | 4 B | no disponible | Apache 2.0 | Hugging Face, oficial | Versión menor de la misma familia; MMLU-Pro 79,1 |
| GPT-OSS-20B | 20 B | no disponible | no disponible | no disponible | MMLU-Pro 74,8 según la tabla del base |

## Limitaciones y advertencias

- Ausencia total de documentación del ajuste: no se describe el dataset, el método de entrenamiento ni la tarea objetivo, lo que impide evaluar si el modelo cumple lo que su nombre sugiere (especialización en SQL).
- La model card del repositorio es una copia de la del base Qwen3.5-9B; no aporta información sobre cambios de comportamiento, sesgos introducidos o capacidades perdidas.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; sin benchmarks específicos no puede acotarse.
- Idiomas: el repositorio no declara idiomas soportados; la cobertura de 201 idiomas corresponde al base y podría no mantenerse tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el titular del ajuste no ofrece garantías ni soporte; conviene verificar la licencia del base enlazada en la model card.
- Contexto extendido: la extensión hasta 1.010.000 tokens requiere técnicas adicionales y no está garantizada su calidad más allá de los 262.144 tokens nativos.
- Despliegue: la arquitectura híbrida con Gated DeltaNet puede no estar soportada por todas las herramientas de inferencia; verificar compatibilidad con llama.cpp u Ollama antes de planificar producción.
- Popularidad mínima (22 descargas, 0 likes) y fecha de creación posterior a la de esta ficha: indica un modelo sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismSQL-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
