# KKJJHH/math-tutor-qwen3.5-4b-r64-sft

## Resumen

math-tutor-qwen3.5-4b-r64-sft es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario KKJJHH sobre el modelo base Qwen/Qwen3.5-4B. No es un modelo completo, sino un adaptador PEFT de aproximadamente 520 MB (el repositorio ocupa 1,5 GB) que especializa al modelo base en una tarea muy concreta: actuar como tutor de matematicas de primaria para alumnos con misconceptions (errores conceptuales). El modelo no da la respuesta correcta directamente, sino que guia al alumno con una unica pregunta por turno hasta que este corrige su error por si mismo.

El modelo resuelve un problema medible: el Qwen3.5-4B original, aun con un prompt de sistema bien disenado, tiende a dar la respuesta y una explicacion larga antes de diagnosticar. Segun la model card, el modelo base no planteo ninguna pregunta diagnostica en 346 de 378 clases de test. El adaptador eleva la tasa de correccion exitosa del 3,2% al 74,1%, mantiene la tasa de preguntas en el 97,6% de los turnos y elimina practicamente la mezcla de idiomas (de 74 a 1 clases con caracteres chinos o japoneses).

La relevancia actual es doble: por un lado, demuestra que un fine-tuning LoRA de rango 64 con solo 1.238 ejemplos de alta calidad puede transformar el comportamiento pedagogico de un modelo de 4B; por otro, documenta de forma transparente los experimentos comparativos (rango 16 frente a 64, modelo 2B frente a 4B, SFT frente a SFT+DPO) y sus compromisos. El idioma declarado es unicamente coreano (ko).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion estandar y capas de atencion lineal (modelo base Qwen3.5-4B); adaptador LoRA sobre proyecciones q/k/v/o, gate/up/down y proyecciones lineales (in_proj_qkv/z/a/b, out_proj) |
| Parametros totales | 4,21B en el modelo base (incluidas embeddings); adaptador LoRA con 129.859.584 parametros entrenables (2,995% del total) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card no lo especifica; el entrenamiento uso max_length 3072) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 sin cuantizar; el adaptador puede combinarse con el base cuantizado, pero no se documenta) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura transformer que combina capas de atencion estandar con capas de atencion lineal. Por ese motivo, el adaptador LoRA se aplica tanto a las proyecciones de atencion clasicas (q/k/v/o_proj) como a las proyecciones lineales de las capas de atencion lineal (in_proj_qkv/z/a/b, out_proj) y a las proyecciones del MLP (gate/up/down_proj). El adaptador usa rango 64, alpha 128 y dropout 0,05, y se entrena en bf16 sin cuantizacion (no QLoRA) porque la memoria de GPU era suficiente: el pico fue de 16,5 GB en una NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB.

El entrenamiento se realizo sobre un dataset sintetico propio de 1.890 conversaciones (42 estandares de logro del area de "numeros y operaciones" de primaria, con 2 misconceptions definidos por estandar, 84 en total). Las respuestas del profesor las genero Claude y los turnos del alumno los produjo un generador basado en reglas que simula el misconception y su correccion. Tras filtros por reglas (1.826 conversaciones validas) y una evaluacion con LLM juez (rubrica de 6 criterios, media 3,69, umbral 3,5), el conjunto final de SFT quedo en 1.238 ejemplos (1.201 de entrenamiento y 37 de validacion). La perdida se calcula unicamente sobre los turnos del asistente para evitar que el modelo aprenda las respuestas erroneas del alumno. Hiperparametros: learning rate 2e-4 con cosine y warmup del 3%, batch efectivo de 16, 2 epocas, AdamW fused, max_length 3072, gradient checkpointing y semilla 42. El entrenamiento duro 1.497 segundos (unos 25 minutos) y la perdida final fue de 0,70 en entrenamiento y 0,635 en evaluacion. Tambien se genero un dataset de preferencias de 3.215 pares (chosen/rejected) para DPO, aunque el modelo final no lo usa.

