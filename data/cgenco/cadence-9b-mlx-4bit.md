# cgenco/cadence-9b-mlx-4bit

## Resumen

cadence-9b-mlx-4bit es una conversión a 4 bits en formato MLX del modelo abhisheke203/cadence-9b, un fine-tune de Qwen/Qwen3.5-9B orientado a escritura y generación de texto conversacional. La conversión la publica el usuario cgenco y está pensada específicamente para ejecutarse en Apple silicon mediante la librería mlx-lm, no para GPUs convencionales. El modelo conserva la arquitectura del Qwen3.5-9B original (tipo qwen3_5) con 8.953.803.264 parámetros totales, empaquetados en un repositorio de 5,1 GB gracias a la cuantización.

El interés de esta ficha radica en que permite ejecutar un modelo de casi 9.000 millones de parámetros en equipos Mac con memoria unificada moderada, algo imposible con los pesos en precisión completa. La cuantización aplicada es de 4 bits con 4,5 bits por peso y tamaño de grupo 64, generada con mlx-lm 0.32.2. El modelo base está afinado para tareas de escritura, por lo que su uso previsto es la generación creativa y conversacional más que el razonamiento técnico o el código.

La relevancia es limitada pero concreta: es una pieza de nicho para desarrolladores que trabajan en macOS y quieren probar un fine-tune de escritura sin depender de servicios en la nube. No hay datos publicados de benchmarks, licencia del modelo fuente ni idiomas declarados, lo que condiciona seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo qwen3_5 (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (4,5 bits por peso, group size 64) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el modelo fuente no declara licencia; la base Qwen3.5-9B es Apache-2.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros según el recuento de safetensors. Sobre esa base, abhisheke203 aplicó un fine-tune orientado a escritura (tag "writing" en el repositorio), del que no se detallan en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO. La conversión de cgenco no reentrena nada: únicamente cuantiza los pesos a 4 bits con mlx-lm 0.32.2, manteniendo el tipo de modelo qwen3_5 para que mlx-lm lo cargue correctamente.

La innovación técnica de esta pieza es puramente de despliegue: la cuantización a 4,5 bits por peso con grupos de 64 reduce el peso en disco a 5,1 GB, lo que hace viable la inferencia en memoria unificada de Apple silicon. El autor recomienda los ajustes heredados del modelo fuente (temperatura 0,9, min_p 0,05 y modo de razonamiento desactivado mediante la configuración de plantilla de chat con enable_thinking en false).

## Capacidades

- Generación de texto creativo y narrativo, orientada a escritura (cuentos, párrafos de apertura, prosa en general).
- Conversación multi-turno en formato chat, con plantilla compatible con mlx-lm.
- Modo de razonamiento desactivable mediante configuración de plantilla de chat (enable_thinking en false); el autor recomienda desactivarlo.
- Generación de texto autoregresiva estándar; no se documentan capacidades de visión, audio ni tool calling.
- Soporte multilingüe: no disponible en la información proporcionada.
- No se declaran capacidades de function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Escritura creativa en local en un Mac: el modelo está afinado para prosa, y con 5,1 GB de pesos en 4 bits se puede cargar en un Mac con memoria unificada de 16 GB o más usando mlx-lm, sin enviar texto a la nube.
- Generación de borradores de párrafos de apertura y textos cortos: el ejemplo de la model card (escribir el párrafo inicial de un relato) refleja el uso previsto; útil para iterar rápido con temperatura 0,9 y min_p 0,05.
- Prototipado de asistentes conversacionales en macOS: al ser un modelo de chat con plantilla integrada, sirve para validar flujos conversacionales antes de migrar a un modelo mayor o a un servicio gestionado.
- Pruebas de fine-tunes de escritura: investigadores que quieran evaluar el efecto del fine-tune de abhisheke203 sobre Qwen3.5-9B pueden comparar esta versión cuantizada con la base sin necesidad de infraestructura GPU.
- Aplicaciones de escritura asistida offline: integrable en editores o herramientas de escritorio para Mac que necesiten sugerencias de texto sin conexión, siempre que se acepte la ausencia de licencia clara.
- Educación y experimentación con cuantización MLX: sirve como caso práctico para estudiar el impacto de la cuantización a 4 bits (4,5 bits por peso) en la calidad de un modelo de 9B en Apple silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 5,1 GB de pesos en 4 bits, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 8-10 GB de memoria unificada libre.
- GPU recomendadas: Apple silicon exclusivamente (MLX no está pensado para CUDA). No aplica A100, H100 ni RTX 4090 con este formato.
- Cabe en consumer hardware: sí, en Mac con chip M1/M2/M3/M4 y memoria unificada de 16 GB o superior; en equipos de 8 GB puede quedar muy justo.
- Opciones de despliegue: mlx-lm (versión 0.32.2 o compatible) mediante `mlx_lm.generate`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cadence-9b-mlx-4bit | 8.953.803.264 | no disponible | safetensors MLX 4-bit | no disponible | Hugging Face (0 descargas) |
| abhisheke203/cadence-9b (fuente) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparación relevante es con el modelo fuente sin cuantizar (mayor calidad potencial, mayor peso en disco) y con la base Qwen3.5-9B (licencia Apache-2.0 clara y sin el fine-tune de escritura). No se dispone de datos de rendimiento para comparar calidad entre ellos.

## Limitaciones y advertencias

- Licencia: el modelo fuente no declara licencia y esta conversión tampoco añade ninguna; el uso comercial queda en un limbo legal aunque la base Qwen3.5-9B sea Apache-2.0.
- Idiomas soportados no declarados: no hay garantía de calidad fuera del inglés, idioma probable del fine-tune de escritura.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificarlo empíricamente.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo fuente, especialmente en matices de estilo, que es precisamente el objetivo del fine-tune.
- Riesgo de alucinación inherente a un modelo de 9B sin datos de evaluación publicados; no hay benchmarks que respalden su fiabilidad.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; creado y actualizado en diciembre de 2026.
- Compatibilidad restringida a Apple silicon y mlx-lm; no es portable a GPUs NVIDIA sin reconversión.
- El autor recomienda desactivar el modo de razonamiento; usarlo activado puede degradar la calidad de la escritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cgenco/cadence-9b-mlx-4bit
- Modelo fuente: https://huggingface.co/abhisheke203/cadence-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
