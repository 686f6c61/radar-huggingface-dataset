# iamonyx/file-gpu

## Resumen

`iamonyx/file-gpu` no es un modelo de inteligencia artificial, sino un repositorio de utilidades y documentación que describe la cola de trabajos GPU de un taller local. El autor, iamonyx, publica en este espacio el script `relever-file-gpu.py`, una herramienta de solo lectura que consulta por SSH el estado de una cola de generación ("fiches" JSON con identificador, prioridad, marca temporal y puntero al paquete del trabajo) y la VRAM ocupada en una única máquina equipada con una RTX 5070 de 12 GB.

El problema que aborda es la gestión serializada de cargas pesadas (renderizado de motor, generación de imágenes, pruebas de modelos) para evitar que dos procesos compitan por la GPU. El motor solo arranca un trabajo si la VRAM ocupada es inferior a 6 000 MiB y queda margen de disco en el sistema (objetivo de 100 GB libres, suelo de 80 GB). La herramienta releva además la cola interna de ComfyUI mediante la API local `/queue`, el uso de disco y los trabajos completados o fallidos en las últimas 24 horas.

Es relevante para desarrolladores que operan estaciones de trabajo con una sola GPU y necesitan observabilidad de una cola de inferencia o render sin introducir un orquestador externo. El repositorio está etiquetado con idioma `fr` y licencia MIT, y no contiene pesos, arquitectura de red neuronal ni pipeline de inferencia: no es evaluable como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de utilidades y documentación, no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `fr` (documentación y textos del repositorio; etiqueta declarada en la model card) |
| Licencia | MIT (código y documentación; el personaje Onyx queda excluido) |
| Formato de pesos | No disponible (el repositorio contiene un script Python `relever-file-gpu.py` y documentación Markdown, incluido `OUTIL-FILE-GPU-V1.md`) |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal en este repositorio. La "arquitectura" del sistema descrito es una cola de tareas basada en ficheros: cada generación se representa como una ficha JSON en directorios de estado (en espera, en curso, hechos, fallos), y un motor las ejecuta de una en una según prioridad, comprobando umbrales de VRAM y disco antes de cada arranque.

El relevo de estado (`relever-file-gpu.py`) opera en modo solo lectura vía SSH: enumera fichas pendientes y activas, lista completadas y fallidas de las últimas 24 horas, consulta `nvidia-smi` para VRAM y proceso propietario, interroga la API `/queue` de ComfyUI y comprueba el espacio libre del disco del sistema. La configuración (host, usuario, rutas) se edita en la cabecera del script. La recogida en Windows se realiza mediante un script PowerShell compacto enviado con `-EncodedCommand`; la documentación del repositorio señala dos trampas verificadas de ese método: el paso por entrada estándar y el límite de aproximadamente 8 191 caracteres de la línea de comandos SSH en Windows.

Los procesos largos se lanzan a través de tareas programadas del sistema, no de sesiones interactivas, para que no mueran al cerrarse la conexión. El relevo se archiva por día con una sección por lectura y genera un resumen de pocas líneas que alimenta el "informe de la mañana" del taller.

## Capacidades

