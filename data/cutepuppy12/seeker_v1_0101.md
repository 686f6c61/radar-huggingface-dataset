# CutePuppy12/seeker_v1_0101

## Resumen

SeekerV1 0101 es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen3-4B mediante ajuste fino supervisado sobre datos de razonamiento, agentes y conversacion en abierto. Lo publica el usuario CutePuppy12 bajo licencia Apache-2.0 y esta orientado a tres tareas concretas: resolucion de problemas matematicos y cientificos paso a paso, ejecucion de trabajos en linea de comandos como agente y toma de decisiones en entornos interactivos descritos en texto.

Su principal innovacion es el "Guesser", una red auxiliar que predice hasta cuatro tokens por adelantado y que el modelo verifica antes de aceptarlos, lo que en sus pruebas internas eleva el rendimiento de 22,5 a 43,2 tokens por segundo en razonamiento sobre una RTX 3070. Ademas, se distribuye tambien en GGUF (Q4_K_M de 2,5 GB, Q5_K_M de 2,9 GB y Q8_0 de 4,3 GB), lo que permite ejecutarlo integramente en un portatil o en una GPU de gama media.

Es relevante ahora porque combina un tamano de 4B con capacidades de agente (llamada a herramientas via plantilla Jinja en llama.cpp, con un agente propio incluido y compatibilidad con servidores OpenAI) y una ventana de contexto de 32.768 tokens recomendada en la documentacion, un equilibrio poco frecuente en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (derivado de Qwen3-4B, con red auxiliar "Guesser" para decodificacion especulativa) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens recomendados en la configuracion de llama-server (`-c 32768`) |
| Tipos de cuantizacion | 4 bits (Q4_K_M, 2,5 GB), 5 bits (Q5_K_M, 2,9 GB), 8 bits (Q8_0, 4,3 GB) en GGUF; safetensors en precision completa |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF (llama.cpp, LM Studio y otras apps GGUF) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B, un transformer causal decoder-only de 4.022 millones de parametros. Sobre esa base se ha aplicado un ajuste fino supervisado (SFT) con tres conjuntos de datos: open-thoughts/OpenThoughts3-1.2M (trazas de razonamiento), open-thoughts/OpenThoughts-Agent-SFT-10K (interacciones de agente con herramientas) y OpenAssistant/oasst2 (conversacion). La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta por fraccion del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como "no disponibles".

La innovacion tecnica destacable es el Guesser: una red auxiliar pequena que propone hasta cuatro tokens futuros y que el modelo comprueba antes de aceptarlos, de modo que la salida final sigue siendo la del modelo principal. Las mejoras de velocidad medidas en PyTorch a 4 bits sobre una RTX 3070 son de 22,5 a 43,2 tokens por segundo en razonamiento, de 20,3 a 37,1 en trabajo de linea de comandos y de 20,4 a 29,6 en chat (el titular de la model card cita "hasta 1,9x"). Las versiones GGUF de un solo archivo todavia no integran el Guesser, pero segun la model card superan los 100 tokens por segundo en la misma tarjeta.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento paso a paso con modo de pensamiento visible ("shows its thinking"); la model card describe etiquetas think.
- Resolucion de problemas matematicos y de ciencias, segun la evaluacion propia (22 de 24 problemas de matematicas en la version de 4 bits frente a 19 de 24 de Qwen3-4B).
- Ejecucion de tareas en linea de comandos: traduce peticiones en lenguaje natural (formal o coloquial) a comandos, lee el resultado y continuacion.
- Juego de entornos interactivos basados en texto (mundos de rejilla): lee la escena y elige el siguiente movimiento (13 de 30 partidas ganadas frente a 2 de 30 de Qwen3-4B).
- Llamada a herramientas y function calling a traves de la plantilla Jinja de llama-server (`--jinja`), con API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Soporte de agentes y razonamiento multietapa, con un agente incluido en el repositorio (`agent/seeker_agent.py`, un unico archivo Python sin dependencias) que pide aprobacion antes de ejecutar cada comando.
- Compatibilidad con harnesses OpenAI-compatibles (se cita Qwen Code testado; otros no verificados).
- Capacidades multilingues: solo ingles declarado; no hay soporte documentado de vision ni audio.

