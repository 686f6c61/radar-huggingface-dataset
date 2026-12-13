# hayevska/hw4-ukrainian-math-lora-c

## Resumen

hw4-ukrainian-math-lora-c es un adaptador LoRA desarrollado por el usuario hayevska sobre el modelo base google/gemma-3-4b-it, orientado a resolver problemas de matematicas de quinto de primaria en ucraniano. El modelo no produce la respuesta directamente, sino que genera una breve explicacion en ucraniano seguida de un programa Python que, al ejecutarse en un sandbox restringido, imprime el resultado final. Esta estrategia de program-of-thought reduce los errores aritmeticos tipicos de los modelos de lenguaje en tareas numericas.

El adaptador se publica como un ejercicio de la competicion Kaggle ukrainian-school-math-slm-hw4-ucu-ai-2026 y esta pensado para un dominio muy acotado: 26 habilidades matematicas concretas de un curso escolar ucraniano. Con 3.855 ejemplos de entrenamiento generados mediante rejection sampling a partir de un modelo profesor (Qwen3-4B) y generadores sinteticos propios, el adaptador alcanza una precision exacta de 0,9867 sobre una particion de validacion de 300 filas.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica concreta (LoRA + program-of-thought + sandbox de ejecucion) para tareas matematicas de dominio estrecho; por otro, ilustra un caso de adaptacion linguistica a un idioma de bajos recursos como el ucraniano. El modelo es de investigacion y competicion, con licencia Gemma y sin datos de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Gemma 3 4B IT) |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_len de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder de 4.000 millones de parametros con capacidades multimodales en su version base. El LoRA utiliza rango 16, alpha 32 y dropout 0,05, y se inserta en las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje, dejando congelado el tower de vision. El entrenamiento emplea AdamW con weight decay 0, warmup lineal del 3 % y decaimiento coseno, 2 epocas, micro-batch 2 y acumulacion de gradiente 8, con una longitud maxima de 768 tokens. Se ejecutaron 482 pasos de optimizador (4 descartados por el loss scaler de fp16), con 1.368.348 tokens de entrenamiento y una perdida final de 0,1017, en 50,2 minutos sobre una unica GPU T4.

Los datos de entrenamiento suman 3.855 ejemplos construidos en varias fases: 2.118 ejemplos reales de 1.085 problemas (26 habilidades), 162 ejemplos de habilidades debiles (D-MUL10, F-MIXED, N-ROUND), 66 ejemplos racionalizados, 1.104 ejemplos sinteticos dirigidos a las habilidades debiles y 405 ejemplos racionalizados sinteticos. El modelo profesor es Qwen3-4B en modo no-thinking, con temperatura 0,7 y top-p 0,8, y las muestras se filtran por rejection sampling: solo se conservan aquellas cuyo programa ejecutado imprime la respuesta conocida. La innovacion principal es la estrategia de program-of-thought con ejecucion en sandbox restringido (solo importaciones de fractions, decimal y math, limite de 2 s de CPU) y normalizacion de la ultima linea impresa a entero, decimal con punto o fraccion reducida a/b.

## Capacidades

- Resolucion de problemas matematicos de quinto de primaria en ucraniano dentro de 26 habilidades del curso.
- Generacion de una explicacion breve en ucraniano (2-4 lineas) seguida de un programa Python ejecutable.
- Razonamiento aritmetico exacto mediante ejecucion de codigo, no mediante calculo directo.
- Manejo de fracciones, decimales y operaciones con enteros y potencias de 10.
- Formato de salida estructurado y predecible (bloque Python delimitado).
- No soporta tool calling ni function calling generico.
- No soporta agentes ni razonamiento multi-paso fuera del flujo explicacion-programa.
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado.
- No dispone de modo thinking ni de vision activa (el tower de vision queda congelado y no se entrena).

## Casos de uso

