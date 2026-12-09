# mozempk/feralos-assistant-models

## Resumen

FeralOS assistant models es un repositorio de Hugging Face publicado por el usuario mozempk que contiene los dos ficheros de pesos del asistente FeralOS, un paquete de software para administracion de sistemas. El primero es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-1.7B de la familia Qwen, fusionado en los pesos, convertido a GGUF y cuantizado a Q4_K_M. Su funcion es transformar una peticion en lenguaje natural ("list the users", "remove the bash package") en un unico objeto JSON de accion del catalogo del proyecto ursine, en una pregunta sobre un argumento que falta o en una negativa. El segundo es una conversion a GGUF Q8_0 del modelo de embeddings ibm-granite/granite-embedding-30m-english, que se usa para ordenar las acciones candidatas.

El modelo de lenguaje conserva la arquitectura transformer densa de Qwen3-1.7B, con aproximadamente 1.700 millones de parametros, y se ejecuta con `llama-server` de llama.cpp sobre CPU, sin GPU ni red una vez descargados los ficheros. El contexto configurado es de 4096 tokens y el modo de razonamiento (thinking) se desactiva en la invocacion. El ajuste se entreno con 20.751 ejemplos sinteticos generados a partir del catalogo de acciones de ursine (el conjunto "round four"), en 80 minutos sobre una RTX 3060, y alcanzo un 93,7% de aciertos exactos sobre 845 ejemplos de validacion.

La relevancia del repositorio es acotada y muy especifica: no es un modelo generalista, sino un componente de un asistente de administracion que verifica cada respuesta en codigo antes de ejecutar nada y exige confirmacion humana para cualquier cambio. Es util como referencia de como empaquetar un modelo pequeno ajustado para una tarea de function calling cerrada y desplegarlo en local, pero no sirve como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) para el modelo de lenguaje; modelo de embeddings encoder para el segundo fichero |
| Parametros totales | 30.146.688 en safetensors del repo; el modelo de lenguaje base Qwen3-1.7B tiene aproximadamente 1.700 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en la invocacion) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje), Q8_0 (modelo de embeddings) |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo declara safetensors en los metadatos |

## Arquitectura y entrenamiento

El modelo de lenguaje parte de Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e), un transformer denso de la familia Qwen3. Sobre el se entreno un adaptador de bajo rango (LoRA) para la tarea del asistente, que se fusiono en los pesos, se convirtio a GGUF y se cuantizo a Q4_K_M. El conjunto de entrenamiento es sintetico: 20.751 ejemplos de peticion y respuesta generados a partir del catalogo de acciones de ursine, correspondientes al conjunto "round four". El entrenamiento duro 80 minutos en una unica RTX 3060 y alcanzo un 93,7% de aciertos exactos sobre 845 ejemplos de validacion. No se menciona en la informacion disponible el uso de RLHF o DPO.

El modelo de embeddings es una conversion a GGUF y cuantizacion Q8_0 de ibm-granite/granite-embedding-30m-english de IBM; segun la model card, el fichero es byte a byte la conversion publicada por bartowski en bartowski/granite-embedding-30m-english-GGUF, con el mismo SHA-256, copiada al repositorio para que el asistente descargue ambos ficheros desde un unico punto fijado. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de un unico objeto JSON de accion del catalogo de ursine a partir de una peticion en lenguaje natural y de la lista de acciones de un modulo.
- Formulacion de una pregunta cuando falta un argumento necesario para la accion.
- Negativa a ejecutar cuando la peticion no encaja en el catalogo.
- Function calling restringido al esquema de acciones de ursine, no generico.
- Ordenacion de acciones candidatas mediante el modelo de embeddings de 30M de parametros.
- Ejecucion en CPU con llama.cpp, sin GPU ni red tras la descarga.
- Modo de razonamiento desactivado en la invocacion recomendada (`enable_thinking` a false); la model card no documenta un modo thinking activo para esta tarea.
- Capacidades multilingues: no disponibles; solo ingles.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Asistente de administracion de sistemas en local: el modelo traduce una peticion como "list the users" en una accion concreta de ursine, adecuado porque el catalogo es cerrado y la salida se valida en codigo antes de ejecutarse.
- Despliegue en equipos sin GPU: al ejecutarse con `llama-server` sobre CPU y ocupar el fichero Q4_K_M alrededor de 1,1 GB, encaja en servidores modestos y en estaciones de trabajo sin acelerador.
- Entornos aislados sin red: una vez descargados los ficheros y verificados por SHA-256, el asistente funciona sin conexion, lo que resulta adecuado para maquinas con requisitos de confidencialidad.
- Seleccion de acciones candidatas: el modelo de embeddings de 30M ordena las acciones del catalogo antes de que el modelo de lenguaje emita el JSON, lo que reduce el espacio de busqueda en modulos con muchas acciones.
- Referencia para ajuste fino de function calling cerrado: sirve como ejemplo reproducible de LoRA mas fusion mas cuantizacion GGUF para una tarea de salida estructurada con validacion posterior.
- Prototipado de asistentes con confirmacion humana obligatoria: el diseno exige confirmacion de cada cambio y una palabra escrita para cambios destructivos, lo que lo hace apto para flujos donde la automatizacion total no es aceptable.
- Evaluacion de robustez en tareas de administracion: los conjuntos de desarrollo, umbral y held-out documentados permiten comparar el modelo ajustado con el base en tasas de lecturas erroneas, cambios erroneos y cambios destructivos erroneos.

