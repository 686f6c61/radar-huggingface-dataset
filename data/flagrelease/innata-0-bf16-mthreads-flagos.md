# FlagRelease/Innata-0-BF16-mthreads-FlagOS

## Resumen

Innata-0 es un sistema nativo de mundo encarnado (embodied world system) publicado por BAAI (Beijing Academy of Artificial Intelligence) y distribuido en este repositorio por FlagRelease como adaptacion a multiples chips dentro del ecosistema FlagOS. El modelo combina tres capacidades nucleares —planificacion, recuperacion y evolucion— y se compone de dos piezas: Innata-0-WAM, una arquitectura Mixture-of-Transformers de tres torres que modela conjuntamente comprension del mundo, prediccion visual condicionada por acciones y generacion de acciones y senales tactiles; e Innata-0-Agent, un agente encargado de la planificacion de tareas, la validacion de la ejecucion, la recuperacion de errores y la acumulacion de experiencia reutilizable.

La relevancia de esta release es doble. Por un lado, es una adaptacion "Day0 cross-chip" que cubre seis plataformas de computo (NVIDIA, MetaX, Hygon, Ascend, Moore Threads y T-Head) sobre una pila de software unificada, con imagenes de contenedor listas para desplegar. Por otro, reporta resultados en el benchmark de simulacion RoboCasa365, donde el stack completo de agente eleva la tasa de exito global del 60,2 % al 65,4 % y, en tareas composicionales no vistas, del 32,4 % al 43,6 %. El repositorio ocupa 113,8 GB en pesos BF16 y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers de tres torres (Innata-0-WAM) mas stack de agente (Innata-0-Agent); el modulo de comprension se ejecuta con Qwen3-VL 8B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (los pesos del repositorio son BF16); no se detallan otras cuantizaciones |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Innata-0-WAM emplea una arquitectura Mixture-of-Transformers con tres torres que se especializan y coordinan entre si: una torre de comprension del mundo (ejecutada en el contenedor con Qwen3-VL 8B), una torre de prediccion visual condicionada por acciones (ACWM, con salida de video de 73 fotogramas MP4) y una torre de generacion de acciones y tacto, que produce tensores de accion de forma 16x14 (RoboDojo) y 16x12 (RoboCasa). Sobre esta base, Innata-0-Agent anade planificacion, validacion de ejecucion, recuperacion de errores y memoria de experiencia reutilizable, con un diseno de co-coordinacion modelo-agente (co-design).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa o atencion lineal. La innovacion destacada de esta publicacion es la portabilidad multi-chip: la pila FlagOS ofrece adaptacion a NVIDIA, MetaX, Hygon, Ascend, Moore Threads y T-Head, con validacion de consistencia frente a los stacks nativos en varios benchmarks publicos. La guia de despliegue del repositorio esta probada sobre 4 GPU MTT S5000 (Moore Threads) con Docker 24.0.9, Ubuntu 22.04.4 LTS, driver 3.3.5-server y SDK 4.3.5.

## Capacidades

- Comprension de imagen unica y de secuencias multimagen (el ejemplo MMSI usa 9 fotogramas ordenados).
- Prediccion visual condicionada por acciones (ACWM): genera video de 73 fotogramas a partir de una trayectoria de acciones.
- Generacion de acciones roboticas en dos espacios: 16x14 (RoboDojo) y 16x12 (RoboCasa), con soporte de inferencia en una o dos GPU mediante paralelismo CFG.
- Generacion de senales tactiles junto con las acciones.
- Planificacion de tareas de varios pasos, validacion de la ejecucion y recuperacion de errores mediante el stack de agente.
- Acumulacion de experiencia reutilizable entre episodios.
- Servidores HTTP con endpoints de salud (`/health`, `/healthz`) y, en el modulo de comprension, API compatible con OpenAI (`/v1/chat/completions`) en el puerto 8101.
- Idiomas: chino e ingles en las entradas de texto.
- No se documentan capacidades de tool calling generico, audio ni modo de razonamiento extendido.

## Casos de uso

