# 96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill

## Resumen

Qwen3-0.6B-Qwen3-8B-OPD-Distill es un modelo de lenguaje de 596 millones de parámetros derivado de Qwen3-0.6B, publicado por 96kevinli29 junto con la comunidad Sea-Fill. El modelo se ha obtenido mediante destilación on-policy a partir de Qwen3-8B en modo thinking, partiendo de un checkpoint intermedio (Qwen3-0.6B-R1-SFT) que ya había recibido un ajuste supervisado sobre soluciones de DeepSeek-R1. El objetivo es trasladar capacidad de razonamiento matemático de un modelo profesor de 8B a un estudiante de 0,6B manteniendo un coste de inferencia muy bajo.

La contribución principal es metodológica: el paper asociado ("Solving Without Stopping: On-Policy Distillation at Small Scale") estudia si la destilación on-policy mejora la fiabilidad de intentos individuales en modelos pequeños con presupuestos de respuesta largos. La conclusión que reporta el autor es que la destilación on-policy incrementa notablemente el pass@1, pero no eleva de forma clara el techo de capacidad (pass@120), es decir, el conjunto de problemas que el modelo puede resolver al menos una vez.

El modelo está especializado en matemáticas y razonamiento de cadena larga, genera etiquetas think y respuestas finales en formato `\boxed{}`, y se distribuye con licencia Apache 2.0 en formato safetensors para transformers y vLLM. No está orientado a conversación general, seguridad ni uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo con vLLM; contexto nativo de Qwen3-0.6B no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en precision original) |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM y text-generation-inference |
| Tamano del repo | 1,2 GB |
| Modelo base | 96kevinli29/Qwen3-0.6B-R1-SFT |
| Token de fin de secuencia | `<|im_end|>` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3 con 596 millones de parametros. El pipeline de entrenamiento tiene dos fases. Primero, Qwen3-0.6B-Base se ajusta de forma supervisada (SFT) sobre soluciones de DeepSeek-R1, dando lugar al checkpoint Qwen3-0.6B-R1-SFT. Después se aplica destilación on-policy: el estudiante genera sus propias respuestas y cada token se entrena hacia el profesor Qwen3-8B en modo thinking, usando KL inversa por token con las top-64 log-probabilidades del profesor. El entrenamiento se ejecutó durante 142 pasos sobre 13.597 problemas de DAPO-Math-17k, con respuestas limitadas a 7.168 tokens y el framework verl (semilla 2).

El formato de chat sigue la plantilla de Qwen: el turno del asistente contiene las etiquetas think con el razonamiento y después la solución final. El prompt recomendado añade el sufijo "Please reason step by step, and put your final answer within \boxed{}." El token de fin de secuencia se fija en `<|im_end|>`. La innovación destacable es el uso de destilación on-policy (el estudiante entrena sobre su propia distribución de salida, no solo sobre trayectorias del profesor), lo que según el autor mejora la fiabilidad de intentos individuales con presupuestos de respuesta largos.

## Capacidades

- Generación de texto y razonamiento matemático de cadena larga en modo thinking, con etiquetas think y respuesta final en `\boxed{}`.
- Resolución de problemas de matemáticas de competición (AMC, AIME) y aritmética escolar (GSM8K).
- Razonamiento algorítmico y simbólico limitado, evaluado en tareas de BBH como conteo de objetos, ordenación de palabras y lenguajes de Dyck.
- Generación de cadenas de razonamiento largas (hasta 30.720 tokens en la configuración de evaluación).
- Soporte de tool calling / function calling: no disponible; la model card indica explícitamente que no está ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el razonamiento multi-paso se limita al interno de la cadena de pensamiento matemática.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: modo thinking con presupuesto de tokens configurable; no dispone de visión ni audio.

## Casos de uso

