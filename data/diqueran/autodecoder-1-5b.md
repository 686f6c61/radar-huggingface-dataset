# diqueran/autodecoder-1.5b

## Resumen

autodecoder-1.5b es un ajuste fino (fine-tune) de Qwen2.5-Coder-1.5B-Instruct especializado en una tarea muy concreta: escribir decoders XML para Wazuh 4.x, el SIEM de codigo abierto, para formatos de log que Wazuh no sabe interpretar de serie. Lo desarrolla el usuario diqueran y es el modelo que alimenta la herramienta autodecoder, que lo ejecuta en la CPU de un gestor Wazuh, valida cada decoder con `wazuh-logtest` y eleva el resultado como alerta para que un administrador lo aplique.

El modelo no es un asistente generalista: esta entrenado para recibir un conjunto de lineas de log que comparten formato y devolver unicamente el XML del decoder (un decoder padre que reconoce el formato y decoders hijo que extraen los campos). Esta pensado para formatos clave=valor, con o sin cabecera syslog; los formatos de texto libre quedan fuera de su alcance segun el propio autor.

Con 1.543.714.304 parametros y una ventana de contexto de 4096 tokens, su interes practico esta en que resuelve una tarea de ingenieria de seguridad tradicionalmente manual con un modelo pequeno que cabe en CPU. El repositorio incluye pesos GGUF (Q8_0 y Q4_K_M), un adaptador LoRA de rango 16 y una gramatica GBNF que restringe la salida a la forma canonica del decoder. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | GGUF Q8_0 (1,6 GB) y Q4_K_M (1,0 GB); adaptador LoRA PEFT en bfloat16 |
| Idiomas soportados | en (segun model card); no disponibles mas datos |
| Licencia | Apache 2.0 (modelo); GPL-2.0 (herramienta autodecoder en GitHub) |
| Formato de pesos | GGUF, safetensors (adaptador LoRA PEFT), gramatica GBNF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. El ajuste se hizo con LoRA de rango 16 y alpha 16 aplicado a todas las capas lineales, con tasa de aprendizaje 2e-4, 3 epocas, tamano de lote 8 con 2 pasos de acumulacion, secuencias de hasta 4096 tokens y precision bfloat16, usando el `SFTTrainer` de TRL. El entrenamiento completo duro aproximadamente una hora en una unica RTX 5090. Posteriormente el adaptador se fusiono con el modelo base, se convirtio con `convert_hf_to_gguf.py` de llama.cpp y se cuantizo con `llama-quantize`.

El dataset consta de 6137 ejemplos: 3132 tareas de generacion (lineas de log de entrada, decoder verificado de salida) y 3005 tareas de reparacion (un decoder roto por un error conocido mas los mensajes del filtro de entrada, y el decoder corregido como salida). Los formatos proceden de un generador programatico (3200 formatos) y de Qwen3.6-35B-A3B (246 formatos, sobremuestreados tres veces). Todos los decoders del dataset cargan y decodifican sus lineas en Wazuh 4.14.11. La innovacion tecnica clave no esta en la arquitectura sino en el pipeline: la gramatica GBNF restringe la generacion a la forma canonica del decoder y el bucle de reparacion con el filtro de aceptacion convierte un modelo con un 36,7% de acierto a la primera en un sistema util en produccion.

## Capacidades

- Generacion de decoders XML de Wazuh 4.x a partir de lineas de log que comparten formato.
- Extraccion de campos en formatos clave=valor, con o sin cabecera syslog.
- Tareas de reparacion: dado un decoder defectuoso y los mensajes de error del filtro, devuelve una version corregida.
- Salida restringida mediante gramatica GBNF a la forma canonica del decoder.
- Integracion con tooling externo: el modelo no ejecuta acciones, pero la herramienta autodecoder lo orquesta junto con `wazuh-logtest`.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.
- No soporta de forma fiable formatos de texto libre (frases, layouts entre corchetes o mixtos).

## Casos de uso

