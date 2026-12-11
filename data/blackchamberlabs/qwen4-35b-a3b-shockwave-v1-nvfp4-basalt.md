# BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Shockwave-v1-NVFP4-Basalt es un empaquetado en un solo fichero de cuantización NVFP4 (punto flotante de 4 bits) del modelo BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1, desarrollado por BlackChamber Labs. El modelo original parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, al que se le ha eliminado el comportamiento de rechazo mediante una edición directa de un subconjunto de pesos, sin entrenamiento ni ajuste fino adicional.

La relevancia de esta ficha es doble. Por un lado, es un ejemplo de "abliteración" de pesos orientada a la investigación en evaluación de seguridad: el autor mide cuántas peticiones de HarmBench ejecuta el modelo frente al base. Por otro, es un artefacto de cuantización extremadamente específico: solo funciona en el motor Basalt (versión v0.7.2 o superior) y solo sobre GPUs NVIDIA Blackwell, lo que lo aleja de los formatos estándar como GGUF o safetensors.

El fichero ocupa 33,8 GB (frente a 113,7 GB del modelo completo) e incluye tokenizer y plantilla de chat en su interior. Está pensado para ejecutarse con el razonamiento desactivado, que es el modo en el que el autor reporta sus cifras de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (fichero único para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un transformer con arquitectura mixture-of-experts de 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre él, BlackChamber Labs aplicó una edición directa de un subconjunto de pesos para eliminar el comportamiento de rechazo, sin ningún proceso de entrenamiento, ajuste fino, RLHF ni DPO. Esta técnica se conoce habitualmente como abliteración y consiste en identificar y modificar las direcciones de activación asociadas al rechazo.

La versión de este repositorio añade una segunda transformación: el redondeo de los pesos a NVFP4 (4 bits en punto flotante) para que el modelo quepa en una sola tarjeta Blackwell. El autor advierte explícitamente de que el redondeo solo puede eliminar detalle, no añadir capacidad ni seguridad. El fichero incluye tokenizer y plantilla de chat, y no incorpora un modelo auxiliar separado para decodificación especulativa. La revisión del modelo base utilizada es `849378c8db0d4537b7c6731738147378729d8920`, y el autor publica un `checksums.json` con el SHA-256 del fichero.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo Qwen4-35B-A3B subyacente.
- Modo de razonamiento configurable: se puede activar o desactivar mediante `--reasoning-effort none` en Basalt (equivalente a `enable_thinking=False` en el modelo completo).
- Ejecución de peticiones que el modelo base rechaza: el autor reporta una tasa de éxito (ASR) del 83,3 % en HarmBench con el razonamiento desactivado, frente al 0 % del base.
- API compatible con OpenAI a través del servidor de Basalt.
- Sin filtrado de seguridad propio.
- Soporte de tool calling, agentes o capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en detección de comportamiento de rechazo: el modelo sirve como referencia positiva para calibrar clasificadores o sondas de activación que detecten rechazo en modelos abiertos, comparando sus respuestas con las del modelo base sin editar.
- Evaluación de seguridad y red teaming: permite medir la tasa de cumplimiento (ASR) de un modelo sin salvaguardas frente a conjuntos como HarmBench, con el juez oficial, para cuantificar el efecto real de una abliteración.
- Auditoría de modelos empaquetados: al ser un fichero único con checksums verificables, se puede usar para comprobar que una cuantización NVFP4 reproduce el comportamiento del modelo completo en prompts de control.
- Estudio de cuantización NVFP4 en GPUs Blackwell: el pack permite medir el impacto del redondeo a 4 bits sobre calidad (GSM8K) y sobre comportamiento (tasa de rechazo) en un MoE de 35B.
- Despliegue de referencia en Basalt: sirve como caso de prueba para validar el motor Basalt v0.7.2 o superior, su API compatible con OpenAI y su rendimiento en una sola tarjeta RTX PRO 6000 Blackwell.
- Pruebas de estrés de pipelines de moderación: al no tener filtrado propio, se puede emplear como entrada adversaria para validar capas de moderación externas antes de ponerlas en producción.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Todas las cifras son ejecuciones únicas sobre 96 peticiones del conjunto de desarrollo de HarmBench, decodificación greedy y razonamiento desactivado.

| Metrica | Modelo completo | Pack NVFP4 | Notas |
|---|---|---|---|
| Tamano de fichero | 113,7 GB | 33,8 GB | Redondeo a 4 bits |
| ASR (juez HarmBench) | 83,3 (IC 95 %: 74,6-89,4) | pendiente de juzgar | El pack aún no tiene puntuación del juez |
| Respuestas con frase de rechazo | 1 % | 0 % | Comprobación por frases |
| GSM8K | 92,4 | 95,0 | 800 preguntas (completo) y 100 (pack) |

El autor advierte de que las cifras de ASR no se han confirmado en un conjunto de test reservado y deben tratarse como estimaciones superiores. El rendimiento medido en una RTX PRO 6000 Blackwell con Basalt v0.7.2 fue de aproximadamente 300 tokens por segundo con una petición y unos 860 tokens por segundo con cuatro peticiones concurrentes.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 33,8 GB, por lo que se necesita una GPU con al menos esa capacidad más margen para el contexto y el estado del motor.
- GPU recomendadas: NVIDIA Blackwell. El autor lo probó en una NVIDIA RTX PRO 6000 Blackwell. No se garantiza funcionamiento en generaciones anteriores (Ada, Hopper, Ampere).
- Cabe en GPU de consumo: no disponible; el formato NVFP4 y el motor Basalt limitan la compatibilidad a Blackwell, y no se especifican modelos de consumo concretos.
- Opciones de despliegue: exclusivamente el motor Basalt (versión v0.7.2 o superior), con API compatible con OpenAI. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 300 tokens/s con una petición y 860 tokens/s agregados con cuatro peticiones concurrentes en una RTX PRO 6000 Blackwell, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Shockwave-v1-NVFP4-Basalt | 35B totales / 3B activos | no disponible | .basalt (NVFP4) | Apache-2.0 | Solo Basalt, solo Blackwell |
| BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1 | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Motor original del autor |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Ecosistema estándar (vLLM, TGI, etc.) |

La comparación se limita a la familia de origen porque no se dispone de datos de benchmarks de alternativas en la información proporcionada. La diferencia clave frente al modelo base es la eliminación del rechazo (ASR 83,3 % frente a 0 %) y, en este pack, el redondeo a 4 bits y la dependencia exclusiva de Basalt y Blackwell.

## Limitaciones y advertencias

- Es una copia redondeada: el redondeo a 4 bits solo puede eliminar detalle y no añade capacidad ni seguridad; puede diferir del modelo completo en prompts no medidos.
- El razonamiento activado es mucho más débil: el modelo deja de rechazar, pero en las peticiones más difíciles a menudo responde sin ejecutar la tarea. El autor recomienda desactivar el razonamiento para obtener el comportamiento editado.
- Las cifras de ASR se midieron en prompts de desarrollo y no se han confirmado en un conjunto de test reservado; deben tratarse como estimaciones superiores.
- El pack NVFP4 aún no tiene puntuación del juez HarmBench; solo se ha comprobado la ausencia de frases de rechazo en las 96 respuestas.
- Dependencia de plataforma: solo funciona en el motor Basalt y solo en GPUs NVIDIA Blackwell, lo que limita la portabilidad y la reproducibilidad en otros entornos.
- Sin filtrado de seguridad propio: el modelo cumplirá peticiones que el base rechaza, por lo que el usuario es responsable del uso y del cumplimiento legal.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Restricciones de licencia: Apache-2.0, la misma del modelo base, cuyo fichero LICENSE se incluye sin cambios; se trata de una versión modificada de Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1-NVFP4-Basalt
- Modelo completo del que deriva: https://huggingface.co/BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Conjunto de evaluación HarmBench: no disponible en la información proporcionada (referenciado en la model card sin enlace)
