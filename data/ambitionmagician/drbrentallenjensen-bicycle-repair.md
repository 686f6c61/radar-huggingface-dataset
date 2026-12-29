# ambitionmagician/drbrentallenjensen-bicycle-repair

## Resumen

Bicycle Repair es un modelo especializado de generacion de texto en ingles para diagnostico y mantenimiento de bicicletas, publicado por ambitionmagician bajo la autoria de Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un ajuste fino por LoRA de HuggingFaceTB/SmolLM2-1.7B, con el adaptador fusionado en los pesos base y distribuido unicamente como GGUF cuantizado en Q4_K_M (1,06 GB). Su objetivo es guiar al mecanico domestico con un enfoque de diagnostico ordenado: nombrar el sintoma, aislar el sistema afectado, comprobar primero las causas baratas y probables, y solo despues recomendar herramientas o recambios.

El modelo es relevante por su enfoque de especialista de un solo tema y ejecucion totalmente offline en hardware modesto. Con 1.711.376.384 parametros (1,7B) y un archivo GGUF de 1.055.608.896 bytes, puede cargarse en cualquier runner compatible con llama.cpp o mediante Ollama sin conexion a la nube ni cuentas de usuario. La especializacion se apoya en un conjunto de entrenamiento pequeno y controlado: 2.152 filas de entrenamiento y 100 de validacion, procedentes de un conjunto de 2.352 pares del que se rechazaron 50 en control de calidad.

