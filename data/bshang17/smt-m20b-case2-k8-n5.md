# bshang17/smt-m20b-case2-k8-n5

## Resumen

`smt-m20b-case2-k8-n5` es un checkpoint intermedio de investigación publicado por el usuario bshang17 en Hugging Face. Se trata de un artefacto de *mid-training* (entrenamiento intermedio) sobre SmolLM2-1.7B orientado a estudiar seguridad y olvido catastrófico en modelos pequeños, dentro de una campaña experimental denominada "safety meta mid-training". El nombre codifica la configuración del experimento: brazo de 20.000 millones de tokens, caso 2 (nivel inferior iniciado con la primera mitad de GSM8K), K = 8 y N = 5, con nivel inferior en bf16.

El modelo no es un modelo final listo para producción: según la propia model card, el entrenamiento se detuvo en el paso 6.000 el 1 de diciembre de 2026 y fue sustituido por el brazo en fp32 (`bshang17/smt-m20b-case2-k8-n5-fp32`). Además, no ha recibido *post-training* (ni SFT ni alineamiento posterior), por lo que se comporta como una base cruda.

Su relevancia es fundamentalmente metodológica: sirve para reproducir y auditar una ablación concreta sobre cómo el entrenamiento continuado con datos de seguridad afecta a capacidades como el razonamiento matemático (GSM8K). El repositorio ocupa 21,7 GB e incluye el checkpoint completo con pesos, estado del optimizador y registro de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | 1,7 mil millones (inferido del nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la de SmolLM2-1.7B es 8.192 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en fp32 en el checkpoint; nivel inferior entrenado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y `optimizer.pt` (checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El checkpoint publicado corresponde a un experimento de *mid-training* de 20.000 millones de tokens ("m20b") en el que se aplica un esquema de dos niveles: el nivel inferior se inicializa con la primera mitad de GSM8K y se entrena en bf16, mientras que los parámetros K = 8 y N = 5 definen la configuración de la ablación (probablemente número de capas o módulos afectados y repeticiones del ciclo, aunque la model card no lo detalla).

El entrenamiento se detuvo en el paso 6.000 y fue reemplazado por una réplica en fp32, lo que sugiere que el equipo detectó inestabilidad numérica o buscaba mayor fidelidad en la reproducibilidad. No se ha aplicado *post-training*: no hay SFT, RLHF ni DPO. El repositorio incluye el log de entrenamiento y los argumentos de ejecución en `logs/`, lo que permite reconstruir la receta. No se especifican la composición exacta del dataset ni el número de tokens de cada fase más allá del total de 20.000 millones.

## Capacidades

- Generación de texto autoregresiva propia de un modelo base de 1,7B parámetros.
- Razonamiento matemático elemental, condicionado por el entrenamiento con GSM8K en el nivel inferior.
- No dispone de *post-training*, por lo que no cabe esperar alineamiento, formato de chat ni instrucciones.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no declaradas).
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar este brazo con el fp32 y con el modelo base para medir cuánto se degrada GSM8K tras el mid-training de seguridad.
- Reproducibilidad de experimentos: el checkpoint incluye `optimizer.pt` y `state.json`, lo que permite reanudar el entrenamiento y verificar la curva de pérdida.
- Auditoría de seguridad en modelos pequeños: analizar cómo evoluciona la negativa a responder contenido dañino en un modelo de 1,7B sin alineamiento posterior.
- Estudio de estabilidad numérica: contrastar el comportamiento en bf16 frente a la réplica fp32 para identificar divergencias en el entrenamiento.
- Docencia y formación: usar el par de checkpoints (bf16 y fp32) como ejemplo práctico de mid-training y de gestión de estados del optimizador.
- Base para *post-training* propio: partir de este checkpoint para aplicar SFT o DPO y evaluar si el mid-training previo mejora la retención de capacidades matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 7 GB solo para pesos (1,7B × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en bf16/fp16: aproximadamente 3,5 GB para pesos.
- VRAM estimada en cuantización de 8 bits: unos 1,8 GB; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para entrenamiento o evaluación a gran escala; cualquier GPU consumer con 8 GB o más para inferencia en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16 y en 4-6 GB con cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI para los pesos safetensors convertidos; el checkpoint incluye `optimizer.pt`, por lo que conviene extraer únicamente los pesos del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k8-n5 | 1,7B | no disponible | no disponible | Hugging Face (checkpoint de investigación) |
| SmolLM2-1.7B | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face |

La comparación con SmolLM2-1.7B es la más directa, ya que este checkpoint deriva de él. Frente a Qwen2.5-1.5B y TinyLlama, la diferencia clave es que este modelo no está post-entrenado y su licencia no está declarada, lo que limita su uso comercial frente a las alternativas con Apache 2.0.

## Limitaciones y advertencias

- Modelo sin *post-training*: no sigue instrucciones ni mantiene formato de chat de forma fiable.
- Checkpoint interrumpido en el paso 6.000 y sustituido por el brazo fp32; no representa el resultado final del experimento.
- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor.
- Idiomas no declarados: el comportamiento multilingüe es incierto.
- Riesgo de alucinación elevado por tratarse de una base sin alineamiento.
- Sesgos desconocidos: no se han publicado evaluaciones de sesgo ni de toxicidad.
- El repositorio incluye `optimizer.pt`, lo que incrementa el tamaño y requiere filtrar los pesos antes de desplegar.
- No apto para producción sin una fase de evaluación y alineamiento adicional.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k8-n5
- Brazo fp32 sustituto: https://huggingface.co/bshang17/smt-m20b-case2-k8-n5-fp32
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
