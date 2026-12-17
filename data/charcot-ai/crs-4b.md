# charcot-ai/crs-4b

## Resumen

CRS-4B es un ajuste fino de Qwen3.5-4B desarrollado por Charcot AI, orientado especificamente al uso de herramientas clinicas (clinical tool use). El modelo parte de Qwen3.5-4B (4,66 mil millones de parametros en BF16) y ha sido entrenado mediante LoRA (rango 32) con aprendizaje supervisado sobre trayectorias sinteticas generadas en Charcot Gym, un entorno de simulacion de historiales clinicos electronicos. Durante el entrenamiento, un agente lee el historial de un paciente, invoca herramientas y escribe registros FHIR R5.

El modelo es relevante porque aborda un nicho concreto: la automatizacion de tareas administrativas y de codificacion clinica mediante llamadas a funciones estructuradas, con verificacion determinista en lugar de jueces LLM. Su tamano compacto (4,66B) y su licencia Apache-2.0 lo hacen desplegable en infraestructura modesta, y su pipeline image-text-to-text indica soporte para entradas multimodales (texto e imagen), aunque la model card no detalla la arquitectura interna mas alla del modelo base.

La ficha se basa en la informacion publicada en Hugging Face y en la model card del autor; no se han publicado resultados de benchmarks para estos pesos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parametros totales | 4,66B (BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados) + adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

CRS-4B es un fine-tuning de Qwen3.5-4B mediante LoRA de rango 32 con aprendizaje supervisado, cuyos adaptadores se fusionaron en los pesos base. El pipeline declarado es `image-text-to-text`, lo que implica que el modelo base acepta entradas de texto e imagen; la model card no detalla la arquitectura interna (atencion, capas, mecanismos de vision) mas alla de remitir a Qwen3.5-4B.

Los datos de entrenamiento proceden de trayectorias sinteticas generadas en Charcot Gym (`charcot-ai/gym-sft`), que cubren tres familias de tareas: conversion de documentos a FHIR, codificacion clinica y gestion de reclamaciones (claims). Incluyen trayectorias de texto e imagen. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La plantilla de chat abre un bloque de razonamiento con etiquetas think y emite llamadas a herramientas en formato Qwen3.5 (`<tool_call>`, `<function=...>`, `<parameter=...>`).

## Capacidades

- Generacion de texto y razonamiento con bloque de pensamiento (etiquetas think).
- Soporte de tool calling / function calling en formato Qwen3.5, con invocacion iterativa de herramientas.
- Razonamiento multi-paso y uso de agentes: el modelo lee un historial, llama a herramientas y escribe recursos FHIR R5.
- Entrada multimodal image-text (pipeline `image-text-to-text`), orientada a documentos clinicos escaneados.
- Capacidades especificas entrenadas: conversion de documentos a FHIR, codificacion clinica y claims.
- Idioma: ingles unicamente.
- No se declaran capacidades de audio ni de vision general fuera del dominio clinico entrenado.

## Casos de uso

- Conversion de documentos clinicos a FHIR R5: el modelo recibe el texto o la imagen de un informe (por ejemplo, un analisis de laboratorio) y genera un recurso FHIR estructurado mediante la herramienta `fhir_create`, adecuado porque fue entrenado exactamente en esa familia de tareas.
- Codificacion clinica automatizada: a partir de notas o diagnosticos, el modelo propone codigos y los registra en el historial, reduciendo el trabajo manual de codificacion.
- Gestion de reclamaciones (claims): el modelo extrae datos del historial y los estructura en el formato requerido para reclamaciones, tarea incluida en el entrenamiento.
- Agentes de lectura de historiales: integrado en un bucle de tool calling, el modelo consulta el historial del paciente, llama a herramientas y compone una respuesta final sin llamadas pendientes.
- Evaluacion de investigacion en uso clinico de herramientas: sirve como referencia para comparar modelos en Charcot Gym mediante `charcot-gym eval` con verificador determinista.
- Prototipado de asistentes administrativos en entornos sanitarios simulados: al ser Apache-2.0 y de 4,66B, puede desplegarse en infraestructura local para pruebas internas antes de escalar a modelos mayores como charcot-27b.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reporta puntuacion para estos pesos y remite a la evaluacion mediante `charcot-gym eval` y al leaderboard de Charcot AI para resultados de otros modelos en el split privado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9-10 GB solo para pesos, mas memoria para el contexto y el procesador multimodal (estimacion orientativa; no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en GPUs de 16 GB con cuantizacion (cuantizaciones no publicadas oficialmente).
- Opciones de despliegue: transformers >= 5.17 (requisito explicito de la model card), con `AutoModelForImageTextToText` y `AutoProcessor`; compatible con endpoints OpenAI (`endpoints_compatible` en los tags); vLLM, llama.cpp u Ollama no estan confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRS-4B | 4,66B | No disponible | Tool use clinico (FHIR, coding, claims) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | Modelo general multimodal | Apache-2.0 | Hugging Face |
| charcot-27b | 27B | No disponible | Tool use clinico en Charcot Gym | No disponible | Hugging Face |

CRS-4B se diferencia del base Qwen3.5-4B por el ajuste especifico en tareas clinicas con herramientas; frente a charcot-27b, ofrece menor tamano y coste de despliegue a cambio de menor capacidad. No se dispone de datos de rendimiento comparativos para estos pesos.

## Limitaciones y advertencias

- No debe usarse para decisiones clinicas: entrenado con tareas sinteticas y sin pruebas en atencion a pacientes.
- Datos de entrenamiento sinteticos, en ingles y limitados a tres familias de tareas (documento a FHIR, codificacion clinica, claims).
- Los argumentos de las llamadas a herramientas no se validan: el modelo puede generar recursos que no sean FHIR R5 valido; hay que comprobarlos antes de usarlos.
- Riesgo de alucinacion en contenido clinico no cubierto por el entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el autor restringe el uso previsto a investigacion y evaluacion.
- Requiere transformers >= 5.17; versiones anteriores pueden no cargar los pesos.
- Contexto maximo e idiomas distintos del ingles no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charcot-ai/crs-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de tareas: https://huggingface.co/datasets/charcot-ai/gym
- Dataset SFT: https://huggingface.co/datasets/charcot-ai/gym-sft
- Repositorio Charcot Gym: https://github.com/Charcot-AI/gym
- Guia de evaluacion: https://github.com/Charcot-AI/gym/blob/main/docs/evaluation.md
- Leaderboard: https://charcot.ai/leaderboard
- Metodologia: https://charcot.ai/methodology
- Modelo hermano: https://huggingface.co/charcot-ai/charcot-27b
- Web del autor: https://charcot.ai