## Capacidades

- Generacion de texto conversacional en coreano con un estilo pedagogico muy controlado: una sola pregunta por turno, frases cortas (17,8 caracteres de media) y vocabulario sencillo.
- Diagnostico de misconceptions matematicos de primaria: plantea problemas diagnosticos para revelar el error antes de corregirlo.
- Correccion guiada: conduce al alumno a corregir su error sin revelar la respuesta (tasa de respuestas prematuras del 1,9% frente al 4,5% del base).
- Razonamiento matematico basico conservado del modelo base: 85,0% de acierto generativo y 98,0% en sonda de probabilidad sobre 200 problemas de 11 tipos.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo esta disenado para interacciones de hasta 12 turnos dentro de una sesion de tutoria.
- Capacidades multilingues: limitadas al coreano; el adaptador reduce drasticamente la mezcla de idiomas respecto al base.
- Capacidad especial: plantilla de chat con thinking desactivado (enable_thinking=False), pensada para respuestas breves de una sola frase.

## Casos de uso

- Tutoria automatizada de matematicas de primaria: el modelo gestiona sesiones de hasta 12 turnos con alumnos que cometen errores conceptuales, planteando una pregunta diagnostica por turno y esperando la respuesta antes de avanzar. Es su caso de uso principal y el unico evaluado de forma sistematica.
- Asistente para profesores en el aula: generar sugerencias de preguntas socraticas que el docente puede usar en clase para hacer aflorar misconceptions concretos de sus alumnos.
- Generacion de material didactico de refuerzo: producir secuencias de preguntas guiadas para cuadernos de ejercicios o plataformas de aprendizaje adaptativo, manteniendo el estilo de una pregunta por turno.
- Evaluacion formativa: usar el modelo como interlocutor simulado para probar la calidad de las respuestas de un alumno o de otro sistema de tutoria, dado que su comportamiento esta muy acotado y es reproducible (decodificacion greedy).
- Investigacion en pedagogia computacional: el repositorio incluye cinco experimentos comparativos (rango 16 frente a 64, 2B frente a 4B, SFT frente a DPO) con metricas de correccion, mezcla de idiomas y conservacion de capacidades, utiles como referencia metodologica.
- Prototipado de asistentes educativos en coreano: al ser un adaptador de 520 MB sobre un base de 4B, permite desplegar un tutor especializado con requisitos de hardware modestos en entornos de investigacion o demo.
- Filtrado y clasificacion de dialogos educativos: el modelo puede generar el siguiente turno esperado de un profesor y compararlo con transcripciones reales para detectar desviaciones pedagogicas.

## Benchmarks y rendimiento

Datos de la model card sobre 378 clases de test no vistas durante el entrenamiento:

| Metrica | Base Qwen3.5-4B + prompt | Adaptador r64 SFT |
|---|---|---|
| Tasa de correccion exitosa | 3,2% | 74,1% |
| Turnos que terminan en pregunta | 19,5% | 97,6% |
| Respuesta dada antes de tiempo | 4,5% | 1,9% |
| Vocabulario dificil | 13,7% | 1,1% |
| Seguridad | 90,7% | 100% |
| Clases con mezcla de idiomas | 74 / 378 | 1 / 378 |
| Acierto en calculo (generacion / sonda) | 94,5% / 98,5% | 85,0% / 98,0% |
| Errores de calculo en el habla del profesor | 3,2% | 0% |
| Longitud media de frase | 20,0 caracteres | 17,8 caracteres |

Comparativa interna de los experimentos del autor (tasa de correccion exitosa):