- Manipulacion robotica en simulacion RoboCasa: el modelo genera tensores de accion 16x12 a partir de observaciones visuales; con dos GPU y paralelismo CFG se reduce la latencia por paso, lo que permite cerrar bucles de control en simulacion.
- Politicas de accion para RoboDojo: salida 16x14 lista para el entorno, con servidor HTTP en el puerto 8102 que expone el endpoint de acciones para integrarse en un bucle de evaluacion externo.
- Prediccion de mundo para planificacion: ACWM genera un video de 73 fotogramas condicionado por una secuencia de acciones, util para evaluar trayectorias candidatas antes de ejecutarlas en el robot real (model-based rollout).
- Inspeccion visual de escenas con Qwen3-VL 8B: el modulo de comprension responde a peticiones de imagen unica (BLINK) y de 9 fotogramas (MMSI) mediante API compatible con OpenAI, apto para etiquetado de escenas y control de calidad de datos.
- Agente de recuperacion de errores en produccion robotica: Innata-0-Agent detecta fallos de ejecucion, replanifica y reutiliza experiencia previa; los resultados de RoboCasa365 (65,4 % global, 43,6 % en tareas composicionales no vistas) indican donde aporta valor frente a la politica base.
- Evaluacion multi-hardware de modelos encarnados: el contenedor FlagOS-Mthreads permite desplegar en minutos sobre Moore Threads y comparar resultados con el stack nativo, util para equipos que validan portabilidad antes de comprar hardware.
- Integracion en asistentes de escritorio: la guia incluye configuracion con AnythingLLM para conversar con el modulo de comprension una vez cargado el modelo.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| RoboCasa365, tasa de exito global | WAM base | 60,2 % |
| RoboCasa365, tasa de exito global | WAM + stack de agente completo | 65,4 % |
| RoboCasa365, tareas composicionales no vistas | WAM base | 32,4 % |
| RoboCasa365, tareas composicionales no vistas | WAM + stack de agente completo | 43,6 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje. Tampoco se detallan metricas de latencia o throughput.

## Requisitos de hardware

- El repositorio de pesos ocupa 113,8 GB en BF16, por lo que la inferencia completa no cabe en una GPU de consumo; se necesita un nodo multi-GPU.
- Configuracion de referencia del autor: 4 GPU MTT S5000 (Moore Threads) con `--shm-size 64g`, `--ipc host` y `memlock` ilimitado.
- El modulo de comprension (Qwen3-VL 8B) es el unico componente cuyo tamano se conoce; el resto de torres no publica numero de parametros, por lo que no se puede estimar VRAM por componente.
- Despliegue soportado: imagen Docker `harbor.baai.ac.cn/flagrelease-public/innata-0-mthreads001-...` con runtime `mthreads`; descarga de pesos via ModelScope (`modelscope download --model FlagRelease/Innata-0-BF16-mthreads-FlagOS`).
- Servidores incluidos: comprension en el puerto 8101 (API OpenAI-compatible), RoboDojo en el 8102, RoboCasa en el 8103 y ACWM en el 8104.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este paquete; la imagen indica explicitamente `vllmnone`, `sglangnone`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria (world models encarnados como Genie, GR-2 o similares), ya que la informacion proporcionada no incluye parametros, contexto ni resultados comparables de otros modelos.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Innata-0 (esta release) | no disponible | no disponible | RoboCasa365: 65,4 % global con agente | Apache 2.0 | Hugging Face y ModelScope |
| Alternativas de world models encarnados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican el numero de parametros ni la longitud de contexto, lo que impide dimensionar el modelo o planificar ventanas de inferencia.
- El modulo de comprension se ejecuta con Qwen3-VL 8B, pero no se documenta si el resto de torres comparten ese backbone ni como se coordinan internamente.
- Los resultados de RoboCasa365 son de simulacion; no hay evidencia en la informacion disponible de transferencia a robot real.
- Los idiomas declarados son solo chino e ingles; no hay soporte documentado de castellano.
- La guia de despliegue esta probada exclusivamente sobre Moore Threads MTT S5000; el soporte en NVIDIA, MetaX, Hygon, Ascend y T-Head se anuncia como adaptacion Day0, pero no se aportan recetas concretas ni resultados por plataforma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre los componentes de terceros incluidos en la imagen.
- Riesgo de alucinacion en las salidas de texto del modulo de comprension: no se documentan evaluaciones de fidelidad ni de sesgos.
- La imagen Docker se distribuye desde un registro propio (`harbor.baai.ac.cn`) y requiere `--privileged`, lo que implica riesgos de seguridad en entornos compartidos.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Innata-0-BF16-mthreads-FlagOS
- Registro de imagenes: harbor.baai.ac.cn/flagrelease-public/innata-0-mthreads001-gemsnone-treenone-cxnone-pluginnone-vllmnone-sglangnone-sglangflnone-cp310-ptnone-musa52-x64-3.3.5-server:202612010717
- AnythingLLM: https://anythingllm.com/
- No se han encontrado en la informacion disponible enlaces a paper, blog tecnico ni repositorio de codigo adicionales.
