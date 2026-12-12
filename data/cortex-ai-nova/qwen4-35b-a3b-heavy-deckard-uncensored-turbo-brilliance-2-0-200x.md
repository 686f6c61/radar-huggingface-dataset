# cortex-ai-nova/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario cortex-ai-nova en Hugging Face. Se trata de una variante "abliterated" y "uncensored" del modelo base, entrenada con cinco datasets propios denominados "Heavy Deckard" mediante Unsloth. El modelo conserva la arquitectura Mixture of Experts del Qwen4 original y anade un sistema propietario de instrucciones denominado "Turbo Brilliance 2.0" que introduce modos de razonamiento y "AI Constructs" activables mediante etiquetas en el prompt.

El modelo esta disenado para usos creativos, roleplay, escritura de ficcion y generacion sin filtros de contenido, ademas de conservar capacidades de razonamiento, codigo y tool calling del modelo base. Su ventana de contexto declarada alcanza 1 millon de tokens, y el autor indica que el modelo puede ejecutarse en aplicaciones como LM Studio, Ollama o Unsloth con cuantizaciones GGUF.

Es relevante ahora por su enfoque en la eliminacion de restricciones de contenido (uncensored/abliterated) combinada con un sistema de modos de razonamiento configurables, aunque su adopcion es practicamente nula (0 descargas, 0 likes en el momento de la consulta) y su procedencia es de un autor individual, no de un laboratorio consolidado. El repositorio ocupa 113,7 GB e incluye pesos en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformers, tipo qwen4_moe |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (maximo declarado); minimo recomendado 32.000 tokens |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q6, Q8, IQ4_XS mencionados); pesos fuente en BF16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, ~114 GB incluyendo 41 GB de ngram BF16); GGUF para cuantizaciones |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, una arquitectura Mixture of Experts (segun el tag qwen4_moe) con aproximadamente 56,8 mil millones de parametros totales segun los pesos en safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos por token; esta discrepancia no queda aclarada en la informacion disponible. El fine-tune se realizo con Unsloth sobre Linux, segun el autor, usando cinco datasets propios ("Heavy Deckard Datasets") de elaboracion manual. El autor describe el ajuste como "light tune" orientado a afectar el razonamiento, la salida y el "caracter" del modelo.

La innovacion principal declarada es el sistema "Turbo Brilliance 2.0 200x", un conjunto de instrucciones y "AI Constructs" (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, ademas de constructos especificos como Brainstorm, Brainstorm Business, Universal Teacher, Agent y Coder) que se activan mediante etiquetas en el prompt y que, segun el autor, "desbloquean" el potencial del modelo. El sistema ofrece 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento muy alto (xhigh). No se especifica el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO. El modelo incluye un componente "ngram" que, segun el autor, pesa 41 GB en BF16 y puede cargarse en SSD o RAM.

## Capacidades

- Generacion de texto y razonamiento en multiples niveles configurables (instruct, low, high, xhigh reasoning) mediante etiquetas en el prompt.
- Escritura creativa, ficcion, roleplay y "todos los generos", segun los tags del autor.
- Generacion de codigo (tag "Coder AI Construct").
- Tool calling y function calling, con ajustes de temperatura recomendados (0,6-0,7) y cuantizaciones minimas Q6/Q8.
- Soporte de agentes y razonamiento multi-paso (tags "agents", "harness", "Agent AI Construct", "AGI Constructs").
- Capacidades multilingues en 16 idiomas.
- Capacidades de imagen a texto (pipeline image-text-to-text declarado).
- Sistema interactivo de ayuda: escribir "help" en un chat nuevo activa la ayuda interactiva de Turbo Brilliance.
- Modo "uncensored" y "abliterated": eliminacion de restricciones de contenido del modelo base.

## Casos de uso

