# lomasta/Sammie-Roto-Panda

## Resumen

Sammie-Roto-Panda es un fork del proyecto Sammie-Roto 2 (original de Zarxrax) mantenido por lomasta, distribuido en el repositorio de Hugging Face `lomasta/Sammie-Roto-Panda`. No se trata de un modelo de lenguaje ni de una red neuronal con pesos publicados en el propio repositorio, sino de un conjunto de paquetes portables listos para ejecutar de una aplicacion de escritorio para rotoscopia, matting y segmentacion de video, que integra el rastreo de SAM2/SAM3 junto con multiples modelos de matting de terceros.

El repositorio ocupa 5,8 GB y contiene los paquetes binarios para Linux x86_64, Windows 10/11 x64 y macOS Apple Silicon, cada uno con su propio entorno Python y todas las dependencias preinstaladas. Los pesos de los modelos no se incluyen: la aplicacion los descarga bajo demanda desde su fuente oficial la primera vez que se usan, previa confirmacion del usuario, de modo que se aplican las licencias y condiciones de acceso de cada modelo (SAM3 y LTX Alpha estan restringidos en Hugging Face y requieren solicitar acceso e iniciar sesion con `hf auth login`).

La relevancia actual del proyecto radica en que empaqueta un flujo de trabajo completo de produccion audiovisual (rotoscopia y extraccion de alfa en video) en formato portable sin instalacion, con soporte para modelos recientes de matting como BiRefNet, RVM, MODNet y RMBG-1.4, gestion de color OpenColorIO para EXR y DPX, y la version 2.3.3+panda.4.0 que anade LTX-2 v1.6.3 con opcion de calidad Full.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (aplicacion de escritorio que orquesta modelos de segmentacion y matting de terceros: SAM2/SAM3, BiRefNet, RVM, MODNet, RMBG-1.4, LTX-2) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | GPL-3.0 (la aplicacion y el fork); cada modelo descargado mantiene su propia licencia |
| Formato de pesos | No incluidos en el repositorio; los modelos se descargan desde su fuente oficial en tiempo de ejecucion |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor, sino de una aplicacion de escritorio que actua como orquestador de multiples modelos de vision por computador para video. El pipeline combina el rastreo de objetos de SAM2/SAM3 con una bateria de modelos de matting (BiRefNet, RVM, MODNet, RMBG-1.4 y otros) para generar mates alfa y rotoscopias sobre secuencias de video.

Los paquetes portables incluyen la aplicacion y su propio interprete de Python con todas las dependencias instaladas, de modo que no requieren instalacion adicional. La version 2.3.3+panda.4.0 incorpora gestion de color OpenColorIO para formatos EXR y DPX, agrupacion de modelos por licencia en la interfaz, LTX-2 v1.6.3 con opcion de calidad Full y configuracion de rutas de modelos mediante `model_paths.yaml` (util para discos externos o recursos compartidos entre varias maquinas, incluidas las offline). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, tecnicas de alineacion o innovaciones algoritmicas propias del fork.

## Capacidades

- Rotoscopia y matting de video: extraccion de mates alfa sobre secuencias mediante modelos de matting especializados (BiRefNet, RVM, MODNet, RMBG-1.4).
- Segmentacion y rastreo de objetos en video mediante SAM2 y SAM3.
- Gestion de color profesional con OpenColorIO para EXR y DPX.
- Descarga automatica de modelos bajo demanda desde su fuente oficial, con confirmacion previa del usuario.
- Agrupacion de modelos por licencia en la interfaz para facilitar la eleccion segun el uso previsto (comercial o no).
- Configuracion de rutas de modelos mediante `model_paths.yaml` para discos externos o recursos compartidos.
- Integracion de LTX-2 v1.6.3 con opcion de calidad Full.
- Verificacion de integridad mediante ficheros `SHA256SUMS` por paquete y `SHA256SUMS.txt` para los archivos comprimidos.
- No se dispone de informacion sobre capacidades de generacion de texto, razonamiento, codigo, tool calling o agentes, por tratarse de una aplicacion de vision para video.

## Casos de uso

