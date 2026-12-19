# daster79/kairos-rails

## Resumen

Kairos Rails v2.0.1 es un sistema peer-to-peer para compartir tiempo de computo entre maquinas, no un modelo de lenguaje. Lo desarrolla Carmpan dentro del proyecto Kairos / Ting y se publica en el Hub de Hugging Face bajo el identificador `daster79/kairos-rails`, con licencia Apache 2.0. Su proposito es permitir que un grupo de usuarios reparta la carga de ejecutar modelos open-weights entre los equipos que ya poseen, ofreciendo ancho de banda, almacenamiento o tiempo de computo acotado en salas abiertas o privadas.

El sistema introduce un mecanismo de "turns" verificables: los miembros ganan turnos por contribuciones aceptadas y los gastan para lanzar trabajos o evaluar modelos de forma conjunta, manteniendo cada propietario el control total sobre su dispositivo. La implementacion se distribuye en tres stacks: un binario Rust para Linux x86-64 (`kairos-rails`), un nucleo Java 21 sin dependencias externas (`org.kairos.ting`) y un SDK TypeScript para Node.js 20 o superior (`@kairos-ting/core`).

La relevancia actual radica en que la ejecucion de modelos open-weights suele exceder la memoria o la capacidad de proceso de un unico equipo; Kairos Rails propone una capa de coordinacion distribuida con criptografia P-256 y consenso BFT para agregar recursos de forma verificable. El repositorio no contiene pesos de ningun modelo, su tamano es de 0.0 GB y no se han publicado especificaciones de arquitectura de red neuronal, parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: sistema distribuido peer-to-peer (no es un modelo de red neuronal) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; se distribuyen binarios y paquetes: binario Rust Linux x86-64, JAR Java 21, tarball npm |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una infraestructura de computo distribuido. La model card describe un sistema peer-to-peer en el que los miembros ofrecen recursos acotados dentro de salas abiertas o privadas y reciben "turns" verificables a cambio de contribuciones aceptadas. La capa criptografica se apoya en P-256 y en un mecanismo de consenso BFT (Byzantine Fault Tolerant) para validar las contribuciones y el intercambio de identidad. No hay datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, porque no existe un proceso de entrenamiento de red neuronal asociado.

El release v2.0.1 incluye un white paper de 9 paginas, un bundle completo con 220 sumas SHA-256 verificadas, el binario Rust compilado con LTO, el JAR de Java 21 y el paquete npm `@kairos-ting/core@2.0.2`. La verificacion en la nube reportada por el autor indica 0 fallos en los tres stacks: 724/724 tests en Rust (723 principales en 35 targets mas 1 test de rechazo de escritura sin root), 16/16 pruebas en Java 21 y 19/19 tests en TypeScript (mas 16/16 en RC1). En Java 21 se midieron 1.000.000 de virtual threads en 246,37 ms y 1.000.000 de cuentas con demurrage plano en 553,90 ms sobre una TPU de 44 vCPU. En TypeScript, 44 `worker_threads` ejecutaron 44.000 ciclos completos de criptografia y protocolo en 676,23 ms, equivalentes a 65.066 ciclos por segundo sin errores.

## Capacidades

- Coordinacion peer-to-peer de recursos de computo entre maquinas de distintos propietarios.
- Salas abiertas y privadas con limites acotados de ancho de banda, almacenamiento o tiempo de computo.
- Contabilidad de contribuciones mediante "turns" verificables, canjeables por ejecucion de trabajos.
- Evaluacion conjunta de modelos open-weights repartiendo la carga entre los miembros.
- Criptografia P-256 para identidad e intercambio de mensajes.
- Consenso BFT para tolerar nodos bizantinos en la validacion de contribuciones.
- SDK en TypeScript para Node.js 20 o superior (`@kairos-ting/core`).
- Nucleo en Java 21 sin dependencias externas, con soporte de virtual threads.
- Binario Rust para Linux x86-64 con compilacion LTO.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias, al no ser un modelo de lenguaje.

## Casos de uso

