# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2

## Resumen

semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2 (abreviado SR2-NP-L8) es un modelo de lenguaje de investigación de 76,59 millones de parámetros desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en potencial escalar, mecánica lagrangiana y geometría riemanniana, con integración mediante BAOAB-CFC y canales de contexto, sin bloque de atención ni fuerza de pares enrutada. Pertenece a la generación 3 del estudio escalera (ladder study) del autor y es la variante de ocho capas de la serie de profundidad.

El modelo se entrenó desde cero sobre OpenWebText con 532.480.000 tokens y un presupuesto de cómputo idéntico al de su gemelo de dos capas (SR2-NP), variando únicamente la profundidad (ocho capas con Δt = 1 frente a dos capas con Δt = 4, mismo tiempo total de integración T = L·Δt = 8). El resultado declarado es una perplejidad de validación de 49,27 en bloques de 512 tokens, un 15,8 % mejor que su gemelo de dos capas (58,51) y un 1,9 % peor que un GPT-2 emparejado en profundidad y anchura (48,37).

Su relevancia es exclusivamente investigadora: sirve como punto de control para aislar el efecto de la profundidad y del mecanismo conservador frente a arquitecturas transformer emparejadas en parámetros o en profundidad y anchura. No está pensado para producción, no tiene etiquetas de chat ni herramientas, y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, integración BAOAB-CFC, canales de contexto, sin bloque de atención y sin fuerza de pares enrutada (SR2-NP) |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE; el potencial, los canales de contexto y los embeddings se comparten entre capas) |
| Longitud de contexto | no disponible (las evaluaciones se realizan en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; tamano del repo 0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un "conservative language model": sustituye el bloque transformer por un sistema dinámico con potencial escalar anisotrópico gaussiano, fuerzas conservativas y métrica de Jacobi sobre variedad riemanniana, integrado con el esquema BAOAB-CFC (BAOAB con CFC). Se prescinde del bloque de atención y de la fuerza de pares enrutada; los canales de contexto son multicanal (multi-channel xi), existe un espacio de Fock para los registros y una canal inversa desactivada ("norc", "nophi"). El potencial es el único componente con pesos por capa (códigos de profundidad, 11.520 parámetros adicionales por las seis capas extra) junto con seis compuertas de destrucción de registros adicionales (148.230 parámetros), que no tienen camino hacia los tokens con el canal inverso apagado. En total, 159.750 parámetros más que el gemelo de dos capas. Con ocho capas, el paso de integración es Δt = 1 (frente a Δt = 4 en dos capas) para mantener T = L·Δt = 8.

El entrenamiento emplea OpenWebText (Skylion007/openwebtext) con exactamente 532.480.000 tokens: 32.500 pasos × 32 × 512. Se usan los mismos datos, calendario de aprendizaje, lotes, tasa de aprendizaje y semilla que el modelo SR2-NP de dos capas. No se indica en la model card el uso de RLHF ni DPO; tampoco se documenta la composición del dataset más allá de ser OpenWebText. El registro de salud del entrenamiento indica cero pasos omitidos, ninguno disparado por watchdog o picos, norma de gradiente global siempre por debajo de 1,0 en los 661 pasos registrados, y un reinicio en el paso 23.365 con el muestreador de lotes restaurado para continuar como un entrenamiento ininterrumpido. La model card menciona gradientes vivos (live gradients) y una ablación de mecanismos, junto con una comparación con un GPT-2 emparejado en parámetros (FF14) y en profundidad y anchura (W2).

## Capacidades

- Generación de texto en inglés para continuaciones a nivel de bloque de 512 tokens, orientada a evaluación de perplejidad en investigación.
- No dispone de bloque de atención ni de mecanismos de chat; no hay plantilla de conversación documentada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (etiqueta de idioma: en).
- Capacidades especiales: modelo de energía conservativo con dinámica lagrangiana, integración BAOAB-CFC, canales de contexto multicanal y espacio de Fock. No se mencionan modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en arquitecturas no transformer: servir como punto de control reproducible de ocho capas para medir el efecto de la profundidad en el modelo conservativo frente a su gemelo de dos capas, manteniendo el presupuesto de computación (T = 8 constante).
- Estudio de ablación de mecanismos: comparar el núcleo conservador (SR2-NP-L8, 49,27 de perplejidad) con la variante con canales de media móvil y atención conservadora en el hueco de pares (SR2-NP-NC-XF-L8, 55,13), dado que a dos capas los dos diseños empatan.
- Evaluación emparejada con transformers: usar el modelo como referencia de parámetros y profundidad iguales frente a un GPT-2 de 8 capas y anchura 384 (W2, 33,7 M parámetros, 48,37; FF14, 76,6 M parámetros, 44,07) en los mismos bloques de validación.
- Reproducción de experimentos de Fock, geometría riemanniana y métrica de Jacobi en el repositorio público del autor (notas de compañía en GitHub), como base para trasladar esos conceptos a tareas de modelado de lenguaje.
- Benchmarking de perplejidad de referencia en OpenWebText: medir el comportamiento en bloques de 512 tokens como línea base de generación 3 en la escalera de profundidad.
- Docencia y divulgación de modelos de energía: mostrar cómo un potencial conservativo integrado con BAOAB puede aprender modelado de lenguaje sin atención, con trazas observables (norma de gradiente, estabilidad por lotes).

## Benchmarks y rendimiento

No hay datos de MMLU, HumanEval ni GSM8K. Los únicos resultados declarados por el autor son de perplejidad en validación de OpenWebText (bloques de 512 tokens, media de las últimas tres evaluaciones de 500 pasos, denominado "settled"; no verificado de forma independiente). La tabla siguiente recoge la comparación con los modelos de la misma escalera.

| Modelo | Capas | Parámetros | Perplejidad (settled) | Diferencia frente a SR2-NP-L8 |
|---|---:|---:|---:|---:|
| **SR2-NP-L8 (este modelo)** | 8 | 76.594.057 | **49,27** | — |
| SR2-NP (2 capas) | 2 | 76.434.307 | 58,51 | −15,8 % |
| SR2 (con fuerza de pares, 2 capas) | 2 | 76.572.110 | 58,32 | −15,5 % |
| GPT-2 emparejado FF14 | 8 | 76.614.144 | 44,07 | +11,8 % (peor) |
| GPT-2 emparejado W2 | 8 | 33.691.776 | 48,37 | +1,9 % (peor) |
| Arm gpt2-matched (coseno propio a 6e-4) | 8 | 33.691.776 | 49,81 | −1,1 % (mejor) |
| SR2-NP-NC-XF-L8 (canales de media móvil + atención conservadora) | 8 | no disponible | 55,13 | +11,9 % (peor) |

Notas del autor: la perplejidad "settled" es la media de las últimas tres evaluaciones (49,25; 49,36; 49,19). El mejor valor es 47,43 en el paso 31.000, lote en el que todos los modelos de la escalera obtienen su mejor puntuación. Las evaluaciones de los distintos modelos usan lotes distintos, por lo que solo se comparan los valores settled.

## Requisitos de hardware

- VRAM estimada para inferencia: 76,59 M parámetros en FP32 son ~0,31 GB de pesos; en FP16 ~0,15 GB; el tamaño del repo es de 0,9 GB, lo que sugiere que la carga completa en memoria (pesos, optimizador o estados) ocupa más. No se publican requisitos oficiales de inferencia.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU de consumo con al menos 2 GB libres debería poder cargar los pesos en memoria, aunque no se documenta soporte CUDA/ROCm ni requisitos de biblioteca distintos de PyTorch.
- Cabe en GPU de consumo: sí, por tamaño de parámetros. No hay datos oficiales de qué GPU concreta (RTX 4090, etc.) ha probado el autor.
- Opciones de despliegue: librería pytorch; el modelo incluye una dinámica de integración propia (BAOAB-CFC) que no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que esas herramientas esperan arquitecturas transformer. No se ofrecen formatos GGUF ni safetensors en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Capas | Parámetros | Perplejidad OpenWebText | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| **SR2-NP-L8 (este modelo)** | 8 | 76,59 M | 49,27 | no disponible (evaluación a 512) | cc-by-4.0 | Hugging Face (pytorch) |
| SR2-NP (2 capas) | 2 | 76,43 M | 58,51 | no disponible (evaluación a 512) | cc-by-4.0 (según escaparate del autor) | Hugging Face |
| GPT-2 emparejado FF14 | 8 | 76,61 M | 44,07 | 1024 (GPT-2 estándar) | no disponible en la ficha | Hugging Face (autor) |
| GPT-2 emparejado W2 | 8 | 33,69 M | 48,37 | 1024 (GPT-2 estándar) | no disponible en la ficha | Hugging Face (autor) |
| SR2-NP-NC-XF-L8 | 8 | no disponible | 55,13 | no disponible | no disponible en la ficha | Hugging Face (autor) |

No se dispone de datos oficiales del GPT-2 original de OpenAI en esta ficha; las comparaciones son contra los modelos emparejados entrenados por el mismo autor en la misma escalera.

## Limitaciones y advertencias

- Modelo de investigación: no está orientado a producción, no tiene plantilla de chat, ni soporte de herramientas, ni evaluaciones de seguridad.
- Sesgos: hereda los sesgos de OpenWebText; no se documenta ningún análisis de sesgo o toxicidad.
- Riesgo de alucinación: propio de un modelo de lenguaje sin entrenamiento de alineamiento (sin RLHF ni DPO documentados); no hay evaluaciones de veracidad.
- Limitación de contexto: nunca se especifica una longitud de contexto nativa más allá de la evaluación en bloques de 512 tokens; no asumas ventanas largas.
- Idioma: solo inglés; el rendimiento en otros idiomas, incluido el castellano, no está evaluado y probablemente será muy pobre.
- Restricción de licencia: CC BY 4.0 permite uso comercial con atribución; la licencia de los datos subyacentes (OpenWebText) debe comprobarse por separado.
- Perplejidad no verificada (verificada: false en el model-index); las comparaciones solo son válidas en los lotes de evaluación del autor.
- El modelo se apoya en un kernel dinámico propietario (BAOAB-CFC, integración de la mecánica lagrangiana) y no es compatible con herramientas estándar de despliegue de transformers (vLLM, TGI, llama.cpp, Ollama).
- La model card está truncada en la fuente proporcionada; faltan datos de entrenamiento, evaluación por varios lotes y requisitos de hardware.
- Compara contra GPT-2 emparejado: este modelo queda un 11,8 % por encima (peor) que el GPT-2 FF14 de igual número de parámetros y profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- Gemelo de dos capas SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Variante con canales de media móvil y atención conservadora (SR2-NP-NC-XF-L8): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-attention-potential-rfqk-norc-nophi-xinc-sr2
- SR2 con fuerza de pares (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado FF14: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- GPT-2 emparejado W2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-w2
- Arm gpt2-matched (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (escalera de gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección Gen 3 (semantic templates): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-semantic-templates-6b09ef3b455cc520d1d3be78
- Colección Gen 3 (canales sin término de contenido): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- Notas de compañía en GitHub (FF14_Parameter_Matched_GPT2.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/FF14_Parameter_Matched_GPT2.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
- Repositorio del proyecto: https://github.com/dimitarpg13/semsimula-paper
