# Asuran9/qwen3-0.6b-toolcall-lora-anchored

## Resumen

`Asuran9/qwen3-0.6b-toolcall-lora-anchored` es un adaptador LoRA (PEFT) para el modelo Qwen/Qwen3-0.6B afinado específicamente en tool calling y function calling con un anclaje explícito al modelo base mediante divergencia KL, de modo que el comportamiento en peticiones sin herramientas permanezca casi idéntico al original. Lo publica el usuario Asuran9 junto con código de entrenamiento, pruebas y resultados completos en un repositorio de GitHub.

El problema que aborda es el olvido catastrófico típico de los fine-tunes de tool calling: el primer adaptador del autor subió la precisión de selección de herramienta en BFCL multiple de 76,0 % a 88,2 %, pero degradó IFEval strict de 58,2 % a 50,1 % porque las respuestas a instrucciones planas derivaban. Con la regularización KL (peso 1) aplicada sobre lotes de prompts sin herramientas en cada paso, la deriva medida en prompts retenidos baja de 0,115 a 0,005 nats por token y el IFEval se recupera hasta 56,6 % con este adaptador (56,7 % una vez fusionado).

Es relevante por su eficiencia: el entrenamiento completo se hizo en 59 minutos en una GPU de portátil con 6 GB de VRAM (RTX 3060), y el adaptador se puede fusionar en los pesos del modelo base y servirse a la misma velocidad que el modelo sin adaptar (185 frente a 183 tokens por segundo con una petición concurrente en vLLM).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-0.6B (Transformer decoder-only denso) |
| Parámetros totales | 0,6B (modelo base Qwen3-0.6B); parámetros del adaptador: no disponible |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); fusionable a pesos del modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un Transformer decoder-only de 0,6B parámetros. La innovación técnica principal es el mecanismo de anclaje: además de los lotes de conversaciones con herramientas, cada paso de entrenamiento incluye un lote de prompts planos sin herramientas sobre el que se penaliza la divergencia KL entre la distribución de siguiente token del modelo adaptado y la del modelo base (peso 1). El resultado es que el adaptador aprende el formato y la selección de herramientas sin desplazar el comportamiento general del modelo.

Datos de entrenamiento: 9.868 conversaciones de Team-ACE/ToolACE (más 400 reservadas para evaluación) y 1.987 prompts de databricks/databricks-dolly-15k para la parte de anclaje. Se entrenó con tres semillas (este repositorio contiene la semilla 0) y cada adaptador se evaluó tres veces. No se menciona RLHF, DPO ni decodificación especulativa. El adaptador se sirvió sin fusionar durante las evaluaciones principales; los resultados con el adaptador fusionado son prácticamente idénticos (87,0 / 84,8 / 90,4 % en BFCL multiple/simple/irrelevance y 56,7 % en IFEval).

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3-0.6B.
- Function calling y tool calling en el formato de Qwen3 (bloque `tool_call` con `name` y `arguments`), con selección correcta entre varias herramientas disponibles.
- Abstención ante herramientas irrelevantes: puede decidir no emitir llamada cuando ninguna herramienta ofrecida es pertinente (BFCL irrelevance).
- Mantenimiento del comportamiento en instrucciones planas gracias al anclaje KL (IFEval strict 56,6 %).
- Razonamiento multi-paso encadenado no disponible en los datos aportados; el adaptador se entrenó y se evaluó con `enable_thinking=False`.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni otros modos.

## Casos de uso

