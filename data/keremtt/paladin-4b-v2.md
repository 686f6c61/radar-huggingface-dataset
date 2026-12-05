# KeremTT/paladin-4b-v2

## Resumen

Paladin 4B v2 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario KeremTT y orientado a tareas de asistencia educativa en turco. Se trata de la segunda iteracion de la familia Paladin, entrenada a partir de los pesos LoRA de la v1, y su proposito declarado es actuar como asistente de aprendizaje para estudiantes turcoparlantes, cubriendo consultas de identidad, conversacion, instrucciones de formato, codigo y hojas de calculo.

El modelo conserva la arquitectura transformer densa de Qwen3-4B con 4.022.468.096 parametros totales y una ventana de contexto heredada del modelo base. El entrenamiento se realizo con QLoRA sobre una GPU T4 de Kaggle, con rango r=16, contexto de 3072 tokens, tasa de aprendizaje 8e-5 y aproximadamente 0,98 epocas sobre 37.968 ejemplos, lo que arroja unas 9,8 horas de computo.

La relevancia actual del modelo es limitada: el propio autor lo marca como archivado y remite a Paladin v5 como version vigente. Aun asi, resulta un caso interesante de ajuste eficiente en recursos muy modestos (una sola T4) sobre un modelo base reciente, con licencia Apache 2.0 y publicacion de pesos en safetensors y GGUF cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso 3072 tokens; el modelo base Qwen3-4B-Instruct-2507 soporta contextos mayores, pero no se confirma en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (≈2,5 GB); pesos completos en safetensors |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, LoRA (adaptadores en `lora/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros. El ajuste se realiza mediante LoRA de rango 16 aplicado sobre el modelo base, continuando desde los adaptadores de la version v1 de Paladin. El entrenamiento empleo QLoRA (cuantizacion de 4 bits durante el ajuste) sobre una unica GPU T4 de Kaggle, con longitud de contexto de 3072 tokens, tasa de aprendizaje 8e-5 y aproximadamente 0,98 epocas.

El conjunto de datos consta de 37.968 ejemplos de entrenamiento y 298 de validacion, compuesto por un conjunto de correcciones manuales, conversaciones y material de lecciones depurados, repeticion de datos de la v1 y ejemplos de codigo y apuntes de clase. La perdida de validacion descendio de 1,159 a 1,068 de forma monotona, sin senales de sobreajuste, con una perdida de entrenamiento media de 1,086. Una particularidad tecnica relevante es que la plantilla de chat fue entrenada para emitir en cada turno del asistente un bloque vacio de etiquetas think, de modo que el servidor de Paladin construye el prompt manualmente (via `/api/generate` de Ollama con `raw`) y la instruccion de sistema debe coincidir exactamente con la definida en `paladin/sunucero.py → SISTEM`.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Respuesta a preguntas de identidad y conversacion multi-turno.
- Seguimiento de instrucciones de formato.
- Generacion de codigo y explicacion de conceptos de programacion.
- Resolucion de tareas y respuestas relacionadas con hojas de calculo (Excel).
- Asistencia educativa: explicaciones de lecciones y apuntes de clase.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking: la plantilla incluye etiquetas think vacias por diseno, sin razonamiento explicito generado.

## Casos de uso

- Asistencia educativa en turco: el modelo puede responder dudas de asignaturas y explicar conceptos a partir del material de lecciones con el que fue ajustado, lo que lo hace adecuado como tutor de refuerzo para estudiantes turcoparlantes.
- Generacion de apuntes y resumenes de clase: dado su entrenamiento sobre notas de curso, puede transformar material academico en resumenes estructurados siguiendo las instrucciones de formato del prompt de sistema.
- Soporte a tareas de programacion: genera fragmentos de codigo y explicaciones en turco o ingles, util como asistente de estudio en asignaturas de informatica.
- Ayuda con hojas de calculo: puede producir formulas y explicaciones de Excel, un caso explicitamente mejorado respecto a la v1.
- Chatbot de practica conversacional: al manejar turco e ingles, sirve para ejercicios de conversacion y correccion de respuestas en entornos de aprendizaje de idiomas.
- Despliegue local ligero: gracias a su cuantizacion Q4_K_M (≈2,5 GB) y su integracion con Ollama mediante `Modelfile.v2`, puede ejecutarse en equipos de sobremesa sin GPU dedicada de gama alta, util para prototipos y demos educativas.
- Base para ajustes posteriores: los adaptadores LoRA publicados en `lora/` permiten continuar el entrenamiento (asi se construyo la v3), lo que lo convierte en punto de partida para experimentos de fine-tuning de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion (1,159 → 1,068) y la perdida media de entrenamiento (1,086), que no son comparables con evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con cuantizacion GGUF Q4_K_M; en precision completa (fp16) en torno a 8 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para Q4_K_M basta con GPUs de 4 GB o incluso CPU.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (con `Modelfile.v2`), llama.cpp (formato GGUF), y por compatibilidad con el modelo base, frameworks como vLLM o TGI (no confirmado explicitamente en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Paladin 4B v2 | 4.022 M | No disponible (entrenado a 3072) | tr, en | Apache 2.0 | Archivado |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | No disponible en la informacion | Multilingue | Apache 2.0 | Activo |
| Paladin v5 | No disponible | No disponible | tr, en (presumible) | No disponible | Version vigente segun el autor |

La comparacion con alternativas de la misma categoria (asistentes educativos en turco de ~4B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo archivado: el autor indica explicitamente que se conserva solo como archivo y remite a Paladin v5 como version actual y superior.
- Alucinacion en conocimiento factico: el autor reconoce que algunos datos de historia y geografia memorizados siguen siendo incorrectos (cita como ejemplo Kizilirmak y Malazgirt en pruebas cortas internas).
- Disenado para uso con fuentes: el propio autor senala que el modelo debe usarse con una biblioteca de referencia (uso "con biblioteca"), y que la v3 se entrenara con ese enfoque.
- Dependencia estricta del prompt: el servidor debe construir el prompt manualmente y la instruccion de sistema debe coincidir exactamente con la definida en el codigo del autor; desviarse de esa plantilla puede degradar las respuestas.
- Cobertura linguistica limitada a turco e ingles.
- Sin datos publicados de benchmarks, por lo que no es posible validar su rendimiento frente a alternativas de forma objetiva.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales que no se detallan en la informacion.
- Capacidades de tool calling y agentes no documentadas; no se recomienda asumirlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeremTT/paladin-4b-v2
- Version vigente (Paladin v5): https://huggingface.co/KeremTT/paladin-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo (`paladin/uretim.py`, `paladin/sunucu.py`): no disponible como enlace directo en la informacion proporcionada.
