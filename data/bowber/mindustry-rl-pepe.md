# bowber/mindustry-rl-pepe

## Resumen

Mindustry RL Pepe es una coleccion de checkpoints de un agente de reinforcement learning entrenado desde cero para jugar al juego Mindustry. Lo publica el usuario bowber en Hugging Face como repositorio de artefactos experimentales, no como un modelo listo para produccion. La aproximacion combina PPO con un algoritmo evolutivo (etiquetado como "evolution") sobre un espacio de acciones completo sin mascaras, sin planificadores ni macros programadas a mano y sin aprendizaje por imitacion ni demos.

El entrenamiento se realiza sobre el mapa Fortress de 256x256 y se organiza en hitos incrementales: mineria manual de cobre, taladro de cobre, taladro de plomo y, en una fase anterior, grafito con prensa. El repositorio incluye los state dicts de PyTorch de cada hito (aproximadamente 6,2 MB cada uno, guardados en fp32), junto con el registro de resultados, las ordenes del propietario y las instantaneas del codigo de politica, evolucion y PPO.

Su relevancia es acotada: se trata de un experimento de investigacion reproducible sobre RL aplicado a un juego de automatizacion con estado parcialmente observable y acciones de largo horizonte. No hay informacion publicada sobre arquitectura de red, numero de parametros, licencia ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se menciona una "policy" implementada en PyTorch, sin detallar capas ni tipo de red) |
| Parametros totales | no disponible (los checkpoints pesan aproximadamente 6,2 MB en fp32) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (agente RL sobre observaciones del juego, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en fp32; el codigo nuevo habilita guardado en fp16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (`.pt`/`.pth`, fp32 en estas copias) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal de la politica: solo indica que existe un directorio `code/` con instantaneas del codigo de politica, evolucion y PPO empleado en estas ejecuciones. El metodo de entrenamiento combina PPO con un componente evolutivo y opera sobre el espacio de acciones completo del juego sin enmascarar acciones, lo que implica un espacio de decision grande y disperso.

El entrenamiento se estructura por hitos verificables sobre el mapa Fortress de 256x256. El hito 1 corresponde a mineria manual de cobre (`t33_FW`); el hito 2, a construir un taladro de cobre (`t33_GA`, `t33_GB`); el hito 3, a un taladro de plomo (`t33_GE`). Existe un checkpoint previo centrado en grafito y prensa (`t31_M`) y ejecuciones de repeticion de los hitos 2 y 3 con moldeado de recompensa por proximidad del taladro al nucleo y un limite de 130 turnos (`t33_NW`, `t33_NX`, `t33_NY`). No se especifican el numero de pasos de entrenamiento, la composicion de recompensas, el tamano del lote ni hiperparametros de PPO o del algoritmo evolutivo.

## Capacidades

- Politica de control para Mindustry con espacio de acciones completo y sin mascaras ni macros predefinidas.
- Ejecucion de tareas de automatizacion tempranas: mineria manual de cobre, construccion de taladro de cobre y construccion de taladro de plomo.
- Comportamiento de aproximacion al nucleo en la colocacion de taladros segun el moldeado de recompensa descrito.
- Ejecucion de tareas anteriores de cadena productiva de grafito y prensa (`t31_M`).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio ni capacidades multilingues.
- No hay soporte documentado de tool calling, function calling ni orquestacion de agentes.

## Casos de uso

- Reproduccion de experimentos de RL: el repositorio contiene los state dicts y las instantaneas de codigo necesarias para volver a evaluar cada hito y comparar la progresion entre fases.
- Investigacion sobre aprendizaje por refuerzo con espacio de acciones completo: sirve como caso de estudio de PPO combinado con evolucion en un entorno de decision de horizonte largo y recompensa dispersa.
- Estudio de moldeado de recompensas: las ejecuciones `t33_NW`, `t33_NX` y `t33_NY` documentan el efecto de recompensar la ubicacion del taladro cerca del nucleo con un limite de turnos, util para analizar como la forma de la recompensa condiciona la politica.
- Linea base para agentes de automatizacion en juegos: los hitos de cobre y plomo permiten fijar un punto de partida medible antes de incorporar planificadores o macros en experimentos posteriores.
- Validacion de control de una politica sobre observaciones del juego: los checkpoints pueden cargarse en Python con PyTorch para inspeccionar la distribucion de acciones emitida en cada turno.
- Documentacion de metodologia reproducible: el par `RESULTS.md` y `TASK.md` recoge el registro de resultados y las ordenes del propietario, util como ejemplo de trazabilidad de experimentos dentro de un repositorio de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enumera los hitos alcanzados por cada checkpoint sin reportar metricas numericas de recompensa, tasa de exito ni comparacion con lineas base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; cada checkpoint ocupa aproximadamente 6,2 MB en fp32, por lo que la inferencia cabera en cualquier GPU consumer con margen amplio, aunque el consumo real depende del entorno del juego y del codigo de inferencia no detallado.
- GPU recomendadas: no especificadas; por el tamano del artefacto, cualquier GPU consumer (por ejemplo, una gama RTX) o incluso CPU serian suficientes para cargar los pesos.
- Cabe en GPU consumer: si, siempre que el entorno de Mindustry y la politica se ejecuten en el mismo host.
- Opciones de despliegue: carga directa de state dicts en PyTorch con el codigo de `code/`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, logicamente porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no documenta lineas base ni modelos comparables, y no se ha facilitado informacion sobre otros agentes RL para el mismo entorno.

## Limitaciones y advertencias

- El repositorio es una publicacion de artefactos experimental, no un modelo con API estable ni documentacion de uso; la model card ya lo califica como coleccion de checkpoints de hitos.
- No hay datos sobre licencia: el uso comercial o su redistribucion queda sin consentimiento explicito del autor.
- Los pesos estan guardados en fp32 en estas copias, aunque el codigo nuevo habilita fp16, por lo que el formato exacto puede variar entre checkpoints.
- Los hitos logrados se limitan a cobre manual, taladro de cobre, taladro de plomo y, en una rama previa, grafito con prensa; no hay evidencia publicada de generalizacion a otros mapas, escenarios o cadenas productivas.
- El periodo de entrenamiento parece muy corto (ejecuciones con limite de 130 turnos en los hitos 2 y 3), lo que sugiere politicas fragiles y no validadas en condiciones distintas a las de entrenamiento.
- No hay evaluacion cuantitativa publicada (tasa de exito, recompensa media, varianza entre semillas), por lo que el rendimiento real no pode verificarse a partir de la ficha.
- Es un modelo de reinforcement learning especifico del dominio Mindustry: no tiene capacidades de lenguaje ni de proposito general y no debe confundirse con un LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bowber/mindustry-rl-pepe
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.
