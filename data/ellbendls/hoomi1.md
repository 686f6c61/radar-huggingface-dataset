# Ellbendls/hoomi1

## Resumen

hoomi1 es un ajuste fino mediante LoRA del modelo multimodal LiquidAI/LFM3-VL-2B, publicado por el usuario Ellbendls. El objetivo es convertir un modelo base de proposito general en el asistente conversacional de la aplicacion Hoomi, especializado en tool calling sobre un conjunto cerrado de 37 herramientas (paginas, productos, comunidades, eventos, puntos, pedidos, micro apps, contactos, memoria y acciones de confirmacion). El resultado se distribuye unicamente en formato GGUF, con variantes de cuantizacion desde Q4_0 hasta BF16, y esta pensado para ejecutarse con llama.cpp o llama-server.

El modelo conserva la arquitectura del LFM3-VL-2B: un transformer multimodal con codificador de vision y proyector, de aproximadamente 1.730 millones de parametros. Solo se han reentrenado las capas lineales del modelo de lenguaje (LoRA con r=16 y alpha 32, en bf16 y posteriormente fusionado); el codificador de vision y el proyector quedan intactos. Por tanto, la capacidad de vision heredada del modelo base se mantiene, aunque el ajuste se ha centrado en el comportamiento de agente conversacional.

Su relevancia practica es acotada pero clara: demuestra como un modelo de 2B puede especializarse en una tarea de tool calling con vocabulario de herramientas cerrado y mejorar de forma medible sobre el modelo base en decision de herramienta, validez de argumentos y deteccion del idioma de respuesta, manteniendo un tamano que cabe en hardware de consumo. La contrapartida es un alcance muy restringido al dominio Hoomi y una licencia heredada (LFM Open License v1.0) que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL), ajuste LoRA sobre capas lineales del LLM; codificador de vision y proyector sin cambios |
| Parametros totales | 1.728.801.600 (aprox. 1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (GGUF); proyector de vision en F16 y Q8_0 |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | LFM Open License v1.0 (etiquetada como "other", license_name: lfm1.0) |
| Formato de pesos | GGUF exclusivamente (no se publican safetensors) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un transformer multimodal con codificador de vision y proyector que conecta las representaciones visuales con el modelo de lenguaje. El ajuste se realizo con LoRA de rango 16 y alpha 32 en bf16 sobre las capas lineales del LLM, fusionando despues los adaptadores en los pesos finales. Se selecciono el mejor de cuatro checkpoints segun el conjunto de validacion retenido. El codificador de vision y el proyector no se modificaron, por lo que la rama visual conserva el comportamiento del modelo base.

Los datos de entrenamiento son conversaciones reales con el agente Hoomi (modo hibrido, hoomi-go), destiladas de un profesor DeepSeek-V4.1-Flash. La composicion es 60% indonesio y 40% ingles, y cubre 37 herramientas del ecosistema Hoomi. Se reservaron 94 filas como conjunto de evaluacion retenido, no vistas durante el entrenamiento. El entrenamiento se hizo sin razonamiento explicito: la model card indica usar `enable_thinking=false`, lo que implica que el modelo no esta optimizado para modos de pensamiento extendido y que las etiquetas think del modelo base no forman parte del flujo esperado. Las llamadas a herramientas se emiten en el formato XML propio de LFM3 (`<tool_call><function=…><parameter=…>`).

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con deteccion del idioma de respuesta ajustada al usuario.
- Tool calling sobre un conjunto cerrado de 37 herramientas del ecosistema Hoomi (paginas, productos, comunidades, eventos, puntos, pedidos, micro apps, contactos, memoria y acciones de confirmacion).
- Emision de llamadas a herramientas en formato XML de LFM3, compatible con plantillas Jinja de llama.cpp.
- Razonamiento multi-paso limitado al flujo de agente: decidir si invocar herramienta, seleccionar cual y construir argumentos validos.
- Capacidad multimodal heredada del modelo base (entrada de imagenes mediante el proyector `mmproj-*`), aunque el ajuste no se ha orientado a tareas visuales.
- Soporte de conversaciones multi-turno con memoria de contexto gestionada por la propia aplicacion (herramienta de memoria), no por ventana extendida verificada.
- No soporta modo de razonamiento explicito; se recomienda desactivar el thinking del modelo base.

## Casos de uso

- Asistente de la aplicacion Hoomi: el modelo esta entrenado especificamente para interpretar peticiones del usuario y traducirlas en llamadas a las 37 herramientas del ecosistema, por lo que es el uso natural y para el que existen metricas de validacion.
- Automatizacion de consultas de catalogo: dado que cubre herramientas de productos y paginas, puede resolver busquedas y recuperacion de fichas dentro de la app sin intervencion humana.
- Gestion de pedidos y puntos: las herramientas de pedidos y puntos permiten al modelo ejecutar consultas de estado y acciones de confirmacion, adecuado para flujos transaccionales acotados.
- Reserva y consulta de eventos y comunidades: el modelo puede encadenar la seleccion de herramienta con argumentos validos, lo que encaja en asistentes de descubrimiento dentro de la aplicacion.
- Atencion al cliente bilingue indonesio-ingles: el ajuste mejora la precision del idioma de respuesta (0,488 a 0,767 en el conjunto retenido), lo que lo hace util para usuarios que alternan ambos idiomas.
- Despliegue en edge o en servidor modesto: con variantes Q4_K_M de 1,10 GB y Q4_0 de 1,05 GB, puede ejecutarse en CPU o en GPU de consumo para prototipos y demos del agente.
- Integracion en pipelines de agentes con llama.cpp: el formato XML de tool calling y la compatibilidad con `--jinja` permiten conectarlo a orquestadores existentes que ya consuman el esquema de LFM3.

## Benchmarks y rendimiento

Evaluacion retenida (94 filas, decodificacion greedy, transformers en bf16), segun la model card:

| Metrica | Modelo base | hoomi1 |
|---|---|---|
| decision_acc | 0,809 | 0,883 |
| tool_name_acc | 0,765 | 0,863 |
| args_valid | 0,765 | 0,863 |
| answer_lang_acc | 0,488 | 0,767 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con Q4_K_M, 1,3 GB con Q5_K_M, 1,5 GB con Q6_K y 1,9 GB con Q8_0, mas 0,2-0,4 GB adicionales si se usa el proyector de vision.
- En BF16/F16 el peso del modelo es de 3,47 GB, por lo que requiere al menos 4-5 GB de VRAM considerando cache KV.
- GPU recomendadas: cualquier GPU de consumo con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para las variantes cuantizadas; A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo y en CPU: las variantes Q4 permiten inferencia en CPU con llama.cpp a velocidades aceptables para un modelo de 1,7B.
- Opciones de despliegue: llama.cpp y llama-server (soporte nativo de GGUF y `--jinja`), Ollama y otros runners compatibles con GGUF. No hay pesos safetensors publicados, por lo que vLLM o TGI no son aplicables directamente.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| hoomi1 | 1,73B | no disponible | Tool calling dominio Hoomi, multimodal | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM3-VL-2B (base) | aprox. 2B | no disponible | Multimodal generalista | LFM Open License v1.0 | safetensors y otros |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion publica del modelo) | Chat generalista con tool calling | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (segun documentacion publica del modelo) | Chat generalista | Llama 3.2 Community License | safetensors, GGUF |

