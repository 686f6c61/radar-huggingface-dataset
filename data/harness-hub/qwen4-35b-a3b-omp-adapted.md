# harness-hub/Qwen4-35B-A3B-omp-adapted

## Resumen

`harness-hub/Qwen4-35B-A3B-omp-adapted` es un adaptador LoRA publicado por harness-hub para el modelo base Qwen/Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura A3B del identificador). El adaptador esta disenado especificamente para funcionar como modelo subyacente del agente oh-my-pi (`omp`) en los tres niveles de esfuerzo de razonamiento disponibles (`low`, `high` y `xhigh`), de modo que un unico adaptador cubre todos ellos.

Su relevancia practica no reside en mejorar la precision bruta, sino en la eficiencia por intento resuelto: bajo `omp`, el adaptador reduce entre un 21% y un 42% los tokens de salida por intento resuelto en SWE-bench Pro, y entre un 39% y un 49% en Terminal-Bench 2.1 en los niveles `low` y `high`. Ese ahorro se traduce en menor latencia y menor coste por tarea en pipelines de agentes de codigo, a cambio de sacrificios de precision acotados y documentados en dos configuraciones concretas.

El repositorio se publico el 23 de diciembre de 2026 bajo licencia Apache 2.0, con 0 descargas y 1 like en el momento de redactar esta ficha, y el tamano del repo aparece como 0.0 GB, lo cual es coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, de arquitectura MoE y modalidad image-text-to-text |
| Parametros totales | 35.000 millones en el modelo base; no disponible el numero de parametros entrenados del adaptador |
| Parametros activos | 3.000 millones en el modelo base (nomenclatura A3B) |
| Longitud de contexto | 256.000 tokens en la configuracion de evaluacion (256k en el servidor `models.yml`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; se menciona una release GGUF con el adaptador fusionado (merge W + (alpha / r) · B·A en float32 y conversion a BF16), sin detallar los niveles de cuantizacion |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango maximo 32 (el ejemplo de servicio usa `--max-lora-rank 32`) que se aplica sobre Qwen4-35B-A3B. El modelo base emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, y su pipeline es `image-text-to-text`, por lo que acepta tanto texto como imagenes. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base, ni si se aplico RLHF o DPO en su entrenamiento previo.

El adaptador se entreno con aprendizaje por refuerzo en TRL, concretamente con GRPO y un regimen asincrono (`async-grpo`), de forma simultanea en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`), con una penalizacion por longitud escalada segun el esfuerzo de cada nivel. El objetivo del entrenamiento es reducir el numero de tokens de salida por intento resuelto sin degradar la tasa de resolucion mas alla de unos margenes tolerados. En la evaluacion, el adaptador se fusiono con los pesos base mediante la formula `W + (alpha / r) · B·A` en float32 y posterior conversion a BF16, el mismo procedimiento que la release GGUF.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es `image-text-to-text`, por lo que el modelo base admite entradas de imagen y texto.
- Razonamiento con esfuerzo configurable: los niveles `low`, `high` y `xhigh` se seleccionan por peticion mediante `chat_template_kwargs.reasoning_effort`, con las etiquetas think activadas.
- Uso de herramientas: el adaptador esta entrenado para el bucle de herramientas del arnes `omp`, que incluye las herramientas `read`, `bash`, `edit`, `write`, `grep` y `glob`.
- Ejecucion de tareas de agentes de larga duracion: las evaluaciones cubren intentos de hasta 4 horas en Terminal-Bench 2.1 y de hasta 2 horas en SWE-bench Pro.
- Edicion y resolucion de problemas de codigo en repositorios, con hasta 65.536 tokens de salida por llamada al modelo.
- Reduccion de consumo de tokens y llamadas a herramientas: entre un 6% y un 12% menos llamadas a herramientas por intento resuelto en SWE-bench Pro y entre un 2% y un 13% menos en Terminal-Bench 2.1.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de resolucion de incidencias en repositorios: integrado via `omp` y vLLM con `--enable-lora`, el adaptador ejecuta ciclos de lectura, edicion y ejecucion de pruebas sobre el repositorio, gastando una mediana de 25.000 a 43.000 tokens por intento resuelto segun el nivel de esfuerzo frente a 42.000 a 54.000 del modelo base.
- Automatizacion de tareas de terminal: en Terminal-Bench 2.1 la mediana de tokens por intento resuelto baja de 17.000 a 10.000 con `low` y de 17.000 a 9.000 con `high`, lo que reduce el coste de agentes que ejecutan comandos de shell en cadenas largas.
- Orquestacion con presupuesto de tokens: cuando se fija un limite de 30.000 tokens de salida por intento en SWE-bench Pro, el adaptador resuelve el 35% / 47% / 18% de los intentos en `low` / `high` / `xhigh`, frente al 18% / 18% / 9% del modelo base, lo que lo hace adecuado para entornos con cuotas estrictas de consumo.
- Despliegue con multiples niveles de coste sobre un mismo artefacto: al cubrir un unico adaptador los tres niveles de esfuerzo, se puede escalar el razonamiento por peticion sin mantener tres adaptadores distintos ni versionado separado.
- Pipelines de CI con tareas de programacion acotadas: el menor numero de llamadas a herramientas por intento resuelto (0,87x a 0,95x segun el caso) reduce el tiempo total de ejecucion de tareas de agente dentro de un flujo de integracion.
- Servicio multiinquilino con LoRA dinamica: vLLM permite servir el modelo base con el adaptador cargado como modulo LoRA (`--enable-lora --max-lora-rank 32 --lora-modules qwen4-omp=...`), de forma que otras aplicaciones pueden seguir usando el modelo base sin el adaptador en el mismo servidor.
- Analisis de capturas y documentacion tecnica combinado con codigo: al heredar la modalidad `image-text-to-text` del base, el adaptador puede recibir imagenes junto con el contexto de la tarea en flujos de depuracion de interfaces.

## Benchmarks y rendimiento

Los resultados se obtuvieron con `omp` 19.3.0, temperatura 1.0, contexto de 256.000 tokens y hasta 64.000 tokens de salida por llamada al modelo, en HF Sandboxes con acceso a internet, con 3 ejecuciones por tarea y comparacion emparejada.

| Benchmark | Esfuerzo | avg@3: base a adaptador | Diferencia [IC 95%] | Tokens de salida por intento resuelto | Llamadas a herramientas por intento resuelto | Tareas (evaluadas / resueltas por ambos) |
|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 70,6% a 67,6% | −3,0 [−10,0; +3,8] | 29,4k a 17,8k (0,61x) | 29 a 25 (0,87x) | 88 / 67 |
| Terminal-Bench 2.1 | high | 72,0% a 66,3% | −5,7 [−11,0; −0,2] | 31,9k a 16,2k (0,51x) | 29 a 27 (0,95x) | 88 / 67 |
| Terminal-Bench 2.1 | xhigh | 72,4% a 75,3% | +2,9 [−2,7; +8,4] | 31,7k a 31,4k (0,99x) | 26 a 25 (0,98x) | 87 / 70 |
| SWE-bench Pro (hard 51) | low | 73,2% a 72,5% | −0,7 [−7,2; +5,9] | 42,8k a 33,6k (0,79x) | 62 a 59 (0,94x) | 51 / 39 |
| SWE-bench Pro (hard 51) | high | 75,8% a 73,2% | −2,6 [−9,8; +3,9] | 46,3k a 27,1k (0,58x) | 64 a 56 (0,88x) | 51 / 43 |
| SWE-bench Pro (hard 51) | xhigh | 82,4% a 77,1% | −5,2 [−11,1; 0,0] | 57,0k a 43,8k (0,77x) | 66 a 59 (0,89x) | 51 / 46 |

Datos adicionales del informe: la mediana del intento resuelto en SWE-bench Pro pasa de 42k / 46k / 54k tokens a 31k / 25k / 43k tokens; con presupuesto de 30k tokens de salida por intento en SWE-bench Pro, el adaptador resuelve el 35% / 47% / 18% en `low` / `high` / `xhigh` frente al 18% / 18% / 9% del modelo base. En Terminal-Bench 2.1 la mediana del intento resuelto baja de 17k / 17k / 21k a 10k / 9k / 19k. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base tiene 35.000 millones de parametros totales y 3.000 millones activos, por lo que el peso relevante para el calculo de memoria es el de los 35B totales, mas la memoria de la cache KV para el contexto configurado.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entorno de evaluacion utiliza vLLM 0.35.0rc1.dev384 (commit `486a9b171`) con transformers 5.25.1, sin detallar el hardware.
- Encaje en GPU de consumo: no disponible; no se indica cuantizacion ni huella de memoria que permita determinarlo.
- Opciones de despliegue: vLLM con `--tokenizer-mode hf --enable-lora --max-lora-rank 32 --lora-modules qwen4-omp=<ruta>`, y una release GGUF con el adaptador ya fusionado en los pesos base (merge en float32 con posterior conversion a BF16).
- Latencia y throughput: no disponibles. Los unicos datos de coste son los tokens de salida y llamadas a herramientas por intento resuelto descritos en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en las tareas evaluadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harness-hub/Qwen4-35B-A3B-omp-adapted | Adaptador LoRA sobre base de 35B totales / 3B activos | 256k tokens | Resuelve mas intentos con presupuesto de 30k tokens en SWE-bench Pro (35/47/18% frente a 18/18/9%) y Terminal-Bench 2.1 (mediana 10k/9k/19k frente a 17k/17k/21k); menor precision en dos configuraciones | Apache 2.0 | Hugging Face, repo con 0 descargas y 1 like |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 256k tokens en el arnes de evaluacion | Referencia base de la comparativa; mayor precision en Terminal-Bench 2.1 `high` (−5,7 puntos del adaptador) y en SWE-bench Pro `xhigh` (−5,2 puntos del adaptador) | No disponible en la informacion proporcionada | Hugging Face, revision `849378c8` usada en la evaluacion |
| Adaptador pi de la misma familia | No disponible | No disponible | La model card indica que el adaptador comparte receta de entrenamiento con la version para pi, sin publicar resultados propios en la informacion disponible | No disponible | Se menciona en el blog de harness adapters de Qwen4 |

No hay en la informacion proporcionada datos de modelos comparables de tipo agente fuera de la familia Qwen4, por lo que la comparativa se limita a estas referencias.

## Limitaciones y advertencias

- Precision inferior en dos configuraciones: Terminal-Bench 2.1 en `high` pierde 5,7 puntos (IC 95% de −11,0 a −0,2) y SWE-bench Pro en `xhigh` pierde 5,2 puntos (IC 95% de −11,1 a 0,0). El intervalo de esta ultima incluye cero.
- El resto de configuraciones se mantiene dentro de los 3 puntos del modelo base, sin diferencias estadisticamente significativas segun los intervalos publicados.
- El adaptador esta condicionado al arnes `omp`: las evaluaciones se hicieron con un conjunto restringido de herramientas (`read`, `bash`, `edit`, `write`, `grep`, `glob`) y con las funciones de titulo, LSP, extensiones, skills, reglas y memoria desactivadas. Su comportamiento fuera de ese bucle de agentes no esta documentado.
- Las ganancias dependen en gran medida del esfuerzo seleccionado: en `xhigh` sobre Terminal-Bench 2.1 el ahorro de tokens es practicamente nulo (0,99x) y las llamadas a herramientas apenas cambian (0,98x).
- Las metricas se obtuvieron con temperatura 1,0 y 3 ejecuciones por tarea, con 51 tareas en SWE-bench Pro (hard 51) y 88/87 tareas en Terminal-Bench 2.1. El numero de tareas resueltas por ambos modelos oscila entre 39 y 70 segun la configuracion.
- En las imagenes de tarea de SWE-bench Pro basadas en Alpine, el complemento nativo de `omp` (compilado para glibc) no carga tal cual y se reenlazo contra musl + gcompat durante la instalacion, en ambos modelos. Quien reproduzca la evaluacion debe aplicar el mismo ajuste.
- Riesgo de alucinacion, sesgos conocidos y cobertura linguistica: no disponibles en la informacion proporcionada.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero la licencia del modelo base Qwen/Qwen4-35B-A3B no figura en la informacion disponible y debe comprobarse antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe evidencia de uso generalizado en produccion.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del agente oh-my-pi: https://github.com/can1357/oh-my-pi
- Blog sobre la receta compartida del adaptador: https://huggingface.co/blog/qwen4-harness-adapters
