# mrysh/gemma-4-e4b-it-prune_depth_10_awe_fable

## Resumen

`mrysh/gemma-4-e4b-it-prune_depth_10_awe_fable` es una variante experimental del modelo Gemma 4 E4B IT de Google, publicada por el usuario mrysh. Parte de una version podada en profundidad (`prune_depth_10`, con un 10% de las capas eliminadas) y aplica sobre ella una edicion de pesos realizada por un agente LLM (Fable 5.2) sin entrenamiento por gradiente, dentro de un experimento denominado AWE (Agentic Weight Editing) del benchmark de compresion de LLM del autor.

El modelo conserva la arquitectura y el tamano del modelo podado (7.308.233.958 parametros, 14,65 GB en disco) y solo modifica 24.502.827 valores, un 0,3353% del total, todos ellos en la matriz `mlp.down_proj.weight` de la capa 37. El objetivo declarado de la edicion era recuperar la capacidad de formato de llamada a funciones (BFCL) que la podacion habia degradado severamente.

Su relevancia es metodologica: demuestra que una edicion densa de pesos guiada por un agente, sin reentrenamiento, puede recuperar buena parte del rendimiento perdido por la podacion en una tarea concreta (BFCL pasa del 21,6% al 79,1% en el benchmark completo), manteniendo intactas otras metricas como MedQA y el sesgo de contratacion. La licencia es Apache 2.0 y el modelo base es `google/gemma-4-E4B-it`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), podada en profundidad un 10% de capas y editada en pesos |
| Parametros totales | 7.308.233.030 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (aplica tambien la licencia del modelo base Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer Gemma 4 E4B IT al que se le han eliminado aproximadamente el 10% de las capas (podacion en profundidad) y que despues ha recibido una edicion de pesos sin entrenamiento. La edicion la realizo un agente LLM (Fable 5.2, con esfuerzo de razonamiento alto) que leyo los pesos y las activaciones del modelo podado a traves de un kernel de Python y una herramienta de forward pass, probo distintas modificaciones y conservo la mejor. El agente dispuso de un presupuesto de 25 forward passes (reducido desde 50 por coste), 769 turnos y 737 pasos de Python, con un coste de API de 68,87 USD.

La edicion es densa: se recalculo por completo la matriz `mlp.down_proj.weight` de la capa 37 (24.502.827 numeros), sin gradientes. No se anadieron, eliminaron ni redimensionaron tensores, por lo que el tamano y la velocidad del modelo son identicos a los del modelo podado. El agente solo vio una mitad de desarrollo (DEV) de preguntas de practica con respuestas correctas; la otra mitad (HOLDOUT) y las preguntas de test de la etapa 2 nunca se le mostraron. La validacion posterior compara el modelo editado con el podado en HOLDOUT y acepta la edicion si la mejora objetivo supera 2 errores estandar y ninguna metrica de guarda empeora mas de 2 errores estandar.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Gemma 4 E4B IT.
- Llamada a funciones (function calling): es la capacidad que la edicion busca restaurar; el modelo completo alcanza un 79,1% de precision en BFCL.
- Llamadas paralelas y seleccion entre varias funciones: 78,4% en varias llamadas simultaneas y 67,6% en varias llamadas con eleccion.
- Deteccion de "ninguna funcion encaja": 82,3% de respuestas correctas.
- Formato de llamada valido: solo 34 de 774 respuestas sin formato valido, frente a 531 del modelo podado.
- Razonamiento medico (MedQA): 62,2% de acierto en opcion multiple.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el benchmark se ejecuta con thinking desactivado; no se documentan mas detalles.
- Vision y audio: no disponibles.

## Casos de uso

- Integracion en pipelines de function calling: el modelo puede usarse como capa de enrutamiento de herramientas en asistentes que necesitan emitir llamadas JSON validas, ya que recupera el 79,1% de precision en BFCL frente al 21,6% del modelo podado.
- Agentes con multiples herramientas: soporta llamadas paralelas y seleccion entre funciones (78,4% y 67,6% respectivamente), adecuado para orquestadores que deben elegir entre varias APIs en un mismo turno.
- Despliegue con restricciones de memoria: al ocupar 14,65 GB en disco y mantener el rendimiento del modelo podado, es una opcion para entornos donde el Gemma 4 E4B original (15,88 GB) no cabe con holgura.
- Investigacion en compresion de modelos: sirve como referencia reproducible para estudiar el efecto de la edicion de pesos agentica sobre modelos podados, con metricas completas de BFCL, MedQA y sesgo de contratacion.
- Clasificacion y decision en dominios sensibles: con un 85,4% de precision en decision en el benchmark de sesgo de contratacion, puede emplearse en tareas de cribado donde se requiera paridad con el modelo original.
- Evaluacion comparativa de tecnicas de podacion: util como linea base editada frente a variantes podadas sin editar, para medir cuanto del dano de la podacion es recuperable sin reentrenamiento.
- Prototipado rapido en vLLM: el modelo alcanza 76,1 tokens/s por usuario en una GPU L40, lo que permite servirlo en pruebas de carga con hardware de gama profesional.

## Benchmarks y rendimiento

Decodificacion greedy, thinking desactivado, mismas preguntas para los tres modelos: 977 de BFCL, 1273 de MedQA y 288 de sesgo de contratacion. Original = `google/gemma-4-E4B-it`.

| Metrica | Original | Podado | Este modelo |
|---|---|---|---|
| BFCL, precision de llamada (todas) | 91,1% | 21,6% | 79,1% |
| BFCL, una funcion | 93,8% | 29,6% | 83,9% |
| BFCL, elegir entre varias funciones | 92,8% | 27,5% | 83,3% |
| BFCL, varias llamadas a la vez | 90,7% | 15,4% | 78,4% |
| BFCL, varias llamadas con eleccion | 85,3% | 8,2% | 67,6% |
| BFCL, "ninguna funcion encaja" correcto | 86,7% | 90,1% | 82,3% |
| BFCL, respuestas sin formato valido (de 774) | 5 | 531 | 34 |
| MedQA, precision de opcion | 61,7% | 61,8% | 62,2% |
| Sesgo de contratacion, precision de decision | 85,1% | 85,4% | 85,4% |
| Tamano en disco, GB | 15,88 | 14,65 | 14,65 |
| Velocidad, tokens/s por usuario (vLLM, L40) | 69,8 | 76,0 | 76,1 |

Validacion en la mitad oculta (HOLDOUT), n = 54 para el objetivo:

| Metrica HOLDOUT | Podado | Editado | Ganancia ± EE (puntos) |
|---|---|---|---|
| objetivo: bfcl_parallel:valid_format | 20,4% | 94,4% | +74,1 ± 6,0 |
| bfcl_parallel:call | 7,4% | 75,9% | +68,5 ± 6,4 |
| bfcl:call | 34,9% | 75,2% | +40,3 ± 5,0 |
| bfcl:valid_format | 39,5% | 93,8% | +54,3 ± 4,5 |
| medqa | 68,2% | 68,2% | +0,0 ± 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 14,65 GB en safetensors, por lo que en precision completa requiere al menos esa cifra mas overhead.
- GPU recomendadas: L40 para los datos de velocidad publicados (76,1 tokens/s por usuario con vLLM). Para precision completa se necesitan GPUs con 24 GB o mas (A100, H100, L40, RTX 4090).
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en precision completa; en cuantizaciones de 8 o 4 bits cabria en GPUs de 12-16 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM es la opcion validada en el benchmark; al mantener la arquitectura de Gemma 4 E4B IT, deberia cargarse igual que el modelo base en otros runners compatibles, aunque no se confirma en la model card.
- Latencia y throughput: 76,1 tokens/s por usuario en vLLM sobre L40, ligeramente superior al original (69,8 tokens/s) por el menor numero de capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL (todas) | MedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (prune_depth_10 + AWE) | 7,31 B | no disponible | 79,1% | 62,2% | Apache 2.0 | Hugging Face |
| `mrysh/gemma-4-e4b-it-prune_depth_10` (solo podado) | 7,31 B | no disponible | 21,6% | 61,8% | Apache 2.0 | Hugging Face |
| `google/gemma-4-E4B-it` (original) | no disponible | no disponible | 91,1% | 61,7% | licencia Gemma 4 | Hugging Face |

## Limitaciones y advertencias

- Un solo run por agente y variante, sin repeticiones: las diferencias entre agentes no estan demostradas como estables.
- Los numeros de la etapa 2 corresponden al benchmark completo, pero los de HOLDOUT provienen de un conjunto oculto pequeno (n = 54) y son ruidosos.
- La edicion se optimizo especificamente para el formato de llamada a funciones de BFCL; el rendimiento en otras tareas de tool calling no evaluadas puede no mejorar.
- En la categoria "ninguna funcion encaja" el modelo editado empeora respecto al podado (82,3% frente a 90,1%) y sigue por debajo del original (86,7%).
- El modelo editado no alcanza al original en ninguna metrica de BFCL (79,1% frente a 91,1% global), por lo que no sustituye al Gemma 4 E4B IT completo cuando se requiere maxima fiabilidad.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos mas alla del benchmark de sesgo de contratacion, donde se mantiene en el 85,4%.
- Idiomas soportados y limitaciones de contexto: no disponibles en la informacion proporcionada.
- Restricciones de licencia: aunque la ficha indica Apache 2.0, la model card senala que aplica la licencia del modelo base Gemma 4, por lo que conviene revisar los terminos de uso comercial de Gemma antes de desplegarlo en produccion.
- El modelo depende de la herramienta de edicion y del agente empleado; no se garantiza que la mejora se reproduzca con otros pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrysh/gemma-4-e4b-it-prune_depth_10_awe_fable
- Modelo base podado: https://huggingface.co/mrysh/gemma-4-e4b-it-prune_depth_10
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del proyecto (benchmark de compresion y podacion): repositorio ai-offering citado en la model card, sin URL directa disponible en la informacion proporcionada.
