# aren-golazizian/qwen3-4b-buglocal-grpo

## Resumen

`aren-golazizian/qwen3-4b-buglocal-grpo` es un adaptador LoRA sobre el modelo base Qwen3-4B, desarrollado por Aren Golazizian y entrenado mediante GRPO (Group Relative Policy Optimization) para una tarea muy concreta: localizar la línea defectuosa en un programa Python corto a partir del codigo, la descripcion de la tarea y la salida de un test que falla. No es un modelo generalista, sino un ajuste especializado de razonamiento sobre codigo con un formato de respuesta restringido (`<answer>N</answer>`).

El adaptador se publica como modulo PEFT (0,1 GB) y requiere cargar el modelo base `unsloth/Qwen3-4B` por separado. Su relevancia practica es acotada pero clara: demuestra que RL con recompensa verificable (linea correcta) puede mejorar la localizacion de fallos en un modelo de 4B sin necesidad de datos de supervision humana, y lo hace con un coste de entrenamiento de aproximadamente una hora en una RTX 4090.

En el conjunto principal de evaluacion (334 ejemplos) el adaptador alcanza un 60,8 % de acierto frente al 53,6 % del Qwen3-4B sin entrenar, con una mejora estadisticamente significativa (p = 0,007). En HumanEvalFix, sin embargo, no se observa mejora, lo que delimita su utilidad al tipo de bugs presente en los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only. El ajuste LoRA utiliza rango 32, alpha 64 y afecta a todas las proyecciones de atencion y MLP. El entrenamiento se realizo con GRPO sobre `GRPOTrainer` de TRL, usando Unsloth para optimizacion de memoria y vLLM para la generacion durante el muestreo.

Los datos de entrenamiento son 667 ejemplos construidos a partir de bugs de PDB-Single-Full emparejados con sus tests de BigCodeBench y LiveCodeBench. La funcion de recompensa asigna 1,0 si la respuesta identifica la linea defectuosa y 0,1 adicional por emitir exactamente una etiqueta `<answer>N</answer>` bien formada. El entrenamiento consistio en 1.000 pasos con 4 ejemplos por paso y 8 respuestas muestreadas por ejemplo, tasa de aprendizaje 2e-5 con decaimiento lineal y 10 % de warm-up. El checkpoint publicado corresponde al paso 450, seleccionado como el mejor de 20 evaluaciones sobre un conjunto de validacion de 118 ejemplos. El coste de entrenamiento fue de aproximadamente una hora en una RTX 4090.

Una innovacion tecnica destacable es el uso de recompensa verificable sin supervision: el modelo aprende a localizar fallos unicamente a partir de la linea correcta como senal, sin juicio humano sobre la explicacion. Esto implica que las explicaciones generadas no estan supervisadas y pueden ser incorrectas aunque la linea senalada sea la correcta.

## Capacidades

- Localizacion de la linea defectuosa en programas Python de hasta 40 lineas con exactamente un bug.
- Generacion de una explicacion breve acompanando la linea senalada (no supervisada).
- Formato de respuesta restringido con etiquetas `<answer>N</answer>`.
- Razonamiento sobre codigo en el sentido de interpretar la descripcion de la tarea, el codigo numerado y la salida de un test fallido.
- Modo thinking desactivado (`enable_thinking=False`); no se emplea la cadena de razonamiento extendida de Qwen3.
- Capacidad multilingue limitada al ingles en los datos de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni vision.

## Casos de uso

- Asistencia en depuracion automatica en pipelines de CI: dado un test que falla, el adaptador senala la linea sospechosa como primer paso de un flujo de reparacion automatica, reduciendo el espacio de busqueda antes de invocar un modelo mayor o un generador de parches.
- Triage de fallos en entornos educativos: en plataformas de correccion automatica de ejercicios de programacion, el modelo puede indicar al estudiante la linea con el error sin revelar la solucion completa.
- Pre-filtrado en sistemas de reparacion de codigo: integrado como componente previo a un modelo de generacion de parches, permite descartar lineas candidatas y focalizar la busqueda, aprovechando su coste reducido (4B) frente a modelos mayores.
- Analisis de regresiones en bases de codigo de ejercicios o katas: para programas cortos con un unico fallo introducido, el adaptador ofrece una senal rapida y barata que puede alimentar un panel de diagnostico.
- Generacion de datos de entrenamiento para modelos mayores: las localizaciones correctas del adaptador pueden usarse como etiquetas debiles para destilar un modelo de mayor tamano en tareas de localizacion de fallos.
- Evaluacion comparativa de tecnicas de RL: el adaptador sirve como referencia reproducible (codigo, datos y script de evaluacion publicados) para investigar GRPO con recompensas verificables en tareas de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card. La metrica es la proporcion de ejemplos en los que el modelo nombra exactamente la linea defectuosa; entre parentesis, intervalos de confianza al 95 %.

