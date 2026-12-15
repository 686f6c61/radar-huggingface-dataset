# AtchayaRaj3/maathi-qwen3.5-4b-lora

## Resumen

Maathi es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por AtchayaRaj3, especializado en la deteccion del intent final en instrucciones escritas en Tanglish (tamil-ingles con code-mixing). El adaptador recibe una instruccion con una senal de autocorreccion (keep, replace, backup, add, cancel, revert) y devuelve en JSON la accion final y los valores resultantes tras aplicar todas las correcciones.

El problema que resuelve es el seguimiento de cambios de intencion en comandos de asistente escritos en texto code-mixed: alarmas, pedidos de comida y llamadas telefonicas. Es relevante porque demuestra una aproximacion de bajo coste (adaptador LoRA entrenado con etiquetas generadas por reglas) para un problema especifico de code-mixing que los modelos generalistas no manejan bien: el Qwen3.5-4B sin ajustar obtiene un 13,7 % de exact match frente al 57,9 % del adaptador.

El adaptador se entrena con LoRA (r=32, alpha=64, 4 epocas, learning rate 1e-5) mediante Adaption AutoScientist, con 5.400 filas de entrenamiento etiquetadas por reglas y 50 filas generales anadidas por la expansion del dataset. El repositorio ocupa 0,2 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | Tamil (ta) e ingles (en), con foco en Tanglish (code-mixing) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 sobre Qwen/Qwen3.5-4B, entrenado durante 4 epocas con learning rate 1e-5 mediante Adaption AutoScientist. La arquitectura subyacente es la del modelo base Qwen3.5-4B, que segun la model card pertenece a la clase multimodal Qwen3.5; el adaptador se entrena sobre la parte de lenguaje. No se detalla en la informacion disponible si el base emplea transformer denso, MoE o atencion lineal.

Los datos de entrenamiento son 5.400 filas de entrenamiento, 600 de desarrollo y 900 de test, generadas por reglas en `src/generate_data.py` (las etiquetas se calculan, no las escribe un LLM). Cada mensaje base se presenta en seis variantes (keep, replace, backup, add, cancel, revert) para evitar que el modelo acierte por coincidencia de palabras clave. La expansion de Adaption anadio 50 filas generales sobre otros temas (escritura, cultura, educacion, matematicas, ciencia), que no forman parte de la tarea Maathi. El conjunto de test usa formulaciones distintas de las plantillas de entrenamiento; el de desarrollo comparte las plantillas de entrenamiento, por lo que sus puntuaciones no miden generalizacion. Se incluye tambien un conjunto de ablacion emparejado frente a no emparejado (`train_unpaired.jsonl`).

## Capacidades

- Extraccion de intent final en instrucciones Tanglish con senales de autocorreccion (keep, replace, backup, add, cancel, revert).
- Salida estructurada en JSON con los campos `action` (alarm, order, call, none), `values` y `backup`.
- Cobertura de tres dominios: horas de alarma, pedidos de comida y llamadas telefonicas.
- Manejo de code-mixing tamil-ingles en texto escrito.
- No soporta voz ni habla: solo texto tecleado.
- No es un modelo de chat general; fuera de la tarea especifica puede rendir peor que el base.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Investigacion sobre seguimiento de intent en texto code-mixed: permite reproducir y comparar metodos de manejo de autocorreccion en Tanglish con un conjunto de datos etiquetado por reglas y un protocolo de evaluacion definido.
- Linea base para manejo de cambios de intencion en comandos de asistente: sirve como referencia cuantitativa (57,9 % exact match) frente a reglas por palabras clave (55,6 %) y al modelo base sin ajustar (13,7 %).
- Prototipos de asistente de alarmas en Tanglish: el adaptador interpreta frases como "7 manikku alarm vei... illa, 8 manikku vei" y devuelve la hora final en JSON, lo que permite integrarlo en un flujo de confirmacion antes de programar la alarma.
- Prototipos de pedidos de comida por texto: extrae la lista final de articulos tras correcciones (add, replace, cancel) y la devuelve estructurada para un sistema de gestion de pedidos, siempre con confirmacion del usuario.
- Demostraciones de gestion de llamadas por comando escrito: identifica la accion "call" y los valores finales (nombres o numeros) tras revertir o anadir destinatarios.
- Evaluacion de tecnicas de expansion de datos: el conjunto incluye filas generales anadidas por Adaption y un conjunto de ablacion emparejado/no emparejado, util para estudiar el efecto de datos fuera de dominio en adaptadores LoRA.
- Docencia y experimentacion con PEFT: el repositorio incluye scripts de generacion, validacion, prediccion y puntuacion, lo que facilita reproducir el entrenamiento y la evaluacion en entornos academicos.