## Casos de uso

- Automatizacion de tareas de sistema de ficheros: el agente incluido convierte instrucciones como "renombrar todos los .jpeg de pictures a .jpg" en comandos encadenados, lee su salida y continua; con aprobacion manual o en contenedor para acotar el riesgo.
- Asistente de terminal integrado en un IDE o harness tipo Qwen Code: se levanta llama-server con `--jinja` y contexto de 32768 tokens y se conecta mediante la API OpenAI-compatible, de modo que el modelo propone y ejecuta comandos de build, test o despliegue.
- Tutoria de matematicas y ciencias: el modelo muestra su razonamiento paso a paso, lo que lo hace adecuado para generar explicaciones encadenadas y comprobables en un cuaderno interactivo en local.
- Agente para juegos o simuladores text-based: lee una descripcion textual del entorno y selecciona la siguiente accion, con un rendimiento autoconsiderablemente mayor que la base en mundos de rejilla (13/30 frente a 2/30).
- Ejecucion local sin salida de datos: con un GGUF de 2,5 GB a 4 bits corre en portatiles, lo que permite procesar transcripciones, tickets o notas privadas sin enviar nada a servicios externos.
- Generacion de scripts de automatizacion en un sandbox: dado un objetivo operativo, el modelo propone el script, se ejecuta en un entorno aislado y se corrige con la salida obtenida, aprovechando la tasa superior de trabajos completados en linea de comandos (15/20 frente a 11/20).
- Inferencia acelerada en equipos modestos: con el Guesser sobre GPU NVIDIA se consiguen 43,2 tokens/s en razonamiento con una RTX 3070 a 4 bits, util para demostraciones y prototipos interactivos.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion propia, ambos modelos a 4 bits, Qwen3-4B en su mejor resultado):

| Tarea | Qwen3-4B | SeekerV1 0101 |
|---|---|---|
| Problemas de matematicas (mas alto mejor) | 19 de 24 | 22 de 24 |
| Trabajos de linea de comandos (mas alto mejor) | 11 de 20 | 15 de 20 |
| Partidas ganadas en juegos de rejilla (mas alto mejor) | 2 de 30 | 13 de 30 |

Comparativa por cuantizacion en la misma evaluacion:

| Version | Tamano | Matematicas | Linea de comandos | Juegos |
|---|---|---|---|---|
| Q4_K_M | 2,5 GB | 22 de 24 | 15 de 20 | 13 de 30 |
| Q5_K_M | 2,9 GB | 23 de 24 | 17 de 20 | 13 de 30 |
| Q8_0 | 4,3 GB | 22 de 24 | 16 de 20 | 13 de 30 |

Rendimiento de agentes (diez tareas pequenas de Linux, version de 5 bits, sandbox sellado con aprobacion automatica):

| Harness | Tareas completadas |
|---|---|
| SeekerV1 agent (incluido) | 9 de 10 |
| Qwen Code | 6 de 10 |

Throughput medido en PyTorch a 4 bits sobre RTX 3070:

| Escenario | Estandar | Con Guesser |
|---|---|---|
| Razonamiento (tokens/s) | 22,5 | 43,2 |
| Linea de comandos (tokens/s) | 20,3 | 37,1 |
| Chat (tokens/s) | 20,4 | 29,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun version GGUF: 2,5 GB (Q4_K_M), 2,9 GB (Q5_K_M) y 4,3 GB (Q8_0) solo para los pesos; hay que anadir la cache KV, que la model card sugiere cuantizar a q8_0 (`-ctk q8_0 -ctv q8_0`) para mantener 32.768 tokens de contexto.
- GPU consumer: cabe con holgura en tarjetas de 8 GB o superiores; el autor mide sobre una RTX 3070 a 4 bits. El modelo esta disenado explicitamente para ejecutarse en un ordenador propio.
- GPU de datacenter (A100, H100, L40S): no son necesarias para un modelo de 4B; sirven para servir muchas peticiones concurrentes con vLLM o TGI.
- Opciones de despliegue: llama.cpp / llama-server con API OpenAI-compatible, LM Studio y cualquier app GGUF, ademas de transformers en Python y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- El Guesser solo esta documentado para GPU NVIDIA y se lanza con `python guesser/guesser.py PATH_TO_MODEL "pregunta"`.
- Throughput: mas de 100 tokens/s para el archivo de 4 bits en RTX 3070 con llama.cpp; entre 20 y 43 tokens/s en PyTorch a 4 bits, segun escenario y uso del Guesser.
- Latencia: no disponible de forma explicita en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeekerV1 0101 | 4,022 B | 32.768 tokens | 22/24 mates, 15/20 CLI, 13/30 juegos (4 bits) | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen3-4B | 4 B | no disponible en la informacion | 19/24 mates, 11/20 CLI, 2/30 juegos (4 bits) | Apache-2.0 (modelo base) | HF, ampliamente desplegado |
| Otras alternativas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no ofrece comparativa con otros modelos de 4B distintos de Qwen3-4B, por lo que no hay datos verificados frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo compacto (4B): puede afirmar hechos erroneos con seguridad; la propia model card desaconseja usarlo en decisiones de seguridad, medicas, legales o financieras.
- Tendencia a llamar a herramientas innecesarias y a declarar tareas completadas de forma prematura; la recomendacion del autor es dar una tarea clara a la vez, ofrecer pocas herramientas y verificar el resultado.
- Riesgo operativo en ejecucion de comandos: hay que mantener activada la aprobacion manual o ejecutar en contenedor o maquina virtual, porque propone y ejecuta comandos reales.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Dependencia de plantilla: el function calling requiere `--jinja` en llama-server; sin esa opcion no funciona el soporte de herramientas.
- Las evaluaciones son propias del autor, con conjuntos pequenos (24, 20, 30 y 10 tareas) y diferencias de uno o dos aciertos que el propio autor califica de posible azar; no equivalen a benchmarks publicos estandarizados.
- El Guesser es una capa auxiliar propia: solo esta documentado para NVIDIA y no se integra en los GGUF, por lo que en llama.cpp no se obtiene esa aceleracion especulativa (aunque el rendimiento bruto es mayor).
- Contexto: la documentacion recomienda 32.768 tokens, pero no aclara si el limite arquitectonico es mayor ni el comportamiento mas alla de ese valor.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no esta afiliado ni patrocinado por Qwen ni Alibaba; hay que mantener los avisos de licencia del modelo base.
- Repositorio recien creado (0 descargas, 0 likes en el momento de la consulta) y sin verificacion independiente de terceros; conviene reproducir la evaluacion antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CutePuppy12/seeker_v1_0101
- Detalles tecnicos (ruta citada en la model card): `DETAILS.md` dentro del repositorio de Hugging Face
- Pesos GGUF citados en la model card: `SeekerV1-0101-Q4_K_M.gguf`, `SeekerV1-0101-Q5_K_M.gguf`, `SeekerV1-0101-Q8_0.gguf`
- Agente incluido (ruta citada en la model card): carpeta `agent/`, con `seeker_agent.py`
- Guesser (ruta citada en la model card): `guesser/guesser.py`
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento: https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M , https://huggingface.co/datasets/open-thoughts/OpenThoughts-Agent-SFT-10K , https://huggingface.co/datasets/OpenAssistant/oasst2
- Paper, blog y demo: no disponible en la informacion proporcionada
