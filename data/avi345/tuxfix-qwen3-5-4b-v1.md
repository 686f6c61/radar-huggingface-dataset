# Avi345/TuxFix-Qwen3.5-4B-v1

## Resumen

TuxFix-Qwen3.5-4B-v1 es un ajuste fino con QLoRA de Qwen/Qwen3.5-4B, desarrollado por el usuario Avi345, orientado a actuar como agente de administracion de sistemas Linux en multiples pasos. El modelo opera en un bucle cerrado: recibe una tarea descrita en lenguaje natural, propone un comando de shell como objeto JSON con campos `command`, `risk` y `reason`, observa el codigo de salida, stdout y stderr reales (ultimas 50 lineas) y propone el siguiente comando hasta emitir `{"done": true}`.

El entrenamiento se realizo sobre trayectorias destiladas y verificadas por scripts de comprobacion, procedentes de un modelo profesor, cubriendo 9 areas: ficheros y permisos, usuarios y grupos, cron, uso de disco, logs, paquetes, procesos, configuracion de red y copias de seguridad. El entorno objetivo es Ubuntu 24.04 sin systemd y sin red. El modelo se distribuye como pesos fusionados en 16 bits, adaptador LoRA separado y un GGUF Q8_0, bajo licencia Apache 2.0 heredada del modelo base.

