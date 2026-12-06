# mseo3/klear8b-planswap-rl-v11-s40

## Resumen

klear8b-planswap-rl-v11-s40 es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) sobre una base de la familia Qwen3, con 8.190.735.360 parametros totales en formato safetensors. Lo publica el usuario mseo3 en Hugging Face y forma parte de una serie iterativa de experimentos de RL (v7, v8, v9, v10 y ahora v11) orientados a un comportamiento muy concreto: la generacion de "planes" y su ejecucion en cuerpos de texto, con una recompensa que evalua la calidad del plan, del cuerpo generado y de la siguiente linea de plan.

La particularidad de esta version es que se trata de una copia en bf16 de un guardado en fp32, y que constituye una revision "sobre-penalizada" de RL v10: se mantiene toda la configuracion de v10 (juez GEPA con rubrica G1 al final del paso sobre plan, cuerpo y siguiente linea de plan; ventaja de completado sobre todo el cuerpo con escala de longitud por fila; 64 puntos por 8 cuerpos; KL 0.001; perdida con media por token) y se cambia unicamente la parte de completado de la recompensa, que pasa a valores DONE 1.0, UNDER 0.5, OFF 0.5 y OVER 0.75.

El modelo es relevante como artefacto de investigacion en RL aplicado a planificacion, no como modelo de proposito general: no hay model card con especificaciones de contexto, idiomas o licencia, cero descargas y cero likes en el momento de la consulta, y el repositorio se limita a los pesos y un manifiesto de integridad. Su interes esta en documentar una ablacion concreta del esquema de recompensa dentro de una misma familia de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Qwen3, segun tag del repositorio); detalles no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (copia bf16 de un guardado fp32) |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo como qwen3, por lo que la base es presumiblemente un transformer decoder-only de la familia Qwen3 con unos 8.190 millones de parametros. No se aportan datos sobre el numero de tokens de preentrenamiento, la composicion del corpus, la longitud de contexto nativa ni si hubo RLHF o DPO en la base; toda la informacion de entrenamiento disponible corresponde a la fase de RL de esta serie.

La fase de RL documentada es un ajuste por refuerzo con referencia KL contra el checkpoint RL v10 s40 (identificador 669ff343), optimizador nuevo y una recompensa compuesta. El juez es un GEPA con rubrica G1 aplicado al final del paso sobre el plan, el cuerpo y solo la siguiente linea de plan. La ventaja de completado se calcula sobre todo el cuerpo con una escala de longitud por fila, la siguiente linea de plan no se entrena, se muestrean 64 puntos por 8 cuerpos, el coeficiente KL es 0.001 y la perdida usa media por token. El cambio respecto a v10 es unicamente la recompensa de completado: DONE 1.0, UNDER 0.5, OFF 0.5 y OVER 0.75 (en v10 UNDER era 0.5 y el resto 1.0). Las filas de entrenamiento son los pasos 41 en adelante de v10 en su orden, seguidas de las filas que v10 nunca entreno, con parches acumulados de las versiones v7 a v11 y paso global 40. El repositorio incluye un MANIFEST.md5 subido en ultimo lugar que lista el resto de ficheros.

## Capacidades

- Generacion de texto y razonamiento en el dominio especifico de planificacion y ejecucion de planes, que es el objetivo declarado del ajuste RL.
- Produccion de "planes" estructurados y de cuerpos de texto que los desarrollan, con una siguiente linea de plan generada pero no entrenada de forma directa.
- No hay evidencia publicada de soporte de tool calling ni de function calling.
- No hay evidencia publicada de capacidades de agente o de razonamiento multi-paso mas alla del esquema plan-cuerpo-siguiente linea.
- Capacidades multilingues: no disponibles; no se documentan idiomas.
- No se documentan modos especiales como thinking mode, vision o audio.
- Al ser un ajuste RL de proposito muy acotado, es probable que las capacidades generales heredadas de la base Qwen3 se hayan estrechado hacia el formato de plan, aunque esto no esta cuantificado en la informacion disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el checkpoint sirve como punto de comparacion directo frente a RL v10 s40 para medir el efecto de endurecer la penalizacion de la recompensa de completado (UNDER 0.5, OFF 0.5, OVER 0.75 frente a la configuracion anterior).
- Ablaciones de esquemas de recompensa: util para estudiar como cambia el comportamiento del modelo al variar los pesos de DONE, UNDER, OFF y OVER manteniendo fijo el juez GEPA, el KL y la escala de longitud.
- Estudio de desviacion respecto a la referencia KL: con KL 0.001 y optimizador nuevo, permite analizar cuanto se aleja el modelo de su referencia tras 40 pasos adicionales.
- Generacion de planes en dominios acotados: si el formato de plan del entrenamiento coincide con el flujo de trabajo de un equipo, el modelo puede producir borradores de plan y cuerpos asociados, siempre con revision humana.
- Reproduccion de pipelines de RL: el MANIFEST.md5 y los parches acumulados v7-v11 permiten reconstruir y auditar la cadena de entrenamiento para replicar el experimento.
- Evaluacion de robustez de jueces automaticos: el uso de un juez GEPA con rubrica G1 sobre plan, cuerpo y siguiente linea es un caso practico para estudiar sesgos y estabilidad de jueces LLM en bucles de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas memoria para el contexto y las activaciones; el repositorio ocupa 16,4 GB.
- En fp32 el modelo requeriria unos 32,8 GB solo para pesos, por lo que el checkpoint bf16 es la opcion practica.
- GPU recomendadas: A100 40 GB o H100 para inferencia comoda en bf16 con contexto amplio; una RTX 4090 de 24 GB puede alojar los pesos en bf16 pero con margen limitado para contexto y activaciones.
- Cabe en GPU de consumo de 24 GB o mas en bf16, y en GPUs de 16 GB solo mediante cuantizacion, para la cual no se publican recetas en el repositorio.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama previa conversion a GGUF; no se documenta ninguna integracion oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v11-s40 | 8,19 B | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| klear8b-planswap-rl-v10-s40 (mseo3) | ~8,19 B (misma base) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, checkpoint de referencia |
| Qwen3 base de ~8 B | ~8 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa se limita a los checkpoints de la misma serie y a la base Qwen3, porque no se dispone de datos de rendimiento ni de especificaciones de contexto para establecer comparaciones cuantitativas con alternativas externas.

## Limitaciones y advertencias

- No hay licencia declarada, por lo que no puede asumirse ningun permiso de uso comercial; debe consultarse al autor antes de cualquier despliegue.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o ventanas largas.
- El ajuste RL esta disenado para un formato muy especifico (plan, cuerpo y siguiente linea de plan); fuera de ese esquema el comportamiento puede degradarse de forma no documentada.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Sesgos conocidos: no disponibles; al no haber evaluacion, no puede descartarse la herencia de sesgos de la base y del juez GEPA usado en el entrenamiento.
- El checkpoint es una copia bf16 de un guardado fp32 que puede no conservarse, de modo que la precision numerica respecto al original no es exacta.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- El repositorio depende de un MANIFEST.md5 para verificar integridad; conviene comprobarlo antes de cargar los pesos.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en integraciones.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v11-s40
- Checkpoint de referencia RL v10 s40: https://huggingface.co/mseo3/klear8b-planswap-rl-v10-s40
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
