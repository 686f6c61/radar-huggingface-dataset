# Kyloe18/matte-hatter-beta

## Resumen

Matte Hatter es una herramienta de rotoscopia asistida por IA para el software de composicion Nuke, distribuida por Gavin Whittaker (usuario de Hugging Face Kyloe18). El repositorio de Hugging Face actua unicamente como host de descarga del instalador `Matte-Hatter-0.4.6-beta-AppleSilicon.dmg`, un paquete de 4,5 GB firmado y notarizado por Apple para equipos con Apple Silicon (macOS).

No se trata de un modelo de lenguaje ni de un modelo de pesos abiertos en el sentido habitual: es un instalador de una aplicacion de VFX que genera mattes (mascaras de transparencia) de personas y objetos dentro de Nuke. La relevancia radica en que automatiza una tarea tradicionalmente manual y costosa en postproduccion (rotoscopia), ofreciendo una alternativa local en macOS sin depender de servicios en la nube.

La informacion publica disponible es muy limitada: no se detalla la arquitectura del modelo subyacente, el tamano de parametros, la longitud de contexto ni los idiomas soportados. La licencia es propietaria (`matte-hatter-beta-terms`), aunque el uso es gratuito incluso en trabajos remunerados segun los terminos enlazados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta de matting para VFX; no se especifica la red neuronal subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | `matte-hatter-beta-terms` (licencia propietaria; uso gratuito incluso en trabajos remunerados) |
| Formato de pesos | no disponible (se distribuye como instalador `.dmg` de 4,5 GB, no como pesos sueltos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo de matting, el conjunto de datos de entrenamiento, el numero de tokens o imagenes procesadas, ni si se emplearon tecnicas de ajuste fino o refinamiento. La model card solo indica que la herramienta genera "AI mattes of people and objects inside Nuke" en equipos Apple Silicon.

El unico dato tecnico verificable del paquete es el instalador: `Matte-Hatter-0.4.6-beta-AppleSilicon.dmg`, de 4,5 GB, firmado y notarizado por Apple, con hash SHA-256 `951abf89c6e509eec4e7bb1fa36ae2dec743a66bb1d722cae5d55fbf839ba57a`. La version es 0.4.6-beta, lo que indica que se trata de software en fase beta publica.

## Capacidades

- Generacion de mattes (mascaras alfa) de personas y objetos dentro de Nuke.
- Rotoscopia asistida por IA para flujos de trabajo de VFX y composicion.
- Integracion como herramienta dentro de Nuke en macOS con Apple Silicon.
- Ejecucion local en el equipo del usuario (no se menciona dependencia de la nube).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Rotoscopia de actores en planos de postproduccion: el operador puede generar mattes de personas directamente en Nuke, reduciendo el tiempo frente al trazado manual de mascaras fotograma a fotograma.
- Extraccion de objetos para composicion: permite aislar objetos concretos de una placa para insertarlos en otra escena o aplicarles correcciones de color.
- Limpieza y borrado de elementos: los mattes generados sirven como base para pintado digital o relleno de zonas no deseadas.
- Prototipado rapido en estudios pequenos: al ser gratuito incluso en trabajos remunerados, es adecuado para freelances y estudios con presupuesto limitado que trabajan en macOS.
- Flujos de trabajo en local por confidencialidad: al ejecutarse en el propio equipo Apple Silicon, evita enviar material sensible a servicios en la nube.
- Estandarizacion de pipelines en Nuke: al integrarse como herramienta nativa, se puede incorporar en scripts y plantillas de produccion existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Equipo macOS con Apple Silicon (requisito explicito del instalador `AppleSilicon.dmg`).
- Tamano del instalador: 4,5 GB; el espacio en disco necesario para la instalacion completa no esta detallado.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible (no se especifican modelos de GPU; el requisito es Apple Silicon).
- Compatibilidad con GPU consumer: limitada a Macs con chip Apple Silicon; no se menciona soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: instalacion del `.dmg` firmado y notarizado por Apple; no se documentan formatos alternativos como GGUF, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con alternativas de la misma categoria (herramientas de matting o rotoscopia asistida por IA), ya que no se publican parametros, benchmarks ni especificaciones del modelo subyacente. Cualquier comparacion cuantitativa seria especulativa.

## Limitaciones y advertencias

- Software en fase beta publica (version 0.4.6-beta): puede contener errores y no se garantiza estabilidad para produccion critica.
- Exclusivo para macOS con Apple Silicon: no hay soporte documentado para Windows, Linux ni Macs con Intel.
- Licencia propietaria (`matte-hatter-beta-terms`): aunque el uso es gratuito incluso en trabajos remunerados, existen terminos especificos que deben revisarse antes de integrarlo en pipelines comerciales.
- No se publican detalles sobre el modelo de IA subyacente, por lo que no es posible evaluar sesgos, riesgos de alucinacion (en el sentido de mattes incorrectos) ni limites de precision.
- No hay informacion sobre idiomas, contexto ni capacidades fuera del matting en Nuke.
- El repositorio de Hugging Face solo aloja el instalador; no contiene pesos ni codigo fuente del modelo.
- Riesgo de dependencia de un unico proveedor y de un formato de distribucion cerrado (`.dmg`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kyloe18/matte-hatter-beta
- Instrucciones de instalacion y repositorio del proyecto: https://github.com/gavdalf/matte-hatter-beta
- Terminos de licencia: https://github.com/gavdalf/matte-hatter-beta/blob/main/LICENSE.md
