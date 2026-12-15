# DavidAkh/Sentinal

## Resumen

Sentinal es un modelo de clasificación de texto de 5,2 millones de parámetros desarrollado por David Akhmedbayev (DavidAkh) que supervisa comandos de terminal de larga duración y determina si su estado actual es Healthy, Failing o Stuck, además de estimar un ETA aproximado. Está diseñado para leer únicamente los últimos 1.024 bytes de salida junto con tres métricas temporales (tiempo transcurrido, duración cubierta por la salida reciente y tiempo desde la última salida nueva), lo que lo hace lo bastante pequeño para comprobar cada panel de terminal activo cada segundo en un portátil.

El modelo emplea una arquitectura transformer a nivel de byte con 6 bloques, anchura 256, 4 cabezas de atención y MLP de 1.024, con embeddings posicionales aprendidos y una ventana de 1.024 bytes. Se entrenó en dos fases: preentrenamiento con enmascaramiento de bytes sobre 6,5 millones de ventanas de terminal extraídas de trayectorias de agentes en Nemotron-Terminal-Corpus y SWE-ZERO-12M, y ajuste fino sobre unas 140.000 ejecuciones de GitHub Actions del dataset GHALogs.

Su relevancia radica en que aborda un problema práctico de los flujos de CI y de los agentes autónomos que ejecutan comandos: detectar fallos y bloqueos en tiempo real sin depender de búsquedas de palabras clave, que generan falsos positivos. Al ser un modelo on-device de 5,2M de parámetros, puede ejecutarse localmente sin enviar datos a servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de byte, 6 bloques, anchura 256, 4 cabezas, MLP 1.024, pre-LayerNorm |
| Parametros totales | 5,2 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 bytes UTF-8 de salida de terminal |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (libreria PyTorch; entrenado con MLX) |

## Arquitectura y entrenamiento

Sentinal es un transformer a nivel de byte con vocabulario de 256 bytes más padding, embeddings posicionales aprendidos y una ventana fija de 1.024 bytes. La representación de entrada combina un mean pooling y la última posición con una proyección de log(1 + elapsed, span, gap), es decir, de las tres variables temporales. Sobre esa representación se montan dos cabezas: un clasificador de tres clases (healthy, failing, stuck) y un regresor log-ETA.

El entrenamiento consta de dos fases. La primera es un preentrenamiento con enmascaramiento de bytes durante 26.000 pasos sobre 6,5 millones de ventanas de terminal construidas a partir de trayectorias de agentes en Nemotron-Terminal-Corpus (NVIDIA, CC BY 4.0) y SWE-ZERO-12M (Apache 2.0). La segunda es un ajuste fino de 40.000 pasos sobre ventanas extraídas de aproximadamente 140.000 ejecuciones de GitHub Actions del dataset GHALogs (CC BY-SA 4.0), con etiquetas derivadas del resultado y las marcas de tiempo de cada ejecución y una partición por repositorio (90% entrenamiento, 5% validación, 5% test). Todo el entrenamiento se realizó con MLX en un MacBook Pro con chip M2 Max.

## Capacidades

- Clasificación de estado de un comando de terminal en tres clases: Healthy, Failing y Stuck.
- Detección de errores en la salida reciente (Failing) con menor tasa de falsos positivos que una búsqueda por palabras clave.
- Detección de bloqueos (Stuck) definidos por silencio de 5 minutos o más, refinando la regla de silencio para reducir falsos positivos.
- Estimación de tiempo restante (ETA) mediante una cabeza de regresión log-ETA.
- Procesamiento a nivel de byte, lo que permite manejar salidas con caracteres arbitrarios, códigos de escape y binarios sin tokenizador.
- Inferencia on-device: no envía datos a ningún servicio externo.
- Soporte de procesamiento por lotes (tensores con dimensión B).
- No dispone de generación de texto, tool calling, capacidades multimodales ni razonamiento multi-paso.

## Casos de uso

