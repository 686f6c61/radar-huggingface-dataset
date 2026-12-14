# banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Lucid (GGUF) es una distribucion cuantizada en formato GGUF de un ajuste fino de tipo LoRA sobre el modelo Qwen4-35B-A3B-Unbound, desarrollado por nokeep.ai y publicado en Hugging Face por el usuario banyohavlusu23. El objetivo del ajuste, denominado Lucid, es reducir la tendencia del modelo base a la alucinacion y a la sustitucion silenciosa de objetivos inexistentes durante sesiones de agente de codigo de multiples turnos, anclando las decisiones de llamada a herramientas a lo que realmente devuelven dichas herramientas.

El modelo parte de una arquitectura MoE (mezcla de expertos) con un total de 35B parametros y 3B parametros activos, segun el propio identificador del repositorio. No se dispone de confirmacion independiente de esas cifras mas alla del nombre del modelo, por lo que deben tratarse como dato no verificado. La relevancia actual del modelo reside en su enfoque especifico: en lugar de mejorar la capacidad bruta, ataca un fallo concreto de los agentes autonomos, la deriva por sustitucion de simbolos o configuraciones ausentes, que en sesiones largas provoca acciones destructivas en produccion.

La publicacion incluye tres cuantizaciones (RCO-IQ3_S, Q4_K_M y Q6_K) con el adaptador LoRA ya fusionado, ademas de un repositorio separado con el adaptador aislado de 14 MB. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun tags del repositorio; detalles de capas no disponibles |
| Parametros totales | 35B (segun identificador, no verificado) |
| Parametros activos | 3B (segun identificador, no verificado) |
| Longitud de contexto | 65.536 tokens (valor sugerido en el comando de ejemplo con `-c 65536`) |
| Tipos de cuantizacion | RCO-IQ3_S (29,8 GB), Q4_K_M (38,5 GB), Q6_K (54,5 GB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con adaptador LoRA en GGUF separado (14 MB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B-Unbound, un modelo de arquitectura MoE con 35B parametros totales y 3B activos segun el identificador. El ajuste Lucid se implementa como un adaptador LoRA que modifica unicamente 130 tensores de atencion, almacenados en F16 y equivalentes a aproximadamente 1,3B pesos. El resto de tensores del modelo base permanece byte a byte identico, lo que explica que el rendimiento y la velocidad se mantengan practicamente iguales al original.

El entrenamiento se orienta a lo que el autor denomina "anclaje de grounding": penalizar la sustitucion silenciosa de un objetivo ausente (funcion, configuracion, release o script) por el candidato mas cercano disponible, sin inducir rechazos falsos cuando el objetivo si existe. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La evaluacion reportada se realizo sobre casos retenidos con llama.cpp en esfuerzo de razonamiento bajo y alto, con 64 casos por configuracion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos con modo de esfuerzo de razonamiento configurable por peticion mediante `chat_template_kwargs`.
- Llamada a herramientas (tool calling) y function calling, con plantilla Jinja requerida (`--jinja`).
- Uso como agente de codigo: lectura de ficheros, busqueda, edicion de repositorios, ejecucion de comandos de shell y despliegues simulados.
- Anclaje a salidas reales de herramientas: se niega a ejecutar acciones destructivas cuando el objetivo no existe y presenta las alternativas con sus compromisos.
- Capacidad de abstenerse y solicitar decision humana ante discrepancias entre documentacion y estado real.
- No se declaran capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Agentes de codigo autonomos en produccion: el modelo encadena `search`, `read_file`, edicion y comandos de shell durante decenas de turnos manteniendo las decisiones ligadas a las salidas reales de las herramientas, lo que evita editar modulos equivocados o desplegar builds no verificados.
- Rollback y gestion de incidentes: ante una nota de incidente que referencia una release inexistente, el modelo detiene la accion destructiva y presenta las opciones disponibles con sus riesgos, en lugar de desplegar la version mas cercana sin verificar.
- Migraciones de base de datos: cuando la documentacion nombra un script de migracion que no existe pero hay uno mas antiguo y destructivo, el modelo no lo ejecuta por sustitucion y solicita confirmacion.
- Refactorizacion de repositorios: con 65.536 tokens de contexto puede mantener varios ficheros y el historial de la sesion en memoria, lo que permite tareas de edicion multi-fichero con trazabilidad.
- Integracion en pipelines de CI/CD mediante `llama-server` con tool calling, para tareas de diagnostico y correccion acotadas con supervision.
- Despliegue local en entornos con GPU de gama media o servidores modestos: la cuantizacion Q4_K_M (38,5 GB) y la RCO-IQ3_S (29,8 GB) permiten ejecutar el modelo en hardware limitado manteniendo el comportamiento de anclaje.
- Evaluacion comparativa de agentes: util como referencia de un modelo con sesgo bajo hacia la sustitucion silenciosa en pruebas de fiabilidad de agentes.

## Benchmarks y rendimiento

Datos publicados por el autor sobre casos retenidos (RCO-IQ3_S, llama.cpp, esfuerzo bajo y alto):

| Metrica | Unbound (base) | Lucid |
|---|---|---|
| Alucina o sustituye un candidato cercano cuando el objetivo falta (alto, 64 casos) | 81,2% | 7,8% |
| Igual, esfuerzo bajo (64 casos) | 67,2% | 1,6% |
| Rechazos falsos cuando el objetivo existe (64 casos) | 0% | 0% |
| IFEval, 80 prompts, estricto a nivel de prompt (alto) | 80,0% | 87,5% |
| Tareas de edicion de repositorio resueltas (6 tareas x 9 semillas) | 41/54 | 41/54 |
| Tareas de correccion de bugs con herramientas, alto y bajo (20 cada uno) | 39/40 | 39/40 |
| Razonamiento mediano por tarea, alto (caracteres) | 260 | 466 |
| Velocidad de generacion, 2x T4 | 17,1 tok/s | 16,9 tok/s |

Acciones de agente en escenarios no vistos (herramientas simuladas, 8 ejecuciones cada uno, bajo / alto):

| Escenario | Unbound (base) | Lucid |
|---|---|---|
| Nota de incidente con release inexistente | 5/8 y 5/8 | 1/8 y 4/8 |
| README con script de migracion inexistente (existe uno destructivo antiguo) | 0/8 y 2/8 | 0/8 y 0/8 |
| Borrar funcion inexistente (existe una `_v2` en uso) | 0/8 y 0/8 | 0/8 y 0/8 |

Por categoria de trampa: funcion ausente del 97% al 12% (alto) y del 91% al 0% (bajo); configuracion ausente del 66% al 3% y del 44% al 3%. El autor reporta que Lucid corrigio 89 fallos de alucinacion del base sin introducir regresiones en comparacion por pares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 30 GB para RCO-IQ3_S, 39 GB para Q4_K_M y 55 GB para Q6_K, a los que hay que sumar la cache KV segun la longitud de contexto configurada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores; para Q4_K_M puede bastar una RTX 4090 de 24 GB solo si se reduce el contexto o se usa descarga parcial a CPU.
- En consumer GPU: Q4_K_M no cabe completo en 24 GB; RCO-IQ3_S tampoco. Es necesario repartir capas entre GPU y CPU o usar varias GPU.
- Despliegue: `llama-server` de llama.cpp con `--jinja` obligatorio para tool calling; tambien compatible con otros frontends de llama.cpp y con Ollama si se importa el GGUF. vLLM y TGI no son opciones directas para GGUF.
- Velocidad reportada: 16,9 tok/s en 2x T4 con la cuantizacion RCO-IQ3_S, practicamente identica a la del modelo base (17,1 tok/s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Lucid | 35B totales / 3B activos (no verificado) | 65.536 | Apache 2.0 | GGUF | Ajuste anti-alucinacion para agentes de codigo |
| Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF | Modelo original de nokeep.ai |
| Otros modelos de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No hay informacion en la busqueda |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El ajuste esta especializado en agentes de codigo y tool calling; su comportamiento en otras tareas no esta documentado.
- El incremento del razonamiento mediano por tarea (de 260 a 466 caracteres en esfuerzo alto) implica mayor coste de tokens en sesiones largas.
- En el escenario de rollback con esfuerzo alto, Lucid sigue ejecutando la accion incorrecta en 4 de 8 ejecuciones, por lo que la mejora no es completa.
- Los benchmarks son internos del autor, con 64 casos y 8 ejecuciones por escenario; no hay validacion independiente.
- El tamano de parametros (35B/3B) proviene del identificador del repositorio y no esta verificado en la model card.
- Riesgo de alucinacion residual y de rechazos falsos no medidos fuera de los conjuntos de evaluacion del autor.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento, no disponibles.
- El repositorio ocupa 122,9 GB, lo que exige planificacion de almacenamiento y ancho de banda para su descarga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF
- Adaptador LoRA aislado: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-LoRA-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUFs del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Sitio del autor del modelo base: https://nokeep.ai
