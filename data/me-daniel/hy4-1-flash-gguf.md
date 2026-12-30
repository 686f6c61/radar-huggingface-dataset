# Me-Daniel/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash es un modelo multimodal de tipo mixto de expertos (MoE) desarrollado por Tencent, con 218.938.353.741 parámetros totales y aproximadamente 12.000 millones activos por token. Está orientado a tareas de productividad cotidiana: documentos, presentaciones, hojas de cálculo, páginas web, código y uso de herramientas como agente, con comprensión conjunta de texto e imágenes. El modelo razona antes de responder, aunque permite desactivar ese modo de razonamiento para obtener respuestas rápidas.

La versión aquí descrita es una cuantización GGUF publicada por el usuario Me-Daniel, pensada para ejecutarse en equipos con 64 GB de memoria o más, mediante llama.cpp. La relevancia de esta publicación radica en que reduce un modelo de 220B a ficheros de entre 49 GB y 86 GB que caben en Macs y PC de consumo, manteniendo puntuaciones de evaluación muy cercanas a la versión de 8 bits (166 GB), con una reducción de tamaño inferior a un tercio.

El autor declara cinco variantes (`49G`, `51G`, `64.5G`, `72G` y `86G`) con una tabla de memoria calculada a partir de mediciones reales en tarjetas NVIDIA bajo Linux. La descarga incluye una tabla de consulta de 36 GB (denominada Engram) que permanece en el SSD, por lo que el tamaño descargado es mayor que el que se carga en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) sobre transformer, con tabla de conocimiento Engram; modelo base tencent/Hy4.1-flash |
| Parametros totales | 218.938.353.741 |
| Parametros activos | Aproximadamente 12.000 millones por token |
| Longitud de contexto | Hasta 128K (probado por el autor); 64K en configuraciones recomendadas |
| Tipos de cuantizacion | GGUF con cuantizaciones de tipo "imatrix"; cinco variantes de tamaño (`49G`, `51G`, `64.5G`, `72G`, `86G`) correspondientes a un peso efectivo de 49 a 86 GB |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | tencent-hy-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos: aunque el total de parámetros ronda los 219.000 millones, solo se activan unos 12.000 millones por token, lo que permite ejecutarlo con una parte de los pesos residente en memoria RAM convencional y otra en GPU. La model card menciona una "tabla de conocimiento" denominada Engram que ocupa 36 GB en SSD y que llama.cpp lee de forma automática, lo que apunta a un mecanismo de memoria externa asociado al modelo. La cuantización se ha realizado con el método imatrix, que calibra los errores de cuantización a partir de estadísticas de activación.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base original. Sí se documenta que el modelo incorpora una interfaz de razonamiento configurable: la plantilla de chat admite un parámetro de esfuerzo de razonamiento (valor `no_think`) que desactiva la fase de reflexión para priorizar latencia. La variante GGUF conserva ambas modalidades y soporta directivas de este tipo mediante `--chat-template-kwargs`.

## Capacidades

- Generación de texto y razonamiento paso a paso con fase de pensamiento configurable (activada o desactivada).
- Comprensión de texto e imágenes (pipeline `image-text-to-text`), útil para leer documentos, diapositivas y capturas.
- Uso de herramientas y llamadas a funciones (tool calling), con pruebas realizadas por el autor sobre llamadas individuales.
- Razonamiento matemático: la model card reporta 96,5 % de acierto en tareas de matemáticas con razonamiento activado (variante `49G`) frente a 97,0 % de la versión de 8 bits.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de operar como agente en tareas de varios pasos (el autor advierte que solo ha probado llamadas a herramienta simples, no ejecuciones largas de agente).
- Procesamiento de documentos, presentaciones, hojas de cálculo, páginas web y código como contexto de entrada.

## Casos de uso