- Ejecucion distribuida de modelos open-weights: un grupo de investigadores reparte la inferencia de un modelo que no cabe en un solo equipo, ofreciendo cada miembro tiempo de computo acotado y recibiendo turnos por su contribucion; el sistema valida cada aportacion con consenso BFT.
- Laboratorios con hardware heterogeneo: varios equipos con GPU distintas se integran en una sala privada y contribuyen en funcion de su capacidad; el mecanismo de turnos compensa a los nodos que aportan mas recursos.
- Evaluacion colaborativa de modelos: un equipo lanza evaluaciones sobre varios modelos open-weights aprovechando el computo agregado de sus maquinas, con la contabilidad de turnos registrando quien aporta que.
- Orquestacion de trabajos por lotes en entornos academicos: los nodos ofrecen almacenamiento y ancho de banda acotados para transferir artefactos y ejecutar tareas, manteniendo cada propietario el control sobre su dispositivo.
- Integracion en herramientas de desarrollo: el SDK de TypeScript permite incorporar la logica de salas y turnos en aplicaciones Node.js 20+ existentes sin reescribir la capa de coordinacion.
- Servicios backend en Java 21: el nucleo `org.kairos.ting` se despliega como JAR sin dependencias externas y aprovecha virtual threads para gestionar un numero elevado de conexiones concurrentes, segun las mediciones del autor de 1.000.000 de hilos virtuales en 246,37 ms.
- Nodos de computo en Linux: el binario Rust x86-64 con LTO se ejecuta como proceso nativo en servidores Linux para participar en salas y validar contribuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje en la informacion disponible, ya que el artefacto no es un modelo de lenguaje. El autor si reporta metricas de verificacion y rendimiento del propio sistema:

| Prueba | Stack | Resultado |
|---|---|---|
| Suite de tests | Rust (`kairos-rails`) | 724/724 tests pasados (723 en 35 targets + 1 de rechazo de escritura sin root) |
| Sumas SHA-256 verificadas | Rust | 183/183 |
| Pruebas de protocolo | Java 21 (`org.kairos.ting`) | 16/16 |
| Virtual threads | Java 21 | 1.000.000 en 246,37 ms (TPU de 44 vCPU) |
| Cuentas con demurrage plano | Java 21 | 1.000.000 en 553,90 ms (TPU de 44 vCPU) |
| Tests | TypeScript (`@kairos-ting/core`) | 19/19 (+ 16/16 en RC1) |
| Ciclos criptograficos y de protocolo | TypeScript | 44.000 ciclos en 676,23 ms con 44 `worker_threads` (65.066 ciclos/s, 0 errores) |

## Requisitos de hardware

- No aplica VRAM de inferencia de un modelo de lenguaje: el sistema no incluye pesos ni requiere GPU para funcionar como capa de coordinacion.
- El binario Rust esta compilado para Linux x86-64; el nucleo Java requiere JDK 21 o superior; el SDK TypeScript requiere Node.js 20 o superior.
- Las mediciones de rendimiento del autor se realizaron sobre una TPU de 44 vCPU para el stack Java 21.
- Opciones de despliegue: ejecucion directa del binario Rust (`./kairos-rails-linux-x86_64`), `java -jar kairos-ting-core-2.0.1.jar` e instalacion via npm (`npm install @kairos-ting/core`).
- No se dispone de datos sobre latencia de red, throughput de transferencia ni requisitos minimos de CPU o RAM para nodos participantes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros sistemas peer-to-peer de computo distribuido ni con modelos de lenguaje, y el artefacto no pertenece a la categoria de modelos de red neuronal.

## Limitaciones y advertencias

- El repositorio no contiene pesos de ningun modelo; quien busque un modelo de lenguaje descargable no lo encontrara aqui.
- El pipeline de Hugging Face figura como "no disponible" y el tamano del repo es de 0.0 GB, lo que refleja que solo se publican documentacion, binarios y paquetes.
- Los idiomas soportados no estan declarados; la documentacion y el white paper estan en ingles.
- Las metricas de rendimiento reportadas (virtual threads, ciclos criptograficos, tests) proceden del propio autor y no han sido verificadas de forma independiente en la informacion disponible.
- El sistema depende de consenso BFT y de criptografia P-256; su seguridad en produccion requiere analisis propio, ya que la model card no detalla el modelo de amenazas ni auditorias externas.
- El binario Rust publicado es exclusivamente para Linux x86-64; no se indican builds para macOS, Windows o ARM.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- No se han publicado datos sobre sesgos, alucinacion o limitaciones de contexto porque el artefacto no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/daster79/kairos-rails
- Demo interactiva (Space): https://huggingface.co/spaces/daster79/kairos-rails
- Repositorio GitHub principal: https://github.com/daster79/kairos
- Monorepo y CI en GitHub: https://github.com/daster79/kairos-rails
- SDK TypeScript en GitHub: https://github.com/daster79/kairos-ting-ts
- Paquete npm: https://www.npmjs.com/package/@kairos-ting/core
- White paper (PDF, incluido en el repo): `./Kairos-Rails-White-Paper.pdf`
- Resumen de verificacion (incluido en el repo): `./VERIFICATION_SUMMARY.md`
