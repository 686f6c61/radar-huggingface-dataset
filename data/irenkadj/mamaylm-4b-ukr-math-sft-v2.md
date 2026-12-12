# irenkadj/mamaylm-4b-ukr-math-sft-v2

## Resumen

MamayLM-4B UKR Math SFT v2 es un adaptador LoRA de tipo SFT (supervised fine-tuning) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario irenkadj en el contexto del curso de Inteligencia Artificial 2026 de la UCU. El adaptador especializa el modelo base para resolver problemas de matematicas de quinto de primaria en ucraniano, generando razonamientos paso a paso y terminando con una linea de respuesta en formato canonico (`Відповідь: <numero>`).

El modelo resuelve un problema muy concreto: la resolucion de problemas aritmeticos verbales en ucraniano con verificacion exacta de la respuesta final. Su relevancia radica en que demuestra como un adaptador pequeno (0,1 GB de pesos LoRA) mejora sustancialmente la precision de un modelo base de 4B parametros en una tarea especifica, pasando de 0,882 a 0,955 de exactitud en un split de validacion fijo de 915 problemas.

La arquitectura subyacente es Gemma 3 (transformer multimodal con torre de vision, aunque esta no se entrena en el adaptador), con 4B parametros y ventana de contexto no especificada en la informacion disponible. El adaptador se distribuye en formato PEFT/safetensors y esta pensado para cargarse sobre el modelo base mediante la libreria `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), adaptador LoRA sobre el modelo base |
| Parametros totales | 4B (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length 1024; generacion limitada a 512 tokens nuevos) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; se recomienda bf16 o float32 por riesgo de overflow en float16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo basado en Gemma 3 de 4B parametros con capacidad multimodal (torre de vision), aunque el adaptador solo entrena el decoder de texto. La configuracion LoRA emplea r=16, alpha=32, dropout 0,05 y se aplica a las proyecciones q/k/v/o y gate/up/down del decoder de texto. El entrenamiento usa TRL `SFTTrainer` en formato prompt-completion, con perdida calculada unicamente sobre la solucion, 2 epocas, learning rate 2e-4, schedule coseno, 5% de warmup, batch 4 con acumulacion de gradiente 4, bf16, gradient checkpointing, longitud maxima 1024 y semilla 42.

Los datos de entrenamiento proceden del `train.csv` del curso (611 problemas de quinto de primaria, excluyendo el split de validacion de 915 problemas). Las soluciones fueron generadas por el profesor google/gemma-3-27b-it con un prompt de chain-of-thought en ucraniano, 6 muestras por problema (temperatura 0,7, top-p 0,95, hasta 768 tokens nuevos, via vLLM). El filtrado conserva solo las muestras cuya linea final coincide con la respuesta de referencia tras normalizacion; los problemas no resueltos por el profesor recibieron una segunda ronda con pistas del dataset. La seleccion final toma hasta 2 soluciones correctas distintas por problema, priorizando muestras con prompt simple y luego las mas cortas (longitud mediana de solucion reducida de 212 a 179 caracteres), lo que produjo 1207 ejemplos. El 10% (122 ejemplos) se reservo para seleccion de checkpoint por eval loss, quedando 1085 ejemplos de entrenamiento. No se usaron modelos propietarios. La precision del profesor fue de 0,97 y los 611 problemas obtuvieron al menos una solucion correcta.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso en ucraniano.
- Resolucion de problemas aritmeticos verbales de quinto de primaria: division con resto, MCD, resta con numeros de varias cifras, tests de divisibilidad, resta con decimales.
- Formato de salida controlado: termina con `Відповідь: <numero>` en formato canonico (entero, decimal con punto o fraccion irreducible a/b).
- Soporte de chat template del modelo base (Gemma 3) mediante `apply_chat_template`.
- Capacidad multimodal heredada del modelo base (torre de vision), aunque no entrenada en el adaptador.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues limitadas al ucraniano para esta tarea; el modelo base puede tener otras, pero el adaptador solo se entreno en ucraniano.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto de primaria en ucraniano: el adaptador genera el razonamiento paso a paso y una respuesta final en formato canonico, lo que permite comparar automaticamente con la solucion de referencia mediante exact match.
- Generacion de soluciones explicadas para plataformas educativas: dado un problema verbal, el modelo produce una cadena de razonamiento en ucraniano que puede mostrarse al alumno como explicacion, con la respuesta final aislada en la ultima linea.
- Evaluacion de modelos base en tareas aritmeticas: el adaptador sirve como referencia de fine-tuning ligero (0,1 GB) para medir la mejora de un modelo de 4B en una tarea concreta frente a su version base con prompt chain-of-thought.
- Prototipado de asistentes de estudio en ucraniano: integrado en un pipeline de `transformers` + `peft`, permite construir un tutor que resuelve problemas de aritmetica basica con formato de salida predecible.
- Investigacion sobre seleccion de datos de destilacion: el adaptador documenta una metodologia reproducible (profesor grande, filtrado por exact match, seleccion de las soluciones mas cortas) que puede replicarse en otras tareas y idiomas.
- Docencia y cursos de IA: sirve como ejemplo completo de SFT con LoRA, TRL y PEFT para estudiantes que necesitan ver el ciclo completo de generacion de datos sinteticos, filtrado, entrenamiento y evaluacion.

## Benchmarks y rendimiento

Resultados reportados por el autor en un split de validacion fijo de 915 problemas del `train.csv` del curso, con exact match en el formato canonico de respuesta y decodificacion greedy:

| Modelo | Precision en validacion |
|---|---|
| MamayLM-4B base, prompt chain-of-thought | 0,882 |
| MamayLM-4B + adaptador SFT v1 | 0,963 |
| MamayLM-4B + este adaptador (v2), mismo prompt | 0,955 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-10 GB de VRAM; el adaptador LoRA anade un coste marginal (0,1 GB en disco). En cuantizacion de 4 bits el modelo base podria caber en torno a 3-4 GB, aunque no se documentan cuantizaciones especificas para este adaptador.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en bf16 sin cuantizar; RTX 3090/4080 tambien son viables para el modelo base en bf16.
- Cabe en GPU de consumo: si, en GPUs con al menos 12 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4070, etc.); en cuantizacion de 4 bits podria caber en GPUs de 8 GB, aunque no se documenta.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card); vLLM se uso para generar los datos de entrenamiento con el profesor, pero no se documenta su uso con el adaptador; llama.cpp/Ollama requeririan fusionar el adaptador con el modelo base y convertirlo a GGUF, lo cual no se documenta.
- Latencia y throughput: no disponibles. La generacion se limita a 512 tokens nuevos con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B + este adaptador (v2) | 4B + LoRA | no disponible | 0,955 | no disponible | Hugging Face |
| MamayLM-4B + adaptador SFT v1 | 4B + LoRA | no disponible | 0,963 | no disponible | Hugging Face (irenkadj/mamaylm-4b-ukr-math-sft-v1) |
| MamayLM-4B base con prompt CoT | 4B | no disponible | 0,882 | no disponible | Hugging Face (INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0) |
| google/gemma-3-27b-it (profesor) | 27B | no disponible | 0,97 (precision de muestreo del profesor) | no disponible | Hugging Face (google/gemma-3-27b-it) |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de matematicas en ucraniano.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en problemas de quinto de primaria del dataset del curso; no generaliza necesariamente a otros niveles educativos ni a otros dominios matematicos.
- Los procedimientos largos digito a digito son el punto mas debil: errores aritmeticos en resta por columnas y factorizacion en primos para el MCD.
- Algunas respuestas caen en bucles de repeticion con decodificacion greedy hasta el limite de 512 tokens.
- El adaptador v2 es ligeramente peor que v1 en precision global (0,955 frente a 0,963); es mejor en MCD y resta de varias cifras, pero peor en tests de divisibilidad y resta con decimales.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; el modelo base Gemma 3 tiene sus propias condiciones que deben verificarse por separado.
- Riesgo de alucinacion en la linea de respuesta si el razonamiento intermedio contiene un error aritmetico no detectado.
- El modelo base Gemma 3 puede desbordar en float16; se recomienda bf16 o float32.
- El adaptador solo cubre el idioma ucraniano para esta tarea; no se documenta comportamiento en castellano ni en otros idiomas.
- La torre de vision no se entrena, por lo que las capacidades multimodales no estan especializadas para esta tarea.
- El autor indica que, para habilidades puramente aritmeticas, la entrega del curso delega en el modelo base la generacion de codigo Python en lugar de usar el adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/irenkadj/mamaylm-4b-ukr-math-sft-v2
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Adaptador v1: https://huggingface.co/irenkadj/mamaylm-4b-ukr-math-sft-v1
- Profesor (Gemma 3 27B IT): https://huggingface.co/google/gemma-3-27b-it
