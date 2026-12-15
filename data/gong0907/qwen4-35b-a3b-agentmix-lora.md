# gong0907/Qwen4-35B-A3B-AgentMix-LoRA

## Resumen

AgentMix es un adaptador LoRA experimental sobre el modelo base Qwen/Qwen4-35B-A3B (un modelo MoE de aproximadamente 35.000 millones de parametros totales, del que el autor no detalla los parametros activos). Lo publica el usuario gong0907 y su objetivo es muy acotado: mejorar la tasa de respuestas Python que se pueden parsear como JSON estricto en tareas de tool calling y salida estructurada. El adaptador entrena unicamente 40.960 parametros en la proyeccion k_proj y v_proj del bloque decodificador 39 (el ultimo), con rango 8 y alpha 16.

El resultado declarado por el autor es modesto y honesto: en un conjunto emparejado de 80 prompts, la coincidencia estricta pasa de 62/80 (77,5 %) a 69/80 (86,25 %), y las siete mejoras proceden exclusivamente de las 24 preguntas de Python; las 56 preguntas de llamadas a base de datos y ficheros no cambian. El propio autor advierte que la muestra es demasiado pequena para inferir mejoras generales de razonamiento o de capacidad agentica.

Su relevancia es metodologica mas que de rendimiento: demuestra que un ajuste de solo 40.960 parametros en la ultima capa puede alterar el formato de salida de un modelo MoE grande, y publica el codigo, los datos y el evaluador para reproducirlo. La licencia es Apache 2.0 y el idioma declarado es chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; adaptador en capa 39, `self_attn.k_proj` y `self_attn.v_proj` |
| Parametros totales | 40.960 parametros entrenables en el adaptador; el modelo base Qwen4-35B-A3B tiene ~35B (cifra no detallada por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores en float32; el modelo base se usa en BF16) |
| Idiomas soportados | zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B en BF16, revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`. Las primeras 39 capas permanecen congeladas. El entrenamiento se realizo en una unica GPU MetaX C550 de 64 GB con una pasada fija sobre 302 ejemplos del dataset `gong0907/Qwen4-AgentMix-302`, en cuatro segmentos de 75, 76, 75 y 76 pasos con 3, 4, 6 y 9 ejemplos de Python respectivamente. Se usaron AdamW con learning rate 5e-5, weight decay 0,01, clip de norma 1,0 y semilla 731224; solo un paso activo el recorte de gradiente. La validacion consistio en 10 prompts y 410 posiciones con teacher forcing, con NLL medio que bajo de 0,055257 a 0,050665 y tokens correctos siguientes de 403 a 404 sobre 410.

La innovacion tecnica del procedimiento es el esquema de entrenamiento: el motor vLLM del fabricante ejecuta las capas previas y guarda la secuencia BF16 completa que entra en la ultima capa; despues, Transformers nativo recalcula la atencion de esa capa y propaga hacia atras a traves del MoE, el mixer y la cabeza de salida congelados. Para limitar el uso de memoria, la perdida de vocabulario se calcula cada 32 posiciones supervisadas, acumulando gradientes de caracteristicas antes de un unico paso hacia atras sobre la ultima capa. Las muestras de herramientas solo supervisan el fragmento de llamada y el token de fin, y las de Python supervisan el JSON final y el token de fin; en total hay 26.474 posiciones supervisadas, EOS incluido. Los 280 ejemplos de decision de herramienta provienen de 65 episodios completados con 529 llamadas. El bucle de entrenamiento completo, con validacion al final de cada vuelta, duro unos 63 segundos sin contar carga, extraccion de estados y pruebas de generacion.

## Capacidades

- Generacion de texto con salida estructurada en JSON estricto para respuestas de Python.
- Tool calling y function calling: llamadas a SQLite y a ficheros, con comparacion por nombre de herramienta y parametros.
- Formato de salida sin bloque de codigo Markdown: el adaptador convierte respuestas que ya contenian el JSON correcto dentro de una valla de codigo en JSON desnudo parseable.
- Razonamiento de codigo Python basico: el ejemplo publicado incluye `divmod(-797, 37)` con resultado correcto `[-22, 17]`, aunque el adaptador comete un error aritmetico en ese caso.
- Capacidad multilingue limitada: solo chino (zh) declarado.
- Modo de pensamiento desactivado en las pruebas de generacion ("cerrar pensamiento", segun la model card).
- Capacidades de vision, audio o agentes multi-paso: no disponible.

## Casos de uso

- Extraccion de JSON estricto en pipelines de agentes: el adaptador reduce las respuestas de Python no parseables de 12 a 5 sobre 24 preguntas, lo que facilita encadenar la salida con un parser sin capa de limpieza de vallas Markdown.
- Generacion de llamadas a herramientas en asistentes con SQLite: el modelo mantiene 30/32 llamadas correctas en el conjunto de prueba, con comparacion exacta de nombre y parametros, adecuado para entornos donde no se toleran llamadas mal formadas.
- Automatizacion de operaciones sobre ficheros: 24/24 llamadas correctas en el conjunto de prueba, util en agentes que crean, leen o modifican ficheros con parametros estructurados.
- Prototipado de evaluadores de salida estructurada: el repositorio incluye `score.py`, `questions.json`, `base.json`, `agentmix.json` y `results.json`, de modo que un equipo puede reproducir el analisis de fallos de parseo sin infraestructura adicional.
- Investigacion sobre ajuste de bajo coste en modelos MoE: el procedimiento de extraccion de estados de la ultima capa con vLLM y recalculo en Transformers sirve de plantilla para entrenar adaptadores en GPUs de memoria limitada.
- Comparacion A/B de adaptadores con `disable_adapter()`: el codigo de carga permite ejecutar el mismo prompt con y sin adaptador en la misma sesion, util para validar cambios de formato antes de desplegar.
- Filtrado de respuestas antes de ejecutar codigo: el evaluador distingue entre salida no parseable, parseable pero incorrecta e incompleta, lo que permite construir una politica de rechazo en produccion.

## Benchmarks y rendimiento

El autor publica una evaluacion emparejada de 80 prompts con decodificacion greedy, semilla 1412, maximo de 192 tokens de salida y pensamiento desactivado. Las 10 categorias de plantilla se validaron con un ejemplo cada una y se generaron 8 ejemplos adicionales con parametros distintos.

| Prueba emparejada | Base | AgentMix |
|---|---:|---:|
| Coincidencia estricta total | 62/80 (77,5 %) | 69/80 (86,25 %) |
| Llamada SQLite | 30/32 | 30/32 |
| Llamada a fichero | 24/24 | 24/24 |
| JSON de Python, coincidencia estricta | 8/24 | 15/24 |
| Python permitiendo una valla de codigo | 16/24 | 19/24 |
| Sin parsear | 12 | 5 |
| Parseado pero incorrecto | 4 | 5 |
| Incompleto | 2 | 1 |
| Total permitiendo una valla | 70/80 | 73/80 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que la muestra no permite inferir capacidad de razonamiento general, contexto largo ni tasa de exito real en tareas de herramientas multi-turno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base se ejecuta en BF16 y el adaptador anade 40.960 parametros en float32, un coste despreciable.
- GPU recomendadas: el entrenamiento se realizo en una MetaX C550 de 64 GB. Para inferencia del base en BF16 se necesita hardware con memoria suficiente para un modelo de ~35B en MoE; no se especifican modelos concretos.
- GPU de consumo: no disponible. La informacion no indica si el modelo cabe en GPUs de consumo.
- Opciones de despliegue: vLLM del fabricante con un hook que suma los deltas escalados a las salidas K/V empaquetadas; Transformers 5.27.1 con PEFT 0.22.0 para carga y verificacion. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se indica que el bucle de entrenamiento completo con validacion tarda unos 63 segundos en la MetaX C550.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gong0907/Qwen4-35B-A3B-AgentMix-LoRA | 40.960 en adaptador; base ~35B | no disponible | apache-2.0 | Hugging Face, ModelScope | Adaptador LoRA sobre Qwen4-35B-A3B; 69/80 en prueba emparejada |
| Qwen/Qwen4-35B-A3B (base) | ~35B | no disponible | no disponible | Hugging Face | Modelo base sin ajuste; 62/80 en la misma prueba |
| Otros adaptadores LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparativa con datos es contra el propio modelo base; no se han encontrado alternativas de la misma categoria con cifras publicadas en la informacion disponible.

## Limitaciones y advertencias

- Muestra muy pequena: 80 prompts emparejados y 302 ejemplos de entrenamiento; el autor advierte que no permite concluir mejoras generales de razonamiento o de capacidad agentica.
- Las mejoras se concentran en Python: las 56 preguntas de llamadas a SQLite y ficheros no experimentan cambios en sus secuencias de tokens de salida.
- Persisten errores aritmeticos: en `divmod(-797, 37)` el adaptador devuelve `[-22, -5]` en lugar de `[-22, 17]`; el parseo correcto no garantiza correccion.
- Aumento de respuestas parseables pero incorrectas: de 4 a 5 en el conjunto de prueba.
- El adaptador solo mejora el formato de salida en un subconjunto de prompts; no se debe asumir mejora en tareas fuera de la distribucion de entrenamiento.
- Idioma declarado unicamente chino (zh); el comportamiento en otros idiomas no esta documentado.
- Requiere cargar el modelo base Qwen4-35B-A3B en la revision exacta `c93e56b88723044caa5fb44d752795e41f7a0cc8`; el repositorio contiene solo el adaptador y no los pesos base.
- El evaluador solo parsea la salida y no ejecuta las llamadas generadas; no mide tasa de exito real en produccion.
- Dependencias de version concreta: Transformers 5.27.1 y PEFT 0.22.0 para la verificacion de recarga.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el autor lo etiqueta como experimental.
- La licencia Apache 2.0 cubre el adaptador, pero no se especifican condiciones adicionales del modelo base en la informacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gong0907/Qwen4-35B-A3B-AgentMix-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/gong0907/Qwen4-AgentMix-302
- ModelScope del modelo: https://modelscope.cn/models/gongfan990/Qwen4-35B-A3B-AgentMix-LoRA
- ModelScope del dataset: https://modelscope.cn/datasets/gongfan990/Qwen4-AgentMix-302
- Codigo y estudios: https://github.com/VanGong1999/Qwen4-RepairLab/tree/main/studies/agentmix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