- Supervisión de pipelines de CI en tiempo real: integrar Sentinal en un runner o en un panel de control para clasificar cada trabajo en ejecución cada segundo y alertar de fallos antes de que termine el proceso, aprovechando su coste computacional mínimo (unos 10,5 ms por comprobación en Neural Engine de M2 Max).
- Detección temprana de fallos de compilación: en trabajos de build, el modelo identifica errores como "error: linker `cc` not found" en la salida reciente y marca el estado como Failing, permitiendo cancelar el trabajo antes de agotar el tiempo asignado.
- Gestión de trabajos bloqueados en agentes autónomos: cuando un agente ejecuta comandos de terminal y no produce salida durante 5 minutos o más, Sentinal confirma o descarta el bloqueo, reduciendo los falsos positivos de la regla de silencio (0,48% frente a 0,72%).
- Estimación de tiempos de finalización en paneles de operaciones: mostrar un rango de ETA (eta/2 a eta×2) para trabajos saludables, con una precisión dentro de 2x en el 41% de los casos y una mediana de desviación de 2,55x, frente al 20-21% de la línea base.
- Monitorización local de sesiones de desarrollo: al ejecutarse en el portátil del desarrollador, puede vigilar todos los paneles de terminal abiertos sin exponer la salida a terceros, algo relevante cuando los logs contienen secretos.
- Filtrado de alertas en sistemas de observabilidad de logs: usar la probabilidad de Failing como señal para priorizar alertas y descartar falsos positivos generados por coincidencias de palabras clave en salidas de tests o instalaciones.
- Análisis posterior de ejecuciones de GitHub Actions: aplicar el modelo sobre logs almacenados de GHALogs para etiquetar estados intermedios y construir series temporales de salud de los trabajos.

## Benchmarks y rendimiento

Conjunto de test formado por repositorios nunca vistos en entrenamiento.

| Metrica | Sentinal | Baseline |
|---|---|---|
| Failing detectado a la tasa de falsos positivos de la busqueda por palabras clave (8,6%) | 85,7% | 73,2% (busqueda por palabras clave) |
| Failing detectado con ~1% de falsos positivos | 63% | No disponible |
| AUROC failing / stuck | 0,960 / 0,9985 | No disponible |
| Stuck: silencio >= 5 min y Sentinal de acuerdo, falsos positivos | 0,48% (100% detectados) | 0,72% (regla de silencio sola) |
| ETA dentro de 2x del valor real (trabajos saludables) | 41% (mediana 2,55x de desviacion) | 20-21% (mediana 5,6-6,1x de desviacion) |

Velocidad: aproximadamente 10,5 ms por comprobacion en el Neural Engine de un Apple M2 Max.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,2 millones de parametros en precision completa (FP32) los pesos ocupan aproximadamente 21 MB, y en FP16 unos 10,4 MB, mas el estado de activaciones para la ventana de 1.024 bytes.
- GPU recomendadas: no se especifican; el autor reporta ejecucion en el Neural Engine de un Apple M2 Max a unos 10,5 ms por comprobacion.
- Cabe en cualquier GPU de consumo e incluso en CPU: el tamano de 5,2M de parametros lo permite en tarjetas integradas y en portatiles sin GPU dedicada.
- Opciones de despliegue: PyTorch (libreria declarada) y safetensors; el entrenamiento se realizo con MLX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: unos 10,5 ms por comprobacion en M2 Max Neural Engine; no se reportan cifras de throughput por lotes.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada. La linea base incluida en la model card es una busqueda por palabras clave (keyword search), no un modelo de aprendizaje automatico, con los resultados recogidos en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinal | 5,2M | 1.024 bytes | Failing 85,7% a 8,6% FPR; AUROC 0,960/0,9985 | CC BY-SA 4.0 | Hugging Face (DavidAkh/Sentinal) |
| Busqueda por palabras clave (baseline) | No aplica | No aplica | Failing 73,2% a 8,6% FPR | No aplica | No aplica |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre logs de CI y sesiones de terminal de agentes; funciona mejor en builds, tests e instalaciones. Los programas interactivos y las TUI a pantalla completa quedan fuera del alcance.
- El conjunto de test contiene solo unos 23 trabajos bloqueados, por lo que los resultados de Stuck deben considerarse prometedores pero no probados.
- El ETA es aproximado; se recomienda mostrarlo como rango (eta/2 a eta×2).
- Stuck esta parcialmente definido por el silencio: la afirmacion del modelo es que reduce los falsos positivos de la regla de silencio, no que detecte bloqueos por si solo. Solo debe confiarse en Stuck cuando `gap` sea 300 o mayor.
- Las etiquetas describen el estado actual, no el resultado final; Failing indica que ha aparecido un error.
- La salida de terminal puede contener secretos. Sentinal se ejecuta localmente y no envia nada, pero conviene tenerlo en cuenta si se registran sus entradas.
- Restriccion de licencia: CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial y distribucion de productos derivados.
- Solo soporta ingles.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Sentinal
- Dataset Nemotron-Terminal-Corpus: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Dataset SWE-ZERO-12M: https://huggingface.co/datasets/AlienKevin/SWE-ZERO-12M-trajectories
- Dataset GHALogs: https://zenodo.org/records/10154920
- Web del autor: https://davidakh.com
- GitHub del autor: https://github.com/davidakh
