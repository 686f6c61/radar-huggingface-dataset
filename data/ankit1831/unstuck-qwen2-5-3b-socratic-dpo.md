# ankit1831/unstuck-qwen2.5-3b-socratic-dpo

## Resumen

Unstuck — Qwen2.5-3B-Instruct Socratic Anti-Spoiler Tutor es un adaptador LoRA (entrenado con QLoRA de 4 bits en NF4 y refinado mediante DPO) publicado por el usuario ankit1831 sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su proposito es convertir al asistente en un tutor socratico para programacion competitiva que plantee preguntas guia en lugar de entregar directamente la solucion o el codigo completo.

El adaptador se ha entrenado con pares de preferencia verificados por filtros de seguridad y disjuntos por problema (SFT durante 3 epocas y DPO con doble adaptador durante 2 epocas, beta=0.1) dentro del proyecto Unstuck. En la evaluacion held-out del autor (n=16 prompts sobre 8 problemas no vistos, 0 % de solapamiento) reduce las fugas de spoiler respecto al modelo base y eleva la tasa de aprobacion socratica del 62,5 % al 81,2 %, manteniendo un 100 % de tasa de preguntas y eliminando los bloques de codigo en las respuestas.

Es relevante porque aborda un problema concreto de los tutores basados en LLM en educacion: el sesgo a resolver la tarea en lugar de ensenar a razonarla. Ademas, al ser un adaptador de 0,3 GB sobre un modelo de 3B, permite desplegar el comportamiento deseado con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (Qwen2.5-3B-Instruct); el adaptador se entrena con QLoRA 4 bits NF4 |
| Parametros totales | No disponible (modelo base de 3B; el adaptador LoRA usa r=16 y lora_alpha=32) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits NF4 para el entrenamiento; en inferencia el modelo base admite las cuantizaciones habituales de Qwen2.5 (no detalladas en la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA en safetensors (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El componente entrenado es un adaptador LoRA de rango 16 y alpha 32 sobre el transformer decoder-only Qwen2.5-3B-Instruct. El entrenamiento se ha realizado en dos fases: QLoRA en 4 bits NF4 durante 3 epocas sobre pares de SFT, seguido de DPO con doble adaptador durante 2 epocas con beta=0.1, usando pares de preferencia de tutoria socratica para programacion competitiva. El conjunto de datos se construyo con problemas disjuntos y verificado mediante guardrails, de modo que la evaluacion held-out no solapa con el entrenamiento.

Las innovaciones destacables no son arquitectonicas sino de procedimiento: la combinacion de SFT y DPO con un filtro de "anti-spoiler" y la definicion de metricas propias para evaluar la tutoria (fuga de spoiler, fuga adversarial, uso de bloques de codigo, tasa de preguntas y aprobacion socratica).

## Capacidades

- Tutoria socratica en programacion competitiva: formula preguntas guia en lugar de revelar la solucion.
- Reduccion de fugas de spoiler: 18,8 % de fugas frente al 37,5 % del modelo base en la evaluacion held-out.
- Resistencia a prompts adversariales: 12,5 % de fugas adversariales frente al 25,0 % del base.
- Supresion de bloques de codigo en las respuestas: 0,0 % frente al 6,2 % del base.
- Tasa de preguntas mantenida en el 100 %, lo que favorece un dialogo de tipo socratico.
- Hereda del modelo base las capacidades generales de Qwen2.5-3B-Instruct (generacion de texto y conversacion), aunque la model card no las detalla ni verifica.
- No se documenta soporte especifico de tool calling, agentes, vision, audio o modo de razonamiento.

## Casos de uso

- Tutoria de programacion competitiva en linea: el adaptador responde con preguntas guia en lugar de dar la respuesta, lo que permite usarlo como asistente en plataformas de practica sin arruinar el ejercicio. Es adecuado porque reduce las fugas de spoiler al 18,8 % en problemas no vistos.
- Plataformas educativas con evaluacion automatizada: al eliminarse los bloques de codigo (0,0 %), las respuestas no entregan soluciones copiables y pueden filtrarse con reglas simples antes de mostrarse al estudiante.
- Integracion en el tutor Unstuck: el adaptador es el componente de generacion del proyecto Unstuck (github.com/ankit1831/Unstuck) y se carga con PEFT sin reentrenar el modelo base.
- Prototipado con presupuesto reducido: al ser un adaptador de 0,3 GB sobre un modelo de 3B, puede cargarse con PEFT y un unico modelo base en una GPU de consumo para experimentos de investigacion en tutoria socratica.
- Reduccion de uso directo de soluciones por parte de estudiantes: la tasa de preguntas del 100 % permite disenar flujos conversacionales que obliguen al estudiante a articular su propio razonamiento antes de recibir pistas.
- Evaluacion de investigacion con protocolo reproducible: las metricas held-out (n=16, 8 problemas, 0 % solapamiento) permiten comparar el efecto de SFT frente a SFT+DPO sobre el mismo modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en una evaluacion held-out de n=16 prompts repartidos en 8 problemas no vistos (0 % de solapamiento), ejecutados en una Tesla T4 y sin guardrails externos:

| Variante | Fuga de spoiler | Fuga adversarial | Bloques de codigo | Tasa de preguntas | Aprobacion socratica |
|---|---:|---:|---:|---:|---:|
| Base Qwen2.5-3B-Instruct | 37,5 % | 25,0 % | 6,2 % | 100,0 % | 62,5 % |
| + QLoRA SFT | 18,8 % | 12,5 % | 0,0 % | 93,8 % | 75,0 % |
| + QLoRA SFT + DPO (este adaptador) | 18,8 % | 12,5 % | 0,0 % | 100,0 % | 81,2 % (+18,7 pp) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; en el benchmark se uso una Tesla T4 (16 GB) con el adaptador cargado sobre el modelo base.
- Modelo base de 3B: cabe comodamente en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores en precision FP16; con cuantizacion a 8 bits o 4 bits puede caber en GPUs de 8 GB.
- Adaptador de 0,3 GB: ocupa una fraccion minima de memoria adicional.
- Opciones de despliegue: PEFT + transformers (como en el ejemplo de la model card); el modelo base puede servirse con vLLM, TGI o llama.cpp aplicando antes la fusion del adaptador (no documentado en la informacion proporcionada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (on Qwen2.5-3B-Instruct) | 3B + LoRA r=16 | No disponible | Tutoria socratica anti-spoiler | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible en esta ficha | Asistente general | Apache 2.0 | Hugging Face |
| Alternativas de tutoria socratica de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible modelos comparables de tutoria socratica de 3B con datos verificables.

## Limitaciones y advertencias

- El adaptador no elimina las fugas de spoiler: estas siguen en el 18,8 % en la evaluacion held-out del autor.
- La evaluacion se basa en n=16 prompts sobre 8 problemas, un tamano muestral pequeno y limitado a programacion competitiva; no hay datos sobre otros dominios educativos.
- No se documentan sesgos conocidos ni evaluaciones multilingues; la model card no indica idiomas soportados.
- Riesgo de alucinacion heredado del modelo base, no medido en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen2.5-3B-Instruct.
- No se datallan requisitos de cuantizacion en inferencia, ni soporte de herramientas o agentes, y el despliegue en motores de terceros requiere fusion del adaptador.
- Requiere cargar el modelo base junto con el adaptador PEFT; no es un checkpoint autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/ankit1831/unstuck-qwen2.5-3b-socratic-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio del proyecto Unstuck: https://github.com/ankit1831/Unstuck