- Escritura creativa y ficcion sin restricciones: el modelo puede generar narrativa, dialogos y escenas de cualquier genero gracias al ajuste uncensored y a los constructos creativos, adecuado para autores que necesitan libertad tematica.
- Roleplay y personajes interactivos: los "AI Constructs" permiten definir personajes y estilos (por ejemplo, combinaciones como "vader" y "comedy") que el modelo mezcla dinamicamente segun el prompt, util para juegos de rol o simulaciones narrativas.
- Generacion de codigo asistida: con el "Coder AI Construct" y soporte de tool calling, puede integrarse en asistentes de programacion o pipelines que requieran llamadas a funciones, usando cuantizaciones Q6/Q8 para mayor fidelidad.
- Agentes autonomos multi-paso: los constructos "Agent" y "AGI" permiten configurar el modelo para tareas de razonamiento encadenado y uso de herramientas, aunque el autor advierte de posible reduccion de velocidad.
- Ensenanza y explicaciones (Universal Teacher AI Construct): orientado a generar material educativo o explicaciones adaptadas, aprovechando la ventana de contexto de hasta 1 millon de tokens para documentos largos.
- Brainstorming de negocio y creativo: los constructos "Brainstorm" y "Brainstorm Business" permiten sesiones de ideacion estructurada sobre prompts largos, con contexto de 100k+ tokens recomendado para casos complejos.
- Procesamiento de documentos extensos: con 1 millon de tokens de contexto maximo, puede resumir o analizar libros, informes o conversaciones multi-turno muy largas, aunque el autor recomienda 100k+ para casos complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: segun el autor, la cuantizacion Q4_K_M con contexto de 100K consume 23,3 GB de VRAM, con el componente "ngram" (14 GB) cargado en SSD o RAM.
- Para tool calling se recomienda cuantizacion minima Q6 o Q8, lo que incrementa los requisitos de VRAM por encima de los 23,3 GB de Q4_K_M.
- GPU recomendadas: no disponible de forma explicita; por el tamano de los pesos BF16 (~114 GB) se requiere hardware de clase A100/H100 para precision completa, mientras que las cuantizaciones GGUF podrian ejecutarse en GPU de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB para Q4_K_M ajustado).
- Cabe en GPU de consumo: posible con cuantizaciones Q4_K_M y contexto reducido, segun la cifra de 23,3 GB aportada por el autor (al limite de una RTX 4090 de 24 GB).
- Opciones de despliegue: LM Studio, Ollama, Unsloth, llama.cpp (via GGUF) y transformers; el autor menciona compatibilidad con "la mayoria de apps de IA".
- Latencia y throughput: no disponible; el autor advierte de posible reduccion de velocidad al usar el constructo "Agent 007" por su tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | ~56,8B totales (MoE) | 1M tokens | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF (DavidAU) | 35B-A3B (MoE) | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF (DavidAU) | 27B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": se ha eliminado deliberadamente parte de los filtros de seguridad del modelo base, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal; no es adecuado para aplicaciones de produccion sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; los ajustes finos con datasets propios y sistemas de instrucciones extensos pueden incrementar la generacion de contenido inventado.
- Procedencia y validacion: publicado por un autor individual (cortex-ai-nova) con 0 descargas y 0 likes; no hay evidencia de evaluacion independiente ni de benchmarks.
- Discrepancia en el numero de parametros: los safetensors indican ~56,8B totales frente a la nomenclatura "35B-A3B" del modelo base; conviene verificar antes de planificar el despliegue.
- Contexto: aunque se declara 1 millon de tokens, el autor recomienda minimo 32k y 100k+ para casos complejos; el rendimiento real a contextos muy largos no esta verificado.
- Tool calling: requiere cuantizaciones altas (Q6/Q8) y ajustes de temperatura especificos; el uso de cuantizaciones bajas puede degradar la fiabilidad.
- Licencia apache-2.0: permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal para el desplegador; se recomienda revision legal y moderacion.
- Idiomas: aunque se listan 16 idiomas, no hay datos sobre la calidad relativa en cada uno; el entrenamiento del fine-tune parece centrado en ingles.
- El sistema "Turbo Brilliance" depende de etiquetas y del comando "help"; su comportamiento fuera de ese formato no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de Turbo Brilliance (Qwen4): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Documentacion de Turbo Brilliance (Qwen3.8-27B): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF
- Guia de uso avanzado (AGI, modos, casos de uso): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Coleccion Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Perfil del autor de Turbo Brilliance: https://huggingface.co/DavidAU
