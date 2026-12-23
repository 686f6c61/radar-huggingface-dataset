# guyue001aaa/ecm327-policy-st1

## Resumen

`guyue001aaa/ecm327-policy-st1` no es un modelo de lenguajes en el sentido habitual, sino un archivo de contenedor Docker (72,1 MB, `linux/amd64`) que empaqueta una política de control para el Simulation Track de la competición ECM 2027. La política se ejecuta como cliente gRPC que se conecta a un evaluador externo mediante la variable de entorno `ECM27_EVAL_ENDPOINT` y devuelve, por cada llamada `Step`, un vector de acciones de 19 dimensiones por entorno. El repositorio de Hugging Face (0,1 GB) actúa únicamente como punto de distribución del artefacto `ecm27-policy-st1-amd64.tar`.

El interés técnico es acotado: se trata de un artefacto de inferencia cerrado, pensado para ejecutarse solo con CPU (2 vCPU / 2 GB de RAM, sin GPU), construido sobre `python:3.12-slim` con únicamente `grpcio`, `protobuf` y `numpy` como dependencias. No se publica información sobre la arquitectura interna de la política (red neuronal, reglas, planificador), ni sobre su entrenamiento, ni sobre el significado del resto de canales de acción más allá de los índices 14 y 15 (pinzas izquierda y derecha, con valores negativos indicando cierre).

La relevancia es, por tanto, la de un artefacto de competición reproducible y verificable: el autor documenta el hash SHA-256 del archivo, la etiqueta de imagen tras la carga (`ecm27-policy:st1`) y una verificación previa contra un evaluador simulado con 2 entornos paralelos, 127 pasos y 254 pares entorno-paso sin valores NaN ni Inf. No hay pipeline, licencia, idiomas ni métricas de rendimiento declaradas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control empaquetada como contenedor; no se describe el modelo interno) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | No disponible |
| Formato de pesos | Contenedor Docker (`ecm27-policy-st1-amd64.tar`, imagen `ecm27-policy:st1`) |
| Dimension de accion | 19 canales por entorno; pinzas en indices 14 (izquierda) y 15 (derecha), negativo = cierre |
| Plataforma | `linux/amd64` |
| Recursos declarados | CPU only, 2 vCPU / 2 GB RAM, sin GPU |
| Protocolo de comunicacion | Cliente gRPC hacia `ECM27_EVAL_ENDPOINT` (no escucha en ningun puerto) |
| Tamano del artefacto | 72,1 MB (tar); repo HF de 0,1 GB |
| SHA-256 | `8B98B316D2FA11673BF83BD4A49CA1BD3C7616107775DA4B1D306EE72020DB13` |
| Dependencias | `python:3.12-slim`, `grpcio`, `protobuf`, `numpy` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la política: no se indica si es una red neuronal (MLP, transformer, política difusa), un controlador basado en reglas o un planificador. El contenedor expone únicamente un entrypoint que arranca un cliente gRPC sin argumentos y se conecta al endpoint indicado por `ECM27_EVAL_ENDPOINT`; por cada llamada `Step` envía un vector de acciones de 19 dimensiones por entorno. Los canales 14 y 15 corresponden a las pinzas izquierda y derecha, con valores negativos interpretados como cierre.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RL, imitación, DPO o cualquier otra técnica de ajuste. La única verificación técnica reportada por el autor es funcional: ejecución contra un evaluador simulado (mock) sobre un canal gRPC real con 2 entornos en paralelo, 127 pasos, dimensión de acción 19 en todos los entornos, ausencia de NaN/Inf y canal de pinza 15 comandado a −1,0 (cerrado) en los 254 pares entorno-paso. No se mencionan innovaciones como decodificación especulativa, atención lineal ni mecanismos híbridos.

## Capacidades

