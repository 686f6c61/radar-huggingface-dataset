# kiel2/Kiel-2-Jotex

## Resumen

Kiel-2-Jotex es un modelo de lenguaje de tipo instruct derivado de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario kiel2 en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo base de 1.500 millones de parámetros de Qwen, convertido a formato GGUF mediante Unsloth, y orientado a generación de texto conversacional. La model card no documenta el corpus de ajuste ni el objetivo concreto del fine-tuning, más allá de las etiquetas `kiel-branded` y `jotex`, que sugieren una personalización de marca o de estilo.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con una ventana de contexto de 32.768 tokens según las especificaciones del modelo base. Su relevancia práctica radica en que se distribuye en cuantizaciones GGUF listas para ejecutar en hardware de consumo, con un Modelfile de Ollama incluido y compatibilidad con `llama-cli` mediante plantilla Jinja, lo que facilita el despliegue local sin infraestructura GPU dedicada.

Al estar construido sobre un modelo base ampliamente conocido y con licencia permisiva, Kiel-2-Jotex resulta útil como punto de partida para experimentación con fine-tuning ligero y despliegue en entornos con recursos limitados, si bien la ausencia de benchmarks publicados y de documentación sobre el proceso de ajuste limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no confirmada en la model card) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M; pesos safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Kiel-2-Jotex se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención de tipo grouped-query attention (GQA), normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base de Qwen2.5 fue preentrenado sobre un corpus de más de 18 billones de tokens según la documentación oficial de Qwen, seguido de fases de ajuste supervisado y optimización de preferencias; sin embargo, la model card de Kiel-2-Jotex no detalla el proceso de entrenamiento propio, ni el número de tokens, ni la composición del dataset de ajuste.

El autor indica que el fine-tuning y la conversión a GGUF se realizaron con Unsloth, una librería optimizada para ajuste eficiente en memoria (LoRA/QLoRA con kernels personalizados). No se documentan innovaciones técnicas adicionales, como decodificación especulativa o mecanismos de atención lineal. La model card menciona la inclusión de un Modelfile de Ollama y el uso de `llama-cli` con `--jinja` para aplicar la plantilla de chat del modelo base.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad moderada, limitado por el tamaño de 1.500 millones de parámetros.
- Generación de código y matemáticas a nivel introductorio, coherente con las capacidades del modelo base.
- Soporte de tool calling y function calling según las capacidades documentadas de Qwen2.5-1.5B-Instruct (no verificado específicamente tras el fine-tuning).
- Capacidad multilingüe heredada del modelo base (Qwen2.5 soporta más de 29 idiomas según su documentación oficial), aunque la model card no confirma qué idiomas se preservan tras el ajuste.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en equipos de sobremesa o portátiles gracias a la cuantización Q4_K_M (aproximadamente 1 GB de peso) y a la ventana de contexto de 32.768 tokens del modelo base, suficiente para conversaciones largas con historial extenso.
- Prototipado de chatbots de marca: al tratarse de un fine-tuning con etiqueta `kiel-branded`, es adecuado para experimentar con estilos de respuesta personalizados antes de escalar a modelos mayores.
- Generación de código asistida en entornos sin GPU: la versión GGUF Q8_0 puede ejecutarse en CPU con llama.cpp, útil para autocompletado o explicación de fragmentos de código en estaciones de trabajo sin acelerador.
- Educación y experimentación con fine-tuning: al estar basado en Qwen2.5-1.5B-Instruct y haber sido ajustado con Unsloth, sirve como ejemplo reproducible de pipeline de ajuste ligero y conversión a GGUF para investigadores que quieran replicar el flujo.
- Despliegue en dispositivos de borde: con Ollama y el Modelfile incluido, el modelo puede integrarse en aplicaciones de escritorio o servidores pequeños para tareas de resumen, clasificación y extracción de información.
- Evaluación comparativa de cuantizaciones: al ofrecer Q8_0 y Q4_K_M, permite medir el impacto de la cuantización en calidad y latencia sobre un mismo fine-tuning, útil en estudios de eficiencia de inferencia.
- Automatización de tareas de texto en pipelines ligeros: generación de respuestas a correos, resúmenes de documentos cortos o reescritura de textos, donde el coste computacional de modelos mayores no está justificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones equivalentes para Kiel-2-Jotex, y tampoco se aportan comparaciones con el modelo base tras el fine-tuning.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para GGUF Q4_K_M y 1,7 GB para GGUF Q8_0, más overhead de contexto (el KV cache crece con la longitud de contexto; a 32.768 tokens puede añadir varios cientos de MB en función de la implementación).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente para las cuantizaciones GGUF; en FP16 se requieren unos 3,5-4 GB, por lo que también cabe en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con 4 GB o más de VRAM; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf kieltech-models/Jotex --jinja`), Ollama (Modelfile incluido), transformers con safetensors, text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la información proporcionada; en un modelo de 1.500 millones de parámetros cuantizado a Q4_K_M en GPU consumer se espera una generación de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kiel-2-Jotex | 1.500 M | 32.768 (heredado) | Apache 2.0 | Hugging Face, GGUF y Ollama | Fine-tuning de Qwen2.5-1.5B-Instruct; sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 | Apache 2.0 | Hugging Face, GGUF, Ollama | Modelo base oficial; con benchmarks publicados por Qwen |
| Llama-3.2-1B-Instruct | 1.230 M | 128.000 | Llama 3.2 Community License | Hugging Face, GGUF, Ollama | Contexto mayor; licencia con restricciones para uso comercial a gran escala |
| Gemma-2-2B-it | 2.600 M | 8.192 | Gemma Terms of Use | Hugging Face, GGUF, Ollama | Mayor tamaño y contexto menor; licencia con condiciones de uso |

La comparativa se basa en las especificaciones públicas de los modelos alternativos; no se dispone de datos de rendimiento comparativo para Kiel-2-Jotex.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Qwen2.5, es previsible que arrastre sesgos presentes en los datos de preentrenamiento de Qwen, pero no hay evaluación específica.
- Riesgo de alucinación: propio de un modelo de 1.500 millones de parámetros; la capacidad reducida aumenta la probabilidad de respuestas incorrectas en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto e idioma: la ventana de contexto de 32.768 tokens corresponde al modelo base y no está confirmada tras el fine-tuning; los idiomas soportados no se especifican, por lo que conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar que el modelo base Qwen2.5-1.5B-Instruct mantiene la misma licencia Apache 2.0 (así es según su documentación oficial).
- Caveats para producción: la ausencia de benchmarks y de documentación del proceso de ajuste impide garantizar la calidad del fine-tuning; se recomienda evaluar con un conjunto propio antes de desplegar. La model card menciona rutas de ejemplo (`kieltech-models/Jotex`) que no coinciden exactamente con el ID del repositorio (`kiel2/Kiel-2-Jotex`), lo que puede causar confusión en el despliegue.
- El recuento de parámetros del repositorio no está verificado por la plataforma; el tamaño de 1.500 millones se infiere del modelo base declarado.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Jotex
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
