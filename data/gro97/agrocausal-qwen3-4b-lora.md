# Gro97/AgroCausal-Qwen3-4B-LoRA

## Resumen

AgroCausal-Qwen3-4B-LoRA es un adaptador LoRA de instrucciones desarrollado por el usuario Gro97 sobre el modelo base Qwen/Qwen3-4B-Base, orientado a razonamiento agronomico condicionado por evidencia. El objetivo declarado es especializar un modelo compacto de 4B parametros para discriminar entre mecanismos de estres vegetal, separar observaciones descriptivas de evidencia causal y ejecutar decisiones agronomicas cuantitativas bajo supuestos explicitos. El autor lo describe como un checkpoint de investigacion y no como un asesor agronomico validado en campo.

El adaptador se entrena con instrucciones supervisadas en formato chat sobre un corpus sintetico de 12.000 ejemplos (AgroCausal-V1-12000) que cubre 44 familias procedimentales, con 4.800 ejemplos de diagnostico mecanistico y 7.200 cuantitativos. La relevancia actual reside en que demuestra un flujo de especializacion barato (LoRA de rango 64) sobre un modelo abierto de 4B, pero con un marco de evaluacion debil: el unico resultado publicado es una tasa de preferencia del 70,81% frente al base en la propia tarea del evaluador, sin exactitud en un conjunto retenido independiente.

