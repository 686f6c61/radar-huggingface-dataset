# mradermacher/Actuate-LFM3-1.7B-GGUF

## Resumen

Actuate-LFM3-1.7B es un ajuste fino (LoRA) del modelo LFM3 de 1.700 millones de parámetros de Liquid AI, especializado en tool calling y function calling para agentes de voz y atención telefónica. El modelo base es `srinath-exe/Actuate-LFM3-1.7B`, y esta ficha corresponde a la versión cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en CPU y GPUs de consumo mediante llama.cpp.

El modelo está entrenado sobre el dataset `nvidia/When2Call`, orientado a decidir cuándo invocar una herramienta en conversaciones, lo que lo hace adecuado para pipelines de agentes conversacionales donde la latencia y el coste por token son críticos. Con 1.728.801.600 parámetros, es un modelo pequeño que prioriza eficiencia sobre conocimiento general.

La relevancia actual radica en su nicho: modelos compactos y especializados en function calling que pueden ejecutarse en local o en entornos con recursos limitados, sin depender de APIs propietarias. La licencia es LFM Open License v1.0 (lfm1.0), lo que impone condiciones específicas para uso comercial que conviene revisar antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LFM3 de Liquid AI), ajuste LoRA |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en LFM3, la familia de modelos de Liquid AI, y ha sido ajustado mediante LoRA sobre el checkpoint `srinath-exe/Actuate-LFM3-1.7B`. El ajuste se realizó sobre el dataset `nvidia/When2Call`, que entrena al modelo para decidir cuándo es apropiado invocar una función o herramienta durante una conversación, una tarea crítica en agentes telefónicos y de atención al cliente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. La innovación principal es la especialización en tool calling dentro de un modelo de tamaño reducido, lo que permite inferencia de baja latencia en hardware modesto. La cuantización GGUF la realiza mradermacher con cuantizaciones estáticas (no ponderadas/imatrix según la model card).

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: el modelo está entrenado para decidir cuándo invocar herramientas y emitir llamadas estructuradas.
- Orientado a agentes de voz y agentes telefónicos (voice-agent, phone-agent).
- Adecuado para atención al cliente automatizada.
- Razonamiento multi-paso limitado por su tamaño (1.7B).
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Agentes telefónicos automatizados: el modelo puede gestionar turnos de conversación y decidir cuándo escalar a una herramienta (consulta de pedidos, transferencia a humano) gracias a su entrenamiento en `When2Call`.
- Atención al cliente en chat: integrado en un backend de función calling, resuelve consultas rutinarias invocando APIs internas con baja latencia.
- Enrutamiento de intenciones: clasifica la intención del usuario y emite la llamada a la herramienta adecuada en pipelines de agentes.
- Asistentes de voz en local: al ser un modelo de 1.7B cuantizado a Q4 (1.2 GB), puede ejecutarse en dispositivos con recursos limitados y sin conexión.
- Automatización de flujos con function calling: integración en orquestadores de agentes que requieren un modelo compacto para la capa de decisión de herramientas.
- Prototipado rápido de agentes: su tamaño reducido permite iterar y desplegar en entornos de desarrollo con GPUs de consumo o CPU.
- Filtrado y triaje de llamadas: decide si una llamada requiere acción automatizada o derivación, usando el patrón de decisión de invocación aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0.9 GB (Q2_K) hasta ~1.9 GB (Q8_0); f16 requiere ~3.6 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles; por el tamaño (1.7B) se espera baja latencia en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Actuate-LFM3-1.7B (este) | 1.7B | no disponible | lfm1.0 | Especializado en tool calling / voice agent |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (típico) | Apache 2.0 | Uso general, buen function calling |
| Llama-3.2-1B-Instruct | 1.2B | 128K | Llama 3.2 Community | Uso general, multilingüe |
| SmolLM2-1.7B-Instruct | 1.7B | 8K (típico) | Apache 2.0 | Uso general, eficiente |

Los datos de contexto y rendimiento de los modelos comparables son orientativos y pueden variar; no se dispone de benchmarks del modelo Actuate para comparación directa.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para conversaciones en castellano sin ajuste adicional.
- Modelo de 1.7B: capacidad de razonamiento y conocimiento general limitada; puede alucinar en consultas abiertas.
- Especializado en tool calling: su rendimiento en tareas generales de texto puede ser inferior a modelos de uso general del mismo tamaño.
- Licencia lfm1.0: revisar condiciones de uso comercial antes de desplegar en producción.
- No se documenta la longitud de contexto; conviene validar el comportamiento en conversaciones largas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la precisión en la emisión de llamadas a herramientas; se recomienda Q4_K_M o superior para producción.
- No hay benchmarks publicados que validen su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Actuate-LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/srinath-exe/Actuate-LFM3-1.7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Actuate-LFM3-1.7B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/When2Call
- Licencia LFM: https://huggingface.co/mradermacher/Actuate-LFM3-1.7B-GGUF/blob/main/LICENSE
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