| Metodo | Test principal (334 ejemplos) | HumanEvalFix (136 ejemplos) |
|---|---|---|
| Linea aleatoria | 7,1 % | 21,8 % |
| Linea nombrada en el mensaje de error (sin modelo) | 21,9 % | 2,2 % |
| Qwen3-4B sin entrenar | 53,6 % (48,2-58,9) | 71,3 % (63,2-78,3) |
| Qwen3-4B + este adaptador | 60,8 % (55,4-65,9) | 70,6 % (62,4-77,6) |

En el conjunto principal el adaptador corrigio 49 respuestas y rompio 25 (test de signos exacto, p = 0,007). La mayor parte de la mejora se concentra en programas que se ejecutan pero devuelven un valor incorrecto: del 43,8 % al 52,7 %. En HumanEvalFix, con bugs mas cortos y escritos por humanos, no hay mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 4B en precision completa se requieren del orden de 8-10 GB, y en cuantizacion de 4 bits aproximadamente 3-4 GB (estimacion general, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090 durante aproximadamente una hora; para inferencia, cualquier GPU con al menos 8 GB de VRAM es suficiente en precision reducida.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se cuantice el modelo base.
- Opciones de despliegue: el autor usa vLLM a traves de Unsloth para evaluacion; el adaptador es compatible con el ecosistema PEFT/Transformers. No se documenta compatibilidad con llama.cpp, Ollama ni TGI (el adaptador LoRA requeriria fusionarse con el modelo base).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores de localizacion de fallos. La comparacion mas directa disponible es con el modelo base sin entrenar, incluida en la tabla de benchmarks:

| Modelo | Parametros | Contexto | Acierto test principal | Licencia |
|---|---|---|---|---|
| Qwen3-4B sin entrenar | ~4B | no disponible | 53,6 % | Apache 2.0 |
| Qwen3-4B + este adaptador | ~4B + LoRA r32 | no disponible | 60,8 % | Apache 2.0 |

No se conocen alternativas comparables de la misma categoria (adaptadores GRPO para localizacion de bugs en modelos de 4B) en la informacion disponible.

## Limitaciones y advertencias

- Entrenado y evaluado solo en programas de hasta 40 lineas con exactamente una linea defectuosa; no generaliza a programas largos ni a multiples fallos.
- Una sola ejecucion de entrenamiento con esta configuracion; no hay medida de variacion entre ejecuciones.
- La recompensa solo verifica el numero de linea; las explicaciones no se comprueban y a veces son incorrectas aunque la linea sea correcta.
- No hay comparacion con ajuste supervisado (SFT) sobre los mismos datos, por lo que no se sabe si GRPO aporta ventaja frente a una alternativa mas simple.
- El conjunto de test principal contiene ejercicios no vistos en entrenamiento, pero los bugs provienen de la misma fuente que los de entrenamiento; la generalizacion a otras distribuciones de bugs no esta demostrada (de hecho, no hay mejora en HumanEvalFix).
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el formato de respuesta restringido reduce la ambiguedad, pero no elimina errores de localizacion.
- Restricciones de licencia: Apache 2.0, permite uso comercial; el modelo base Qwen3-4B tambien es Apache 2.0.
- El fragmento de codigo de la model card no fue ejecutado por el autor; las puntuaciones provienen de `scripts/evaluate.py` con vLLM a traves de Unsloth.
- El adaptador requiere el prompt exacto construido por `buglocal.build_messages`; un formato distinto puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aren-golazizian/qwen3-4b-buglocal-grpo
- Repositorio con codigo, datos y resultados: https://github.com/ArenGolazizian/buglocal-grpo
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Copia de Unsloth del modelo base: https://huggingface.co/unsloth/Qwen3-4B