- Onboarding de nuevas fuentes de log en un SIEM Wazuh: cuando una aplicacion emite un formato que Wazuh no reconoce, el modelo genera el decoder XML en segundos en lugar de que un analista lo escriba a mano, y la herramienta lo valida antes de aplicarlo.
- Parsing de logs de appliances de red y VPN: los formatos clave=valor con cabecera syslog (por ejemplo, eventos de conexion y desconexion de un demonio de VPN) son el caso de uso principal y el que mejor resuelve el modelo.
- Automatizacion de la gestion de decoders en produccion: el bucle propose-validate-repair permite procesar lotes de formatos nuevos sin intervencion manual, dejando al administrador solo la revision y aplicacion de la alerta generada.
- Reparacion de decoders existentes: cuando un decoder falla en `wazuh-logtest`, el modelo recibe el decoder roto y los mensajes del filtro y propone una correccion, reduciendo el tiempo de depuracion.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con llama.cpp (Q8_0 de 1,6 GB), puede correr directamente en el propio gestor Wazuh sin GPU dedicada, lo que encaja en infraestructuras de seguridad on-premise.
- Formacion y auditoria de reglas de deteccion: el modelo sirve como generador de ejemplos de decoders correctos para revisar la cobertura de parsing de un despliegue Wazuh.
- Prototipado de pipelines de normalizacion de logs en equipos de SecOps que quieran evaluar la viabilidad de automatizar el parsing antes de invertir en desarrollo propio.

## Benchmarks y rendimiento

Resultados medidos contra Wazuh 4.14.11 sobre 60 formatos de log escritos a mano, ninguno presente en los datos de entrenamiento. Un formato se considera resuelto cuando el decoder pasa el filtro de aceptacion, carga en Wazuh, decodifica todas las lineas (incluidas las reservadas) y extrae al menos el 80% de los valores de referencia. Hasta tres intentos, cada uno reparando los problemas reportados por el filtro.

| Sistema | Carga | Valores extraidos | Solved@1 | Solved@3 |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct, con notas de sintaxis | 0,0 | 0,0 | 0,0 | 0,0 |
| Qwen2.5-Coder-14B-Instruct, con notas de sintaxis | 3,3 | 2,2 | 1,7 | 1,7 |
| autodecoder-1.5b, Q8_0 | 61,7 | 53,0 | 36,7 | 36,7 |

Prueba de extremo a extremo en una VM limpia con Ubuntu 24.04 y el paquete oficial `wazuh-manager 4.14.11`: tras proponer y aplicar decoders, el gestor en vivo decodifico 22 de los 26 formatos clave=valor (84,6%) y extrajo el 69,6% de los valores esperados de lineas reservadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta pensado para ejecutarse en CPU con llama.cpp.
- Memoria RAM: aproximadamente 1,6 GB para Q8_0 y 1,0 GB para Q4_K_M, mas el overhead del runtime.
- GPU recomendadas: no aplica para el caso de uso previsto; el entrenamiento se realizo en una RTX 5090 (una hora aproximadamente).
- Cabe en cualquier GPU de consumo si se desea acelerar la inferencia, aunque el diseno apunta a CPU del gestor Wazuh.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de gramatica GBNF; la herramienta autodecoder orquesta el flujo completo con `uv run autodecoder propose`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autodecoder-1.5b | 1,5B | 4096 | 36,7 Solved@1 (Q8_0) | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | 0,0 Solved@1 con notas de sintaxis | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct | 14B | no disponible | 1,7 Solved@1 con notas de sintaxis | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en la misma prueba; no se han publicado comparaciones con otros fine-tunes especializados en Wazuh.

## Limitaciones y advertencias

- Formatos de texto libre (frases, layouts entre corchetes y mixtos): el modelo decodifica menos de un tercio de ellos.
- Valores entrecomillados que contienen espacios, como `door="Main Entrance"`, suelen extraerse solo parcialmente.
- Un decoder cuya raiz solo coincide con una clave comun, como `<prematch>time=</prematch>`, tambien decodifica formatos posteriores que empiezan por la misma clave; hay que revisar la raiz antes de instalar un decoder.
- El modelo se equivoca en aproximadamente un tercio de los formatos no vistos, por lo que es imprescindible validar con `wazuh-logtest` antes de instalar cualquier decoder.
- Entrenado y probado sobre Wazuh 4.14.11; Wazuh 5 cambia el motor de decoders y el modelo no es compatible con esa version.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente en la generacion de XML; se mitiga con la gramatica GBNF y el filtro de aceptacion, no con el modelo por si solo.
- Restricciones de licencia: el modelo es Apache 2.0 (uso comercial permitido); la herramienta autodecoder del repositorio GitHub es GPL-2.0, lo que condiciona su integracion en productos propietarios.
- El proyecto no esta afiliado ni respaldado por Wazuh, Inc.; Wazuh es una marca registrada de Wazuh, Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diqueran/autodecoder-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/diqueran/autodecoder-dataset
- Repositorio de la herramienta autodecoder: https://github.com/JetBerri/wazuh-autodecoder
- Wazuh: https://wazuh.com
