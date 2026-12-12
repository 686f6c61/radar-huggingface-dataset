# KVC899/DoodleOS-source

## Resumen

DoodleOS-source es el repositorio de código fuente de DoodleOS, una distribución Linux basada en Debian 13 que añade una capa propia de escritorio, aplicaciones de sistema, instalador, sandbox, antivirus, SDK y herramientas de construcción. El repositorio no contiene un modelo de inteligencia artificial, sino el código de un sistema operativo; la etiqueta "AI's sandbox" que aparece en la model card hace referencia al entorno de ejecución aislado (os/rust/runner) en el que DoodleOS ejecuta componentes de IA, no a un modelo entrenado. Lo desarrolla el usuario KVC899 y se publica en Hugging Face como espejo de distribución del código fuente.

El propósito del repositorio es hacer auditable todo lo que DoodleOS añade sobre Debian: el escritorio, las aplicaciones del sistema, el instalador, App Check, el sandbox, Doodle Antivirus, el SDK y los scripts de compilación. La model card invita explícitamente a leer el código y a construir la distribución por cuenta propia, y remite a os/README.md como punto de entrada para entender la estructura y el proceso de build.

Es relevante ahora porque distribuye código de sistema operativo a través de una plataforma habitualmente usada para pesos de modelos, y porque su licencia (DoodleOS Personal License 1.0) permite uso personal pero prohíbe el uso comercial sin acuerdo escrito, lo que la aparta de la definición oficial de open source. El repositorio tiene un tamaño de 0.0 GB según los metadatos y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una distribución Linux basada en Debian 13) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | DoodleOS Personal License 1.0 (licencia propia; GPL-2.0-or-later en os/antivirus; SIL Open Font License en las fuentes) |
| Formato de pesos | no disponible (código fuente; no hay pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio contiene código fuente de un sistema operativo, no un modelo entrenado. La base es Debian 13, sobre la que DoodleOS añade componentes propios organizados en el árbol os/: el escritorio y las aplicaciones de sistema, el instalador, App Check, el sandbox, Doodle Antivirus (os/antivirus y os/rust/avd), el programa de administración (os/rust/admin), el runner de sandbox para IA (os/rust/runner), el SDK (os/sdk) y los scripts de compilación descritos en os/README.md.

Los componentes sensibles están escritos en Rust (avd, open, admin, runner) y el SDK incluye código Python (os/sdk/lib/doodlepkg.py) encargado de verificar las firmas Doodle. El repositorio excluye deliberadamente el servidor que emite las firmas de aplicaciones y las claves secretas; según la model card, DoodleOS funciona sin ese servidor, no lo contacta al abrir una aplicación y escanea cada app localmente al instalarla. No hay datos de entrenamiento, dataset ni proceso de RLHF porque no existe un modelo.

## Capacidades

- Distribución de código fuente auditable de un sistema operativo basado en Debian 13.
- Escritorio y aplicaciones de sistema propios, con código legible y modificable.
- Instalador propio y scripts de compilación para reconstruir la distribución.
- App Check y sandbox: el código de os/rust/open define qué se abre y en qué sandbox.
- Doodle Antivirus (os/antivirus y os/rust/avd), compatible con ClamAV y licenciado GPL-2.0-or-later.
- Programa de administración único (os/rust/admin): el único que modifica el sistema como administrador.
- Runner de sandbox para componentes de IA (os/rust/runner).
- SDK para desarrollar aplicaciones (os/sdk, guía en os/docs/SDK.md y sitio para desarrolladores).
- Verificación de firmas Doodle mediante código abierto (os/sdk/lib/doodlepkg.py).
- No incluye capacidades de generación de texto, razonamiento, código, visión ni tool calling, al no ser un modelo.

## Casos de uso

- Auditoría de seguridad de una distribución: un equipo puede revisar os/rust/admin y os/rust/open para verificar qué procesos requieren privilegios y qué se ejecuta dentro de cada sandbox antes de desplegar DoodleOS en entornos controlados.
- Construcción de una distribución derivada: partiendo de os/README.md y de los scripts de build, un desarrollador puede recompilar DoodleOS sobre Debian 13 y adaptar el escritorio o las aplicaciones de sistema a sus necesidades.
- Desarrollo de aplicaciones con el SDK: usando os/sdk y la guía os/docs/SDK.md, un desarrollador puede crear apps firmadas con Doodle Signature; la licencia permite vender las aplicaciones creadas con el SDK.
- Análisis del aislamiento de componentes de IA: os/rust/runner sirve como referencia para estudiar cómo se encapsula la ejecución de procesos de IA en un sandbox a nivel de sistema operativo.
- Integración de antivirus en un pipeline: os/antivirus y os/rust/avd, al ser GPL-2.0-or-later y trabajar con ClamAV, pueden reutilizarse en flujos de escaneo de paquetes o artefactos.
- Estudio académico de licencias: el repositorio es un caso práctico de licencia source-available con restricción comercial, útil para comparar modelos de licenciamiento de software.
- Verificación de la cadena de firma de paquetes: os/sdk/lib/doodlepkg.py permite auditar cómo se valida una Doodle Signature sin depender del servidor del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no existen métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: el repositorio se clona y se compila según os/README.md; las ISOs y sus checksums se distribuyen en https://huggingface.co/KVC899/DoodleOS. Los componentes en Rust requieren un toolchain de Rust; el SDK incluye código Python.
- Latencia y throughput: no disponibles y no aplicables a un repositorio de código fuente.
- Almacenamiento: el tamaño del repositorio figura como 0.0 GB en los metadatos, dato que conviene verificar al clonar, ya que un árbol de código de sistema operativo completo suele ocupar más.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque DoodleOS-source no es un modelo de IA. Como referencia de categoría, podría compararse con otras distribuciones Linux source-available, pero no se dispone de datos de benchmarks ni de especificaciones equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no soporta tool calling ni agentes; cualquier evaluación como modelo carecería de sentido.
- La licencia DoodleOS Personal License 1.0 permite uso, lectura, modificación y distribución gratuitos solo para uso personal; prohíbe cualquier uso comercial sin acuerdo escrito.
- El nombre, logotipo, iconos, fondos de pantalla y demás material gráfico de DoodleOS no están incluidos en la licencia; si se redistribuye una versión modificada hay que retirarlos y darle otro nombre.
- No es open source en el sentido oficial: la restricción comercial lo excluye de esa definición, tal como reconoce la propia model card.
- El repositorio no incluye el servidor de firmas Doodle ni las claves secretas; quien quiera replicar la infraestructura de firma completa deberá implementarla por su cuenta.
- Los metadatos indican 0 descargas y 0 likes, y un tamaño de repositorio de 0.0 GB, lo que sugiere que el espejo puede estar incompleto o recién creado; conviene verificar el contenido real antes de confiar en él.
- No se declaran idiomas soportados ni pipeline; la fecha de creación y actualización (diciembre de 2026) debe tratarse con cautela.
- Las licencias de os/antivirus (GPL-2.0-or-later), las fuentes (SIL OFL) y los archivos de os/session/protocols difieren de la licencia principal y deben respetarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KVC899/DoodleOS-source
- ISOs y checksums: https://huggingface.co/KVC899/DoodleOS
- Sitio oficial de DoodleOS: https://doodleos.kvchub.com/
- Sitio para desarrolladores: https://doodleos-dev.kvchub.com/
- Punto de entrada del código (os/README.md): https://huggingface.co/KVC899/DoodleOS-source/blob/main/os/README.md
- Antivirus: https://huggingface.co/KVC899/DoodleOS-source/tree/main/os/antivirus y https://huggingface.co/KVC899/DoodleOS-source/tree/main/os/rust/avd
- Sandbox de apertura de apps: https://huggingface.co/KVC899/DoodleOS-source/tree/main/os/rust/open
- Programa de administración: https://huggingface.co/KVC899/DoodleOS-source/tree/main/os/rust/admin
- Runner de IA: https://huggingface.co/KVC899/DoodleOS-source/tree/main/os/rust/runner
- SDK: https://huggingface.co/KVC899/DoodleOS-source/tree/main/os/sdk y guía en https://huggingface.co/KVC899/DoodleOS-source/blob/main/os/docs/SDK.md
- Verificación de firmas: https://huggingface.co/KVC899/DoodleOS-source/blob/main/os/sdk/lib/doodlepkg.py
- Licencia: https://huggingface.co/KVC899/DoodleOS-source/blob/main/LICENSE
