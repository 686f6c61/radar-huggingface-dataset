# AXERA-TECH/c-fast-foundationstereo-axera

## Resumen

c-fast-foundationstereo-axera es un paquete de inferencia publicado por AXERA-TECH en Hugging Face que contiene un modelo de estimacion de profundidad estereo (stereo matching) optimizado para los aceleradores NPU AX650 de Axera. El repositorio incluye un peso en formato propietario `.axmodel` (generado con el compilador de Axera) y un script `infer.py` con el que se ejecuta la inferencia sobre un par de imagenes rectificadas (izquierda y derecha), obteniendo un mapa de disparidad.

El modelo parece derivarse de C-FAST / FoundationStereo, enfoques de matching estereo basados en redes neuronales, pero la model card no documenta arquitectura, parametros, dataset de entrenamiento ni metricas. El repositorio ocupa 0,6 GB y el nombre del fichero de pesos indica una resolucion de entrada de 1792x928, precision bp2 (probablemente 2 bits de pesos o un formato propietario equivalente) y destino AX650.

Su relevancia es acotada: se trata de un artefacto de despliegue para hardware Axera, no de un modelo de proposito general. Resulta util para desarrolladores que integren vision estereo en dispositivos con NPU AX650 y necesiten un binario listo para ejecutar, pero la ausencia de documentacion tecnica limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de matching estereo; detalles no documentados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (el binario `.axmodel` indica optimizacion propietaria para NPU AX650; el nombre sugiere precision bp2) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.axmodel` (formato propietario de Axera para NPU AX650) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, la composicion del dataset de entrenamiento ni el proceso de optimizacion. El nombre del fichero (`c_fast_foundationstereo_bp2_1792x928_ax650_dw_opt.axmodel`) sugiere una variante de FoundationStereo optimizada para el NPU AX650, con resolucion de trabajo 1792x928 y algun tipo de cuantizacion o compresion de pesos indicada por `bp2` y `dw`. No hay datos verificables sobre si se aplico destilacion, poda o cuantizacion posterior al entrenamiento.

El unico artefacto documentado es el script de inferencia, que acepta las imagenes izquierda y derecha y una opcion `--restore-size` para reescalar la salida al tamano original. No se detalla el pipeline de preprocesado (rectificacion, normalizacion) ni el postprocesado del mapa de disparidad.

## Capacidades

- Estimacion de disparidad estereo a partir de un par de imagenes rectificadas (izquierda y derecha).
- Inferencia sobre NPU AX650 mediante el runtime de Axera (formato `.axmodel`).
- Opcion de restaurar el tamano original de la salida (`--restore-size`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.
- No se documenta soporte de vision mas alla del matching estereo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Robotica movil con camaras estereo: el modelo genera un mapa de disparidad por par de frames, util para evitar obstaculos en robots con NPU AX650 integrado donde no cabe una GPU.
- Vehiculos autonomos de baja velocidad o AGV industriales: estimacion de profundidad en tiempo real sobre hardware embebido Axera para navegacion y deteccion de obstaculos cercanos.
- Drones con carga computacional limitada: calculo de disparidad a bordo para mantenimiento de altura y evitacion de colisiones usando el NPU AX650.
- Escaneo 3D de corto alcance: reconstruccion de nubes de puntos a partir de los mapas de disparidad para inspeccion industrial o medicion de volumenes.
- Automatizacion de almacenes: localizacion de palets y objetos en cintas transportadoras mediante vision estereo en dispositivos Axera.
- Prototipado de vision estereo en borde: validacion rapida de pipelines con el script `infer.py` antes de integrar el modelo en una aplicacion mayor.
- Investigacion en matching estereo eficiente: uso como referencia de despliegue de una variante de FoundationStereo cuantizada en NPU, aunque sin metricas publicadas para comparar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de error de disparidad (EPE, D1), latencia, throughput ni comparaciones con otros modelos.

## Requisitos de hardware

- NPU AX650 de Axera (requisito implicito por el formato `.axmodel` y el nombre del fichero).
- VRAM/RAM estimada: no disponible; el repositorio ocupa 0,6 GB, lo que da una cota superior aproximada del peso del artefacto.
- GPU recomendadas: no aplica; el binario esta compilado para NPU Axera y no se documenta ejecucion en GPU NVIDIA, AMD ni en CPU.
- No cabe en GPU consumer en el sentido habitual porque no hay pesos en safetensors ni GGUF; la ejecucion depende del runtime de Axera.
- Opciones de despliegue: runtime de Axera con el script `infer.py` incluido; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no incluye comparaciones con otros modelos estereo (por ejemplo, variantes de FoundationStereo, RAFT-Stereo o IGEV-Stereo) ni datos que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Documentacion tecnica muy escasa: no hay arquitectura, parametros, dataset ni metricas publicadas.
- Dependencia total del hardware Axera AX650 y de su runtime; el `.axmodel` no es portable a otras plataformas.
- El nombre del fichero sugiere cuantizacion agresiva (`bp2`), lo que puede degradar la precision del mapa de disparidad; no hay datos que lo confirmen o cuantifiquen.
- Resolucion de entrada fija en el nombre del fichero (1792x928); no se documenta comportamiento con otras resoluciones ni con imagenes no rectificadas.
- Riesgo de alucinacion en el sentido de disparidades incorrectas en regiones sin textura, oclusiones o cambios de iluminacion; no hay evaluacion publicada.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso, pero se recomienda revisar los terminos del runtime de Axera, que no se detallan en la model card.
- Sin garantias de mantenimiento: 110 descargas y 0 likes en el momento de la consulta; el repositorio puede no estar soportado activamente.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/c-fast-foundationstereo-axera
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
