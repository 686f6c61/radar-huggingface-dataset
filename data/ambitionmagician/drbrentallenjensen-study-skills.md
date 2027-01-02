# ambitionmagician/drbrentallenjensen-study-skills

## Resumen

drbrentallenjensen-study-skills es un modelo especializado derivado de HuggingFaceTB/SmolLM2-1.7B, publicado por el usuario ambitionmagician (Radical Blueprinting Research, Dr. Brent Allen Jensen). Resuelve una tarea concreta: actuar como entrenador de tecnicas de estudio basadas en ciencia del aprendizaje (recuerdo activo, repeticion espaciada, intercalado, ejemplos resueltos), en lugar de ser un asistente generalista.

El modelo parte de una arquitectura transformer de 1.711.376.384 parametros (SmolLM2-1.7B) y se ha ajustado mediante un LoRA especializado de 500 pasos sobre una Jetson Orin Nano. Se distribuye en formato GGUF Q4_K_M (1,06 GB) y tambien como modelo de Ollama, lo que permite ejecutarlo en local con recursos muy modestos.

Su relevancia es doble: por un lado muestra un caso de especializacion vertical low-cost sobre un modelo pequeno; por otro, documenta de forma transparente una evaluacion con un conjunto sellado de 100 items, con una mejora medible frente al modelo base (token-F1 de 0,2057 a 0,2721, delta de +0,0664; NLL de 2,2306 a 1,8376). El autor advierte explicitamente que es un entrenador de metodo de estudio, no un tutor escolar, y que puede equivocarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base SmolLM2-1.7B, ajuste LoRA) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,06 GB); formato de distribucion en Ollama |
| Idiomas soportados | no disponible (los metadatos del Hub no declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors si el repo base/subido los incluye; no se detalla en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA (Low-Rank Adaptation) sobre HuggingFaceTB.SmolLM2-1.7B, un transformer de 1,7 mil millones de parametros desarrollado por HuggingFace. El entrenamiento del adaptador se realizo en 500 pasos (500/500) ejecutandose en una NVIDIA Jetson Orin Nano, lo que sugiere un ajuste de bajo coste orientado a un dominio estrecho: tecnicas de estudio y aprendizaje autorregulado.

El autor indica que el ajuste se evaluo con un conjunto sellado de 100 items no vistos durante el entrenamiento y con generacion codiciosa (greedy), reportando token-F1 y NLL. No se documentan en la informacion disponible el numero de tokens empleados, la composicion del dataset, ni si se aplico RLHF o DPO. La etiqueta "study-skills" y la tematica (recuperacion activa, repeticion espaciada, practica intercalada, ejemplos resueltos) apuntan a un dataset sintetico o curado especificamente para coaching de metodos de estudio, pero el detalle de su construccion no esta publicado en el fragmento disponible.

## Capacidades

- Generacion de texto en consultas sobre tecnicas de estudio: conversion de capitulos en preguntas de recuperacion, planificacion de revisiones espaciadas, uso de ejemplos resueltos, etc.
- Orientacion hacia el recuerdo activo y la verificacion honesta (distinguir reconocimiento de produccion desde cero).
- Respuesta con estilo "coaching method-first": primero propone metodo, luego responde.
- Comportamiento definido de rechazo a realizar trabajo evaluable por el usuario (se niega, por diseno, a resolver el ejercicio en su lugar).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible; los metadatos no declaran idiomas y la model card esta en ingles.

## Casos de uso

- Coach de tecnicas de estudio personal: el usuario formula una consulta generica ("como preparar un examen en una semana") y el modelo responde guiandolo hacia recuperacion activa y espaciado, gracias a su especializacion via LoRA.
- Apoyo a docentes y disenadores instruccionales: conversion de material de clase en preguntas de recuperacion y planes de revision espaciada para integrarlos en guias de asignatura.
- Integracion en aplicaciones educativas locales: su tamano (~1,1 GB en Q4_K_M) permite despliegue en escritorio, navegador via Ollama o en raspberry/Jetson, sin dependencia de nube.
- Asistente offline en entornos sin internet (aulas, bibliotecas, formacion en campo): al ejecutarse en Ollama localmente, sirve como guia de metodo sin enviar datos del usuario a servicios externos.
- Herramienta de estudio en terminal/CLI para estudiantes de posgrado: consultas rapidas sobre interleaving vs. blocked practice, o como estructurar sesiones de ejemplo resuelto.
- Evaluacion comparativa de especializacion low-cost: caso de estudio reproducible para investigadores que quieren medir el impacto de un LoRA de 500 pasos sobre un modelo base pequeno con un set sellado.
- Punto de partida para especializaciones adicionales: al compartir base SmolLM2-1.7B y licencia Apache 2.0, puede reusarse como plantilla para otros dominios de coaching educativo.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card. El autor reporta una evaluacion con 100 items sellados, generacion greedy, frente al modelo base:

| Metrica | Base (SmolLM2-1.7B) | Especialista | Delta |
|---|---|---|---|
| Token-F1 (set sellado, 100 items) | 0,2057 | 0,2721 | +0,0664 |
| NLL de referencia | 2,2306 | 1,8376 | -0,3930 |

Umbral de exito declarado por el autor: +0,05 sobre F1. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: en GGUF Q4_K_M (1,06 GB de pesos) el modelo cabe holgadamente en 2 GB de VRAM; para otras cuantizaciones no se dispone de datos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1050 Ti, RTX 2050/3050, RTX 4090, etc.); tambien puede ejecutarse en CPU. El ajuste se realizo sobre una Jetson Orin Nano, por lo que es viable en hardware de borde.
- Cabe en consumer GPU: si, con amplio margen en cualquier GPU con >=4 GB.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-study-skills`), llama.cpp (formato GGUF), y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, etc.).
- Latencia y throughput: no disponibles. Dado el tamano y la cuantizacion, cabria esperar decenas de tokens/s en GPU de gama media y en CPU moderna, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-study-skills | 1,71 B (LoRA sobre SmolLM2-1.7B) | no disponible | Token-F1 0,2721 en set sellado de 100 items | Apache 2.0 | HF + Ollama |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,71 B | 8 192 tokens (segun documentacion de SmolLM2, a confirmar en la fuente) | Token-F1 0,2057 en el mismo set sellado | Apache 2.0 | HF |
| SmolLM2-360M | ~0,36 B | 8 192 tokens (segun documentacion de SmolLM2, a confirmar) | no disponible para este set | Apache 2.0 | HF |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens (segun documentacion de Qwen2.5, a confirmar) | modelo generalista sin especializacion en estudio | Apache 2.0 | HF |

En comparativa fuera de dominio, modelos generalistas del mismo rango de parametros producen respuestas en torno a tecnicas de estudio sin entrenamiento especifico; el autor no aporta evaluaciones directas contra ellos.

## Limitaciones y advertencias

- El propio autor lo declara: es un entrenador de metodo de estudio, no un profesor, tutor ni orientador, y puede equivocarse; hay que verificar cualquier contenido importante con los materiales del curso.
- La mejora reportada (delta de +0,0664 en F1) procede de una distribucion sintetica en un set sellado de 100 items; no garantiza resultados academicos reales.
- Uso del corpus: no se documenta si el dataset del LoRA se ha construido sinteticamente, con datos de terceros o con licencias compatibles con Apache 2.0 en todas sus partes; conviene revisar el repositorio antes de uso comercial.
- No hay datos publicados sobre sesgos del modelo.
- Riesgo de alucinacion no medido; en un dominio especifico como pedagogia basada en evidencia conviene contrastar recomendaciones con literatura original.
- Longitud de contexto no explicitada en la model card ni en los metadatos del Hub; asume la del modelo base.
- Idiomas declarados: ninguno en los metadatos; el modelo card esta en ingles y la salida en castellano puede ser de calidad inferior.
- Comportamiento de rechazo intencional a resolver ejercicios: puede ser confundido por usuarios que esperen un asistente general.
- Etiqueta "endpoints_compatible" en Hub: segun los metadatos, el modelo es compatible con los endpoints de Hugging Face; no se han documentado pruebas especificas al respecto.
- No se ha confirmado el hardware del usuario: aunque el Q4_K_M cabe en casi cualquier equipo actual, otras cuantizaciones mayores no estan documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-study-skills
- Ejecucion via Ollama: `ollama run ambitionmagician/drbrentallenjensen-study-skills`
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kits y bibliotecas "Pro" del autor: https://drbrentallenjensen.gumroad.com
- Otros trabajos del autor: https://huggingface.co/ambitionmagician
- Licencia: https://huggingface.co/ambitionmagician/drbrentallenjensen-study-skills/blob/main/README.md (segun la model card; Apache 2.0)
- No se han encontrado papers, articulos tecnicos ni demos adicionales en la informacion disponible.
