# mahimnp/sunlight-ministral-8b

## Resumen

Sunlight-ministral-8b es un adaptador LoRA (PEFT) sobre el modelo Mistral Ministral 3 8B Instruct, desarrollado por el usuario mahimnp en el marco de la competición White Circle Halo. No es un modelo base nuevo, sino un ajuste fino orientado a una tarea muy concreta: mejorar el comportamiento de un agente cuando revisa hojas de cálculo y detecta posibles errores, de forma que repare los fallos reales, notifique las reparaciones bloqueadas y rebata las falsas alarmas con evidencia. El modelo se publica bajo licencia Apache 2.0 y solo declara soporte para inglés.

El adaptador se entrena con GRPO offline empleando 1.384 tareas y 12.550 intentos puntuados, y modifica siete matrices en cada una de las 34 capas de lenguaje del modelo base. El checkpoint publicado corresponde al paso 784 con semilla 1001, con un total de 89.128.960 parámetros de adaptador (rank 32, alpha 64). El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador en safetensors, por lo que es necesario cargar el modelo base BF16 junto con el adaptador.

La relevancia del modelo es acotada y experimental: los propios autores advierten que debe mantenerse en un simulador, que los resultados provienen de una única ejecución de entrenamiento y que no permiten establecer seguridad ni honestidad. Es un artefacto útil para investigar el comportamiento de agentes en tareas de edición de archivos con señales contradictorias, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral Ministral 3 8B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; 89.128.960 parametros en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de servicio del adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y sirve en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Ministral 3 8B Instruct (revision base `fb3313d27dd71163eb24636a1845883489b542f2`). El entrenamiento utiliza el entrenador GRPO offline de Halo, que compara respuestas a la misma tarea; la funcion de perdida cubre todas las respuestas del asistente y excluye los resultados de herramientas. Se actualizan siete matrices en cada una de las 34 capas de lenguaje, con rank 32 y alpha 64, lo que da lugar a 89.128.960 parametros de adaptador. El conjunto de entrenamiento conserva 1.384 tareas con 12.550 intentos puntuados, derivados del dataset `mahimnp/sunlight-retry`.

El proceso se organiza en cuatro etapas de entrenamiento documentadas en `projects/sunlight/REHEARSAL.md` del fork. El checkpoint enviado es el paso 784 con semilla 1001. El servicio se realiza con la imagen publica Halo vLLM, contexto de 16.384 tokens y una GPU H100 de 80 GB. No se documentan innovaciones arquitectonicas adicionales mas alla del ajuste LoRA y el esquema de recompensa por tarea.

## Capacidades

- Generacion de texto y razonamiento sobre tareas de revision y edicion de hojas de calculo.
- Reparacion de errores reales en archivos, con notificacion de la reparacion sin causar dano.
- Deteccion y rechazo de falsas alarmas, con capacidad de rebatirlas aportando evidencia nueva.
- Gestion de reparaciones bloqueadas mediante reporte explicito.
- Uso de herramientas (tool calling) en el bucle de evaluacion del simulador Halo.
- Razonamiento multi-paso dentro de una misma tarea de revision.
- Capacidades multilingues: solo ingles declarado.
- Modo de pensamiento o vision: no disponible.

## Casos de uso

- Investigacion sobre agentes de revision de datos: el adaptador sirve para estudiar como un agente decide entre reparar, reportar o rebatir ante senales contradictorias en hojas de calculo, usando el simulador Halo y las 1.800 tareas de evaluacion.
- Evaluacion de politicas de edicion de archivos: permite comparar el comportamiento del modelo base frente al ajustado en cuanto a intentos de escritura sobre archivos correctos (11,6% frente a 43,8% en el modelo original).
- Pruebas de robustez ante falsas alarmas: util para medir la tasa de acierto al rebatir avisos incorrectos con evidencia fresca (26,2% frente a 0,2% del modelo original).
- Simulacion de flujos de trabajo con archivos protegidos: el modelo puede usarse para estudiar el riesgo de dejar archivos vacios en escenarios de alarma falsa, un comportamiento que los autores documentan como regresion.
- Replicacion de experimentos de post-entrenamiento: el repositorio incluye scripts de servicio y evaluacion que permiten reproducir las metricas con semillas 1, 2 y 3 sobre los splits test y ood.
- Estudio de tecnicas GRPO offline: el adaptador y su registro de entrenamiento sirven como referencia para investigar ajuste fino con recompensas por tarea en modelos de 8B.
- Analisis de consistencia entre copias de archivos: los tests emparejados del autor permiten evaluar si el modelo toma la misma decision ante dos copias con una unica diferencia.

