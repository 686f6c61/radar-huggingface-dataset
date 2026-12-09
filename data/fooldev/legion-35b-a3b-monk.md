# FoolDev/Legion-35B-A3B-MONK

## Resumen

Legion-35B-A3B-MONK es un ajuste fino del modelo multimodal Qwen4-35B-A3B (Qwen4-Exp) publicado por el usuario FoolDev bajo licencia Apache 2.0. No se trata de un entrenamiento adicional: es una edición directa de pesos que aplica una técnica de "abliteration", es decir, la eliminación ortogonal de la dirección de rechazo (refusal direction) del espacio de activaciones del modelo de lenguaje, de modo que el modelo responda a peticiones que el modelo base declinaría. La edición se realizó con monk, una reimplementación en Rust del flujo de trabajo de heretic, y no modifica la arquitectura ni añade pesos nuevos.

Arquitectónicamente hereda todas las peculiaridades de Qwen4-Exp: un transformer híbrido de 40 capas con 10 capas de atención completa y 30 de atención lineal gated-DeltaNet, un MoE disperso de 256 expertos (8 enrutados + 1 compartido por token), hyper-connections de 4 flujos y un contexto nativo de 1.048.576 tokens. El recuento real de parámetros en safetensors es de 56.823.261.843 (~57B), de los cuales solo ~3B están activos por token; buena parte de esa cifra corresponde a la tabla de embeddings n-gram PLE.

El interés del modelo es doble: por un lado, ofrece la capacidad multimodal y de contexto largo de Qwen4 sin las restricciones de rechazo del modelo original, lo que lo hace atractivo para investigación sobre alineación y para aplicaciones que requieren respuestas sin filtros; por otro, sirve como caso de estudio de hasta dónde llega una edición de pesos training-free sobre un modelo de 57B. Conviene señalar que el checkpoint incluye la torre de visión sin ablacionar y que el GGUF publicado contiene únicamente el modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención mixta (10 capas full-attention + 30 capas gated-DeltaNet linear-attention), hyper-connections de 4 flujos, embeddings n-gram PLE, cabeza MTP auxiliar |
| Parametros totales | 56.823.261.843 (~57B, incluye tabla PLE) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M publicado); safetensors en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (solo language model, arquitectura `qwen4exp`) |

Otros datos técnicos: hidden size 2048, head_dim 256, 16 cabezas de atención y 2 de KV, vocabulario de 248.320 tokens, RoPE parcial (factor 0.25), 333 tensores de visión (`model.visual.*`), 1101 tensores de lenguaje (`model.language_model.*`) y 1466 tensores en total (~113,6 GB en bf16). El repositorio ocupa 149,2 GB.

## Arquitectura y entrenamiento

El modelo base Qwen4-Exp no es un decoder estándar. Combina atención completa en una de cada cuatro capas (10 de 40) con atención lineal gated-DeltaNet en las 30 restantes, de forma que solo las capas full-attention mantienen una caché KV creciente; esto abarata enormemente el contexto largo. El bloque MoE enruta cada token a 8 de 256 expertos más un experto compartido, lo que da capacidad de clase 35B con ~3B activos, aunque obliga a mantener todos los expertos residentes en memoria. Las hyper-connections mantienen un residual de 4 flujos de anchura 8192 que se colapsa a 2048 solo en el mixer final, y las normas viven dentro de los mixers (no hay `input_layernorm` ni `model.norm`). La tabla de embeddings n-gram PLE explica la mayor parte del recuento de ~57B.

Sobre el entrenamiento original de Qwen4-35B-A3B no se proporciona información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO): no disponible. Lo que sí está documentado es la intervención de abliteration: se ejecutó el modelo sobre prompts contrastivos dañinos/inocuos, se leyó la activación residual por capa (la entrada del bloque de atención, señal de hidden size, dada la anchura multi-flujo de las hyper-connections), se estimó la dirección de rechazo como la diferencia de activación media normalizada en la capa más separadora (capa 20 en esta ejecución) y se ortogonalizó esa dirección en todos los escritores del residual: embedding de entrada, cada `o_proj` de atención completa, cada `out_proj` de atención lineal, cada `down_proj` del experto compartido y el `down_proj` fusionado de cada experto enrutado. En total, 121 tensores de pesos en las 40 capas del decoder. No se añadieron pesos ni se hizo fine-tuning; la torre de visión y la cabeza MTP quedaron intactas por diseño.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en el modelo de lenguaje.
- Procesamiento de imagen y vídeo (pipeline image-text-to-text), siempre que se empareje con el procesador del modelo base (`AutoProcessor.from_pretrained("Qwen/Qwen4-35B-A3B")`), ya que el repo no incluye preprocesador de imagen.
- Contexto extremadamente largo: hasta 1.048.576 tokens nativos, con coste de caché reducido por el uso mayoritario de atención lineal.
- Capacidad MoE de clase 35B con ~3B activos, lo que permite throughput alto manteniendo calidad de modelo grande.
- Plantilla de chat incluida (`chat_template.jinja`) y tokenizador de texto, por lo que el chat solo-texto funciona de forma autónoma.
- Comportamiento sin rechazo (abliterated/uncensored): responde a prompts que el modelo base declinaría.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible; heredable del modelo base pero no confirmado.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar las respuestas del modelo ablacionado con las del Qwen4-35B-A3B original sobre el mismo conjunto de prompts permite medir el efecto de eliminar la dirección de rechazo en un modelo de 57B, con la ventaja de que la edición es training-free y reproducible.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto y solo 10 capas con caché KV creciente, se pueden ingerir libros completos, expedientes o bases de código y hacer preguntas sobre ellos en una sola pasada.
- Procesamiento de vídeo e imagen a texto: al conservar la torre de visión intacta, sirve para describir escenas, extraer texto de capturas o resumir secuencias de vídeo emparejándolo con el procesador del modelo base.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o material editorial con temáticas sensibles donde el modelo base aplicaría rechazos, con la advertencia de revisión humana obligatoria.
- Despliegue local en una sola máquina: la variante GGUF Q4_K_M permite ejecutarlo con Ollama u ogre sobre hardware de consumo alto o estaciones de trabajo, útil para prototipado sin infraestructura cloud.
- Red teaming y evaluación de robustez: emplearlo como generador adversario para probar clasificadores de contenido, filtros de moderación o sistemas de detección de prompts dañinos.
- Asistencia técnica en dominios regulados con contenido sensible (seguridad ofensiva, análisis de malware): útil para investigación defensiva, siempre que se cumplan las políticas internas y legales aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base u otros modelos.