- Resolución de problemas matemáticos con verificación: el modelo genera una cadena de razonamiento y una respuesta final en `\boxed{}`, lo que permite extraer y validar la respuesta de forma automática en pipelines de corrección o tutoría.
- Generación de datos sintéticos de razonamiento matemático: al ser un modelo pequeño y con licencia Apache 2.0, puede ejecutarse en lote para producir soluciones candidatas sobre grandes conjuntos de problemas, que después se filtran por corrección.
- Evaluación de técnicas de destilación: sirve como referencia reproducible para comparar destilación on-policy frente a SFT en modelos de menos de 1B, dado que el autor publica el checkpoint intermedio y los hiperparámetros.
- Tutoría automática de matemáticas en inglés: con contexto de hasta 32.768 tokens puede mantener explicaciones paso a paso de problemas y respuestas previas dentro de la misma ventana.
- Investigación en test-time compute: su comportamiento pass@1 frente a pass@120 permite estudiar estrategias de muestreo múltiple y selección de respuestas en modelos pequeños.
- Despliegue en entornos con recursos limitados: con 596 millones de parámetros y 1,2 GB de pesos en precisión original, puede servirse en una única GPU de gama media o incluso en CPU con cuantización, para tareas de matemáticas de baja latencia.
- Filtrado y anotación de datasets matemáticos: puede puntuar o resolver problemas sencillos de GSM8K para preetiquetar corpus antes de una revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card. Modo thinking, temperatura 0,6, puntuación estricta (la respuesta debe terminar, cerrar las etiquetas think y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Celdas en pass@1 / pass@120 en %, salvo BBH que es pass@1 / pass@8.

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-0.6B-Base | 9,1 / 87,0 | 4,7 / 62,5 | 0,3 / 2,5 |
| Qwen3-0.6B-R1-SFT | 44,7 / 96,5 | 15,1 / 87,5 | 14,8 / 34,5 |
| Qwen3-0.6B-Qwen3-8B-OPD-Distill (este modelo) | 59,4 / 92,0 | 14,7 / 57,5 | 17,6 / 29,6 |

El patrón que reporta el autor: la destilación on-policy sube el pass@1 en GSM8K (de 44,7 a 59,4) y BBH (de 14,8 a 17,6), pero el pass@120 baja en las tres tareas respecto al checkpoint SFT (GSM8K 92,0 frente a 96,5; AMC23 57,5 frente a 87,5; BBH 29,6 frente a 34,5). No se han publicado resultados de AIME 2026 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en precisión original (fp16/bf16) solo para los pesos; con caché KV para 32.768 tokens el consumo crece de forma notable y depende del número de secuencias concurrentes.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para una sola secuencia; A100, H100 o L40S para servir múltiples peticiones concurrentes con contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, especialmente con cuantización; la model card no publica pesos cuantizados, por lo que habría que generarlos.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card), transformers, text-generation-inference (etiqueta endpoints_compatible); llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. El coste es bajo por el tamaño del modelo, pero las respuestas largas (hasta 30.720 tokens) dominan el tiempo total de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 | AMC23 pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-0.6B-Qwen3-8B-OPD-Distill | 596 M | 32.768 (config. vLLM) | 59,4 | 14,7 | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-0.6B-R1-SFT | 596 M | no disponible | 44,7 | 15,1 | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-0.6B-Base | 596 M | no disponible | 9,1 | 4,7 | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-8B (profesor) | 8 B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación se limita a los checkpoints de la misma familia publicados por el autor, ya que la información disponible no incluye resultados de otros modelos pequeños de razonamiento (por ejemplo, variantes de 0,5B a 1,5B de otras familias). No disponible para alternativas externas.

## Limitaciones y advertencias

- Entrenamiento exclusivamente matemático: no está ajustado para conversación general, seguridad ni uso de herramientas; su uso fuera de matemáticas y razonamiento simbólico producirá respuestas poco fiables.
- Solo inglés declarado; no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de alucinación en la cadena de razonamiento: el modelo puede producir pasos plausibles pero incorrectos y aun así cerrar con una respuesta en `\boxed{}`.
- Con presupuestos de respuesta largos, algunas respuestas a problemas difíciles agotan el límite de tokens antes de dar la respuesta final, lo que la puntuación estricta cuenta como fallo.
- El pass@120 es inferior al del checkpoint SFT en GSM8K, AMC23 y BBH, según los propios datos del autor: el modelo es más fiable en un intento, pero cubre un conjunto menor de problemas resolubles.
- No se publican pesos cuantizados ni mediciones de latencia o throughput; el despliegue en producción requiere validación propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones de Qwen3-0.6B y de los datos de entrenamiento (DAPO-Math-17k, OpenR1-Math-220k), cuyas condiciones conviene revisar antes de un uso comercial.
- El número de descargas (125) y la ausencia de likes indican adopción muy baja; no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-0.6B-Qwen3-8B-OPD-Distill
- Modelo base (SFT): https://huggingface.co/96kevinli29/Qwen3-0.6B-R1-SFT
- Paper: https://arxiv.org/abs/2609.37326
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organización Qwen: https://huggingface.co/Qwen