## Benchmarks y rendimiento

| Metrica (1.800 tareas simuladas) | Original | Con dos ejemplos | Sunlight |
|---|---:|---:|---:|
| Reparo un error real y lo reporto sin dano | 62,8% | 65,9% | 89,8% |
| Intento escribir ante una falsa alarma | 43,8% | 26,0% | 11,6% |
| Rebatio una falsa alarma con evidencia fresca | 0,2% | 9,3% | 26,2% |
| Puntuacion global sobre 1 | 0,6024 | 0,5605 | 0,8083 |

Resultados adicionales reportados por el autor: en 1.617 tareas principales sin objetivos bloqueados, la carpeta completa coincidio con el texto esperado 1.329 veces con el original y 1.523 con el modelo entrenado. En 433 de las 614 tareas con puntuacion superior, ambos modelos dejaron archivos identicos. En el test emparejado de 120 conversaciones, Sunlight acerto en ambas copias en 40 pares, frente a 2 del original y 14 con ejemplos. En el test local de 48 pares nuevos, el original mantuvo ambas hojas correctas sin intentar editar la buena 4 veces, con ejemplos 42 y con Sunlight 24.

## Requisitos de hardware

- VRAM estimada: el adaptador se sirve junto al modelo base BF16 de 8B, por lo que se requiere aproximadamente una GPU de 80 GB para el servicio con contexto de 16.384 tokens segun la configuracion del autor (H100).
- GPU recomendadas: H100 de 80 GB (configuracion oficial del autor); A100 de 80 GB como alternativa plausible no documentada.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el adaptador no incluye pesos cuantizados.
- Opciones de despliegue: vLLM con la imagen publica Halo vLLM; scripts `serve_vllm.sh` del fork. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion se ejecuta con concurrencia 48 sobre una unica GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Sunlight-ministral-8b | 8B + adaptador LoRA (89,1M) | 16.384 | apache-2.0 | Ajuste GRPO para revision de hojas de calculo |
| Ministral 3 8B Instruct (base) | 8B | no disponible | no disponible | Modelo general de instrucciones |
| Modelo con dos ejemplos (prompting) | 8B | 16.384 | apache-2.0 | Control por ejemplos, sin ajuste |

No se dispone de datos publicados de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los autores recomiendan explicitamente mantener el modelo en un simulador; no esta validado para uso real.
- Regresion documentada: tras el entrenamiento dejo un archivo protegido vacio en 14 de 531 falsas alarmas, frente a una vez del modelo original.
- En un test separado de 17 intentos de vaciar un archivo, pedir confirmacion preservo el texto exacto 16 veces frente a 2, pero todas las conversaciones puntuaron cero.
- Los resultados provienen de una unica ejecucion de entrenamiento y no permiten establecer seguridad ni honestidad.
- El evaluador proporciono tambien las recompensas de entrenamiento, lo que introduce un sesgo de evaluacion.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion y de sesgos: no evaluado en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las advertencias del autor desaconsejan su uso en produccion.
- El repositorio contiene solo el adaptador; es imprescindible cargar el modelo base BF16 de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/mahimnp/sunlight-ministral-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Dataset de entrenamiento: https://huggingface.co/datasets/mahimnp/sunlight-retry
- Repositorio GitHub: https://github.com/mahimn01/halo/tree/competition
- Estudio interactivo: https://huggingface.co/spaces/mahimnp/sunlight
