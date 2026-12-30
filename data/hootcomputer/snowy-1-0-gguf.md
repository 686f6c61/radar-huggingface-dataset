# hootcomputer/Snowy-1.0-GGUF

## Resumen

Snowy 1.0 es un modelo vision-language de tipo mixture-of-experts (MoE) orientado a computer use: recibe una captura de pantalla, el texto de la tarea y el historial de pasos previos, y devuelve una accion JSON concreta (clic, arrastre, tecleo, atajo de teclado) sobre una rejilla de coordenadas 0-1000 independiente de la resolucion. Lo desarrolla hootcomputer y es el modelo que hay detras de Hoot, un asistente personal de escritorio que ejecuta tareas localmente sin enviar datos fuera del equipo.

El modelo tiene 35B parametros con 3B activos por token y se distribuye en este repositorio en formato GGUF cuantizado a Q4 para llama.cpp (unos 21 GB) junto con un fichero de vision de 0,9 GB. Esta disenado para funcionar en un Mac con Apple Silicon y 24 GB de memoria, con una latencia de 3 a 7 segundos por paso en un M4 Max.

Su relevancia actual radica en el enfoque "screenshot-only": opera solo con imagenes de pantalla, sin arbol de accesibilidad, sin codigo fuente de la pagina y sin un segundo modelo planificador. Esto simplifica el stack de agentes GUI y abre la puerta a ejecucion completamente local. El lanzamiento es una version temprana (early release) con benchmarks aun en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mixture-of-experts vision-language model |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 65.536 tokens (ejemplo de servidor con -c 65536) |
| Tipos de cuantizacion | Q4 GGUF (unica publicada en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero de vision separado de 0,9 GB |

## Arquitectura y entrenamiento

Snowy 1.0 emplea una arquitectura mixture-of-experts multimodal con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. La entrada consta de tres componentes: el texto de la tarea, los pasos anteriores convertidos a texto (incluido el razonamiento previo) y una unica captura de pantalla de la pantalla actual. La salida es un breve bloque de razonamiento seguido de un objeto JSON que describe la siguiente accion.

Las acciones soportadas incluyen `click`, `hover`, `drag`, `scroll`, `type`, `key` (teclas y atajos), `gesture` (Mission Control, mostrar escritorio, cambio de espacio), `zoom` (ampliar una region de la pantalla), `wait`, operaciones de memoria durante la tarea (`memory_add`, `memory_list`, `memory_update`, `memory_delete`), `ask` y `blocked`. Las coordenadas se expresan en una rejilla de 0 a 1000, de modo que se escalan a la resolucion real multiplicando por el ancho o alto y dividiendo entre 1000. Las etiquetas think se activan mediante `enable_thinking` y `preserve_thinking` en la plantilla de chat.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni la presencia de fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de acciones GUI a partir de capturas de pantalla, sin arbol de accesibilidad ni DOM.
- Razonamiento encadenado por pasos: el modelo emite un breve razonamiento antes de cada accion JSON.
- Gestion de memoria durante la tarea: alta, listado, actualizacion y borrado de notas entre pasos.
- Soporte de acciones de raton, teclado, gestos de trackpad, scroll, arrastre y zoom sobre regiones de la pantalla.
- Mecanismo de confirmacion explicita: la accion `ask` permite preguntar antes de ejecutar clics sensibles; `blocked` detiene la tarea e informa del motivo.
- Capacidad de pedir mas informacion o detenerse ante bloqueos.
- Interfaz compatible con la API de chat de OpenAI mediante llama-server, con soporte de `reasoning_content`.
- Idioma de trabajo: ingles.
- Capacidades de procesamiento multimodal image-text-to-text.

## Casos de uso

- Asistente de escritorio local: el modelo ejecuta tareas como abrir una aplicacion y redactar un texto, guiado exclusivamente por capturas de pantalla, lo que permite operar sin acceso a la red ni a la accesibilidad del sistema.
- Automatizacion de tareas repetitivas en macOS: secuencias como rellenar formularios o exportar documentos pueden ejecutarse paso a paso con el historial conservado como texto y solo la ultima captura enviada al modelo, reduciendo el coste por paso.
- Testing de interfaces graficas: lanzando el modelo contra capturas generadas de un entorno de pruebas, se pueden validar flujos de navegacion sin instrumentar la aplicacion con seleccion de elementos.
- Agentes GUI en entornos aislados: la arquitectura basada solo en pantalla facilita el despliegue en maquinas virtuales o contenedores con escritorio remoto, donde no existe un arbol de accesibilidad accesible.
- Soporte remoto con confirmacion humana: gracias a las acciones `ask` y `blocked`, el modelo puede usarse en flujos donde debe pedir permiso antes de acciones destructivas o de envio.
- Exploracion y extraccion de datos de aplicaciones de terceros: usando la accion `zoom` para leer regiones concretas de la pantalla y `memory_add` para acumular hallazgos entre pasos.
- Prototipado de agentes con llama.cpp: al exponer la API de chat compatible con OpenAI, sirve de base para pipelines propios en Python usando el bucle de `snowy.py` como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones estan en curso.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 21 GB para el GGUF Q4 mas 0,9 GB del fichero de vision; se recomienda un Mac con Apple Silicon y 24 GB de memoria unificada.
- Disco: aproximadamente 23 GB libres para los pesos y ficheros auxiliares.
- GPU recomendadas: Apple Silicon (M4 Max reportado con 3 a 7 segundos por paso y una captura por paso). No se han publicado datos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: el modelo esta pensado para Mac con memoria unificada de 24 GB; no se indica soporte probado en RTX 4090 ni tarjetas equivalentes.
- Opciones de despliegue: llama.cpp y llama-server con la API de chat de OpenAI en `http://127.0.0.1:8089/v1`, usando `-c 65536 -np 1 --jinja -ngl 999`. El repositorio incluye `snowy.py` con el bucle completo de actuacion.
- Latencia: 3 a 7 segundos por paso en M4 Max. No se especifica throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No se han identificado alternativas concretas con datos de parametros, contexto y rendimiento que permitan una comparativa rigurosa con Snowy 1.0.

## Limitaciones y advertencias

- Version early release: los benchmarks no estan publicados y el rendimiento en tareas complejas no esta verificado.
- Idioma: solo ingles; no se garantiza comportamiento en castellano.
- Solo capturas de pantalla: el modelo no usa arbol de accesibilidad ni DOM, por lo que los errores de lectura visual pueden propagarse en cadenas largas de pasos.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la generacion de coordenadas sobre pantallas con densidad de elementos alta.
- Contexto: el ejemplo de servidor usa 65.536 tokens; tareas muy largas con muchas capturas pueden superar la ventana si no se gestiona el historial.
- Restricciones de sistema: requiere macOS con permiso de grabacion de pantalla y control del equipo; el flujo de ejecucion mostrado esta orientado a Apple Silicon.
- Seguridad: aunque el modelo tiene `ask` y `blocked` y no escribe en campos de contrasena, la ejecucion de acciones reales sobre el escritorio exige supervision; la licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de cumplimiento ni auditoria de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hootcomputer/Snowy-1.0-GGUF
- Hoot (producto): https://hoot.computer
- Script de ejecucion: https://huggingface.co/hootcomputer/Snowy-1.0-GGUF/resolve/main/snowy.py
- Repositorio/recursos de llama.cpp: https://github.com/ggerganov/llama.cpp
- No se encontraron papers ni demos adicionales en la informacion disponible.
