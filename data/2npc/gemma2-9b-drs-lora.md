# 2npc/gemma2-9b-drs-lora

## Resumen

`2npc/gemma2-9b-drs-lora` es un adaptador LoRA de aproximadamente 108 MB que convierte el modelo base `google/gemma-2-9b-it` en un parser de estructuras de representacion del discurso (DRS, Discourse Representation Structure) para ingles. El modelo recibe una frase y devuelve su significado formal en notacion SBN (Simple Box Notation), el formato empleado por el Parallel Meaning Bank. Lo publica el usuario 2npc y esta pensado como herramienta especializada de analisis semantico, no como modelo de proposito general.

La relevancia practica es acotada pero clara: el parsing DRS es una tarea de linguistica computacional que normalmente requiere pipelines especializados, y aqui se resuelve con un ajuste fino ligero sobre un modelo instruct de 9.000 millones de parametros. El adaptador se entrena con LLaMA-Factory sobre un dataset de pares texto-DRS en formato SBN y se sirve mediante PEFT junto al modelo base, que se descarga por separado.

Al ser un adaptador LoRA, hereda la arquitectura, el contexto y las capacidades del Gemma 2 9B instruct original, pero su comportamiento queda restringido a la tarea de parsing. La licencia es la de Gemma, lo que impone las condiciones de uso de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Gemma 2 9B instruct) |
| Parametros totales | ~9.000 millones (modelo base); adaptador LoRA de ~108 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma 2 9B; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite bf16 y cuantizaciones estandar) |
| Idiomas soportados | ingles (la tarea de parsing esta disenada para texto en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-2-9b-it`, un transformer decoder de aproximadamente 9.000 millones de parametros. El ajuste se realiza con LoRA de rango 8, alpha 16 y dropout 0, con modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`, es decir, se adaptan tanto las proyecciones de atencion como las del bloque feed-forward.

El entrenamiento usa el dataset `DRS_parsing_gold` de LLaMA-Factory: texto en ingles emparejado con DRSs dorados en formato SBN. Se ejecutan 10 epocas (2.980 pasos) con tasa de aprendizaje 1e-4, schedule coseno y 10 % de warmup, batch efectivo 32 (4 GPUs x 1 x acumulacion de gradiente 8), precision mixta bf16 y semilla 42. La perdida final de entrenamiento es 0,0077 y la de evaluacion 0,0361. El stack es LLaMA-Factory, PEFT 0.11.1, Transformers 4.44.0 y PyTorch 2.2.0. No se documenta el volumen de tokens ni la composicion exacta del dataset.

## Capacidades

- Parsing DRS: convierte una frase en ingles en su representacion semantica en notacion SBN, incluyendo roles (Agent, Time, Theme, Result) y referencias a synsets de WordNet (por ejemplo, `male.n.02`, `organize.v.03`).
- Procesamiento por lotes: admite entrada y salida en JSON para parsear muchas frases en una sola ejecucion.
- Generacion de texto restringida a la tarea: no esta pensada para conversacion general, codigo ni matematicas; su comportamiento esta condicionado al prompt de parsing.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles en la tarea de parsing; el modelo base soporta mas idiomas pero el adaptador no fue entrenado para ellos.
- Capacidad especial: modo de generacion determinista recomendado (`do_sample=False`) para reproducibilidad del parseo.

## Casos de uso

- Analisis semantico en investigacion linguistica: el modelo produce DRS en SBN para corpus en ingles, lo que permite anotar automaticamente datasets de semantica formal y comparar con anotaciones doradas del Parallel Meaning Bank.
- Construccion de pipelines de PNL: integracion como etapa de representacion del significado previa a tareas de inferencia textual o traduccion semantica, sustituyendo parsers DRS tradicionales por un modelo neuronal.
- Extraccion de estructura evento-participante: identificar agentes, tiempos, temas y resultados en frases para alimentar bases de conocimiento o grafos de eventos.
- Prototipado de sistemas de comprension lectora: usar el DRS generado como representacion intermedia para razonamiento sobre el significado de oraciones en ingles.
- Evaluacion de modelos de semantica: servir como baseline o referencia al comparar aproximaciones neuronales al parsing DRS frente a sistemas simbolicos.
- Docencia en linguistica computacional: herramienta practica para que estudiantes visualicen la representacion formal del significado de una frase y comparen con la notacion SBN.
- Anotacion asistida: generar borradores de DRS que un linguista revise posteriormente, reduciendo el coste de anotacion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de entrenamiento y evaluacion (train loss 0,0077; eval loss 0,0361), sin metricas estandar como MMLU, HumanEval o GSM8K, ni metricas especificas de parsing DRS (por ejemplo, exact match o F1 sobre SBN).

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 24 GB en bf16 con el modelo base cargado junto al adaptador.
- GPU recomendadas: A100, L4, RTX 3090 o RTX 4090 (segun la model card).
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con 24 GB; no en GPUs con menos memoria.
- Opciones de despliegue: transformers + PEFT (ruta documentada); tambien es posible fusionar el LoRA (`merge_and_unload`) y servir el modelo resultante con vLLM u otras herramientas compatibles con Gemma 2.
- Latencia y throughput: no disponibles. La model card advierte que las maquinas solo-CPU y los Mac son demasiado lentos para uso practico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2npc/gemma2-9b-drs-lora | ~9.000 M (base) + LoRA | no disponible | Parsing DRS (SBN) | Gemma Terms | Hugging Face |
| google/gemma-2-9b-it | ~9.000 M | no disponible en esta ficha | Modelo instruct general | Gemma Terms | Hugging Face |
| Parsers DRS simbolicos (p. ej. Boxer) | no aplica | no aplica | Parsing DRS | variable | Software academico |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. Los parsers simbolicos como Boxer cubren la misma tarea pero con enfoque basado en reglas, sin que se hayan publicado comparaciones directas en la model card.

## Limitaciones y advertencias

- Sesgos: al derivar de Gemma 2, puede heredar sesgos presentes en los datos del modelo base, aunque la tarea de parsing acota la generacion.
- Riesgo de alucinacion: el modelo puede producir synsets o roles invalidos en frases complejas o fuera de dominio; no se documenta una validacion formal de la salida.
- Limitaciones de idioma: el adaptador esta entrenado para ingles; su uso con otros idiomas no esta soportado.
- Limitaciones de contexto: la longitud de contexto no se declara en la model card y el rendimiento en frases largas no esta documentado.
- Restricciones de licencia: es un derivado de Gemma y queda sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, incluida la necesidad de aceptar la licencia del modelo base en Hugging Face.
- Requisito de prompt exacto: la model card insiste en mantener el mismo layout de prompt y la misma instruccion de entrenamiento; desviarse puede degradar la salida.
- Entorno de ejecucion: requiere GPU con al menos 24 GB; el uso en CPU o Mac no es practico.
- Madurez: el repositorio tiene pocas descargas (36) y un solo like, sin senales de adopcion amplia ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2npc/gemma2-9b-drs-lora
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Tokens de Hugging Face: https://huggingface.co/settings/tokens
- PyTorch (instalacion con CUDA): https://pytorch.org
