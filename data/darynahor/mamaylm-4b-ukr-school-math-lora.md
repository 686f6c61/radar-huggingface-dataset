# DarynaHor/MamayLM-4B-ukr-school-math-lora

## Resumen

MamayLM-4B-ukr-school-math-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4B parametros adaptada al ucraniano por el INSAIT Institute. El adaptador resuelve problemas de matematicas escolares de quinto grado del curriculo ucraniano paso a paso y termina siempre con una linea con el formato "Відповідь: <numero>". Lo desarrolla DarynaHor como parte de la tarea Homework 4 de un curso de IA.

El interes tecnico del artefacto no esta en el modelo en si, sino en la metodologia de destilacion y generacion de datos: el autor filtro las soluciones de un modelo profesor (Qwen3-4B-Instruct-2507) exigiendo coincidencia exacta con la respuesta dorada y mas del 80% de texto en ucraniano, y completo el conjunto con 300 problemas sinteticos generados por codigo para reforzar habilidades debiles. El resultado es un adaptador pequeno (0,3 GB de repo) que mejora la exactitud de validacion del 0,902 del modelo base al 0,965.

Es relevante como ejemplo reproducible de un pipeline de especializacion de bajo coste: QLoRA de rango 16 sobre una base cuantizada a 4 bits, dos epocas y una tasa de aprendizaje de 2e-4, alcanzando mejoras de casi 5 puntos en un dominio acotado con solo 1062 ejemplos. La ficha describe el adaptador, no el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); pesos del adaptador en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ucraniano (unico idioma declarado) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | 16 / 16 |
| Epocas de entrenamiento | 2 |
| Tasa de aprendizaje | 2e-4 |
| Tamano del repositorio | 0,3 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4B parametros, ajustado por INSAIT para instrucciones en ucraniano. El entrenamiento usa QLoRA: la base se mantiene cuantizada a 4 bits y solo se entrenan las matrices de bajo rango, con rango 16, alpha 16, dos epocas y learning rate 2e-4. La herramienta de entrenamiento mencionada es Unsloth, segun las etiquetas del repositorio.

El conjunto de datos consta de 1062 ejemplos en su version v3. De ellos, 762 provienen de problemas del split de entrenamiento resueltos por Qwen3-4B-Instruct-2507 como modelo profesor, con dos filtros estrictos: la solucion debe contener exactamente la respuesta dorada y al menos el 80% del texto debe estar en ucraniano. Los 300 restantes son problemas sinteticos generados por codigo para cubrir habilidades debiles detectadas en evaluacion. El objetivo de salida es una solucion paso a paso terminada en la linea "Відповідь: <numero>", lo que hace la evaluacion determinista por comparacion de la respuesta final.

## Capacidades

- Resolucion de problemas de matematicas escolares de quinto grado del curriculo ucraniano, con razonamiento paso a paso.
- Formato de salida controlado: termina siempre con la linea "Відповідь: <numero>", lo que facilita la extraccion automatica de la respuesta.
- Generacion de texto conversacional en ucraniano, heredada del modelo base ajustado a instrucciones.
- Especializacion en un dominio estrecho (aritmetica y problemas verbales escolares), no en matematicas avanzadas.
- Soporte de tool calling, agentes, vision o audio: no disponible (no declarado en la model card).
- Capacidades multilingues: limitadas al ucraniano segun la informacion disponible.

## Casos de uso

- Correccion automatica de deberes de matematicas: el adaptador produce la solucion paso a paso y una respuesta final en formato fijo, lo que permite a un corrector automatico comparar la linea "Відповідь:" con la solucion dorada sin parseo complejo.
- Tutoria educativa en ucraniano: integrado en una aplicacion de apoyo escolar, explica el procedimiento y no solo el resultado, adecuado para alumnos de quinto grado.
- Generacion de bancos de ejercicios resueltos: combinado con un generador de problemas sinteticos, puede producir pares problema-solucion para ampliar materiales didacticos.
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia reproducible de un pipeline profesor-alumno con filtrado por exactitud y calidad linguistica.
- Filtrado de calidad en pipelines de datos: la logica de entrenamiento (exigir respuesta dorada y >80% de texto en ucraniano) es reutilizable para curar datasets de matematicas en lenguas de bajos recursos.
- Prototipado de asistentes educativos en entornos con GPU de consumo: el adaptador de 0,3 GB sobre una base de 4B cuantizada cabe en hardware modesto, lo que permite desplegar demos locales sin infraestructura de datacenter.

## Benchmarks y rendimiento

La model card reporta exactitud de validacion (accuracy sobre la respuesta final) en dos conjuntos: val y dev300.

| Modelo | val | dev300 |
|---|---|---|
| Base, mejor prompt | 0,902 | 0,907 |
| SFT v2 (sin sinteticos) | 0,959 | 0,937 |
| SFT v3 (con sinteticos) | 0,965 | 0,953 |

No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, una base de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos, mas overhead de activaciones y contexto; el adaptador anade un tamano despreciable (0,3 GB de repo).
- GPU recomendadas: no especificadas en la model card. Por tamano, una GPU de consumo con 8-12 GB de VRAM deberia ser suficiente para inferencia en 4 bits; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits; no confirmado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar la base MamayLM-Gemma-3-4B-IT-v1.0 y aplicar el adaptador con la libreria peft; despliegue con vLLM, TGI o llama.cpp no documentado para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-ukr-school-math-lora (este) | 4B base + LoRA r16 | No disponible | val 0,965 / dev300 0,953 | No disponible | Hugging Face, 27 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | val 0,902 / dev300 0,907 con mejor prompt | No disponible | Hugging Face (INSAIT) |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | No disponible | No evaluado en esta tarea como alumno | No disponible | Hugging Face |

La comparativa se limita a los modelos implicados en el pipeline de entrenamiento; no se dispone de datos de otros adaptadores equivalentes para matematicas escolares en ucraniano.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado solo para problemas de matematicas de quinto grado en ucraniano; el rendimiento fuera de ese ambito no esta evaluado y probablemente degrade.
- Sesgos conocidos: no documentados por el autor; al derivar de datos sinteticos y de un modelo profesor, puede heredar sesgos de ambos.
- Riesgo de alucinacion: presente en cualquier modelo generativo; el formato de respuesta final ayuda a detectar fallos, pero no los elimina.
- Limitaciones de idioma: solo ucraniano declarado; el filtro de entrenamiento exige >80% de texto en ucraniano, por lo que el soporte de otros idiomas no esta garantizado.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base (Gemma 3 tiene sus propios terminos) antes de cualquier despliegue en produccion.
- Conjunto de validacion pequeno (val y dev300): las diferencias entre versiones (0,959 frente a 0,965) pueden no ser estadisticamente significativas.
- Artefacto de curso: entrenado como tarea academica, sin garantias de mantenimiento ni soporte.
- Requiere cargar el modelo base completo: el adaptador por si solo no es desplegable.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DarynaHor/MamayLM-4B-ukr-school-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria PEFT: https://huggingface.co/docs/peft
- Unsloth: https://github.com/unslothai/unsloth
