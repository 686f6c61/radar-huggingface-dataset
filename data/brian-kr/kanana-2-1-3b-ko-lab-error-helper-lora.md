# Brian-kr/Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA

## Resumen

Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA es un adaptador LoRA de tipo SFT (supervised fine-tuning) desarrollado por el usuario Brian-kr sobre el modelo base kakaocorp/kanana-2-1.3b-instruct, un transformer decoder-only de 1.300 millones de parametros de Kakao. El adaptador no modifica la arquitectura del modelo base: se aplica como pesos adicionales sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) para especializar al modelo en una tarea muy concreta.

La tarea que resuelve es la asistencia en coreano a principiantes que encuentran errores durante practicas de Python, Jupyter, Linux y llama.cpp. El modelo guia al usuario con un formato fijo de tres lineas (causa, comprobacion, solucion) en registro formal coreano (존댓말), y cuando la informacion es insuficiente pregunta por el dato que falta en lugar de inventar una solucion. Es relevante como ejemplo de adaptacion ligera y de bajo coste de un modelo pequeno a un dominio muy acotado, con un entrenamiento de solo 52 pasos y 5,51 GiB de VRAM maxima en una NVIDIA L40.

El adaptador tiene 7,86 millones de parametros entrenables, rango 16 y alfa 16 en la version distribuida, y esta pensado para cargarse junto al modelo base mediante PEFT. Su utilidad practica es limitada fuera del escenario de laboratorio descrito, pero ilustra bien como un SFT pequeno puede imponer un formato de respuesta estricto en un modelo de 1,3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Kanana-2-1.3B-Instruct) |
| Parametros totales | 7,86 millones de parametros entrenables en el adaptador; el modelo base tiene 1.300 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la longitud maxima de entrenamiento fue de 512 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones que soporte su repo) |
| Idiomas soportados | coreano (ko) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Rango LoRA | 16 |
| Alfa LoRA | 32 en entrenamiento, 16 en la version distribuida |
| Modulos adaptados | q_proj, k_proj, v_proj, o_proj |
| Revision del modelo base | bf4786aa2a1908adce942d53976270132732f720 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Kanana-2-1.3B-Instruct, un transformer decoder-only de 1,3B parametros de Kakao. La tecnica es LoRA estandar: se congelan los pesos del modelo base y se entrenan matrices de baja dimension sobre las proyecciones de atencion q_proj, k_proj, v_proj y o_proj, con rango 16 y alfa 32 durante el entrenamiento (alfa 16 en la version final). El entrenamiento se realizo en una NVIDIA L40 en precision BF16, durante 4 epocas y 52 pasos, con una tasa de aprendizaje de 0,0002, longitud maxima de 512 tokens y semilla 71. El tiempo de entrenamiento fue de 23,3 segundos y el pico de memoria GPU asignada por PyTorch fue de 5,51 GiB. La perdida se calculo solo sobre los tokens de respuesta y la perdida de validacion final fue de 2,077.

Los datos son 80 escenarios sinteticos de error construidos manualmente. Para entrenamiento se usaron 40 escenarios con cinco formulaciones de pregunta cada uno, lo que da 200 filas; validacion y test usan 20 escenarios separados cada uno. Los escenarios cubren rutas de ficheros, entornos virtuales y dependencias, disco y cache, y carga de modelos y estado del servidor. Los tipos de error se solapan entre los splits. El ajuste es de estilo y formato, no de conocimiento tecnico nuevo. El autor advierte de un problema observado con Transformers 5.27.0: con la cache de generacion activada aparecen tokens repetidos, por lo que la evaluacion se hizo con use_cache=False tanto en el modelo base como en el adaptador.

## Capacidades

- Generacion de texto en coreano con registro formal (존댓말).
- Asistencia a principiantes ante errores en Python, Jupyter, Linux y llama.cpp.
- Respuesta con estructura fija de tres lineas: causa, comprobacion y solucion.
- Peticion de informacion adicional cuando no hay evidencia suficiente para diagnosticar el error, en lugar de asumir un entorno.
- Razonamiento de diagnostico limitado a los tipos de error vistos en entrenamiento (rutas, entornos virtuales, dependencias, disco, cache, carga de modelos, puertos).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de la secuencia causa-comprobacion-solucion.
- No se documenta capacidad de vision ni de audio.
- No se documenta modo de razonamiento extendido mas alla del formato de tres lineas.

## Casos de uso

- Asistencia en laboratorios de formacion: el adaptador responde a alumnos que encuentran errores de rutas o de ejecucion de binarios con un formato uniforme de tres lineas, lo que facilita la correccion automatica de respuestas en un curso.
- Soporte en foros o chats de principiantes de Python y Jupyter: integrado detras de un bot de ayuda, pide los datos que faltan (version, ruta, mensaje de error) antes de proponer una solucion, reduciendo respuestas genericas.
- Diagnostico de errores de llama.cpp en entornos de practica: el modelo reconoce sintomas como ficheros no encontrados o puertos ocupados y propone comprobaciones concretas como ejecutar pwd o cambiar el puerto de un servidor.
- Validacion de formato en pipelines docentes: como el adaptador impone una estructura estricta, se puede usar para generar respuestas de referencia o para comparar estilos de explicacion en materiales de formacion.
- Prototipo de asistente de troubleshooting interno: sirve como base para evaluar si un modelo de 1,3B con un SFT pequeno puede cubrir un dominio acotado antes de invertir en un modelo mayor.
- Demostracion de fine-tuning eficiente: el adaptador es un ejemplo reproducible de SFT con LoRA (52 pasos, 5,51 GiB de pico) que se puede usar en talleres sobre PEFT y modelos coreanos.

