# ITLL/Liquid.GPT6.Thinking.1B-GGUF

## Resumen

Liquid.GPT6.Thinking.1B-GGUF es la version cuantizada en Q8_0 del modelo WithinUsAI/Liquid.GPT6.Thinking.1B, un ajuste fino derivado de LiquidAI/LFM2.5-1.2B-Thinking. Lo publica el usuario ITLL en Hugging Face y el modelo base lo desarrolla WithinUsAI. La arquitectura es `lfm2` (Lfm2ForCausalLM), con 1.170.340.608 parametros y un diseno hibrido de 16 capas (10 de convolucion corta y 6 de atencion completa), oculto de 2048 y vocabulario de 65536. El problema que resuelve es ofrecer un modelo de ~1B con razonamiento permanente activado para entornos con recursos limitados.

El modelo es relevante ahora porque combina un tamano pequeno con modos de esfuerzo de razonamiento configurables mediante el parametro `reasoning_effort` de la plantilla de chat (`med`, `high` por defecto, `xhigh`, `xhyper`), sin modo "off". El ajuste fino se ha realizado en tres fases mas dos rondas de correccion (fix1 y fix2), con mezcla de datasets de razonamiento, codigo y matematicas. El archivo GGUF actual (fix2) mide 1.246.263.104 bytes y se ha verificado con SHA-256.

El modelo esta pensado para generacion de texto conversacional y tareas de razonamiento paso a paso, no para multimodalidad. Su licencia (LFM Open License v1.0) permite uso comercial con la condicion de no superar 10 millones de dolares de ingresos anuales. La informacion no especifica la longitud de contexto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2 (Lfm2ForCausalLM) hibrida: 10 capas short-conv + 6 capas full-attention |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (pesos 2D en Q8_0, 93 tensores; otros 55 en F32) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

Detalles adicionales: oculto 2048, vocabulario 65536, embedding atado, longitud del tokenizer 64402, BOS 1 / EOS 7 / PAD 0, 148 tensores en total.

## Arquitectura y entrenamiento

La arquitectura `lfm2` de Liquid AI es un modelo hibrido que alterna 10 capas de convolucion corta (short-conv) con 6 capas de atencion completa, con dimension oculta de 2048 y embeddings atados. Esta mezcla reduce coste de atencion en capas conv y mantiene atencion completa en un subconjunto de capas. El modelo es un ajuste fino de LiquidAI/LFM2.5-1.2B-Thinking. La conversion a GGUF se hizo con `convert_hf_to_gguf.py --outtype q8_0` de llama.cpp.