El repositorio pesa 0,5 GB y contiene unicamente los pesos del adaptador (no un modelo fusionado), por lo que requiere cargar Qwen/Qwen3-4B-Base con PEFT. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 64 (tamano de repo 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, no fusionado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realizo mediante instrucciones supervisadas en formato chat, con 2 epocas, rango LoRA 64 y alpha 128, dropout 0, tasa de aprendizaje 1e-5, programador coseno con ratio minimo 0,1 y 0,5 ciclos, warmup 0,07, recorte de gradiente 1, weight decay 0,04 y entrenamiento solo sobre las respuestas (train on inputs = False). Los modulos objetivo son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El autor indica que la revision exacta del base, el tamano de lote efectivo y la semilla no se proporcionaron, por lo que no se reclama reproducibilidad exacta.

Los datos de entrenamiento son completamente sinteticos: el corpus original AgroCausal-V1 contiene 12.000 ejemplos de entrenamiento, 480 de desarrollo y 720 de prueba, repartidos en 44 familias procedimentales (4.800 de diagnostico mecanistico y 7.200 cuantitativos). La plataforma de entrenamiento aplico aumento de datos cuyo contenido exacto y calidad no han sido verificados de forma independiente. Una auditoria del dataset parseo 13.200 registros sin duplicados exactos de prompt y recalculo salidas seleccionadas en 8.130 registros, no todas las respuestas ni diagnosticos. No se menciona RLHF ni DPO; el metodo es exclusivamente SFT con LoRA.

## Capacidades

- Generacion de texto en ingles con formato conversacional (chat).
- Razonamiento agronomico condicionado por evidencia: distincion entre observaciones descriptivas y evidencia causal.
- Diagnostico mecanistico de estres vegetal (comparacion entre mecanismos competidores).
- Calculo agronomico cuantitativo bajo supuestos explicitos (por ejemplo, correccion de humedad en lotes de grano, masas de venta, agua eliminada).
- Razonamiento multi-paso dentro de un mismo turno, orientado a problemas procedimentales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el adaptador se declara solo para text-generation.

## Casos de uso

- Correccion de humedad y calculo de masa comercial de grano: el modelo recibe peso inicial, humedad inicial y humedad objetivo, y devuelve masa de venta y agua eliminada bajo el supuesto de ausencia de perdida de materia seca. Es adecuado porque el corpus de entrenamiento incluye 7.200 ejemplos cuantitativos de este tipo.
- Clasificacion de mecanismos de estres en cultivos: dado un conjunto de sintomas y observaciones de campo, el adaptador compara hipotesis (deficit hidrico, carencia nutricional, fitotoxicidad) y explicita que evidencia falta para decidir. Util como asistente de triaje en herramientas de extension agraria.
- Generacion de informes tecnicos con supuestos explicitos: el modelo produce respuestas que separan datos observados de inferencias, lo que facilita la revision humana en informes de diagnostico.
- Prototipado de asistentes conversacionales de soporte agronomico en ingles: al ser un adaptador de 0,5 GB sobre un base de 4B, se puede desplegar en una unica GPU consumer para demos internas.
- Evaluacion comparativa de tecnicas de especializacion: sirve como caso de estudio reproducible de SFT con LoRA sobre Qwen3-4B para investigacion en adaptacion de dominio.
- Filtrado previo de consultas agronomicas: puede usarse como primera capa para reformular preguntas ambiguas en terminos cuantitativos (variables, unidades, supuestos) antes de pasarlas a un sistema mayor.
- Generacion de ejercicios y problemas sinteticos de agronomia cuantitativa para docencia, siempre con revision humana por el riesgo de alucinacion numerica.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Tasa de preferencia mejor tarea (AutoScientist) | 70,81% |
| Tasa de preferencia objetivo | 70% |
| Iteraciones de optimizacion completadas | 1 de 3 |
| Exactitud en conjunto retenido independiente | No medida |
| Tasa de victoria de dominio y puntuacion normalizada | Sin confirmar |
| Rango en leaderboard | No se reclama ninguno |

El valor exacto de la ejecucion es `best_win_rate = 0.7081`, reportado por la API de Adaption. El panel mostro aproximadamente 71% adaptado frente a 29% base en su propia evaluacion de tarea. El autor advierte que la diferencia de unos 42 puntos porcentuales no es un incremento de exactitud medido, que no se dispone de tamano de muestra, incertidumbre del evaluador ni resultados emparejados por item, y que el resultado no establece significancia estadistica, calibracion ni generalizacion a explotaciones reales. Los conjuntos de desarrollo y prueba comparten familias generadoras con el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en bfloat16 para el base de 4B mas el adaptador; aproximadamente 3-4 GB con cuantizacion de 4 bits del base (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para inferencia holgada en bfloat16; RTX 3090/4080 suficientes con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits y en tarjetas de 12-16 GB en bfloat16 con margen.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador, aunque el base Qwen3-4B-Base puede servirse con ellos tras fusionar el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio contiene solo el adaptador; es necesario descargar Qwen/Qwen3-4B-Base y cargarlo con PeftModel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgroCausal-Qwen3-4B-LoRA | 4B base + LoRA r64 | No disponible | Agronomia causal, ingles | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3-4B-Base | 4B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Alternativas de dominio agronomico de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados que permitan comparar este adaptador con otros modelos agronomicos de tamano similar; la unica comparacion reportada es frente a su propio base en la evaluacion interna de la plataforma (70,81% de preferencia).

## Limitaciones y advertencias

- El autor declara explicitamente que es un checkpoint de investigacion y no un asesor agronomico validado en campo.
- No hay exactitud medida en un conjunto retenido independiente; el 70,81% de preferencia procede del evaluador de la propia plataforma, sin intervalos de confianza ni resultados emparejados.
- Los conjuntos de desarrollo y prueba comparten familias generadoras con el entrenamiento, y los ejemplos generados por la plataforma no se auditaron por solapamiento.
- Todos los datos son sinteticos; las plantillas repetidas y los supuestos sinteticos limitan la interpretacion.
- No se ha realizado revision agronomica independiente.
- Riesgo de alucinacion en calculos numericos y diagnosticos: no usar como unica base para aplicacion de pesticidas, dosificacion de fertilizantes, diagnostico de cultivos o intervenciones costosas.
- Idioma limitado al ingles; no se declara soporte de castellano.
- La plantilla de chat original del entrenamiento no esta confirmada de forma independiente; conviene usar el tokenizer exportado con el adaptador y mantener el mismo renderizado de prompt entre base y adaptado.
- No se proporcionaron revision exacta del base, tamano de lote efectivo ni semilla, por lo que no se garantiza reproduccion exacta del entrenamiento.
- El adaptador no esta fusionado: requiere cargar el base y PEFT, lo que anade complejidad de despliegue frente a un modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gro97/AgroCausal-Qwen3-4B-LoRA
- Dataset AgroCausal V1: https://huggingface.co/datasets/Gro97/AgroCausal-V1-12000
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio PEFT: https://github.com/huggingface/peft
