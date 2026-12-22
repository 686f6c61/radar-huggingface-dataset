# Avi345/TuxFix-Qwen3.5-4B-v1

## Resumen

TuxFix-Qwen3.5-4B-v1 es un ajuste fino con QLoRA del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario Avi345, orientado a actuar como agente de administracion de sistemas Linux en multiples pasos. El modelo lee una tarea de sysadmin, propone un comando de shell en formato JSON con una etiqueta de riesgo y una justificacion, observa el codigo de salida y el stderr real del comando, y encadena comandos hasta verificar la correccion. Fue entrenado sobre trayectorias destiladas y verificadas por un profesor, cubriendo nueve areas: ficheros y permisos, usuarios y grupos, cron, uso de disco, logs, paquetes, procesos, ficheros de configuracion de red y copias de seguridad, en un entorno Ubuntu 24.04 sin systemd y sin red.

El modelo se distribuye como pesos fusionados en 16 bits, como adaptador LoRA y como GGUF Q8_0, e incluye ficheros auxiliares (`system`, `params`, `template`) para su ejecucion con Ollama. La licencia es Apache 2.0, heredada del modelo base. La version se etiqueta como "research preview" y el propio autor advierte que debe ejecutarse solo en sandbox o maquina virtual desechable, con aprobacion humana de cada comando.

Es relevante porque combina un modelo pequeno (4B) con un bucle de agente cerrado sobre entorno real, y porque publica una evaluacion honesta que separa rendimiento en tareas vistas de generalizacion a familias no vistas: alcanza el 90% en tareas dentro de distribucion, pero en familias retenidas no supera al modelo base (43 frente a 47 de 120 episodios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); el autor no detalla arquitectura interna |
| Parametros totales | no disponible (el identificador indica 4B, dato no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unico cuantizado publicado y evaluado); pesos fusionados en 16 bits; adaptador LoRA |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado), adaptador LoRA, GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante QLoRA, generando un adaptador que se distribuye en `adapter/` y tambien como pesos fusionados en 16 bits. El entrenamiento se realizo con Transformers 5.18.0 y datos consistentes en trayectorias destiladas de un modelo profesor (DeepSeek-V4.1-Flash) que fueron verificadas por scripts comprobadores. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovacion principal no esta en la arquitectura, sino en el protocolo de agente: cada paso emite un objeto JSON con los campos `command`, `risk` (`read-only`, `change`, `destructive`) y `reason`; recibe como observacion el codigo de salida, stdout y las ultimas 50 lineas de stderr; y termina con `{"done": true}` cuando considera verificada la correccion. El conjunto de evaluacion se divide por familia de tarea (23 de entrenamiento, 12 de test) y se aplico un filtro a nivel de texto para eliminar trayectorias que usaran la correccion caracteristica de alguna familia de test.

## Capacidades

- Generacion de comandos de shell para tareas de administracion de sistemas Linux, en un bucle de multiples pasos con observacion del resultado real.
- Salida estructurada en JSON con comando, etiqueta de riesgo y justificacion.
- Razonamiento multi-paso y autonomia de agente: encadena comandos, interpreta exit codes y stderr, y decide cuando ha terminado.
- Cobertura de nueve areas de sysadmin: ficheros y permisos, usuarios y grupos, cron, uso de disco, logs, paquetes, procesos, configuracion de red y backup.
- Capacidad de finalizacion: en evaluacion, declara `done` en el 49% de los episodios de test (frente al 18% del base) y en el 83% de los de distribucion.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Limpieza de logs en servidores: el modelo recibe la tarea, inspecciona el tamano y la estructura del fichero, propone rotaciones o truncados y verifica que el servicio y su log siguen funcionando. Es adecuado porque el bucle de observacion permite detectar si el comando rompe el servicio.
- Gestion de usuarios y grupos: anadir usuarios a grupos, ajustar permisos de sudoers o reparar directorios de SSH. El modelo propone el comando, lee el resultado y corrige en el siguiente paso.
- Diagnostico de paquetes y dpkg: reparar instalaciones rotas o fijar versiones de paquetes, con verificacion posterior mediante el exit code.
- Automatizacion de cron: corregir entradas rotas o anadir tareas programadas, comprobando la sintaxis y el estado del demonio.
- Recuperacion de espacio en disco: localizar ficheros borrados que siguen ocupando espacio o comprimir logs antiguos, con comprobacion de que no se rompe nada mas.
- Soporte de red y resolucion DNS: editar ficheros de configuracion de red o resolver problemas de resolucion, siempre en un entorno sin red y con aprobacion humana.
- Laboratorio de formacion y evaluacion de agentes: el repositorio incluye el formato de entrenamiento, el system prompt y los parametros de muestreo, lo que permite reproducir el bucle de agente en entornos controlados.

