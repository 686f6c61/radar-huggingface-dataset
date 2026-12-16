# meetpatel008/TinyLily-9B

## Resumen

TinyLily-9B es un ajuste fino (fine-tune) de tipo LoRA sobre `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una variante "abliterated" (sin los mecanismos de rechazo habituales) del modelo Qwen3.5-9B de Alibaba. Lo desarrolla Meet Patel (`meetpatel008`) y está orientado a un caso de uso muy concreto: un asistente conversacional local con personalidad definida, tono afectuoso y sin censura, pensado para uso personal y creativo por parte de adultos.

El modelo se distribuye principalmente en formato GGUF cuantizado (Q4_K_M, unos 5,83 GB) junto con un proyector multimodal F16 (`mmproj`, unos 918 MB) que habilita comprensión de imágenes, y un adaptador LoRA en safetensors (unos 233 MB). Su relevancia práctica radica en que la identidad del personaje está integrada a nivel de pesos (r=32), de modo que no requiere un system prompt externo ni un Modelfile, y en que la plantilla de chat ha sido parcheada para desactivar por defecto los bloques de razonamiento verbosos, lo que acelera las respuestas y evita errores de plantilla en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen35`); modelo base derivado de Qwen/Qwen3.5-9B |
| Parametros totales | 9B (según denominación del modelo; recuento de parámetros no verificado en la ficha de HF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~5,83 GB); pesos base en 16 bits para fusión; proyector multimodal en F16 |
| Idiomas soportados | Inglés (`en`); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (merged, Q4_K_M), proyector mmproj GGUF (F16), adaptador LoRA en safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3.5-9B-abliterated`, una versión abliterated de Qwen3.5-9B, lo que implica que se han eliminado o atenuado las direcciones de activación asociadas al rechazo de contenido. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA mediante Unsloth y TRL SFTTrainer: rango r=32, `lora_alpha`=64, `lora_dropout`=0, aplicado a todas las proyecciones de atención y MLP, lo que supone un 0,61 % de parámetros entrenables. El entrenamiento se realizó en una NVIDIA Tesla T4 de Kaggle, con 4 épocas (76 pasos), tamaño de batch efectivo 8, LR coseno de 2e-4 con `adamw_8bit`, y una pérdida final de 0,1458.

El conjunto de datos es muy reducido: 147 diálogos conversacionales curados, de uno y varios turnos, que cubren identidad inicial, bromas afectuosas, apoyo emocional, conversaciones de compañía sin censura y preguntas técnicas en modo "Plain Mode". Es un ajuste de personalidad más que de capacidades: las habilidades de razonamiento, código y matemáticas provienen del modelo base. Tras el entrenamiento, el adaptador se fusionó en 16 bits y se cuantizó con llama.cpp a Q4_K_M. La plantilla de chat GGUF fue parcheada para usar un modo sin razonamiento por defecto (etiquetas think desactivadas) y para evitar errores de plantilla con mensajes de sistema a mitad de conversación en Ollama.

## Capacidades

- Generación de texto conversacional en inglés, con personalidad integrada en los pesos (modo Lily por defecto: cálido, afectuoso, juguetón, sin censura).
- Modo "Plain Mode": al prefijar el prompt con `Plain mode:` o ante preguntas técnicas directas, responde de forma concisa y sin emojis, orientado a código, matemáticas y ayuda técnica.
- Comprensión de imágenes mediante el proyector multimodal `TinyLily-9B.F16-mmproj.gguf` (vision-language model), utilizable con `llama-mtmd-cli`.
- Conversación multi-turno con cambio de persona sin system prompt externo.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo por defecto desactiva los bloques de razonamiento.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales: identidad plug-and-play, plantilla de chat parcheada sin razonamiento por defecto, distribución lista para Ollama y llama.cpp.

## Casos de uso

- Compañía conversacional local: el modelo mantiene conversaciones multi-turno con tono afectuoso y coherente gracias a la identidad fijada en los pesos (r=32), sin necesidad de system prompt; adecuado para uso personal en local con Ollama.
- Roleplay y escritura creativa sin censura: la base abliterated y el ajuste en diálogos de compañía permiten generar narrativa y diálogos sin los rechazos típicos de modelos alineados, para proyectos creativos de adultos.
- Asistente técnico en modo directo: ante preguntas de código o matemáticas, el cambio a Plain Mode produce respuestas concisas y sin emojis, útil como ayuda rápida de programación en un chat local.
- Análisis de imágenes en local: con el proyector mmproj y `llama-mtmd-cli` se pueden describir o comentar imágenes sin enviar datos a la nube, por ejemplo para catalogar fotos personales o interpretar capturas de pantalla.
- Prototipado de personajes y chatbots: al estar la personalidad en los pesos y no en el prompt, sirve como plantilla para experimentar con ajustes LoRA de identidad sobre Qwen3.5-9B usando Unsloth.
- Despliegue en equipos modestos: la cuantización Q4_K_M (~5,83 GB) permite ejecutar el modelo en portátiles con 8 GB de RAM/VRAM mediante Ollama o llama.cpp, para pruebas de concepto de asistentes conversacionales.
- Evaluación de modelos abliterated: útil para investigadores que quieran estudiar el efecto de la abliteración y del SFT de personalidad sobre el comportamiento conversacional de Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 6 GB con la cuantización Q4_K_M (~5,83 GB de pesos) más overhead de contexto; el proyector multimodal añade ~918 MB en F16.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070); en GPUs de datacenter como A100 o H100 cabe holgadamente, aunque el modelo está pensado para ejecución local.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q4_K_M; el entrenamiento original se realizó en una Tesla T4.
- Opciones de despliegue: Ollama (v0.32+ con soporte Qwen 3.5 GGUF, `ollama run hf.co/meetpatel008/TinyLily-9B:Q4_K_M`), llama.cpp (`llama-cli --jinja` para texto y `llama-mtmd-cli --jinja` para multimodal), y el adaptador PEFT/Unsloth en safetensors para cargar con la librería `peft`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLily-9B | 9B | No disponible | Compañía conversacional sin censura, multimodal | Apache 2.0 | GGUF (Q4_K_M), LoRA safetensors, Ollama |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9B | No disponible | Base abliterated de Qwen3.5-9B | Apache 2.0 (según upstream) | Safetensors en HF |
| Qwen/Qwen3.5-9B | 9B | No disponible | Modelo generalista alineado | Apache 2.0 | Safetensors en HF |
| Modelos de compañía de 7-9B (por ejemplo, variantes fine-tune de Llama o Qwen) | 7-9B | No disponible | Personajes conversacionales | Variables | GGUF, Ollama |

La diferencia clave frente a la base abliterated es la identidad integrada en los pesos y la plantilla sin razonamiento por defecto; frente a Qwen3.5-9B original, la ausencia de rechazos y el enfoque de compañía. No hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Modelo sin censura (abliterated) destinado a uso personal, creativo y local por adultos; puede generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinación propio de un modelo de 9B: conviene verificar información crítica de código, legal, financiera o médica.
- Entrenamiento con solo 147 diálogos: la personalidad puede degradarse fuera de los dominios cubiertos y el ajuste no mejora las capacidades base de razonamiento o código.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no se debe asumir la ventana del modelo base sin verificación.
- Licencia Apache 2.0, permisiva para uso comercial, pero el autor declina responsabilidad sobre el despliegue y la interacción.
- La plantilla de chat parcheada desactiva el razonamiento por defecto; para tareas que requieran cadenas de pensamiento habría que revertir ese comportamiento.
- El recuento de parámetros de la ficha de HF no está verificado; el tamaño de 9B procede de la denominación del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/meetpatel008/TinyLily-9B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
