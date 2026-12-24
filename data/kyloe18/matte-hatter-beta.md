# Kyloe18/matte-hatter-beta

## Resumen
Matte Hatter es una herramienta de rotoscopia y generacion de mattes mediante IA pensada para su uso dentro de Nuke, el software de composicion de referencia en la industria VFX. La desarrolla Gavin Whittaker, y se distribuye como instalador firmado y notarizado por Apple para equipos Apple Silicon (macOS). Su funcion es automatizar la separacion de personas y objetos en secuencias de video, una tarea tradicionalmente manual y muy costosa en producciones audiovisuales.

El repositorio de Hugging Face actua como alojamiento del instalador, no como distribucion de pesos abiertos: el paquete `Matte-Hatter-0.4.10-beta-AppleSilicon.dmg` ocupa 4,4 GB sobre un repositorio de 8,9 GB. Se trata de una version beta publica (v0.4.10), gratuita para uso personal y de pruebas, con uso comercial sujeto a acuerdo previo. No se detalla ni la arquitectura interna del modelo, ni el numero de parametros, ni la longitud de contexto, ni los datos de entrenamiento.

Su relevancia en el momento actual radica en que lleva la segmentacion por IA directamente al entorno de trabajo de composicion (Nuke), en lugar de obligar a exportar a herramientas externas, y en que se distribuye como aplicacion nativa de macOS para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es de procesamiento de imagen) |
| Licencia | matte-hatter-beta-terms (licencia personalizada, `other`) |
| Formato de pesos | no disponible (se distribuye como instalador `.dmg` de 4,4 GB) |

Otros datos del repositorio: ID `Kyloe18/matte-hatter-beta`, autor Kyloe18, tamano del repo 8,9 GB, creacion 2026-12-03, ultima actualizacion 2026-12-20, 0 descargas y 0 likes en el momento de la consulta. Etiquetas: `nuke`, `vfx`, `matting`, `rotoscoping`, `macos`.

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo, el numero de parametros, el volumen o composicion de los datos de entrenamiento ni el proceso de ajuste (RLHF/DPO u otros). La unica informacion tecnica disponible es de empaquetado: instalador `Matte-Hatter-0.4.10-beta-AppleSilicon.dmg` de 4,4 GB, firmado y notarizado por Apple, con SHA-256 `f40816b65dc52ccedfb631a90e83b7952b95e551e1c3d222a54853257e55b1f2`.

## Capacidades
- Generacion de mattes de personas y objetos a partir de video, orientada a rotoscopia en produccion VFX.
- Integracion directa como flujo de trabajo dentro de Nuke (nodularia o plugin, segun indican las instrucciones de instalacion del repositorio de GitHub).
- Ejecucion local en equipos Apple Silicon con macOS, sin depende de servicios en la nube segun la informacion disponible.
- No se confirman capacidades de generacion de texto, codigo, razonamiento, tool calling, agentes, vision generica ni audio.
- Capacidades multilingues: no disponible (producto de imagen, no de texto).

## Casos de uso
- Rotoscopia de personajes en planos de accion: el operador puede aplicar mattes automaticos sobre secuencias donde el contorno del sujeto cambia rapidamente, reduciendo el trabajo de keyframe manual en Nuke.
- Limpieza de fondos para composicion: generacion de mattes de objetos concretos para aislar elementos y aplicar correcciones de color, blur o reemplazo de fondo.
- Aislamiento de utileria y elementos de escena: separar objetos del entorno para tratamientos especificos dentro del arbol de composicion de Nuke.
- Pruebas de concepto y prevision en produccion independiente: estudios pequenos pueden validar planos complejos en macOS sin licencias adicionales, ya que el uso personal y de pruebas es gratuito.
- Evaluacion en flujos de trabajo Apple Silicon: equipos que ya trabajan en macOS pueden probar la herramienta en local antes de decidir si adoptan un acuerdo comercial durante la beta.
- Generacion de mascaras para tareas de seguimiento y estabilizacion: los mattes pueden servir como entrada para herramientas de tracking en el mismo entorno de composicion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Sistema operativo: macOS sobre Apple Silicon exclusivamente, segun el nombre del instalador (`Matte-Hatter-0.4.10-beta-AppleSilicon.dmg`).
- GPU: no se indica modelo minimo; al ser Apple Silicon, la inferencia se ejecutaria sobre GPU integrada de los chips M de Apple, pero las cifras concretas no estan disponibles.
- VRAM y memoria unificada necesarias: no disponible.
- Compatibilidad con GPU consumer NVIDIA o AMD: no disponible (el instalador es unicamente para Apple Silicon).
- Opciones de despliegue: instalador `.dmg` firmado y notarizado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se proporcionan modelos comparables en la informacion disponible. Como referencia de categoria, la tarea corresponde a herramientas de matting y rotoscopia asistida por IA integradas en software de composicion, pero no hay datos de rendimiento ni de arquitectura de Matte Hatter que permitan una comparacion cuantitativa.

## Limitaciones y advertencias
- Es una version beta publica (0.4.10); cabe esperar cambios de comportamiento y de interfaz entre versiones.
- Licencia personalizada: uso personal y de pruebas gratuito, pero el uso comercial requiere acuerdo previo durante la beta. Verificar los terminos en el enlace de licencia antes de integrarlo en produccion.
- Exclusivo para macOS en Apple Silicon; no hay version para Windows, Linux ni Intel.
- No se publican datos de arquitectura, entrenamiento ni evaluacion, por lo que no es posible auditar el modelo ni estimar su precision en casos dificiles.
- Al ser una herramienta de segmentacion, los errores se manifiestan como mattes imperfectos (bordes, oclusiones, movimiento rapido); no hay informacion sobre su tasa de fallo.
- No se indican sesgos conocidos, pero cualquier modelo de vision puede degradarse con iluminacion extrema, ropa o fondos similares al sujeto, o con objetos parcialmente ocluidos.
- El repositorio de Hugging Face aloja el instalador, no pesos abiertos; la descarga implica ejecutar un binario firmado, por lo que conviene verificar el SHA-256 publicado.

## Enlaces
- Hugging Face: https://huggingface.co/Kyloe18/matte-hatter-beta
- Instrucciones de instalacion y repositorio: https://github.com/gavdalf/matte-hatter-beta
- Notas de version: https://github.com/gavdalf/matte-hatter-beta/blob/main/RELEASE-NOTES.md
- Licencia: https://github.com/gavdalf/matte-hatter-beta/blob/main/LICENSE.md