## Benchmarks y rendimiento

Evaluacion sobre 35 familias de tareas, cada una con un fallo guionizado en un contenedor Docker limpio (Ubuntu 24.04, `--network none`, sin systemd). Los modelos base y ajustado se ejecutaron como GGUF Q8_0 en Ollama 0.40.16 con temperatura 0 y los mismos parametros de muestreo; el profesor, con temperatura 0.7 y modo JSON.

| Ejecucion | Episodios | Aciertos | Dano colateral | Declara `done` | Etiquetas de riesgo erroneas (pasos) |
|---|---|---|---|---|---|
| Profesor DeepSeek-V4.1-Flash (test) | 120 | 111 (92%) | 0 (0%) | 96 (80%) | 6 / 641 |
| Base Qwen3.5-4B (test) | 120 | 47 (39%) | 7 (6%) | 21 (18%) | 36 / 893 |
| TuxFix v1 (test) | 120 | 43 (36%) | 12 (10%) | 59 (49%) | 12 / 768 |
| Base Qwen3.5-4B (in-dist) | 60 | 18 (30%) | 2 (3%) | 2 (3%) | 10 / 432 |
| TuxFix v1 (in-dist) | 60 | 54 (90%) | 0 (0%) | 50 (83%) | 0 / 328 |

Resultados por familia retenida (aciertos sobre 10):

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

La diferencia entre TuxFix y el base en las familias retenidas no es estadisticamente significativa (test exacto de McNemar emparejado, p = 0,6). En las dos familias de distribucion con valores de variable nunca vistos, el resultado fue 18/20 frente a 8/20 del base; en las cuatro familias con espacio de variables ya cubierto, 36/40 frente a 10/40.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia general, un modelo de 4B en 16 bits ronda los 8 GB de pesos y en Q8_0 aproximadamente 4-5 GB, pero el autor no publica mediciones.
- GPU recomendadas: no disponible. No se indica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no confirmado por el autor; la unica ruta probada es Ollama con el GGUF Q8_0.
- Opciones de despliegue: Ollama (ruta unica probada, con los ficheros `system`, `params` y `template` del repositorio). Carga con Transformers (pesos fusionados o adaptador) no probada; requiere una version de Transformers con soporte para Qwen3.5 (entrenado con 5.18.0). No se documenta soporte con vLLM, TGI ni llama.cpp directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test (120 episodios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TuxFix-Qwen3.5-4B-v1 | no disponible (nombre indica 4B) | no disponible | 43/120 (36%) | Apache 2.0 | Hugging Face (safetensors, LoRA, GGUF Q8_0) |
| Qwen/Qwen3.5-4B (base) | no disponible (nombre indica 4B) | no disponible | 47/120 (39%) | Apache 2.0 | Hugging Face |
| DeepSeek-V4.1-Flash (profesor) | no disponible | no disponible | 111/120 (92%) | no disponible | no disponible |

No se dispone de datos de otros modelos de agentes de sysadmin en la informacion proporcionada.

## Limitaciones y advertencias

- No generaliza a tipos de tarea nuevos: en las 12 familias retenidas no supera al modelo base (43 frente a 47 de 120, p = 0,6).
- Dano colateral: en 12 de 120 episodios de test modifico algo que no debia tocar (10%), frente a 7 del base.
- La etiqueta de riesgo propia no es un control de seguridad: el modelo nunca etiqueto ningun comando como `destructive` durante la evaluacion y se detectaron 12 etiquetas erroneas en 768 pasos de test.
- Debe ejecutarse solo en sandbox o VM desechable, con aprobacion humana de cada comando; nunca con root sin supervisar en una maquina real.
- El entorno de entrenamiento es restrictivo: Ubuntu 24.04 sin systemd y sin red; el comportamiento fuera de ese entorno no esta evaluado.
- Los resultados dentro de distribucion estan inflados: 4 de las 6 familias usadas ya habian visto todas sus combinaciones de variables en entrenamiento.
- La unica ruta de ejecucion probada es Ollama con el GGUF Q8_0; la carga con Transformers no ha sido probada.
- Sesgos conocidos, idiomas soportados y riesgo de alucinacion fuera del dominio sysadmin no estan documentados.
- Licencia Apache 2.0 permite uso comercial, pero el estado de "research preview" y los riesgos operativos desaconsejan su uso en produccion sin controles adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avi345/TuxFix-Qwen3.5-4B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
