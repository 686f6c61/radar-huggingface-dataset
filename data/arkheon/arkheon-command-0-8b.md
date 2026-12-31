# Arkheon/Arkheon-Command-0.8B

## Resumen
Arkheon-Command-0.8B es un modelo especializado de "lectura de ordenes" o clasificacion cerrada desarrollado por Arkheon Technologies. No es un modelo generativo conversacional: dada una orden corta en turco o ingles, devuelve la orden identificada, la unidad de cada numero y los campos que la componen, puntuando cada opcion de un conjunto cerrado en una sola pasada hacia delante. Tiene 752 millones de parametros y se construye como una adaptacion LoRA sobre `chaoliangUNSW/Jev-Style-0.8B-Decision-v3`, que a su vez deriva de `Qwen/Qwen3.5-0.8B`.

Su interes radica en que combina una arquitectura no causal (bidireccional en el estilo de BERT/RoBERTa) con decodificacion de tipo "verdict-slot": en lugar de generar texto, lee los logits en ranuras concretas (`->`) y compara `logit(" yes") - logit(" no")`. Esta pensado para un producto concreto (el modo Command de una simulacion), por lo que su utilidad practica esta ligada al diccionario de ordenes de esa aplicacion. Se distribuye en GGUF Q6\_K (630 MB) para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no causal (bidireccional), lectura por ranuras de veredicto |
| Parametros totales | 752 M (segun model card); recuento del repo sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6\_K (GGUF); otros no disponibles |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-0.8B`, se convierte con `chaoliangUNSW/Jev-Style-0.8B-Decision-v3` a un esquema "decision" (Jev-Style) y finalmente se ajusta mediante LoRA sobre el conjunto de ordenes de Arkheon. La caracteristica tecnica central es que la atencion se configura como `NON_CAUSAL`, es decir, sin mascara causal: el modelo ve toda la secuencia a la vez, lo que es coherente con una tarea de lectura y clasificacion, no de generacion autoregresiva.

La salida no es textual. En cada opcion candidata se consulta una ranura del tipo `" ->"` y se calcula la diferencia entre los logits de `" yes"` y `" no"`. De este modo, el modelo puntua un conjunto cerrado de alternativas en una sola pasada (equivalente a una evaluacion de log-verosimilitud de etiquetas). No se registran datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Tampoco se documenta uso de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades
- Lectura cerrada de ordenes cortas escritas o transcritas en ingles y turco.
- Identificacion de la orden: devuelve cual es la orden entre un conjunto finito de opciones.
- Extraccion de la unidad de cada numero presente en la orden.
- Extraccion de los campos individuales de la orden (direccion, objetivo, posicion, etc., segun el esquema de la tabla de ordenes del producto).
- Puntuacion conjunta en una sola pasada hacia delante (sin generacion autoregresiva).
- Evaluacion por ranura (`verdict-slot`) con umbrales calibrados para derivar a un operador casos de baja confianza.
- No es un modelo de chat ni de generacion de texto abierto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso
- Control por voz o texto en un simulador con modo Command: el modelo lee la frase del usuario y decide a que orden de la tabla corresponde, permitiendo dirigir la accion del simulador sin parsing manual.
- Extraccion de parametros numericos de ordenes (velocidad, distancia, direccion): asigna a cada numero su unidad y campo, lo que evita ambiguedades como "cincuenta" sin unidad.
- Entrada al sistema con umbral de confianza: combinado con los umbrales calibrados de la model card, los casos por debajo del umbral se presentan como opcion al operador en lugar de ejecutarse, reduciendo falsos positivos.
- Atencion en turco e ingles simultaneamente: relevante para productos bilingues en los que el usuario mezcla idiomas en la misma orden.
- Despliegue en edge o portatil: con 630 MB en Q6\_K y 752 M de parametros, puede ejecutarse en una GPU de portatil (RTX 4080 Laptop en las pruebas del autor) con latencia mediana de 145–259 ms por lectura.
- Sustitucion de reglas o clasificadores por expresiones regulares en pipelines de comandos: el modelo resuelve variaciones de redaccion y transcripciones imperfectas de forma mas robusta que regex.
- Validacion en servidor de baja latencia: al requerir una o dos llamadas de scorer por lectura y no generar tokens, encaja en servicios de decision en linea donde la latencia p95 importa.

## Benchmarks y rendimiento
Resultados publicados por el autor en cinco conjuntos de prueba ciegos y bilingues (un acierto cuenta como correcto solo si todos los campos de la orden son correctos). Se obtuvieron con el fichero Q6\_K sobre una RTX 4080 Laptop.

| Conjunto | Casos | Acierto completo | Intervalo 95 % |
|---|---:|---:|---:|
| Blind set 1 | 968 | 92,8 % | 91,0 – 94,2 % |
| Blind set 2 (mas dificil: varios objetivos, offsets, posiciones escritas, peticiones deicticas) | 315 | 85,7 % | 81,4 – 89,1 % |
| Blind set 3 (plantillas de tarea y cambios sobre una tarea en curso) | 295 | 93,2 % | 89,8 – 95,6 % |
| Blind set 4 (ordenes propias de un vehiculo, otra orden junto a una tarea, decision de espera) | 537 | 95,5 % | 93,4 – 97,0 % |
| Blind set 5 (ordenes cortas junto a una enviada, en espera o en ejecucion) | 234 | 91,0 % | 86,7 – 94,1 % |

- Desglose por pregunta en el blind set 2: orden 94,9 %, unidad 100 % (165/165), "where" 94,2 %, direccion 99,3 %, objetivo 100 % (42/42).
- Con umbrales ajustados sobre un conjunto de calibracion separado (1162 casos), las lecturas ejecutadas sin consulta al operador y aun incorrectas fueron 2,3 %, 5,4 %, 0,7 %, 0,2 % y 0,4 % en los cinco conjuntos ciegos.
- Latencia por lectura: mediana de 145 a 259 ms segun el conjunto, p95 de 256 a 322 ms (mediana de 1 a 2 llamadas al scorer).
- No se publican resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware
- VRAM estimada: alrededor de 0,7 GB para cargar el fichero Q6\_K de 630 MB mas el overhead de contexto y activaciones; el modelo cabe holgadamente en GPUs de consumo.
- GPU utilizadas en las pruebas: una NVIDIA RTX 4080 Laptop. Modelos como RTX 3060 12 GB, RTX 4060/4070 o superiores son sobrados para esta cuantizacion.
- Tambien cabe en CPU (menos de 1 GB de memoria) si se despliega con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp con `attention_type = NON_CAUSAL` y lectura de `logit(" yes") - logit(" no")` en cada ranura `" ->"`. No se documenta soporte en vLLM, TGI, Ollama como chat, de forma directa para este tipo de lectura no causal.
- Latencia medida: mediana 145–259 ms, p95 256–322 ms (RTX 4080 Laptop, Q6\_K). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Arkheon-Command-0.8B | 752 M | No disponible | No causal, decision cerrada | Apache-2.0 | GGUF en HF |
| Jev-Style-0.8B-Decision-v3 | No disponible | No disponible | No causal, decision (base upstream) | No disponible | HF |
| Qwen3.5-0.8B | No disponible | No disponible | Generativo causal (base) | No disponible | HF |
| Arkheon-Verdict-0.8B | ~0,8 B (hermano) | No disponible | No causal, decision cerrada (otra tabla) | Apache-2.0 | GGUF en HF |

La comparativa con modelos generales no es significativa porque Arkheon-Command solo tiene sentido frente a su propia tabla de ordenes; para una decision cero-shot generica el autor recomienda usar Jev-Style-0.8B-Decision-v3.

## Limitaciones y advertencias
- Modelo altamente especializado: su conjunto de opciones proviene de la tabla de ordenes de un producto concreto (modo Command de una simulacion). No es un modelo de decision generalista cero-shot; fuera de ese esquema su utilidad se degrada severamente.
- No genera texto ni es conversacional; no sirve como modelo de chat.
- El acierto se evalua por coincidencia total de todos los campos: un fallo en un campo invalida la lectura completa, lo que hay que tener en cuenta al integrar con sistemas que toleren errores parciales.
- Riesgo de alucinacion acotado por el diseno (opciones cerradas), pero presente cuando la orden queda fuera del esquema o tiene ruido de transcripcion.
- Idiomas limitados a ingles y turco.
- Sesgos: no se documentan sesgos conocidos.
- Licencia Apache-2.0 permite uso comercial, pero las modificaciones son Copyright 2026 Arkheon Technologies y el modelo no esta afiliado a Alibaba Cloud/Qwen ni a terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Arkheon/Arkheon-Command-0.8B
- Modelo hermano: https://huggingface.co/Arkheon/Arkheon-Verdict-0.8B
- Modelo base decision: https://huggingface.co/chaoliangUNSW/Jev-Style-0.8B-Decision-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