- Agentes de atención al cliente con un catálogo reducido de herramientas: el modelo elige la función correcta entre varias con un 86,8 % de acierto en BFCL multiple y se abstiene cuando ninguna herramienta aplica (90,4 % en irrelevance). Por su tamaño cabe en un servidor modesto y su latencia es baja.
- Enrutamiento de consultas a APIs internas: con `enable_thinking=False` y un template de chat con herramientas, cada petición de usuario se traduce en una llamada JSON a `get_weather`, `get_time` u otras funciones declaradas; el soporte nativo de vLLM con `--tool-call-parser hermes` permite desplegarlo directamente en producción.
- Despliegue unificado de un solo modelo: al estar anclado al modelo base, una vez fusionado se puede servir un único modelo para peticiones con y sin herramientas, evitando mantener dos modelos o dos endpoints distintos.
- Automatización en pipelines de CI/CD o scripts internos: el adaptador Llama a funciones deterministas (consulta de inventario, lectura de bases de datos, envío de formularios) a partir de lenguaje natural, con la ventaja de que respuestas a instrucciones simples no se degradan respecto al base (56,6 % en IFEval frente a 50,1 % del primer adaptador).
- Prototipado y experimentación en equipos con recursos limitados: se entrenó en una RTX 3060 Laptop de 6 GB en 59 minutos, lo que permite iterar rápidamente sobre el propio adapter y el dataset ToolACE sin infraestructura de gran escala.
- Servicio de alto rendimiento con muchas peticiones concurrentes: con el adaptador fusionado en vLLM el modelo sostiene entre 1.359 y 1.767 tokens por segundo con 16 a 64 peticiones concurrentes en una GPU de portátil, relevante para asistentes de gran volumen con tareas acotadas.
- Evaluación de técnicas de mitigación del olvido catastrófico: el repositorio de GitHub incluye tests y resultados comparando el adaptador anclado con uno entrenado sin anclaje y con una línea base por replay, útil como referencia académica o metodológica en investigación sobre fine-tuning de tool calling.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de tres ejecuciones de evaluación, adaptador sin fusionar):

| Prueba | Ítems | Qwen3-0.6B base | Primer adaptador (3 semillas) | Este adaptador (semilla 0) | Anclado (3 semillas) |
|---|---|---|---|---|---|
| BFCL multiple (elegir la herramienta correcta) | 200 | 76,0 % | 88,2 % | 86,8 % | 87,8 % |
| BFCL simple (una sola herramienta ofrecida) | 400 | 83,3 % | 85,6 % | 84,6 % | 85,2 % |
| BFCL irrelevance (no realizar llamada) | 240 | 88,6 % | 88,2 % | 90,4 % | 88,8 % |
| BFCL all items | 840 | 83,1 % | 86,9 % | 86,8 % | 86,8 % |
| IFEval strict, por prompt | 541 | 58,2 % | 50,1 % | 56,6 % | 57,0 % |

Notas del autor: el intervalo de confianza al 95 % del incremento en BFCL multiple respecto al base es de +5,5 a +16,3 puntos; la diferencia entre adaptadores anclado y sin anclaje en BFCL multiple es de 0,4 puntos (−1,8 a +0,9). En IFEval, el adaptador anclado queda 1,2 puntos por debajo del base (−3,0 a +0,7) y 6,9 por encima del primer adaptador (+4,4 a +9,5). El 90,4 % en irrelevance corresponde a la semilla 0; las otras dos semillas obtuvieron 87,6 % y 88,3 %, por lo que el autor recomienda esperar el nivel del base en esa métrica, no una ganancia. Con el adaptador fusionado, una sola ejecución dio 87,0 / 84,8 / 90,4 % en BFCL multiple/simple/irrelevance y 56,7 % en IFEval.

Rendimiento en vLLM sobre RTX 3060 Laptop, 64 tokens por petición (tokens de salida por segundo):

| Peticiones concurrentes | Base | Este adaptador, fusionado |
|---|---|---|
| 1 | 183 | 185 |
| 4 | 548 | 549 |
| 16 | 1.359 | 1.358 |
| 32 | 1.698 | 1.708 |
| 64 | 1.747 | 1.767 |

## Requisitos de hardware

