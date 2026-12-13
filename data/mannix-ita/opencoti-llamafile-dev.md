# ManniX-ITA/opencoti-llamafile-dev

## Resumen

opencoti-llamafile-dev es un repositorio de compilaciones de desarrollo del motor opencoti-llamafile, mantenido por el usuario ManniX-ITA. No se trata de un modelo de lenguaje, sino de binarios ejecutables del motor de inferencia basado en llamafile y llama.cpp, publicados para que proyectos downstream (como xollama) puedan integrar y probar funcionalidad que aun no ha llegado a una version estable. El repositorio alberga snapshots de desarrollo, no releases.

La relevancia de este repositorio es logistica: permite a integradores acceder a builds con antelacion a su publicacion oficial. Cada snapshot incluye un binario anfitrion en formato cosmocc APE (ejecutable en Linux x86_64/aarch64, macOS y Windows como .exe), una biblioteca CUDA cargable (ggml-cuda.so), un archivo BUILD_INFO.md con el commit de origen y las comprobaciones superadas, y un archivo SHA256SUMS. El repositorio de releases estables y respaldadas es ManniX-ITA/opencoti-llamafile.

El tamano del repositorio es de 64,0 GB, coherente con la acumulacion de binarios y bibliotecas CUDA de multiples snapshots. La licencia declarada es Apache 2.0. No se dispone de informacion sobre arquitectura de modelo, parametros, contexto ni idiomas, ya que el contenido publicado son artefactos de motor y no pesos de un modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de binarios del motor llamafile/llama.cpp, no de pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; artefactos: binario cosmocc APE, biblioteca CUDA `ggml-cuda.so`, `BUILD_INFO.md`, `SHA256SUMS` |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: este repositorio no contiene un modelo entrenado ni datos de entrenamiento. Contiene compilaciones del motor opencoti-llamafile, derivado de llamafile y llama.cpp, empaquetadas como ejecutables APE con cosmocc. Cada build se identifica con una cadena de version que arrastra la etiqueta de la release anterior (por ejemplo, `opencoti-0.10.5-c7-<YYMMDDHHMM><NNN>`), lo que constituye el identificador del build de desarrollo y no una afirmacion de que equivalga a esa release.

La estructura del repositorio incluye un archivo de pin (`pin/llamafile-binary.txt`) con directivas de repositorio, revision y etiqueta, mas una fila por artefacto con su SHA256, y un directorio por snapshot (`builds/<build-id>/`). Las compilaciones han superado unicamente las comprobaciones listadas en su BUILD_INFO.md. No se documenta en la informacion disponible ningun proceso de entrenamiento, ajuste fino o alineacion.

## Capacidades

- Distribucion de binarios de motor de inferencia en formato APE multiplataforma: Linux x86_64, Linux aarch64, macOS y Windows (como .exe).
- Carga opcional de aceleracion CUDA mediante la biblioteca `ggml-cuda.so`, que se coloca junto al binario; el directorio del ejecutable tiene prioridad en la busqueda.
- Verificacion de integridad mediante SHA256 por artefacto y archivo SHA256SUMS.
- Fijacion por revision de commit y SHA256 para builds que deban permanecer inmutables.
- Integracion en proyectos downstream (mencion explicita de xollama) para pruebas de funcionalidad no publicada.
- No se documentan capacidades de generacion, razonamiento, codigo, vision, tool calling, agentes ni multilingues, porque el repositorio no contiene pesos de modelo.

## Casos de uso

- Pruebas de integracion downstream: un proyecto como xollama puede fijar un build de desarrollo por revision y SHA256 y validar su cadena de integracion antes de que exista una release estable.
- Validacion de parches del motor: equipos que contribuyen a la cadena de parches de opencoti pueden comprobar una serie de cambios concreta contra sus propios casos de prueba.
- Verificacion de aceleracion CUDA: colocar `ggml-cuda.so` junto al binario y ejecutar la bateria de pruebas para confirmar que la iteracion CUDA funciona en el entorno objetivo, teniendo en cuenta que una iteracion solo CUDA no genera un identificador de build nuevo.
- Reproducibilidad de incidencias: al reportar un fallo con el identificador de build y el SHA256 de la DSO, el mantenedor puede reconstruir exactamente el artefacto afectado.
- Despliegue en entornos heterogeneos: el mismo binario APE sirve para estaciones Linux, macOS y Windows, lo que simplifica la matriz de pruebas de un equipo.
- Empaquetado y distribucion interna: el formato de pin permite a un cliente de descarga (el usado por opencoti) resolver y verificar artefactos de desarrollo de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo que se cargue con el motor, no del binario en si.
- GPU recomendadas: no disponible en la informacion proporcionada; se documenta soporte CUDA mediante `ggml-cuda.so` sin lista de GPU validadas.
- Compatibilidad con GPU de consumo: no disponible.
- Plataformas de ejecucion: Linux x86_64, Linux aarch64, macOS y Windows (binario APE); aceleracion CUDA opcional.
- Opciones de despliegue: el propio binario opencoti-llamafile como ejecutable autonomo; no se detallan integraciones con vLLM, TGI u otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo de artefacto | Licencia | Estabilidad | Notas |
|---|---|---|---|---|
| ManniX-ITA/opencoti-llamafile-dev (este repositorio) | Binarios de motor (APE + DSO CUDA) | Apache 2.0 | Snapshots de desarrollo, solo pruebas de integracion | Actualizacion solo bajo peticion; puede reemplazarse o eliminarse |
| ManniX-ITA/opencoti-llamafile | Binarios de motor | Apache 2.0 | Releases estables, fijadas y con respaldo | Repositorio recomendado para uso productivo |
| llamafile (upstream) | Binarios de motor APE | no disponible en la informacion | Releases upstream | Base sobre la que se construye opencoti |
| llama.cpp (upstream) | Codigo y binarios de motor | no disponible en la informacion | Releases upstream | Motor subyacente |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Estos artefactos no son releases: pueden reemplazarse o eliminarse sin aviso y no existe cadencia de actualizacion.
- Deben fijarse por revision de commit y SHA256, nunca solo por la rama `main`, si se necesita estabilidad.
- La cadena de version arrastra la etiqueta de la release anterior; no debe interpretarse como equivalencia con esa release.
- Las comprobaciones superadas son unicamente las listadas en BUILD_INFO.md; no hay garantia adicional de calidad.
- Un bug debe reportarse con el identificador de build y el SHA256 de la DSO, ya que una iteracion solo CUDA no genera un identificador nuevo.
- Uso previsto: pruebas de integracion; no se recomienda para produccion.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma porque el repositorio no contiene un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial del codigo, pero el estado de desarrollo desaconseja su uso en produccion.

## Enlaces

- Repositorio de desarrollo: https://huggingface.co/ManniX-ITA/opencoti-llamafile-dev
- Repositorio de releases estables: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Patron de descarga de artefactos: `https://huggingface.co/ManniX-ITA/opencoti-llamafile-dev/resolve/<rev>/<hf-path>`