## Benchmarks y rendimiento

Conjunto de test: 900 filas retenidas con formulaciones distintas de las plantillas de entrenamiento. Un "grupo" se considera correcto solo si las seis variantes de senal del mismo mensaje base son correctas.

| Sistema | Exact match | Precision por grupo | Tasa de valores obsoletos | JSON valido |
|---|---|---|---|---|
| Reglas por palabras clave (escritas por el autor) | 55,6 % | 0 % | 33,3 % | 100 % |
| Qwen3.5-4B sin ajustar | 13,7 % | 0 % | 34,3 % | 99,9 % |
| Adaptador Maathi | 57,9 % | 0 % | 50,7 % | 100 % |

La senal mas debil es cancel (2,0 % de exact match), porque las formulaciones de cancel en test no aparecen en entrenamiento; por eso la precision por grupo es 0 %. El juez de Adaption informa de una tasa de victoria del 77 % del modelo adaptado frente al base en este dataset, pero solo del 40 % en tareas generales (el base gana el 60 %). Son comparaciones de juez, no precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, el requisito depende del base y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; depende del modelo base Qwen3.5-4B y de la cuantizacion elegida.
- Opciones de despliegue: no se documentan; el repositorio proporciona `src/predict.py` para inferencia con el adaptador y el script de evaluacion `eval/score.py`.
- Latencia y throughput estimados: no disponibles.
- Nota de carga: el adaptador se entreno sobre la clase multimodal Qwen3.5, por lo que sus pesos se nombran `model.language_model.layers.*`; cargarlo sobre la clase solo-texto requiere renombrarlos a `model.layers.*`. El repositorio de GitHub incluira el script de correccion una vez verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maathi (adaptador LoRA sobre Qwen3.5-4B) | Adaptador sobre base de 4B | No disponible | 57,9 % exact match; 0 % por grupo | Apache-2.0 | Hugging Face, codigo en GitHub, dataset en Kaggle |
| Qwen3.5-4B sin ajustar | 4B | No disponible | 13,7 % exact match; 0 % por grupo | No disponible en la informacion proporcionada | Modelo base en Hugging Face |
| Reglas por palabras clave (autor) | No aplica (sistema basado en reglas) | No aplica | 55,6 % exact match; 0 % por grupo | No disponible | Codigo en el repositorio del autor |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las plantillas Tanglish se construyen por reglas y no han sido revisadas por un hablante nativo de tamil.
- El conjunto de test es sintetico, no mensajes reales de usuarios.
- Cubre tres dominios y solo texto tecleado; no es apto para voz.
- No debe usarse para pagos, fines medicos, emergencias ni ninguna accion sin confirmacion del usuario.
- Tasa de valores obsoletos del 50,7 % en el adaptador, superior a la del base (34,3 %) y a la de las reglas (33,3 %).
- La senal cancel tiene un 2,0 % de exact match, por lo que la precision por grupo es 0 %.
- Fuera de la tarea especifica el modelo adaptado puede rendir peor que el base (juez de Adaption: 40 % frente a 60 % en tareas generales).
- El adaptador no es un modelo de chat general.
- La carga requiere renombrar las capas si se usa la clase solo-texto del base.
- `adapter_config.json` apunta al espejo de Together AI del modelo base (`togethercomputer/Qwen3.5-4B`); debe usarse el oficial `Qwen/Qwen3.5-4B`.

## Enlaces

- Hugging Face: https://huggingface.co/AtchayaRaj3/maathi-qwen3.5-4b-lora
- Dataset en Kaggle: https://www.kaggle.com/datasets/atchayarajm/maathi-tanglish-final-intent-contrast-set
- Codigo en GitHub: https://github.com/atchayarajoffical3/maathi
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
