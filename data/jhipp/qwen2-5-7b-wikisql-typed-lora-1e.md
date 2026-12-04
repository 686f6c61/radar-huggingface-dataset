# jhipp/Qwen2.5-7B-WikiSQL-Typed-LoRA-1E

## Resumen

Qwen2.5-7B-WikiSQL-Typed-LoRA-1E es un adaptador LoRA desarrollado por el usuario jhipp sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo completo, sino de un conjunto de tres adaptadores (tres semillas distintas) entrenados durante una epoca sobre 1.718 preguntas del conjunto WikiSQL. Su proposito es muy acotado: transformar una pregunta en ingles junto con un esquema indexado en un plan tipado que contiene un unico filtro numerico y una unica agregacion sobre una sola tabla.

El modelo no genera SQL general. El formato de salida esperado es una plantilla del tipo `SELECT MAX COLUMN 1 WHERE COLUMN 0 > 5`, lo que lo convierte en una pieza de investigacion para estudiar el ajuste fino de bajo rango en tareas de text-to-SQL restringidas. Su relevancia es limitada y experimental: el propio autor recomienda probar primero una estrategia de recuperacion (retrieval) con el modelo base sin ajustar antes de adoptar estos adaptadores.

El repositorio ocupa 0,1 GB (solo los pesos LoRA en safetensors), se distribuye bajo licencia MIT y esta etiquetado para investigacion. No cuenta con descargas ni likes en el momento de la consulta, y su idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (declarado) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA via libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. La tecnica empleada es LoRA (Low-Rank Adaptation) mediante la libreria PEFT, lo que implica que solo se entrenan matrices de bajo rango mientras el modelo base permanece congelado. Se publican tres semillas distintas, todas entrenadas durante una unica epoca sobre 1.718 preguntas de WikiSQL.

La tarea de entrenamiento es una reformulacion tipada de text-to-SQL: a partir de una pregunta en ingles y un esquema indexado, el modelo debe emitir un plan con un filtro numerico y una agregacion sobre una tabla. No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset mas alla de WikiSQL, ni sobre el uso de RLHF o DPO. El autor documenta un smoke test en una GPU NVIDIA L4 con la semilla tipada 21, en el que el demo genero el plan esperado y una consulta SQLite de juguete devolvio 11.0, pero advierte que esto valida un unico prompt y un unico adaptador, no la precision global.

## Capacidades

- Generacion de planes tipados de text-to-SQL restringidos a una tabla, un filtro numerico y una agregacion.
- Interpretacion de preguntas en ingles junto con un esquema indexado de columnas.
- Generacion de texto segun el pipeline declarado (text-generation).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el alcance es de un solo paso y una sola tabla.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino eficiente: comparar el rendimiento de tres semillas LoRA frente a una linea base de recuperacion (retrieval) con el modelo sin ajustar, tal como propone el autor.
- Prototipado de pipelines text-to-SQL acotados: para preguntas simples con un filtro y una agregacion sobre una tabla, el adaptador puede generar el plan tipado que luego se traduce a SQL.
- Docencia y experimentacion con PEFT: el repositorio incluye guias de reproduccion (`REPRODUCING.md`) que permiten reconstruir la evaluacion y entender el flujo completo.
- Pruebas de robustez frente a reordenacion de columnas: el autor reporta resultados especificos en un escenario de reordenacion, util para estudiar sensibilidad al esquema.
- Validacion de infraestructura CUDA: el demo con `--seed 21` sirve como smoke test en GPUs como la NVIDIA L4 para verificar que el entorno de inferencia funciona.
- Analisis de paridad entre ajuste fino y retrieval: util para decidir, en un proyecto real, si conviene un adaptador LoRA o una estrategia de recuperacion de ejemplos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor sobre 200 preguntas reservadas (held-out):

| Metrica | Adaptadores ajustados (3 semillas) | Qwen sin ajustar con 4 ejemplos recuperados |
|---|---|---|
| Coincidencia con la referencia (tabla original) | 155-158 de 200 | 153 de 200 |
| Coincidencia con la referencia (tabla modificada) | 155-158 de 200 | 153 de 200 |
| Reordenacion de una columna | 150-153 de 200 | 139 de 200 |

El autor indica que los intervalos pareados incluyen cero, por lo que la mejora frente a retrieval no es concluyente en el escenario principal. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 7B, los requisitos dependen del modelo base y de su cuantizacion.
- GPU recomendadas: el autor valida el demo en una NVIDIA L4; no se especifican otras GPUs.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; dependera de la cuantizacion del modelo base de 7B.
- Opciones de despliegue: la libreria declarada es peft; el demo se ejecuta con `python demo.py --seed 21` y admite modo `--offline` para probar el parser y un ejemplo SQLite de juguete sin pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-WikiSQL-Typed-LoRA-1E | 7B base + LoRA | no disponible | Text-to-SQL tipado restringido | MIT | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible en esta ficha | Instruccion general | no disponible | Hugging Face |
| Estrategia de retrieval con Qwen2.5-7B-Instruct | 7B | no disponible | Few-shot con ejemplos recuperados | no disponible | Uso directo del modelo base |

La comparativa mas relevante es interna al propio repositorio: el autor contrasta sus adaptadores con el modelo base sin ajustar usando cuatro ejemplos recuperados, y concluye que conviene probar retrieval primero. No se dispone de comparaciones con otros adaptadores text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo genera planes con un filtro numerico y una agregacion sobre una tabla; no produce SQL general.
- Idioma limitado al ingles segun la model card.
- Los resultados frente a retrieval no son concluyentes: los intervalos pareados incluyen cero en el escenario principal.
- La mejora en reordenacion de columnas (150-153 frente a 139) no constituye una garantia general de robustez, segun el propio autor.
- El smoke test en L4 valida un unico prompt y un unico adaptador, no la precision global ni las otras semillas.
- Riesgo de alucinacion en la generacion de planes no contemplado explicitamente en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia MIT permite uso comercial, pero el caracter experimental y la ausencia de validacion en produccion desaconsejan su adopcion sin evaluacion propia.
- Sin descargas ni likes registrados, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jhipp/Qwen2.5-7B-WikiSQL-Typed-LoRA-1E
- Guia (setup, resultados por semilla y limitaciones): https://huggingface.co/jhipp/Qwen2.5-7B-WikiSQL-Typed-LoRA-1E/blob/main/GUIDE.md
- Reproduccion de la evaluacion: https://huggingface.co/jhipp/Qwen2.5-7B-WikiSQL-Typed-LoRA-1E/blob/main/REPRODUCING.md
- Licencia upstream: https://huggingface.co/jhipp/Qwen2.5-7B-WikiSQL-Typed-LoRA-1E/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