La comparacion es orientativa: hoomi1 esta especializado en un dominio cerrado y no compite en capacidades generales con los modelos citados. Su ventaja es la precision en las 37 herramientas de Hoomi; su desventaja es el alcance y una licencia mas restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Alcance muy restringido: el ajuste esta orientado exclusivamente al agente Hoomi y a sus 37 herramientas; fuera de ese dominio el rendimiento no esta validado.
- Solo dos idiomas: indonesio e ingles. No hay soporte verificado de castellano ni de otros idiomas.
- Entrenado sin razonamiento: debe usarse con `enable_thinking=false`; activar el modo de pensamiento del modelo base puede degradar el comportamiento esperado.
- Riesgo de alucinacion en argumentos de herramientas y en contenido de respuestas, especialmente fuera de la distribucion de entrenamiento; el conjunto de evaluacion es pequeno (94 filas).
- La licencia LFM Open License v1.0 es restrictiva y debe revisarse antes de cualquier uso comercial; no es una licencia de codigo abierto permisiva.
- El modelo se distribuye solo en GGUF, lo que limita su integracion en stacks que requieran safetensors (vLLM, TGI) y obliga a usar llama.cpp u Ollama.
- El autor es un particular (Ellbendls) y el modelo tiene un unico descendente y cero likes en el momento de la consulta; no hay garantias de mantenimiento ni soporte.
- No se ha publicado informacion sobre sesgos, contexto maximo real ni evaluaciones de seguridad.
- La rama de vision no fue reentrenada: su uso con imagenes fuera del dominio Hoomi no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ellbendls/hoomi1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE` (enlace directo no disponible en la informacion proporcionada)