- Lectura de estado de una cola de trabajos GPU basada en fichas JSON: pendientes (identificador, prioridad, antigüedad), en curso, completados y fallidos en las últimas 24 horas.
- Consulta de VRAM usada y total, e identificación del proceso que la ocupa mediante `nvidia-smi`.
- Consulta de la cola interna de ComfyUI a través de la API local `/queue`.
- Comprobación de espacio libre en el disco del sistema, con umbrales configurables (objetivo 100 GB, mínimo 80 GB).
- Archivado diario del relevo en un directorio de estado e impresión de un resumen breve.
- Operación no destructiva: el script no interactúa con el motor ni modifica la cola.
- Compatibilidad con máquinas gestionadas vía SSH, con ejecución remota de PowerShell desde Linux mediante `-EncodedCommand`.
- No ofrece generación de texto, código, razonamiento, visión, tool calling, agentes ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Observabilidad de un taller de generación con GPU única: el script se ejecuta por cron al final de la jornada y, a primera hora, imprime el estado de la cola y las fichas fallidas, permitiendo decidir qué relanzar sin abrir sesiones interactivas.
- Planificación de trabajos en una RTX 5070 de 12 GB: la comprobación de VRAM ocupada inferior a 6 000 MiB antes de arrancar permite encadenar renderizados e inferencias sin desbordar la memoria de la tarjeta.
- Integración con ComfyUI: el interrogatorio de `/queue` permite monitorizar los trabajos internos del servidor local de ComfyUI junto con las fichas propias, detectando atascos en la cola interna.
- Control de espacio en disco en un nodo de generación: la verificación de 100 GB libres objetivo y 80 GB mínimo evita que un lote de renders o imágenes de referencia llene el disco del sistema y tumbe el motor.
- Supervisión remota desde otra máquina: el relevo por SSH se lanza desde un cliente Linux o macOS contra un nodo Windows, sin instalar agentes adicionales en el nodo.
- Trazabilidad de fallos: las fichas fallidas conservan su registro y permanecen clasificadas en el directorio de estado, lo que permite analizar patrones de error por paquete de trabajo en una ventana de 24 horas.
- Automatización de tareas programadas de Windows: los procesos largos se ejecutan como tareas planificadas invocando PowerShell con `-EncodedCommand`, sobreviviendo a la desconexión de la sesión SSH.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no requiere GPU para ejecutarse: `relever-file-gpu.py` solo necesita Python 3 y acceso SSH al nodo gestionado.
- El nodo descrito en la documentación dispone de una RTX 5070 con 12 GB de VRAM; la regla de arranque exige menos de 6 000 MiB de VRAM ocupada antes de lanzar un trabajo.
- Se recomienda que el disco del sistema mantenga al menos 100 GB libres, con un suelo operativo de 80 GB para permitir arranques.
- Herramientas implicadas en el nodo: `nvidia-smi`, un servidor local de ComfyUI con la API `/queue` accesible, y tareas programadas del sistema para procesos largos.
- En el lado Windows, la línea de comandos de PowerShell enviada por SSH está limitada a unos 8 191 caracteres, por lo que el script embebido debe ser compacto y enviarse codificado en base64 con `-EncodedCommand`.
- Latencia y rendimiento: no disponible.

## Comparativa con modelos similares

No disponible: se trata de una utilidad de visibilidad de cola de trabajos y no de un modelo. Como referencias conceptuales del mismo cometido cabría citar gestores de cola para GPU como SLURM, Redis Queue o los mecanismos de cola de ComfyUI, aunque no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de visión: no puede usarse como base para inferencia, fine-tuning ni despliegue generativo.
- La recogida por SSH depende de un script PowerShell embebido, sujeto al paso por entrada estándar y al límite de unos 8 191 caracteres de la línea de comandos SSH en Windows.
- La configuración (host, usuario, rutas) está en la cabecera del script con ejemplos genéricos: debe adaptarse antes de usar y, si se versiona, conviene revisar que no se filtren credenciales.
- La licencia MIT cubre código y documentación, pero excluye el personaje Onyx, que sigue siendo propiedad del taller: cualquier reutilización del repositorio debe respetar esa excepción.
- El repositorio no incluye datos de rendimiento, fiabilidad, latencia ni pruebas automatizadas: la madurez de la herramienta debe verificarse directamente sobre la máquina objetivo.
- Las métricas de popularidad del espacio en Hugging Face son nulas (0 descargas, 0 likes en la fecha de creación de esta ficha), lo que sugiere un uso puramente interno sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/iamonyx/file-gpu
- Documentación de la herramienta citada en la model card: `OUTIL-FILE-GPU-V1.md` (incluida en el propio repositorio)
- Licencia: `LICENCE.md` (incluida en el propio repositorio)
- Script: `relever-file-gpu.py` (incluido en el propio repositorio)