## Requisitos de hardware

- VRAM para bf16: ~113,6 GB de pesos en safetensors bf16, más overhead de activaciones y caché KV; requiere múltiples GPU de 80 GB (por ejemplo, 2× A100/H100 80 GB como mínimo, 4× para margen cómodo).
- VRAM para GGUF Q4_K_M: aproximadamente 20-25 GB para el modelo de lenguaje, según la implementación y el contexto configurado.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16; para cuantizaciones GGUF, RTX 4090 (24 GB) o RTX 3090 pueden ejecutar Q4_K_M con contexto moderado, aunque el contexto completo de 1M tokens exige mucha más memoria.
- ¿Cabe en GPU de consumo? Sí, en formato GGUF Q4_K_M en tarjetas de 24 GB, con la salvedad de que el GGUF solo incluye el modelo de lenguaje (sin torre de visión).
- Opciones de despliegue: llama.cpp (runtime con soporte `qwen4`), Ollama (versión reciente; ≤ 0.40.x falla con `unknown pre-tokenizer type: 'qwen4'`), ogre (servidor compatible con Ollama que maneja llama-server), transformers con safetensors. vLLM y TGI: no documentado.
- Latencia y throughput: no disponibles. La activación de ~3B parámetros por token sugiere throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Legion-35B-A3B-MONK | ~57B | ~3B | 1.048.576 | Apache 2.0 | Abliterado, multimodal, GGUF solo LM |
| Qwen4-35B-A3B (base) | ~57B | ~3B | 1.048.576 | Apache 2.0 | Modelo original con rechazos, incluye procesador de imagen |
| Janus-35B-HERETIC (FoolDev) | ~57B (heredado) | ~3B | no disponible en la información | Apache 2.0 | Hermano del mismo autor, abliterado con heretic |
| Thanatos-27B-HERETIC (FoolDev) | ~27B | no aplica (denso) | no disponible en la información | Apache 2.0 | Hermano del mismo autor, menor tamaño |

## Limitaciones y advertencias

- Alucinación: como cualquier LLM, puede generar información falsa con aparente seguridad; la abliteración no corrige este comportamiento y puede aumentar la confianza en respuestas erróneas.
- Sesgos: no se documenta ningún análisis de sesgos; al eliminar la dirección de rechazo se puede incrementar la probabilidad de respuestas estereotipadas u ofensivas en temas sensibles.
- Sin filtros de seguridad: el modelo responde a peticiones dañinas por diseño; su uso en producción exige capas de moderación externas y revisión humana.
- Idiomas: no se especifican los idiomas soportados; no se puede asumir un rendimiento multilingüe equivalente al del modelo base sin evaluación.
- Preprocesador de imagen ausente: el repo no incluye procesador de imagen; para entrada visual hay que emparejarlo con el del modelo base, y el GGUF no lleva torre de visión.
- Runtime frágil: Qwen4 es reciente; Ollama ≤ 0.40.x y builds antiguos de llama-server fallan con `unknown pre-tokenizer type: 'qwen4'`. Es necesario un llama.cpp actualizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del contenido generado recae en el desplegador.
- Memoria: los 256 expertos deben permanecer residentes; no es posible cargar solo los expertos activos, lo que encarece el despliegue frente a un modelo denso de 3B.
- Reproducibilidad: la edición se hizo con monk, una herramienta independiente; no se publican los prompts contrastivos ni los scripts exactos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FoolDev/Legion-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk: https://github.com/foolish-dev/monk
- Herramienta heretic: https://github.com/p-e-w/heretic
- Servidor ogre: https://github.com/foolish-dev/ogre
- Blog sobre projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Modelo hermano Janus-35B-HERETIC: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo hermano Thanatos-27B-HERETIC: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
- Apoyo al autor: https://buymeacoffee.com/cardoffoolm