La ficha refleja que se trata de un modelo de laboratorio con 0 descargas y 0 likes en el momento de la consulta, publicado el 29 de diciembre de 2026, lo que conviene tener en cuenta al evaluar su madurez y su soporte a largo plazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B, con adaptador LoRA fusionado) |
| Parametros totales | 1.711.376.384 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (secuencia de entrenamiento: 256 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada, 1.055.608.896 bytes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `drbrentallenjensen-bicycle-repair-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer decoder-only de 1,7B parametros, y aplica un ajuste fino mediante LoRA con rango r16 y alpha32 sobre las proyecciones q y v. El adaptador fue fusionado en los pesos base y el resultado se cuantizo a GGUF Q4_K_M. El entrenamiento uso una longitud de secuencia de 256 tokens, acumulacion de gradiente de 16, tasa de aprendizaje de 1.5e-4 con planificador coseno y 500 pasos, ejecutados en una Jetson Orin Nano, finalizando el 28 de diciembre de 2026. El formato de prompt empleado tanto en entrenamiento como en la plantilla de Ollama es `### Instruction:` / `### Response:`.

El conjunto de datos consta de 2.152 filas de entrenamiento y 100 de validacion, derivadas de un conjunto de 2.352 pares tras rechazar 50 en control de calidad. No se documenta el uso de RLHF o DPO, ni detalles sobre la composicion del corpus original (fuentes, proporciones o filtrado). El autor reporta una evaluacion "sellada" de 100 items con decodificacion greedy y un maximo de 96 tokens nuevos: la token-F1 paso de 0,2626 en el modelo base a 0,3779 en el ajustado (delta de +0,1153), y la NLL de referencia con teacher forcing mejoro de 2,0669 a 1,7275. El autor advierte explicitamente que este delta demuestra aprendizaje sobre esa distribucion retenida y no dominio real de todos los casos de reparacion de bicicletas.

## Capacidades

- Diagnostico de ruidos y sintomas mecanicos: clics, crujidos, saltos de cadena y rozamientos, diferenciando si aparecen al pedalear, en punto muerto, frenando o girando.
- Ajuste de transmision: configuracion e indexado de desviadores, distincion entre estiramiento de cable y patilla doblada.
- Centrado de ruedas: evaluacion de tension de radios y criterios para descartar una llanta.
- Mantenimiento de rodamientos: bujes, direccion y pedalier (juego, precarga, sensacion granulosa).
- Frenos: purgado, alineacion, asentado de pastillas y localizacion de chirridos.
- Planificacion de revision pre-viaje y seleccion priorizada de un kit de herramientas domestico.
- Generacion de texto en ingles con formato de instruccion/respuesta.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (no disponible).
- Capacidad multilingue no disponible: el modelo declara solo ingles.

## Casos de uso

- Asistencia en taller domestico: el modelo guia una secuencia de comprobaciones ante un sintoma concreto (por ejemplo, "la cadena salta bajo carga en los piñones pequenos"), priorizando causas baratas y descartes antes de recomendar recambios.
- Diagnostico remoto por texto en foros o chats de ciclismo: un usuario describe cuando ocurre el ruido y el modelo propone hipotesis y comprobaciones ordenadas, util en entornos sin conexion o con privacidad de datos.
- Formacion de mecanicos noveles: sirve como companero de practica que explica que comprobar primero en indexado de desviadores, tension de radios o precarga de rodamientos.
- Soporte offline en tienda o estacion de reparacion sin red: al ejecutarse con Ollama o llama.cpp en un equipo de gama media, funciona sin dependencias de nube ni cuentas.
- Generacion de listas de verificacion pre-viaje: el modelo puede producir checklists ordenadas para revisar frenos, ruedas, transmision y direccion antes de salir.
- Ayuda en la seleccion de herramientas: dado un nivel de usuario y un tipo de tarea, propone un kit minimo priorizado para mantenimiento en casa.
- Clasificacion inicial de gravedad: orienta sobre cuando un problema (llanta deformada, buje con holgura, freno que roza) puede abordarse en casa y cuando conviene acudir a un mecanico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion facilitado por el autor es una prueba interna sellada de 100 items con token-F1 y NLL de referencia:

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Token-F1 (examen sellado, 100 items) | 0,2626 | 0,3779 | +0,1153 |
| NLL de referencia (teacher forcing) | 2,0669 | 1,7275 | -0,3394 |

Metodo reportado: formato de entrenamiento exacto, decodificacion greedy, maximo 96 tokens nuevos, token-F1 evaluada fuera de placa. No hay comparacion con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para el archivo Q4_K_M de 1,06 GB, mas overhead de contexto y runtime; en la practica cabe holgadamente en 2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU y en placas como Jetson Orin Nano, hardware usado por el autor para el entrenamiento.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en muchos equipos integrados.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-bicycle-repair`) y cualquier runner compatible con llama.cpp; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (especialistas de reparacion de bicicletas de ~1,7B en GGUF). Como referencia del modelo base, se incluye SmolLM2-1.7B:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bicycle Repair (este modelo) | 1,7B | No disponible | Apache-2.0 | GGUF Q4_K_M | Especialista en reparacion de bicicletas, solo ingles |
| HuggingFaceTB/SmolLM2-1.7B | 1,7B | No disponible en esta ficha | Apache-2.0 | Multiples | Modelo base generalista; no especializado en bicicletas |

## Limitaciones y advertencias

- Riesgo de alucinacion: el propio autor advierte que el modelo "puede ser fluido y equivocado"; es un 1,7B ajustado con 500 pasos y 2.152 filas, por lo que no debe tratarse como fuente autoritativa.
- Seguridad: frenos, direccion, ruedas y cualquier sistema que sostenga al ciclista a velocidad son criticos; hay que verificar pares de apriete, limites de desgaste y procedimientos contra la documentacion del fabricante. Una horquilla o cuadro agrietado o doblado no se arregla con una respuesta de modelo.
- Idioma: solo ingles; no hay capacidades multilingues documentadas.
- Contexto: la secuencia de entrenamiento es de 256 tokens y la longitud de contexto efectiva no esta documentada; conversaciones largas o manuales extensos pueden degradar la respuesta.
- Licencia: Apache-2.0, permisiva para uso comercial, pero conviene conservar los avisos de atribucion y la advertencia de seguridad.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el repositorio es muy reciente (29 de diciembre de 2026) y no hay evidencia externa de uso en produccion.
- Evaluacion: el delta de token-F1 (+0,1153) proviene de un examen interno de 100 items; no sustituye a benchmarks publicos ni a validacion en casos reales.
- Un solo tema por modelo: el autor indica que este modelo cubre exclusivamente reparacion de bicicletas y no otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-bicycle-repair
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-bicycle-repair
- Kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
