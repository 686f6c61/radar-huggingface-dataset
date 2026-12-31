# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen
MiMo-V2.6-Distill-Qwen-9B-MLX-bf16 es una conversion a formato MLX en precision completa (bf16) del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo multimodal de 9.4B parametros desarrollado por el equipo MiMo de Xiaomi mediante fine-tuning supervisado de Qwen3.5-9B. La conversion mantiene intacta la torre de vision del modelo original y la publica bajo licencia MIT, orientada a ejecucion nativa en Apple Silicon con la libreria mlx-vlm.
El modelo resuelve dos casos de uso principales combinados en un solo checkpoint: lectura de imagenes (image-text-to-text) y generacion de codigo de tipo agente, con soporte de tool calling. Al estar destilado sobre datos generados por MiMo para tareas de codigo, agentes, codigo visual y ciberseguridad, resulta adecuado para flujos de trabajo agenticos en local, especialmente en entornos macOS donde no se dispone de GPU NVIDIA.
Su relevancia radica en que es una de las pocas conversiones MLX en bf16 sin cuantizar de un modelo multimodal de 9B, con la torre de vision preservada y 18.8 GB distribuidos en cuatro shards. Existen variantes cuantizadas del mismo autor (8-bit y 4-bit) para maquinas con 16 GB y 8 GB de memoria respectivamente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 (9.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta variante); existen variantes separadas en 8-bit y 4-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 760 tensores, 4 shards, 18.8 GB) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3.5 multimodal: un codificador de vision (qwen3_5_vision) que alimenta a un decodificador de texto (qwen3_5_text). El checkpoint original XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B fue construido mediante supervised fine-tuning de Qwen3.5-9B con datos generados por MiMo que cubren programacion, tareas generales de agente, codigo visual y ciberseguridad.
Esta variante de divinetribe no altera los pesos salvo la conversion de formato a MLX bf16; el autor indica explicitamente que la unica intervencion realizada es la conversion. No se ha publicado informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO en la informacion disponible.

## Capacidades
- Generacion de texto y conversacion multi-turno con plantilla de chat aplicada mediante `apply_chat_template`.
- Comprension de imagenes (image-text-to-text): lectura de figuras, conteo de objetos, descripcion de escenas y evaluacion de poses.
- Generacion de codigo orientada a agentes, con soporte de tool calling segun las etiquetas del modelo.
- Capacidades agenticas y de razonamiento en multiples pasos, segun el proposito declarado del checkpoint.
- Codificacion visual: lectura de capturas de pantalla y traduccion a codigo.
- Generacion de alt-text para imagenes de producto y de interfaz.
- Ejecucion en modo solo texto usando `num_images=0` y sin argumento `image=`.
- Soporte de cuantizacion alternativa: variantes 8-bit y 4-bit del mismo autor.

## Casos de uso
- Agentes de programacion en local sobre Apple Silicon: el modelo puede integrarse en un servidor compatible con la API de Anthropic (el autor mantiene Claude Code Local, proyecto que ejecuta Claude Code 100% en local mediante MLX) para resolver tareas de codigo y usar tool calling sin enviar datos a la nube.
- Control de calidad visual en tiempo real: tal y como documenta el ejemplo del autor, se puede alimentar con fotogramas de una camara y pedirle que verifique si la pose humanoide detectada es anatomicamente correcta y si hay miembros extra o cruzados.
- Generacion de alt-text automatico para catalogos de producto e interfaces: el modelo describe el contenido de la imagen para accesibilidad y metadatos.
- Reconstruccion de interfaz desde capturas: dado un screenshot de UI, el modelo puede devolver codigo que reproduzca el layout, aprovechando su entrenamiento en codigo visual.
- Asistencia a tareas de ciberseguridad: el dataset de entrenamiento incluye dominios de ciberseguridad, por lo que puede apoyar revisiones de codigo, analisis de configuraciones y redaccion de remedios.
- Chat multimodal en escritorio macOS: conversaciones que combinan imagenes y texto en una aplicacion local, sin dependencia de GPU NVIDIA ni de servicios externos.

## Benchmarks y rendimiento
| Benchmark | MiMo-V2.6-Distill-Qwen-9B | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61.1 | 60.0 |

El unico benchmark publico citado en la informacion disponible es SWE-bench Verified, con 61.1 para el checkpoint SFT frente a 60.0 de su base Qwen3.5-9B. Otras evaluaciones del informe tecnico de MiMo (MiMo Code, MiMo Visual Coding) son conjuntos internos de los autores y no se presentan como resultados externos verificables.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repo ocupa 18.8 GB en bf16, por lo que se recomienda al menos 24 GB de memoria unificada en Apple Silicon para cargar el modelo completo con margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada grande (Mac Studio, MacBook Pro de gama alta). No aplica a A100, H100 ni RTX 4090 en el formato MLX publicado.
- Cabe en GPU consumer: no en GPUs NVIDIA consumer con este formato; para equipos de 16 GB el autor ofrece la variante 8-bit y para 8 GB la variante 4-bit.
- Opciones de despliegue: mlx-vlm sobre Apple MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (esta ficha) | 9.4B | no disponible | SWE-bench Verified 61.1 | MIT | Hugging Face, formato MLX bf16 |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9.4B | no disponible | SWE-bench Verified 61.1 | MIT | Hugging Face, formato original |
| Qwen/Qwen3.5-9B | 9B (aprox.) | no disponible | SWE-bench Verified 60.0 | no disponible | Hugging Face |
| divinetribe/MiMo-V2.6-9B-MLX-8bit | 9.4B | no disponible | no disponible | MIT | Hugging Face, formato MLX 8-bit |
| divinetribe/MiMo-V2.6-9B-MLX-4bit | 9.4B | no disponible | no disponible | MIT | Hugging Face, formato MLX 4-bit |

## Limitaciones y advertencias
- Al ser una conversion de formato, los sesgos y errores del checkpoint original MiMo-V2.6-Distill-Qwen-9B se heredan sin cambios.
- Riesgo de alucinacion en descripciones visuales: el propio autor documenta que, en su ejemplo de control de pose, el modelo situo los brazos abajo en lugar de en guardia alta, senalando que la lectura visual no es perfecta.
- Solo se proporciona informacion sobre benchmarks de codigo (SWE-bench Verified); no hay datos publicados sobre tareas de vision, matematicas o multilingue.
- Los idiomas soportados no estan declarados en la informacion disponible; no se garantiza un rendimiento uniforme fuera del ingles.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones de los modelos base (Qwen3.5-9B) por si imponen requisitos adicionales.
- Restriccion practica importante: esta variante esta pensada exclusivamente para el runtime MLX de Apple Silicon; no es directamente utilizable en infraestructura NVIDIA sin reconvertir los pesos.
- El repo pesa 18.8 GB, lo que excluye su uso en portatiles con 16 GB o menos salvo que se recurra a las variantes cuantizadas.

## Enlaces
- Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