## Benchmarks y rendimiento

El autor publica una unica evaluacion sobre 20 filas de test no vistas, con decodificacion greedy, maximo de 160 tokens generados y cache de generacion desactivada. La metrica es el cumplimiento del formato de tres lineas (causa, comprobacion, solucion).

| Modelo | Cumplimiento del formato de tres lineas |
|---|---:|
| Kanana base (kakaocorp/kanana-2-1.3b-instruct) | 0/20 |
| Kanana + este LoRA | 20/20 |

El autor senala que la metrica solo mide la estructura de la respuesta, no la correccion tecnica. En la evaluacion cualitativa se observan fallos: en un caso de dos servidores usando el puerto 8000 el adaptador sugiere cambiar el segundo puerto, pero en un caso donde /health requiere GET recomienda POST, no detecta un desajuste de mayusculas en un nombre de fichero y en un caso de ficheros duplicados recomienda borrar el original sin comprobacion previa. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,3B en BF16 ocupa aproximadamente 2,6 GB de pesos; con el adaptador y el overhead de activaciones y cache KV el consumo real sera mayor. El autor reporta 5,51 GiB de pico durante el entrenamiento en BF16, lo que da una referencia del orden de magnitud.
- GPU recomendadas: el autor entreno en una NVIDIA L40. Para inferencia, cualquier GPU con al menos 8 GB de VRAM deberia poder cargar el modelo base en BF16 o FP16; con cuantizacion de 4 bits el modelo base cabe en GPUs consumer de 6-8 GB.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, aunque no se han publicado mediciones especificas para este adaptador.
- Opciones de despliegue: el autor documenta carga con transformers y peft (PeftModel.from_pretrained). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el adaptador; al ser un LoRA sobre un modelo de 1,3B, seria necesario fusionar el adaptador con el modelo base o usar un servidor que soporte adaptadores PEFT.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (23,3 s para 52 pasos).
- Advertencia de despliegue: con Transformers 5.27.0 y la cache de generacion activada se observaron tokens repetidos; el autor recomienda desactivar la cache (use_cache=False).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA | 7,86 M en adaptador sobre base de 1,3B | no disponible (entrenado a 512 tokens) | SFT LoRA para errores de laboratorio en coreano | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct (modelo base) | 1,3B | no disponible | Modelo instructivo general en coreano | Kanana Open License | Hugging Face |
| Adaptadores LoRA comunitarios sobre modelos coreanos pequenos | variable | variable | Especializacion de dominio | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada. La comparacion mas directa es con el modelo base, que obtiene 0/20 en la metrica de formato frente a 20/20 del adaptador.

## Limitaciones y advertencias

- El adaptador es un ajuste de estilo y formato entrenado con 80 escenarios sinteticos; no aporta conocimiento tecnico nuevo ni garantiza la correccion de los diagnosticos.
- Se han observado errores tecnicos concretos en la evaluacion: recomendar POST donde se requiere GET, no detectar desajustes de mayusculas en nombres de fichero y sugerir borrar ficheros sin comprobacion.
- El modelo solo esta entrenado y evaluado en coreano; no se documenta comportamiento en otros idiomas.
- La longitud maxima de entrenamiento es de 512 tokens, lo que limita la complejidad de los errores que puede tratar.
- Con Transformers 5.27.0 y cache de generacion activada aparecen tokens repetidos; es necesario desactivar la cache.
- Licencia Kanana Open License: el uso y la redistribucion estan sujetos a las restricciones de la seccion 2.2 y a las condiciones de redistribucion de la seccion 3. Hay que revisar el fichero LICENSE antes de un uso comercial.
- El autor advierte de que los comandos y rutas generados deben verificarse en el entorno real, ya que versiones distintas de sistema operativo o librerias pueden cambiar el resultado.
- Riesgo de alucinacion en opciones de comandos y rutas no vistas durante el entrenamiento.
- El repositorio no tiene descargas ni likes en el momento de la consulta y el tamano del repo es de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el adaptador es muy pequeno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Brian-kr/Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Revision del modelo base usada: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct/tree/bf4786aa2a1908adce942d53976270132732f720
- Licencia Kanana Open License: https://huggingface.co/Brian-kr/Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA/blob/main/LICENSE
- Aviso de copyright de Kakao: https://huggingface.co/Brian-kr/Kanana-2-1.3B-KO-Lab-Error-Helper-LoRA/blob/main/NOTICE
- Libreria PEFT: https://github.com/huggingface/peft