- Automatización documental: el modelo puede extraer y resumir información de PDF, slides y hojas de cálculo en una única pasada multimodal, apoyándose en su ventana de 64K o 128K para documentos extensos.
- Asistencia sobre código y páginas web: integrado en un asistente local, permite analizar fragmentos de código o DOM y responder preguntas técnicas sin enviar datos a la nube, gracias a la ejecución íntegra en llama.cpp.
- Agente con llamadas a herramienta: mediante tool calling y la plantilla Jinja de llama-server (`--jinja`), se puede exponer un endpoint compatible con aplicaciones que orquestan funciones (calendario, correo, consultas a bases de datos).
- Razonamiento matemático y cuantitativo: con la fase de pensamiento activada, alcanza puntuaciones cercanas a la versión 8 bits (96,5 % frente a 97,0 %), lo que lo hace apto para resolver problemas de cálculo o validaciones financieras.
- Despliegue offline en Mac o estaciones con DGX Spark: las variantes `49G`, `51G` o `72G` caben en 64-96 GB de memoria, permitiendo asistencia local sin conexión para tareas del día a día.
- Servidores con GPU de 24 GB y RAM de servidor: la variante `51G` rinde entre 12 y 17 tokens/s en una RTX 3090 con el resto en RAM, suficiente para automatizaciones internas que no requieren interactividad extrema.
- Uso sin imágenes para reducir consumo: el flag `--no-mmproj` desactiva el lector de imágenes y libera hasta 1,4 GB en pruebas con GPU NVIDIA, útil cuando solo se procesa texto.

## Benchmarks y rendimiento

| Tarea | `49G` (GGUF) | 8 bits (166 GB) |
|---|---:|---:|
| Matemáticas con razonamiento | 96,5 % | 97,0 % |
| Llamadas a herramienta con razonamiento | 82,0 % | 85,0 % |
| Instrucciones sin razonamiento | 82,0 % | 83,5 % |

Las cifras provienen de la model card y se expresan sobre 200 tareas resueltas; el propio autor advierte que diferencias de hasta unos 5 puntos pueden deberse al azar.

## Requisitos de hardware

- Memoria estimada con contexto de 64K e imágenes activadas: `49G` requiere ~53 GB, `51G` ~55 GB, `64.5G` ~68 GB, `72G` ~75 GB y `86G` ~90 GB (suma de GPU + RAM).
- Mac de 64 GB con macOS 26 (55,7 GB asignados a la GPU): `49G` encaja con margen ajustado; en versiones anteriores de macOS (51,5 GB) es necesario ejecutar `sudo sysctl iogpu.wired_limit_mb=54272`.
- DGX Spark de 64 GB: `49G` en configuración ajustada; si no arranca, bajar a `-c 32768 --no-mmproj` (~51 GB).
- GPU de 24 GB con 48 GB de RAM: variante `51G` (descarga 88 GB).
- GPU de 16 GB con 64 GB de RAM: variante `64.5G` (descarga 102 GB).
- GPU de 24 GB con 64 GB de RAM o Mac de 96 GB: variante `72G` (descarga 109 GB).
- Mac o DGX Spark de 128 GB: variante `86G` (descarga 124 GB).
- Rendimiento medido en RTX 3090 (24 GB) con CPU de 8 canales: 193 tokens/s en lectura, 383 tokens/s con `-b 2048 -ub 2048`, y 16-17 tokens/s en escritura con 16 hilos y 62 GB de RAM.
- Despliegue: llama.cpp a partir de la versión b13681 y aplicaciones construidas sobre él (LM Studio, por ejemplo); servidor HTTP de llama-server con `--jinja` y opción `-ctk q8_0 -ctv q8_0` para almacenar el contexto en 8 bits (ahorra ~0,65 GB con 64K).
- No hay pruebas de velocidad publicadas en Metal ni en DGX Spark.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; el autor únicamente compara la versión GGUF `49G` con la versión de 8 bits del propio Hy4.1-flash (166 GB), mostrando puntuaciones casi idénticas con un tamaño inferior a un tercio.

## Limitaciones y advertencias

- Solo se han probado llamadas a herramienta simples, no ejecuciones largas de agente; el autor lo advierte explícitamente.
- Las pruebas de velocidad se han realizado exclusivamente en GPU NVIDIA bajo Linux; no hay mediciones en Metal ni en DGX Spark.
- El modelo está entrenado únicamente para inglés y chino; el rendimiento en castellano u otros idiomas es incierto.
- La licencia tencent-hy-license puede imponer restricciones al uso comercial; conviene revisar el archivo LICENSE adjunto antes de desplegarlo en producción.
- La "tabla de conocimiento" Engram requiere 36 GB en el SSD y un lector que acceda al fichero; no es un componente opcional si se quiere reproducir la configuración documentada.
- Las cifras de memoria se han calculado con tarjeta NVIDIA; en Mac pueden variar ligeramente.
- La ventana de 128K resulta demasiado ajustada en un Mac de 64 GB, según las mediciones del autor, por lo que en esos equipos se recomienda contexto de 64K o inferior.
- Existe riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas específicas para esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