El entrenamiento de WithinUsAI se estructuro en tres fases (perdida held-out: fase 1 de 1.6476 a 1.4406; fase 2 de 2.3226 a 0.6540; fase 3 de 2.3351 a 1.9925; valores no comparables entre fases por usar conjuntos distintos) y dos rondas de correccion. La fase fix2 se entreno con 6.900 ejemplos usables (100 reservados), 1.038.113 tokens de perdida, LoRA r64 fusionado a bf16, perdida solo en el turno del asistente incluyendo las etiquetas think, sin truncamiento a 8192, semilla 1147 y una perdida held-out de 2.2553 a 0.1588. Los datos incluyen GSM8K (2.500 filas), drills de aritmetica procedural (1.600), correccion de codigo verificada por ejecucion (1.600), retencion general (400) y razonamiento adaptativo (400). Tambien se incluyen datasets de la lista de tags (TeichAI, Roman1111111, empero-ai, techfren, greghavens, Kazuki1450, zai-org/AgentInstruct, FlaneAI, FVLabs). No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con razonamiento permanente siempre activo.
- Razonamiento paso a paso con cuatro niveles de profundidad seleccionables: `med`, `high` (por defecto), `xhigh` y `xhyper`.
- Razonamiento adaptativo: monitorizar el avance, detectar una ruta bloqueada o erronea, cambiar de estrategia, autocorregirse y extraer una regla reutilizable.
- Resolucion de problemas matematicos y aritmeticos con drills verificados.
- Generacion y depuracion de codigo, con comprobacion de correccion por ejecucion en los datos de entrenamiento.
- Estilo de razonamiento estructurado planificar-ejecutar-verificar.
- Soporte de licencia y restricciones: atribucion obligatoria al autor original.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Asistente local de razonamiento en portatiles: con 1.170 millones de parametros y cuantizacion Q8_0, cabe en una GPU de consumo, lo que permite ejecutar razonamiento paso a paso en equipos sin aceleradores de datacenter.
- Tutor de matematicas: el modelo esta entrenado con GSM8K y drills aritmeticos procedurales con verificacion explicita, adecuado para explicar resolucion de problemas paso a paso.
- Generacion y revision de codigo en entornos con recursos limitados: los datos de entrenamiento incluyen correccion de codigo verificada, por lo que puede usarse como asistente de escritorio.
- Razonamiento adaptativo en tareas de diagnostico: la capacidad de detectar un camino bloqueado, cambiar de estrategia y autocorregirse encaja con tareas de correccion iterativa.
- Prototipado de agentes con nivel de esfuerzo ajustable: elegir `med` reduce latencia para peticiones simples; `xhigh` o `xhyper` aumenta la profundidad en problemas complejos.
- Investigacion de decodificacion especulativa o de modelos hibriles: la mezcla short-conv/attention y el razonamiento permanente sirven de base para experimentos sobre estilos de razonamiento.
- Integracion en pipelines de CI sin GPU especializada: el GGUF Q8_0 de ~1,25 GB puede ejecutarse con llama.cpp u Ollama en una estacion de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos valores citados son perdidas held-out (1.6476->1.4406, 2.3226->0.6540, 2.3351->1.9925 en las tres fases iniciales; 2.2553->0.1588 en fix2), que el propio autor indica explicitamente que no son afirmaciones de benchmark.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 1.246.263.104 bytes (~1,16 GiB de pesos) mas las activaciones.
- GPU de datacenter compatibles: A100, H100 (sin problema).
- GPU de consumo: cabe en tarjetas de 4 GB o superiores; consumidores comunes como RTX 3060/4060/4090 pueden ejecutarlo.
- CPU: ejecutable via llama.cpp con arquitectura `lfm2` soportada; builds antiguas sin soporte `lfm2` rechazaran la carga.
- Opciones de despliegue: llama.cpp con soporte `lfm2`, Ollama u otro runtime GGUF que implemente `lfm2`. TGI no soportado por el formato (se necesitaria safetensors/transformers). vLLM: no disponible en la informacion.
- Latencia y throughput: no disponibles.
- Configuracion importante: single-BOS (`tokenizer.ggml.add_bos_token=true`); la plantilla de chat no emite `bos_token`.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liquid.GPT6.Thinking.1B-GGUF (ITLL) | 1.170.340.608 | lfm2 hibrida | no disponible | lfm1.0 | GGUF Q8_0 |
| LiquidAI/LFM2.5-1.2B-Thinking (base) | ~1.2B | lfm2 hibrida | no disponible | lfm1.0 | safetensors |
| WithinUsAI/Liquid.GPT6.Thinking.1B (padre) | 1.170.340.608 | lfm2 hibrida | no disponible | lfm1.0 | safetensors |

No dispone de datos de rendimiento de benchmark que permitan comparar resultados con alternativas; se indica "no disponible" para esa dimension.

## Limitaciones y advertencias

- La longitud de contexto no se documenta, lo que impide planificar casos con ventanas extensas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no hay datos evaluados; un modelo de 1B suele ser mas propenso a errores en dominios abiertos.
- Idioma: no se especifican idiomas soportados y los datasets son mayoritariamente en ingles (GSM8K, datasets de razonamiento), por lo que el rendimiento en castellano no esta garantizado.
- Licencia: LFM Open License v1.0 con umbral comercial de 10 millones de dolares de ingresos anuales; se debe conservar la atribucion.
- Razonamiento permanente: no existe modo "off"; los valores invalidos de `reasoning_effort`, incluido `"off"`, lanzan error por diseno.
- Requiere una build de llama.cpp con soporte `lfm2`; builds antiguas no cargaran el archivo.
- Los propios autores advierten de que las perdidas held-out no son benchmarks; no se presentan resultados comparables con modelos de referencia.
- Los datos provienen de multiples datasets externos con sus propias licencias, que deben respetarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ITLL/Liquid.GPT6.Thinking.1B-GGUF
- Modelo base (WithinUsAI): https://huggingface.co/WithinUsAI/Liquid.GPT6.Thinking.1B
- Modelo original could be derivado de LiquidAI/LFM2.5-1.2B-Thinking: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Dataset GSM8K mencionado: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- Paper de LFM2: no disponible en la informacion proporcionada.