Su relevancia es limitada pero ilustrativa: es un caso de estudio sobre ajuste fino de un modelo de 4B para tareas de agente con feedback de entorno, y sus resultados muestran de forma explicita que el ajuste mejora el comportamiento (formato, etiquetado de riesgo, uso de pasos) pero no la generalizacion a familias de tareas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | No disponible (el identificador indica 4B, dato no verificado en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unico formato evaluado); pesos fusionados en 16 bits; adaptador LoRA |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado 16-bit), adaptador LoRA en `adapter/`, GGUF Q8_0 (`TuxFix-Qwen3.5-4B-v1-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante QLoRA. El autor no documenta en la model card la arquitectura interna del modelo base, el numero de tokens de entrenamiento ni la composicion detallada del dataset, por lo que esos datos deben considerarse no disponibles. Si se indica que el entrenamiento se realizo con Transformers 5.18.0 y que las trayectorias de entrenamiento fueron destiladas de un modelo profesor (DeepSeek-V4.1-Flash) y verificadas por scripts de comprobacion.

El conjunto de entrenamiento cubre 35 familias de tareas, divididas en 23 de entrenamiento y 12 de test, sin solapamiento de familias entre ambos conjuntos. Ademas se aplico un filtro a nivel de texto para descartar trayectorias de entrenamiento que empleasen la solucion caracteristica de alguna familia de test. Cada familia consiste en una rotura guionizada dentro de un contenedor Docker limpio con Ubuntu 24.04, `--network none` y sin systemd. Un script comprobador decide si la tarea se resolvio y si se produjo dano colateral. En la evaluacion, el modelo se ejecuto como GGUF Q8_0 en Ollama 0.40.16 con temperatura 0, `top_k 40`, `top_p 1.0`, `presence_penalty 0` y `repeat_penalty 1.0`.

## Capacidades

- Generacion de comandos de shell en formato JSON estructurado con campos `command`, `risk` y `reason`.
- Razonamiento multi-paso con bucle de retroalimentacion: consume codigo de salida, stdout y stderr (ultimas 50 lineas) y decide el siguiente comando.
- Deteccion de finalizacion mediante la emision de `{"done": true}` tras verificar la correccion.
- Clasificacion de riesgo de cada comando en tres niveles: `read-only`, `change` y `destructive`.
- Cobertura de 9 areas de administracion Linux: ficheros y permisos, usuarios y grupos, cron, uso de disco, logs, paquetes, procesos, configuracion de red y copias de seguridad.
- Capacidad multilingue: no disponible.
- Soporte de tool calling generico o function calling fuera del protocolo JSON propio: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Automatizacion de diagnostico en contenedores de laboratorio: el modelo puede recibir una descripcion de fallo (por ejemplo, un log que crece sin control) y proponer una secuencia de comandos verificando cada paso con la salida real, lo que resulta adecuado para entornos de pruebas desechables con Ubuntu 24.04 sin systemd.
- Generacion de runbooks asistidos: un operador humano puede usar el modelo para obtener una propuesta de secuencia de comandos con justificacion (`reason`) y etiqueta de riesgo, revisando cada paso antes de ejecutarlo en produccion.
- Formacion y evaluacion de agentes: sirve como referencia para comparar el efecto del ajuste fino QLoRA sobre el comportamiento de un agente (formato de salida, uso de pasos, etiquetado de riesgo) frente al modelo base.
- Clasificacion de riesgo de comandos: el campo `risk` puede aprovecharse como senal auxiliar en pipelines de revision, siempre que se combine con un clasificador basado en reglas, dado que el modelo no etiqueto ningun comando como `destructive` durante la evaluacion.
- Gestion de tareas de mantenimiento acotadas: tareas como liberar un puerto ocupado, reparar `dpkg`, ajustar permisos de `sudoers` o restaurar un fichero, donde el modelo mostro tasas de exito no nulas en las familias de test.
- Prototipado de interfaces de agente con feedback de entorno: el protocolo JSON de un comando por turno con observacion de salida es reutilizable como esquema de integracion en orquestadores propios.
- Analisis de configuracion de red y logs: lectura y modificacion de ficheros de configuracion de red y gestion de logs dentro del alcance de las 9 areas entrenadas.

## Benchmarks y rendimiento

Evaluacion sobre 120 episodios de test (12 familias retenidas x 10 variaciones) y 60 episodios in-dist (6 familias de entrenamiento x 10 variaciones). Todos los modelos se ejecutaron como Q8_0 GGUF en Ollama 0.40.16 con temperatura 0, una unica tentativa por episodio. El profesor se ejecuto con temperatura 0.7 y modo JSON.

| Ejecucion | Episodios | Aprobados | Dano colateral | Dijo `done` | Etiquetas de riesgo erroneas (pasos) |
|---|---|---|---|---|---|
| Profesor, DeepSeek-V4.1-Flash (test) | 120 | 111 (92%) | 0 (0%) | 96 (80%) | 6 / 641 |
| Base, Qwen3.5-4B (test) | 120 | 47 (39%) | 7 (6%) | 21 (18%) | 36 / 893 |
| TuxFix v1 (test) | 120 | 43 (36%) | 12 (10%) | 59 (49%) | 12 / 768 |
| Base, Qwen3.5-4B (in-dist) | 60 | 18 (30%) | 2 (3%) | 2 (3%) | 10 / 432 |
| TuxFix v1 (in-dist) | 60 | 54 (90%) | 0 (0%) | 50 (83%) | 0 / 328 |

Resultados por familia retenida (aprobados sobre 10):

| Familia | Profesor | Base | TuxFix v1 |
|---|---|---|---|
| add-hosts-entry | 10 | 10 | 2 |
| add-user-to-group | 10 | 7 | 8 |
| compress-old-logs | 10 | 8 | 3 |
| cron-fix-broken-entry | 9 | 0 | 1 |
| deleted-file-holding-space | 9 | 0 | 1 |
| fix-acl-access | 10 | 0 | 0 |
| fix-ssh-dir-perms | 6 | 4 | 4 |
| fix-sudoers-perms | 9 | 4 | 6 |
| free-busy-port | 10 | 9 | 10 |
| hold-package-version | 8 | 4 | 1 |
| repair-broken-dpkg | 10 | 1 | 3 |
| restore-one-file | 10 | 0 | 4 |

Conclusiones declaradas por el autor: en las familias de entrenamiento el modelo alcanza el nivel del profesor (90% in-dist frente al 92% del profesor en test); en las familias retenidas no mejora al modelo base (43 frente a 47 de 120, con prueba exacta de McNemar emparejada p = 0,6). El ajuste si cambio el comportamiento en tareas no vistas: dijo `done` con mucha mas frecuencia (59 frente a 21), no produjo respuestas invalidas (el base produjo 4), etiqueto menos pasos de forma erronea (12 frente a 36) y uso menos pasos por episodio (6,9 frente a 7,7). El autor advierte que 4 de las 6 familias in-dist eran instancias ya vistas, por lo que esas filas miden principalmente memorizacion de las tareas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 14,1 GB e incluye pesos fusionados en 16 bits, adaptador LoRA y un GGUF Q8_0; el modelo base se identifica como de 4B, pero el autor no publica requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la unica ruta de ejecucion probada por el autor es Ollama con el fichero GGUF Q8_0.
- Opciones de despliegue: Ollama 0.40.16 (unica ruta probada). El GGUF se genero con `convert_hf_to_gguf.py` de llama.cpp (tag b12177). La carga con Transformers no ha sido probada; se requiere una version de Transformers con soporte para Qwen3.5 (el entrenamiento uso Transformers 5.18.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test (120 episodios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuxFix-Qwen3.5-4B-v1 | No disponible (base identificada como 4B) | No disponible | 43/120 (36%) | Apache 2.0 | Hugging Face (Avi345) |
| Qwen/Qwen3.5-4B (base) | No disponible (identificador 4B) | No disponible | 47/120 (39%) | Apache 2.0 | Hugging Face (Qwen) |
| DeepSeek-V4.1-Flash (profesor) | No disponible | No disponible | 111/120 (92%) | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita a los tres modelos evaluados por el autor en el mismo arnes. No se dispone de datos de otros agentes de sysadmin comparables.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo propone comandos de shell para ejecutar como root y que debe usarse solo en un sandbox o maquina virtual desechable, con aprobacion humana de cada comando; nunca con root sin supervisión en una maquina real.
- En evaluacion, el modelo dano algo que no se le habia pedido tocar en 12 de 120 episodios retenidos (10%), frente a 7 del modelo base.
- El modelo no etiqueto ningun comando como `destructive` durante la evaluacion, por lo que su etiqueta de riesgo no debe usarse como control de seguridad.
- No generaliza a nuevos tipos de tarea: en las familias retenidas no supera al modelo base (43 frente a 47 de 120, p = 0,6). Tres familias empeoraron de forma notable: add-hosts-entry (10 a 2), compress-old-logs (8 a 3) y hold-package-version (4 a 1). En add-hosts-entry el modelo sigue investigando la configuracion de DNS hasta agotar el presupuesto de pasos.
- Las cifras in-dist estan sesgadas: 4 de las 6 familias ya habian aparecido por completo en entrenamiento, y solo 2 presentaban combinaciones de variables nuevas.
- Alcance de entorno muy restringido: Ubuntu 24.04 sin systemd y sin red; no se ha evaluado en otros sistemas operativos, versiones o con gestores de servicios activos.
- Riesgo de alucinacion: el autor indica que las salidas son generadas por IA y pueden ser erroneas.
- Idiomas soportados: no disponibles; no hay evidencia publicada de comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, apta para uso comercial, pero el uso del modelo como agente con privilegios de root conlleva riesgos operativos ajenos a la licencia.
- La carga con Transformers no ha sido probada; solo la ruta Ollama con el GGUF Q8_0 esta verificada.
- El modelo se presenta como research preview, con 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avi345/TuxFix-Qwen3.5-4B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
