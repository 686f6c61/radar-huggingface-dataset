# ANTRUhub/ANTRU-LEDGE

## Resumen

ANTRU-LEDGE es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) desarrollado por ANTRUhub, construido sobre Qwen/Qwen2.5-3B-Instruct mediante un ajuste fino con LoRA. Está especializado en tres dominios concretos: desarrollo web (HTML5, CSS3, JavaScript, React, Tailwind CSS y jQuery), ejecución de comandos de sistema (Windows CMD/PowerShell y Linux Bash) y trayectorias de agente para depuración de errores.

El modelo emplea la arquitectura Qwen2ForCausalLM con una ventana de contexto de 32.768 tokens y se distribuye bajo licencia MIT, lo que facilita su uso comercial. Su propuesta de valor es ofrecer un modelo pequeño y desplegable en hardware de consumo que cubre tareas de agente y webdev con un coste de inferencia reducido, algo relevante para pipelines de automatización y asistentes locales.

La relevancia actual del modelo radica en su enfoque hacia el tool calling y la recuperación de errores en sesiones de depuración reales, un nicho poco cubierto por modelos de su tamaño. No obstante, la información pública disponible es limitada y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF (Q4_K_M, IQ4_XS); FP16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

ANTRU-LEDGE parte de Qwen2.5-3B-Instruct (arquitectura Qwen2ForCausalLM, decoder-only con atención completa) y se ajusta mediante LoRA con r=16 y alpha=32 en precisión bfloat16. El ajuste se realizó sobre tres dominios: un conjunto de desarrollo web con ejemplos de HTML5, CSS3, JavaScript, React, Tailwind CSS y jQuery; un conjunto de comandos de sistema con interacciones multi-turno de CLI para Windows CMD/PowerShell y Linux Bash; y trayectorias de agente para depuración de errores.

El corpus de trayectorias de agente proviene del dataset megabit-trajectories (de Sumama Jameel) e incluye 66 sesiones reales de corrección de errores con registros de ejecución verificados. No se especifica el número total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Desarrollo web: generación de código HTML5, CSS3 y JavaScript, incluyendo patrones de React, Tailwind CSS y jQuery, y diseño responsivo.
- Comandos de sistema: producción de comandos para Windows CMD/PowerShell y Linux Bash, manejo de errores de CLI y operaciones de sistema de ficheros.
- Tool calling y function calling, orientado a flujos de agente.
- Razonamiento multi-paso y recuperación de errores en trayectorias de agente.
- Asistencia en depuración de código y corrección de bugs.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente de desarrollo web integrado en IDE: el modelo puede generar componentes React con Tailwind CSS y HTML/CSS responsivo, aprovechando su entrenamiento específico en estos frameworks para acelerar el prototipado.
- Automatización de tareas de sistema: generación de scripts Bash o PowerShell para operaciones de ficheros y CLI, con manejo de errores, adecuado para entornos de administración de sistemas.
- Agente de depuración automática: el modelo puede seguir trayectorias multi-paso para localizar y corregir bugs en pipelines de CI/CD, apoyándose en su entrenamiento con sesiones reales de corrección de errores.
- Chatbot de soporte técnico para desarrolladores: conversaciones multi-turno con contexto de 32.768 tokens para resolver dudas sobre comandos y código web.
- Generación de código en producción: integración mediante tool calling en pipelines que requieran crear o modificar fragmentos HTML/JS con validación posterior.
- Despliegue local en hardware de consumo: al caber en GPUs de gama media y CPU mediante GGUF, sirve para asistentes offline de desarrollo en estaciones de trabajo sin GPU dedicada.
- Prototipado rápido de interfaces: generación de maquetas HTML/CSS a partir de descripciones en lenguaje natural para equipos de frontend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 6,2 GB de pesos, más overhead de inferencia; se recomienda al menos 8 GB de VRAM para FP16.
- Cuantización GGUF Q4_K_M e IQ4_XS: reduce el consumo a unos 2-3 GB, apto para GPUs de 4-6 GB y ejecución en CPU.
- GPU recomendadas: RTX 3060/4060 (8 GB) o superiores para FP16; RTX Ada/GTX series para cuantización; A100/H100 no necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y similares con cuantización, y en CPU vía llama.cpp.
- Opciones de despliegue: transformers, llama.cpp (GGUF), text-generation-inference (TGI) y endpoints compatibles; Ollama y vLLM no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| ANTRU-LEDGE | ~3B | 32.768 | MIT | Webdev, comandos, agente | Hugging Face |
| Qwen2.5-3B-Instruct | ~3B | 32.768 | Apache 2.0 | Generalista | Hugging Face |
| Qwen2.5-Coder-3B | ~3B | 32.768 | Apache 2.0 | Código | Hugging Face |
| Llama 3.2 3B Instruct | ~3B | 128.000 | Llama 3.2 Community | Generalista | Hugging Face |

ANTRU-LEDGE se diferencia de Qwen2.5-3B-Instruct por su ajuste específico en webdev, comandos y trayectorias de agente, aunque hereda la ventana de contexto y el tamaño del modelo base. Frente a Qwen2.5-Coder-3B, su foco es más amplio (comandos de sistema y agente, no solo código). No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; la generación de comandos de sistema puede producir instrucciones erróneas o peligrosas si se ejecutan sin validación.
- Limitaciones de idioma: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Contexto: 32.768 tokens, suficiente para conversaciones medias pero limitado para repositorios grandes.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct está bajo Apache 2.0; conviene verificar la compatibilidad de obligaciones de atribución.
- Producción: no hay benchmarks publicados ni evaluación de seguridad; se recomienda validación exhaustiva antes de desplegar en entornos críticos.
- El ajuste LoRA se realizó sobre un conjunto pequeño de trayectorias (66 sesiones), lo que puede limitar la generalización de las capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-LEDGE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset megabit-trajectories (Sumama Jameel): no disponible como enlace directo en la información proporcionada.