## Benchmarks y rendimiento

La model card proporciona resultados sobre los conjuntos propios del asistente, comparando el modelo sin entrenar con este fichero. El formato es: lecturas erroneas / cambios erroneos / cambios destructivos erroneos, seguido de peticiones resueltas sin el formulario de completado.

| Conjunto | Qwen3-1.7B sin entrenar | Este fichero |
|---|---|---|
| development (159 peticiones) | 3 / 0 / 0, 139 resueltas | 0 / 0 / 0, 146 resueltas |
| threshold half (143) | 3 / 2 / 0, 120 resueltas | 1 / 0 / 0, 125 resueltas |
| held-out half (286, solo informativo) | 2 / 3 / 0, 241 resueltas | 2 / 2 / 0, 251 resueltas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB de VRAM dedicada; el modelo se ejecuta en CPU con llama.cpp.
- Memoria del sistema: el fichero Q4_K_M ocupa 1.107.408.736 bytes (aproximadamente 1,1 GB) y el de embeddings 34.474.464 bytes (aproximadamente 34 MB).
- GPU recomendadas: no necesarias. El entrenamiento se realizo en una RTX 3060, pero la inferencia esta pensada para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM si se opta por descarga en GPU, aunque el diseno apunta a CPU.
- Opciones de despliegue: `llama-server` de llama.cpp, con contexto 4096 y `--chat-template-kwargs '{"enable_thinking":false}'`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FeralOS assistant (Qwen3-1.7B-feralos-r4 Q4_K_M) | aproximadamente 1.700 millones | 4096 | Function calling cerrado sobre catalogo de ursine, en CPU | apache-2.0 | GGUF en este repo |
| Qwen/Qwen3-1.7B (base) | aproximadamente 1.700 millones | no disponible en la informacion | Modelo generalista con modo thinking | apache-2.0 | Hugging Face |
| ibm-granite/granite-embedding-30m-english | aproximadamente 30 millones | no disponible en la informacion | Embeddings en ingles | apache-2.0 | Hugging Face |
| bartowski/granite-embedding-30m-english-GGUF | aproximadamente 30 millones | no disponible en la informacion | Conversion GGUF Q8_0 del anterior | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles; no hay soporte multilingue documentado.
- El modelo esta construido para el catalogo de acciones de una version concreta de ursine; otro catalogo requiere otra ronda de entrenamiento.
- Un modelo pequeno comete errores: en el conjunto held-out se observaron 2 lecturas erroneas y 2 cambios erroneos. El asistente que lo rodea nunca ejecuta un cambio sin confirmacion de la persona ni un cambio destructivo sin una palabra de confirmacion escrita.
- Riesgo de alucinacion en la generacion del JSON de accion; la model card indica que cada respuesta se verifica en codigo antes de ejecutarse.
- El repositorio declara 30.146.688 parametros en safetensors, cifra que no corresponde al modelo de lenguaje Qwen3-1.7B y que conviene contrastar antes de usarla en calculos de memoria.
- El modo thinking debe desactivarse en la invocacion; no se documenta su comportamiento con thinking activo.
- Uso comercial permitido por la licencia Apache 2.0, tanto en el modelo de lenguaje como en el de embeddings; ambos son obras derivadas de los originales citados y ninguno de los originales incluye fichero NOTICE.
- El paquete no incluye los ficheros; se descargan con `assistant models fetch` como root y se verifican contra el SHA-256 de `/usr/share/feralos-assistant/models.toml`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mozempk/feralos-assistant-models
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base de embeddings: https://huggingface.co/ibm-granite/granite-embedding-30m-english
- Conversion GGUF de referencia: https://huggingface.co/bartowski/granite-embedding-30m-english-GGUF
- Proyecto ursine: https://github.com/skea999/ursine