- Generación de acciones de control en entornos simulados: un vector de 19 dimensiones por entorno y por paso.
- Comunicación cliente gRPC contra un evaluador externo mediante `ECM27_EVAL_ENDPOINT`.
- Control de pinzas izquierda y derecha a través de los canales 14 y 15 (valores negativos = cierre).
- Ejecución en CPU sin GPU, con requisitos declarados de 2 vCPU y 2 GB de RAM.
- Soporte de múltiples entornos en paralelo a nivel de protocolo (verificado con 2 entornos).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Participación en el Simulation Track de ECM 2027: el contenedor se carga con `docker load -i ecm27-policy-st1-amd64.tar` y se ejecuta conectado a la red del evaluador con `ECM27_EVAL_ENDPOINT` apuntando al host y puerto del evaluador; es el uso previsto y documentado por el autor.
- Evaluación local reproducible: el hash SHA-256 publicado permite verificar la integridad del tar antes de cargarlo, lo que facilita auditorías y comparaciones entre envíos.
- Integración en pipelines de CI para competiciones: al no requerir GPU y tener solo tres dependencias Python, el contenedor puede ejecutarse en runners estándar de 2 vCPU / 2 GB para validar que el cliente arranca, conecta y emite acciones con la dimensión correcta.
- Pruebas de protocolo gRPC: sirve como cliente de referencia para validar un evaluador propio (mock) que implemente el mismo contrato de `Step` y espere vectores de 19 dimensiones.
- Control de pinzas en tareas de manipulación simulada: los canales 14 y 15 permiten comandar apertura y cierre de ambas pinzas, útil en escenarios de agarre dentro del simulador de la competición.
- Despliegue en entornos sin GPU: al ejecutarse solo con CPU, puede correr en máquinas virtuales pequeñas o contenedores restringidos donde no hay acelerador disponible.
- Referencia para validación de acciones: la verificación publicada (sin NaN/Inf, pinza cerrada en todos los pasos) puede replicarse como test de humo antes de enviar una nueva versión de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una prueba funcional contra un evaluador simulado: 127 pasos, 2 entornos en paralelo, dimensión de acción 19, cero NaN/Inf y canal de pinza 15 a −1,0 en los 254 pares entorno-paso. No hay métricas de recompensa, tasa de éxito ni latencia.

## Requisitos de hardware

- VRAM: no aplica; el contenedor declara ejecución CPU only.
- Recursos declarados: 2 vCPU y 2 GB de RAM, sin GPU.
- GPU recomendadas: ninguna; no se requiere acelerador.
- Compatibilidad con GPU de consumo: no aplica (no usa GPU).
- Plataforma: `linux/amd64`.
- Opciones de despliegue: Docker (`docker load` + `docker run --rm --network <evaluator-network> -e ECM27_EVAL_ENDPOINT=<host:port> ecm27-policy:st1`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles. El contenedor no escucha en ningún puerto; solo actúa como cliente gRPC saliente.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros artefactos comparables del mismo autor o de la misma competición (ECM 2027 Simulation Track) con los que contrastar parámetros, contexto, rendimiento o licencia.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `guyue001aaa/ecm327-policy-st1` | Contenedor de política (cliente gRPC) | No disponible | No aplica | No disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se publica licencia: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- No se describe la arquitectura ni el entrenamiento de la política, por lo que no es posible auditar su comportamiento interno ni reproducir su entrenamiento.
- El artefacto está acoplado a un contrato externo concreto (gRPC, `Step`, vector de 19 dimensiones, índices 14 y 15 para pinzas); cualquier cambio en el evaluador o en la especificación de acciones puede romper la compatibilidad.
- Solo se ha verificado contra un evaluador simulado (mock) con 2 entornos y 127 pasos; no hay evidencia publicada de rendimiento en el evaluador real de la competición.
- Plataforma limitada a `linux/amd64`; no se indica soporte para ARM u otras arquitecturas.
- Sin métricas de calidad, recompensa o tasa de éxito: no hay base para afirmar que la política resuelva tareas del Simulation Track.
- Riesgo de alucinación y sesgos: no aplica en el sentido de modelos de lenguaje, pero no hay información sobre sesgos de la política ni sobre su robustez ante distribuciones de entorno distintas de las probadas.
- El repositorio tiene 0 descargas y 0 likes, y no declara pipeline ni idiomas; la información disponible es mínima y proviene únicamente de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/guyue001aaa/ecm327-policy-st1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
