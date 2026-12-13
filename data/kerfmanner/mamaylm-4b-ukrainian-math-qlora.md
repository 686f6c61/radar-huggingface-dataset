# kerfmanner/mamaylm-4b-ukrainian-math-qlora

## Resumen

MamayLM-4B Ukrainian Math es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un derivado de Gemma 3 de 4.000 millones de parametros especializado en ucraniano. Lo desarrolla el usuario kerfmanner y resuelve un problema muy concreto: dado un enunciado de matematicas de quinto de primaria en ucraniano, el modelo genera un fragmento corto de Python que asigna el resultado a la variable `answer`; al ejecutar ese codigo se obtiene la respuesta final. No es, por tanto, un modelo que responde en lenguaje natural, sino un generador de codigo verificable.

El interes tecnico esta en el enfoque: en lugar de pedir la respuesta directamente, se obliga al modelo a producir un programa ejecutable, de modo que la respuesta se valida ejecutandola en un sandbox. El adaptador se entrena unicamente sobre ese formato de prompt, con 1.405 ejemplos construidos a partir de 1.220 problemas de entrenamiento, y mejora la exactitud del modelo base del 94,1% al 98,7% en una particion de validacion estratificada por habilidad (306 problemas, 29 habilidades).

Es un artefacto pequeno (repo de 0,1 GB, solo pesos del adaptador), de nicho y con licencia Gemma, pensado para reproducir un trabajo academico de un curso, no para uso general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 3, via MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es una fraccion (r=16 sobre proyecciones de atencion y MLP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_seq_length de 1024) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantizacion (bitsandbytes); el adaptador se aplica sobre esa base |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Gemma 3 (4B), en su variante MamayLM ajustada para ucraniano. El entrenamiento usa QLoRA: la base se carga cuantizada en 4-bit NF4 con doble cuantizacion y se entrenan adaptadores de bajo rango (r=16, alpha=32, dropout=0,05) sobre las proyecciones de atencion y MLP del modelo de lenguaje. Hiperparametros: learning rate 1,5e-4 con scheduler coseno y 3% de warmup, batch efectivo de 16, 3 epocas, longitud maxima de secuencia 1024 y semilla 42. Solo se entrena sobre la respuesta del modelo, no sobre el prompt.

Los datos se construyen con una estrategia tipo STaR (arxiv:2203.14465): el propio modelo base genera soluciones en tres pasadas (una greedy, una con muestreo y una con las pistas del problema en el prompt), y solo se conservan aquellas cuyo codigo ejecutado coincide exactamente con la respuesta de referencia. De 3.218 muestras generadas se aceptaron 1.747, que dieron lugar a 1.405 ejemplos de entrenamiento; las habilidades mas debiles recibieron hasta tres soluciones distintas por problema. No se uso ningun problema de validacion en el entrenamiento.

## Capacidades

- Generacion de codigo Python corto a partir de un enunciado matematico en ucraniano, con el resultado asignado a la variable `answer`.
- Resolucion de problemas de matematicas de quinto de primaria: redondeo, reduccion de fracciones, numeros mixtos, maximo comun divisor, unidades de masa y operaciones con decimales y potencias de 10.
- Formato de prompt fijo orientado a tool use (el adaptador solo fue entrenado con ese formato concreto).
- Salida ejecutable y verificable en sandbox, con posibilidad de reintento cuando el codigo falla.
- No cubre vision, audio, agentes multi-paso ni conversacion general; el modelo base si es multimodal y conversacional, pero el adaptador no fue evaluado en esas capacidades.

## Casos de uso

- Evaluacion automatizada de problemas escolares: el modelo genera el codigo, se ejecuta en un sandbox y se compara el resultado con la respuesta de referencia, lo que permite puntuar sin intervencion humana.
- Generacion de soluciones verificables en un pipeline educativo: util para construir bancos de ejercicios resueltos de quinto de primaria en ucraniano donde la correccion se comprueba ejecutando el codigo.
- Reproduccion de investigacion: sirve para replicar el experimento del repositorio del proyecto (particion, inferencia y scoring) con los CSV de la competicion de Kaggle.
- Prototipo de asistente de matematicas para edades tempranas en ucraniano, siempre que la respuesta final se obtenga del codigo ejecutado y no del texto del modelo.
- Filtrado de datos sinteticos: puede usarse para generar soluciones candidatas que luego se validan por ejecucion, descartando las que no cuadran con la referencia.
- Estudio de adaptacion de bajo rango: como ejemplo de QLoRA sobre un modelo de 4B para una tarea estrecha y con metrica objetiva, util en docencia o formacion sobre fine-tuning.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una particion de validacion fija y estratificada por habilidad (306 problemas, 29 habilidades, semilla 42), decodificacion greedy y un reintento cuando el codigo falla:

| Modelo | Exactitud | Seis habilidades debiles (63 problemas) |
|---|---|---|
| MamayLM-4B, mismo prompt, sin adaptador | 94,1% (288/306) | 46/63 |
| Este adaptador (epoca 3) | 98,7% (302/306) | 59/63 |

Puntuacion en el test de Kaggle: 0,99157. El autor advierte que la epoca se eligio sobre esta misma particion de validacion, por lo que el 98,7% es ligeramente optimista.

Desglose por habilidad debil:

| Habilidad debil | Problemas | Base | Adaptador |
|---|---|---|---|
| Redondeo (N-ROUND) | 12 | 7 | 12 |
| Reduccion de fracciones (F-REDUCE) | 11 | 8 | 11 |
| Numeros mixtos (F-MIXED) | 7 | 4 | 7 |
| Maximo comun divisor (N-GCD) | 10 | 8 | 10 |
| Unidades de masa (U-MASS) | 11 | 8 | 9 |
| Decimales x y / por potencias de 10 (D-MUL10) | 12 | 11 | 10 |

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,1 GB; el modelo base de 4B debe descargarse aparte.
- Inferencia en 4-bit NF4: la base cuantizada ocupa del orden de 2-3 GB de VRAM, mas overhead de activaciones; una GPU consumer de 8 GB o mas deberia ser suficiente en la practica (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para 4-bit; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090, entre otras).
- Despliegue: el flujo oficial usa transformers + peft + bitsandbytes; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Se requiere un sandbox de Python para ejecutar el codigo generado y la logica de reintento del repositorio del proyecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B math QLoRA) | 4B base + LoRA | no disponible | Codigo Python verificado por ejecucion para matematicas de 5º en ucraniano | Gemma | Hugging Face (kerfmanner) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Modelo conversacional ucraniano derivado de Gemma 3 | Gemma | Hugging Face (INSAIT-Institute) |
| Gemma 3 4B IT (original) | 4B | no disponible | Modelo general multimodal de Google | Gemma | Hugging Face (google) |

No se dispone de datos de benchmarks comparativos con otros adaptadores de matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Toneladas y centner: falla a menudo en problemas como "16 t 3 c en centner", usando 100 centner por tonelada en lugar de 10.
- Respuestas en fraccion o decimal: para un entero dividido entre 10, 100 o 1000, el dataset espera una fraccion (por ejemplo `207/10`), pero el modelo suele dar un decimal (`20.7`).
- Parte fraccionaria de un numero mixto: a veces devuelve el valor completo como decimal.
- Alcance muy limitado: entrenado y evaluado sobre 29 tipos de problemas cortos de quinto de primaria de un unico dataset; otros temas, cursos e idiomas no estan probados.
- No es un tutor: las explicaciones son breves y no se evaluaron; solo se comprobo la respuesta final.
- La respuesta debe tomarse del codigo ejecutado, no de la linea `Відповідь:` del texto, que se escribe antes de ejecutar y puede ser incorrecta.
- El adaptador solo funciona con el formato de prompt concreto con el que fue entrenado; otros formatos degradan el resultado.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy.
- Riesgo de alucinacion en el codigo generado: debe ejecutarse siempre en un sandbox aislado.
- El 98,7% de validacion es ligeramente optimista por la seleccion de epoca sobre esa misma particion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kerfmanner/mamaylm-4b-ukrainian-math-qlora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del proyecto: https://github.com/kerfmanner/ukrainian-school-math-slm-hw4
- Prompt usado: https://github.com/kerfmanner/ukrainian-school-math-slm-hw4/blob/main/prompts/tool_use_python.yaml
- Paper STaR: https://arxiv.org/abs/2203.14465
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