- Rotoscopia en produccion audiovisual: la aplicacion permite generar mates alfa sobre secuencias de video combinando SAM2/SAM3 para el rastreo con modelos de matting como BiRefNet o RVM, reduciendo el trabajo manual de recorte fotograma a fotograma en composicion VFX.
- Extraccion de alfa en pipelines con EXR y DPX: la gestion de color OpenColorIO de la version 2.3.3+panda.4.0 permite trabajar con formatos de cine lineal y mantener la consistencia cromatica en flujos de postproduccion profesional.
- Segmentacion de objetos en video para analisis: el rastreo con SAM2/SAM3 permite aislar objetos concretos a lo largo de una secuencia, util en tareas de conteo, seguimiento o anotacion de datasets de vision.
- Despliegue en estaciones de trabajo sin instalacion: los paquetes portables incluyen Python y todas las dependencias, por lo que se pueden ejecutar directamente en Linux, Windows o macOS sin configurar entornos, lo que simplifica el reparto entre equipos de produccion.
- Entornos con recursos compartidos u offline: `model_paths.yaml` permite apuntar a un almacen de modelos en un disco externo o en un recurso de red compartido por varias maquinas, incluidas las que no tienen conexion a internet, siempre que los modelos se hayan descargado previamente.
- Seleccion de modelos segun licencia: la agrupacion por licencia en la interfaz y la documentacion del README de GitHub sobre que modelos permiten uso comercial facilitan elegir combinaciones compatibles con proyectos comerciales o con requisitos de licencia estrictos.
- Prototipado rapido de flujos de matting: al incluir varios modelos de matting (BiRefNet, RVM, MODNet, RMBG-1.4) en un mismo entorno, se pueden comparar resultados sobre el mismo material sin montar pipelines independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Linux x86_64: GPU NVIDIA con driver 580 o superior (CUDA 13).
- Windows 10/11 x64: GPU NVIDIA con driver 580 o superior (CUDA 13).
- macOS: Apple Silicon con macOS 13 o superior; se recomiendan 64 GB o mas de memoria para LTX Alpha.
- No se dispone de estimaciones de VRAM por modelo ni de latencia o throughput.
- No se dispone de informacion sobre si la aplicacion cabe en GPU de consumo concretas (RTX 4090, etc.).
- Opciones de despliegue: paquetes portables autoextraibles con scripts de arranque (`start_sammie_portable.sh` en Linux, `run_sammie.bat` en Windows, `run_sammie.command` en macOS); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de aplicacion.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Portabilidad | Modelos incluidos | Notas |
|---|---|---|---|---|---|
| Sammie-Roto-Panda (este) | Aplicacion de rotoscopia y matting | GPL-3.0 | Paquetes portables Linux/Windows/macOS | No incluidos; descarga bajo demanda | Fork de Sammie-Roto 2 con OpenColorIO, LTX-2 v1.6.3 y nuevos modelos de matting |
| Sammie-Roto 2 (Zarxrax) | Aplicacion de rotoscopia y matting | No disponible en la informacion | No disponible | No disponible | Proyecto original del que deriva este fork |
| SAM2 / SAM3 (Meta) | Modelos de segmentacion y rastreo | No disponible en la informacion (SAM3 con acceso restringido en Hugging Face) | N/A | Pesos del modelo | Se integran dentro de Sammie-Roto-Panda como motor de rastreo |
| BiRefNet, RVM, MODNet, RMBG-1.4 | Modelos de matting | Cada uno con su propia licencia | N/A | Pesos del modelo | Se integran dentro de Sammie-Roto-Panda como motores de matting |

No se dispone de informacion suficiente para comparar metricas de rendimiento con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelos: la aplicacion los descarga desde su fuente oficial, por lo que el uso esta sujeto a las licencias y condiciones de acceso de cada modelo por separado.
- SAM3 y LTX Alpha estan restringidos en Hugging Face: es necesario solicitar acceso en sus paginas e iniciar sesion con `hf auth login` antes de poder usarlos.
- La licencia GPL-3.0 de la aplicacion y del fork impone obligaciones de copyleft si se redistribuye o modifica el software; los paquetes incluyen dependencias Python de terceros bajo sus propias licencias.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion ni limitaciones de idioma, al no ser un modelo de lenguaje.
- Los requisitos de hardware son estrictos en el caso de NVIDIA (driver 580+ y CUDA 13) y en macOS para LTX Alpha (64 GB+ de memoria), lo que puede excluir equipos mas antiguos.
- No se dispone de informacion sobre latencia, throughput ni calidad de los resultados de matting en distintos tipos de material.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia publica de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lomasta/Sammie-Roto-Panda
- Repositorio GitHub del fork: https://github.com/lukaszomasta/Sammie-Roto-Panda
- Notas de la version sobre uso comercial de modelos: https://github.com/lukaszomasta/Sammie-Roto-Panda#which-models-allow-commercial-use
- Release v2.3.3-panda.4.0: https://github.com/lukaszomasta/Sammie-Roto-Panda/releases/tag/v2.3.3-panda.4.0
- Proyecto original Sammie-Roto 2: https://github.com/Zarxrax/Sammie-Roto-2