- Generacion de ejercicios resueltos para docentes: el adaptador produce explicacion y programa ejecutable, lo que permite revisar la solucion paso a paso y detectar errores logicos en el enunciado.
- Evaluacion automatica de respuestas de alumnos: dado un problema y la respuesta del estudiante, el adaptador puede generar la solucion de referencia y comparar con la normalizacion de respuesta.
- Construccion de un tutor de matematicas en ucraniano para educacion primaria: la explicacion breve en ucraniano y el codigo ejecutable permiten mostrar al alumno el razonamiento y verificar el resultado.
- Investigacion en program-of-thought: sirve como caso de estudio reproducible de como el rejection sampling con profesor y la ejecucion en sandbox mejoran la precision aritmetica en modelos pequenos.
- Adaptacion linguistica a idiomas de bajos recursos: el pipeline de generacion sintetica y filtrado por ejecucion es reutilizable para otros idiomas y dominios escolares.
- Benchmark de tecnicas de adaptacion eficiente: con 50 minutos de entrenamiento en una T4 y 0,2 GB de repo, es un punto de partida accesible para comparar LoRA, rejection sampling y generadores sinteticos.
- Prototipado de asistentes educativos de dominio estrecho: el formato de salida fijo facilita la integracion en un pipeline de validacion y correccion automatica.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision exacta en validacion (300 filas, greedy) | 0,9867 (296/300) |
| Precision en habilidades debiles (D-MUL10, F-MIXED, N-ROUND) | 30/31 |
| Precision en N-DIVREM | 8/11 |
| Precision en conjunto sintetico held-out (seed 2042, 300 filas) | 281/300 |
| Comparacion con sft_A (adaptador ronda 1) en validacion greedy | 296/300 frente a 294/300 |
| Comparacion con sft_A en habilidades debiles | 30/31 frente a 25/31 |
| Comparacion con sft_A en conjunto sintetico held-out | 281/300 frente a 193/300 |
| Autoconsistencia (k=5, temperatura 0,7) | no disponible (marcado como n/a) |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base Gemma 3 4B IT requiere aproximadamente 8-9 GB en fp16 y unos 3-4 GB en cuantizacion de 4 bits.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3090, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB o superiores con cuantizacion; en fp16 requiere al menos 10-12 GB.
- Opciones de despliegue: PEFT con transformers, vLLM con soporte de adaptadores, llama.cpp u Ollama si se fusiona el adaptador en un GGUF.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 50,2 minutos en una T4 con 1,37 millones de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw4-ukrainian-math-lora-c | 4B (base) + LoRA r16 | no disponible (768 en entrenamiento) | 0,9867 en validacion propia | gemma | Hugging Face |
| sft_A (adaptador ronda 1) | 4B (base) + LoRA | no disponible | 294/300 en validacion, 193/300 en sintetico | no disponible | no disponible publicamente |
| google/gemma-3-4b-it (base sin adaptar) | 4B | no disponible | no disponible en esta tarea | gemma | Hugging Face |

## Limitaciones y advertencias

- Dominio muy estrecho: solo cubre 26 habilidades de matematicas de quinto de primaria en ucraniano; fuera de ese ambito el rendimiento no esta caracterizado.
- Precision desigual por habilidad: en N-DIVREM obtiene 8/11 frente a 11/11 del adaptador anterior, lo que indica regresion en esa habilidad concreta.
- La regla de aceptacion fijada antes del entrenamiento fue rechazada (fallo en no_skill_loses_more_than_1_row), por lo que el autor no considera el adaptador aceptado formalmente.
- Dependencia de un sandbox de ejecucion: el resultado solo es valido si el codigo se ejecuta en un entorno restringido con las importaciones permitidas y el limite de tiempo.
- Riesgo de alucinacion en la explicacion textual: el texto en ucraniano puede contener afirmaciones incorrectas aunque el programa produzca la respuesta correcta.
- Sesgos linguisticos y de dominio no evaluados: no hay analisis de sesgos de genero, culturales o de otro tipo en los enunciados.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones adicionales.
- Sin datos de despliegue en produccion, latencia, throughput ni robustez ante entradas adversariales.
- El modelo base tiene capacidades multimodales, pero el adaptador no entrena el tower de vision y no se evalua el uso con imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hayevska/hw4-ukrainian-math-lora-c
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Competicion Kaggle: ukrainian-school-math-slm-hw4-ucu-ai-2026 (no se proporciona URL directa en la informacion disponible)
- Repositorio de codigo (src/hw4/synth mencionado en la model card): no disponible
