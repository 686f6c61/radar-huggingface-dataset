# nahuelgenchi/genesis

## Resumen

Genesis es un paquete de despliegue para inferencia local de un modelo de lenguaje de tipo mixture-of-experts (MoE) de 35B, distribuido por el usuario nahuelgenchi en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una cuantizacion GGUF derivada del modelo base ukisai/Swift-Qwen4-35B-A3B, empaquetada junto con un router en Python y toda la infraestructura necesaria para ejecutarlo en un solo PC Linux. El repositorio incluye scripts de instalacion idempotentes, verificacion de pesos mediante SHA256, unidades systemd de usuario y una suite de benchmarks congelada.

El componente diferencial no es el modelo en si, sino la capa de orquestacion: un router en el puerto 8080 que envuelve el motor llama.cpp en el puerto 8081, activa el motor bajo demanda, cambia de perfil por peticion y aplica una puerta de verificacion de compilacion y estilo sobre las respuestas de codigo. Se exponen dos perfiles de editor, Fast Chat (sin modo thinking) y Deep Code xHigh (con modo thinking), pensados para integrarse en el editor Zed.

La relevancia de Genesis reside en su enfoque de reproducibilidad y control de almacenamiento: el instalador evita duplicar pesos entre `.git/lfs` y la cache de Hugging Face, soporta despliegue en equipos de 16 a 32+ GB de RAM y ofrece verificacion determinista del estado del sistema. Los metadatos del Hub indican 56.376.690.560 parametros totales y un tamano de repositorio de 27,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, derivada de Qwen4; inferencia via llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (shards cuantizados; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards, ~27,5 GB en total; verificacion SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo subyacente es ukisai/Swift-Qwen4-35B-A3B, una variante de la familia Qwen4 con arquitectura MoE. Genesis anade una capa de despliegue que incluye un router HTTP, un supervisor del motor llama.cpp, un generador de perfiles, un tuner de page-cache de RAM y un modulo verificador SSE. La herramienta `tools/graft_mtp.py` construye los shards GGUF injertados a partir de un split base de 40 bloques mas el shard donante de 41 bloques, lo que sugiere una modificacion estructural del modelo original para integrar capas adicionales (posiblemente multi-token prediction, por las siglas MTP).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card se centra en el proceso de instalacion y operacion, no en el entrenamiento. La innovacion tecnica destacable es la puerta de verificacion compile-and-style: las respuestas de codigo pasan por un compilador C99 (`gcc`) y una comprobacion de estilo canonico antes de entregarse al editor, lo que reduce la tasa de codigo no compilable en produccion.

## Capacidades

- Generacion de texto conversacional multi-turno mediante el perfil Fast Chat.
- Razonamiento extendido con modo thinking mediante el perfil Deep Code xHigh.
- Generacion de codigo con verificacion automatizada de compilacion en C99 y comprobacion de estilo.
- Integracion con el editor Zed mediante bloques de proveedor compatibles con endpoints.
- Router con streaming SSE hacia el cliente.
- Cambio de perfil por peticion y activacion bajo demanda del motor de inferencia.
- Guardado y restauracion de slots (checkpoints de estado) para continuidad de sesion.
- Suite de benchmarks reproducible con agregador determinista y scoreboard renderizado.
- Soporte de tooling de instalacion determinista para agentes automatizados de codigo.

## Casos de uso

- Asistente de codigo en editor local: el router expone un endpoint compatible con el editor Zed y aplica la puerta de compilacion C99 antes de devolver sugerencias, lo que es adecuado para desarrollo en C/C++ donde el codigo no compilable es costoso de depurar.
- Desarrollo asistido en equipos sin GPU dedicada: con 16 a 32 GB de RAM y 27 GB de disco, el modelo puede ejecutarse en CPU mediante llama.cpp, lo que permite usar IA local en portatiles y estaciones de trabajo modestas.
- Entornos con requisitos de privacidad: al no requerir cuenta de red ni API key, todo el procesamiento ocurre en la maquina local, lo que encaja en proyectos con datos sensibles que no pueden salir del perimetro.
- Automatizacion de tareas de refactorizacion: el perfil Deep Code xHigh con modo thinking permite tareas de razonamiento multi-paso sobre bases de codigo, con verificacion de estilo integrada en el flujo.
- Despliegue reproducible en laboratorio o docencia: los scripts `install.sh`, `update.sh` y `verify.sh` permiten montar el mismo entorno en multiples maquinas de forma determinista, util para cursos o equipos de investigacion.
- Evaluacion comparativa de modelos: la suite congelada de 10 prompts y el scoreboard determinista permiten medir regresiones entre versiones del modelo o cambios de cuantizacion.
- Servicio local de chat para documentacion tecnica: el perfil Fast Chat sin modo thinking ofrece respuestas de baja latencia para consultas conversacionales sobre documentacion interna.

## Benchmarks y rendimiento

El repositorio incluye una suite congelada de 10 prompts (`benchmarks/suite.json`), un runner (`run_benchmark.py`), registros por ejecucion en `runs/`, un agregador determinista (`build_scoreboard.py`) y un scoreboard renderizado (`SCOREBOARD.md`). Sin embargo, en la informacion proporcionada no se incluyen los resultados numericos de dicha suite ni comparaciones con MMLU, HumanEval, GSM8K u otros benchmarks estandar.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: 16 GB minimo, 32+ GB recomendado para el perfil completo; el instalador soporta explicitamente tiers de 16 a 24 GB y de 32+ GB.
- Disco: 27 GB libres para los pesos GGUF, idealmente en SSD NVMe, mas aproximadamente 2 GB para el arbol de compilacion de llama.cpp.
- Almacenamiento secundario: se soporta montar un NVMe secundario (por ejemplo en `/mnt/genesis-nvme`) para pesos y checkpoints de slots cuando el sistema operativo reside en SATA.
- GPU: no se especifican requisitos de GPU en la informacion disponible; el despliegue descrito es sobre CPU con llama.cpp.
- Opciones de despliegue: llama.cpp como motor de inferencia, router Python propio en el puerto 8080, unidades systemd de usuario (`systemctl --user`), editor Zed como cliente.
- Latencia y throughput: no disponibles.
- Ahorro de almacenamiento: el instalador evita duplicar pesos entre `.git/lfs` y `~/.cache/huggingface`, con descarga por HTTP Range con reanudacion y verificacion SHA256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Genesis (nahuelgenchi) | 56,4B totales (MoE) | no disponible | apache-2.0 | GGUF | Paquete de despliegue local con router y verificacion de codigo |
| ukisai/Swift-Qwen4-35B-A3B | ~35B (MoE, ~3B activos segun nombre) | no disponible | no disponible | no disponible | Modelo base del que deriva Genesis |
| Qwen4 (familia) | no disponible | no disponible | no disponible | no disponible | Familia de origen; variantes y licencias no confirmadas en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados; el uso multilingue no esta garantizado.
- La longitud de contexto no esta publicada, lo que impide planificar casos de uso con ventanas largas.
- El modelo base ukisai/Swift-Qwen4-35B-A3B no incluye informacion de licencia en los metadatos disponibles; aunque Genesis declara apache-2.0, la cadena de licencias del modelo original deberia verificarse antes de uso comercial.
- La arquitectura requiere 27 GB de disco y al menos 16 GB de RAM; en equipos de 16 GB el rendimiento puede degradarse por presion de memoria y paginacion.
- La puerta de verificacion de codigo esta limitada a C99; las respuestas en otros lenguajes no pasan por comprobacion de compilacion.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad establecida ni soporte documentado fuera de la propia model card.
- El uso de `sudo -n` en dos lineas de las unidades systemd para un hook opcional de limite de potencia implica que un hook mal configurado podria fallar silenciosamente.
- La fecha de creacion del repositorio (2026-12-13) y el uso de la etiqueta "qwen4" deben tratarse con cautela: la informacion disponible no permite confirmar la procedencia exacta del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahuelgenchi/genesis
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- llama.cpp (motor de inferencia referenciado): https://github.com/ggerganov/llama.cpp
- Editor Zed (cliente referenciado): https://zed.dev