- VRAM para inferencia: un modelo de 0,6B en bfloat16 ocupa del orden de 1,2 GB de pesos más overhead de KV cache, ejecutable en GPU consumer con 4 a 6 GB; el entrenamiento completo se realizó en una RTX 3060 Laptop de 6 GB (59 minutos).
- GPUs recomendadas: cualquier GPU consumer reciente (RTX 3060 o superior); para alto throughput, GPU de datacenter como A100 o H100, aunque el modelo es pequeño y funciona bien en hardware modesto.
- SÍ cabe en GPU consumer, incluida una RTX 3060 de portátil con 6 GB.
- Opciones de despliegue: vLLM (`vllm serve` con `--enable-auto-tool-choice --tool-call-parser hermes --default-chat-template-kwargs '{"enable_thinking": false}'`), o como adaptador LoRA separado con `--enable-lora --lora-modules toolcall=Asuran9/qwen3-0.6b-toolcall-lora-anchored`; y Transformers + PEFT con `PeftModel.from_pretrained`.
- Latencia y throughput: con el adaptador fusionado en vLLM, entre 185 tokens/s (1 petición) y 1.767 tokens/s (64 concurrentes) en RTX 3060 Laptop. Cargar el adaptador como LoRA separado en vez de fusionado se midió con el primer adaptador (misma forma) y costó entre un 21 % y un 40 % del throughput del modelo base.
- La fusión (`merge_and_unload()`) preserve las métricas: fusionado 87,0 / 84,8 / 90,4 % en BFCL multiple/simple/irrelevance frente a 87,0 / 85,0 / 90,4 % sin fusionar, y 56,7 % en IFEval en ambos casos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | BFCL multiple | IFEval strict | Licencia |
|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 0,6B | Denso | 76,0 % | 58,2 % | Apache-2.0 |
| `Asuran9/qwen3-0.6b-toolcall-lora` (primer adaptador, sin anclaje) | adaptador sobre 0,6B | LoRA | 88,2 % (3 semillas) | 50,1 % | Apache-2.0 |
| `Asuran9/qwen3-0.6b-toolcall-lora-anchored` (este) | adaptador sobre 0,6B | LoRA con anclaje KL | 86,8 % (semilla 0); 87,8 % media 3 semillas | 56,6 % (semilla 0); 57,0 % media 3 semillas | Apache-2.0 |

No se dispone de datos comparativos con otros modelos de tool calling de tamaño similar (por ejemplo, series específicas de function calling de otros fabricantes) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado con `enable_thinking=False`; el autor indica explícitamente que debe mantenerse desactivado, por lo que el modo de razonamiento de Qwen3 no se ha validado con este adaptador.
- Solo inglés: la model card declara `en`, por lo que no hay garantía de calidad en otros idiomas.
- Riesgo de alucinación inherente a modelos de 0,6B parámetros; el adaptador mejora el formato de llamada pero no elimina la posibilidad de seleccionar mal la herramienta o inventar argumentos.
- En BFCL irrelevance la ganancia del 90,4 % es específica de la semilla 0; las otras dos semillas están en el nivel del modelo base (87,6 % y 88,3 %).
- La métrica IFEval strict queda ligeramente por debajo del base (56,6 % frente a 58,2 %); la diferencia no es distinguible de cero según el intervalo de confianza del autor, pero conviene verificarla en el dominio propio.
- Cargar el adaptador sin fusionar en vLLM reduce el throughput un 21-40 % respecto al base (medido con un adaptador de igual forma); para producción se recomienda fusionarlo.
- La licencia Apache-2.0 del adaptador se apoya en la licencia del modelo base Qwen3-0.6B; conviene verificar que el uso comercial cumpla la licencia del modelo base.
- El repositorio está recién creado (0 descargas, 0 likes) y tiene un tamaño de 0,0 GB en el momento de la consulta; los pesos pueden no estar presentes o la publicación puede ser reciente, por lo que conviene verificar su disponibilidad antes de integrarlo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Asuran9/qwen3-0.6b-toolcall-lora-anchored
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Primer adaptador (sin anclaje): https://huggingface.co/Asuran9/qwen3-0.6b-toolcall-lora
- Código, tests y resultados completos: https://github.com/agirishkumar/toolcall-lora
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