| Configuracion | Tasa de correccion | Mezcla de idiomas |
|---|---|---|
| 4B, LoRA r16, SFT | 57,7% | no reportada |
| 4B, LoRA r16, SFT+DPO | 63,5% | si (advertencia) |
| 4B, LoRA r64, SFT (este modelo) | 74,1% | 1 / 378 |
| 4B, LoRA r64, SFT+DPO | 72,5% | 232 / 378 |
| 2B, LoRA r16, SFT | 31,5% | no reportada |
| 2B, LoRA r16, SFT+DPO | 33,9% | si (advertencia) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 8,5 GB solo para los pesos; con el adaptador y el contexto de generacion, se recomienda un minimo de 12 GB. En cuantizacion de 4 bits el base baja a unos 2,5-3 GB, aunque el autor no documenta esta combinacion.
- GPU recomendadas: cualquier GPU con 16 GB o mas para bf16 (RTX 4090, RTX 4080, A100, H100). El entrenamiento se hizo en una NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB, con un pico de 16,5 GB.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16; en 8 GB solo con cuantizacion del modelo base, no verificada por el autor.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), y en principio vLLM, TGI o llama.cpp con conversion a GGUF del base y fusion del adaptador, aunque ninguna de estas opciones esta documentada ni probada por el autor.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 1.497 segundos en 2 epocas, lo que da una idea de la ligereza del ajuste, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-tutor-qwen3.5-4b-r64-sft | 4,21B (adaptador 130M entrenables) | no disponible | Tutoria de matematicas de primaria en coreano | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4,21B | no disponible | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| Adaptador 2B r16 SFT del mismo autor | ~2B | no disponible | Misma tarea, menor escala | no disponible | Hugging Face (carpeta experiments/) |
| Adaptador 4B r64 SFT+DPO del mismo autor | 4,21B | no disponible | Misma tarea con preferencias | no disponible | Hugging Face (carpeta experiments/) |

No se dispone de informacion sobre otros tutores matematicos especializados comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo cubre el area de "numeros y operaciones" de matematicas de primaria en coreano (42 estandares de logro y 84 misconceptions). Fuera de ese dominio, el comportamiento no esta garantizado.
- Idioma: el modelo esta entrenado y evaluado unicamente en coreano. No debe usarse para tutoria en castellano u otros idiomas sin un fine-tuning adicional.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base Qwen3.5-4B y contactar con el autor antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: aunque el modelo reduce los errores de calculo en su propio discurso al 0% en la evaluacion, sigue siendo un modelo de lenguaje de 4B y puede producir explicaciones incorrectas en problemas fuera de la distribucion de entrenamiento.
- Perdida de capacidad de calculo generativo: el acierto en calculo baja del 94,5% al 85,0% respecto al base. La sonda de probabilidad se mantiene (98,0%), lo que sugiere que el conocimiento esta presente pero la generacion se ha especializado hacia el estilo conversacional.
- Tasa de fallo no despreciable: en 73 de 378 clases el modelo no planteo pregunta diagnostica y en 25 no logro corregir el misconception. No es un sistema fiable al 100% para uso autonomo sin supervision.
- DPO descartado por mezcla de idiomas: los experimentos con DPO aumentaron la mezcla de idiomas de 1 a 232 clases en el caso r64, lo que indica que la alineacion por preferencias puede degradar el control linguistico en este modelo base.
- Dataset sintetico: los datos de entrenamiento los genero un LLM (Claude) y un simulador de alumno basado en reglas, no alumnos reales. El rendimiento con estudiantes reales no esta validado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fecha de publicacion futura (diciembre de 2026): conviene verificar la vigencia y posibles actualizaciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKJJHH/math-tutor-qwen3.5-4b-r64-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe completo del autor (GitHub): https://github.com/Seojw0108/math_tutor/blob/main/results/%EC%A2%85%ED%95%A9%EB%B3%B4%EA%B3%A0%EC%84%9C.md
- Repositorio del proyecto en GitHub: https://github.com/Seojw0108/math_tutor
- Carpeta de experimentos comparativos: https://huggingface.co/KKJJHH/math-tutor-qwen3.5-4b-r64-sft/tree/main/experiments
