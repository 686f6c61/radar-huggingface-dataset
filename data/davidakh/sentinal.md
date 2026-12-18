# DavidAkh/Sentinal

## Resumen

Sentinal es un modelo de clasificación de texto de 5,2 millones de parámetros desarrollado por David Akhmedbayev (DavidAkh) que monitoriza la salida de comandos de terminal de larga duración y predice su estado actual: sano (Healthy), fallando (Failing) o atascado (Stuck), junto con una estimación aproximada del tiempo restante (ETA). Está diseñado para ejecutarse en local, con una latencia de unos 10,5 ms por comprobación en una Apple M2 Max, lo que permite evaluar cada panel de terminal activo cada segundo en un portátil.

El modelo aborda un problema concreto de los flujos de trabajo de CI/CD y de los agentes que ejecutan comandos: detectar pronto que un build o una instalación está fallando o bloqueado sin recurrir a búsquedas de palabras clave, que generan falsos positivos. Es relevante porque combina un tamaño muy reducido (5,2M parámetros) con una ventana de 1.024 bytes y tres señales temporales (tiempo transcurrido, ventana de salida reciente y tiempo desde la última salida), lo que lo hace viable para monitorización continua en el propio dispositivo.

La arquitectura es un transformer byte-level de 6 bloques con anchura 256, entrenado en dos fases: preentrenamiento enmascarado de bytes sobre 6,5 millones de ventanas de terminal procedentes de trayectorias de agentes, y ajuste fino sobre unas 140.000 ejecuciones de GitHub Actions. La licencia es CC BY-SA 4.0, heredada del conjunto de datos de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-level (6 bloques, anchura 256, 4 cabezas, MLP 1024, pre-LayerNorm) |
| Parametros totales | 5.194.500 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 bytes (ventana de salida UTF-8) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch / safetensors |
| Entrada adicional | Tres escalares float: elapsed, span, gap |
| Salidas | Probs [B, 3] (healthy, failing, stuck) y eta_seconds [B] |
| Libreria | PyTorch (entrenado con MLX) |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

Sentinal es un transformer byte-level con vocabulario de 256 bytes más padding y embeddings posicionales aprendidos sobre una ventana fija de 1.024 bytes. Consta de 6 bloques transformer con anchura 256, 4 cabezas de atención, MLP de 1.024 y pre-LayerNorm. La representación final combina un mean pooling con la última posición y una proyección de log(1 + elapsed, span, gap) que incorpora las tres señales temporales. Sobre esa representación se aplican dos cabezas: un clasificador de 3 clases y un regresor de log-ETA.

El entrenamiento se realizó en dos fases. Primero, un preentrenamiento con enmascarado de bytes durante 26.000 pasos sobre 6,5 millones de ventanas de terminal construidas a partir de trayectorias de agentes en Nemotron-Terminal-Corpus (NVIDIA, CC BY 4.0) y SWE-ZERO-12M (Apache 2.0). Después, un ajuste fino de 40.000 pasos sobre ventanas extraídas de aproximadamente 140.000 ejecuciones de GitHub Actions del conjunto GHALogs (CC BY-SA 4.0), con etiquetas derivadas del resultado y las marcas de tiempo de cada ejecución. La partición se hizo por repositorio: 90% entrenamiento, 5% validación y 5% test. Todo el entrenamiento se llevó a cabo con MLX en un MacBook Pro con M2 Max.

## Capacidades

- Clasificación de estado de comandos de terminal en tres clases: Healthy, Failing y Stuck, con probabilidades por clase.
- Regresión de ETA aproximada (segundos restantes estimados) para trabajos sanos.
- Procesamiento byte-level, lo que permite manejar salida arbitraria de terminal sin tokenizador específico.
- Detección temprana de errores en logs de build, tests e instalaciones (por ejemplo, errores de enlazador o fallos de compilación).
- Detección de procesos atascados combinada con la regla de silencio (gap ≥ 300 s).
- Ejecución local en el dispositivo, sin envío de datos a servicios externos.
- Integración mediante una API Python sencilla (`Sentinal.from_pretrained` y `check`).
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe más allá del inglés.

## Casos de uso

- Monitorización de builds de CI/CD en tiempo real: el modelo lee los últimos 1.024 bytes de la salida de cada job y clasifica su estado cada segundo, permitiendo abortar builds fallidos antes de que consuman minutos de ejecución, con una tasa de detección de fallos del 85,7% a la tasa de falsos positivos de una búsqueda por palabras clave (8,6%).
- Detección de trabajos atascados en pipelines largos: combinado con la regla de silencio de 5 minutos, reduce los falsos positivos de esa regla del 0,72% al 0,48% manteniendo el 100% de detección en el conjunto de test.
- Paneles de terminal para desarrolladores: una herramienta local que muestre el estado y el ETA de cada pestaña de terminal abierta, con una latencia de 10,5 ms por comprobación en M2 Max.
- Supervisión de agentes que ejecutan comandos: al estar entrenado con trayectorias de agentes (Nemotron-Terminal-Corpus y SWE-ZERO-12M), puede señalar cuándo una sesión de agente está fallando o bloqueada para que el orquestador decida reintentar o cancelar.
- Estimación de tiempos de finalización en tareas de instalación o test: el ETA, presentado como rango (eta/2 a eta×2), permite dar al usuario una previsión razonable; el 41% de las estimaciones en trabajos sanos caen dentro de un factor 2 del valor real, frente al 20-21% de la línea base.
- Filtrado de logs para alertas: usar la probabilidad de Failing como señal de alerta en sistemas de monitorización existentes, ajustando el umbral según la tolerancia a falsos positivos (al 1% de falsos positivos detecta el 63% de los fallos).
- Ejecución en entornos con requisitos de privacidad: al procesar los logs localmente y no enviar nada fuera, es adecuado para máquinas con salidas que puedan contener secretos.

## Benchmarks y rendimiento

Conjunto de test formado por repositorios nunca vistos en entrenamiento.

| Metrica | Sentinal | Baseline |
|---|---|---|
| Failing detectado a la tasa de falsos positivos de la búsqueda por palabras clave (8,6%) | 85,7% | 73,2% (keyword search) |
| Failing detectado con ~1% de falsos positivos | 63% | No disponible |
| AUROC failing | 0,960 | No disponible |
| AUROC stuck | 0,9985 | No disponible |
| Stuck: silencio ≥ 5 min y Sentinal de acuerdo, falsos positivos | 0,48% (100% detectados) | 0,72% (regla de silencio sola) |
| ETA dentro de un factor 2 del valor real (trabajos sanos) | 41% (mediana 2,55x de desviación) | 20-21% (mediana 5,6-6,1x de desviación) |
| Latencia por comprobación | ~10,5 ms en Apple M2 Max Neural Engine | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (5,2M parámetros); no se han publicado cifras de cuantización.
- GPU recomendadas: no se especifican; el modelo se entrenó y evaluó en Apple M2 Max usando MLX y Neural Engine.
- Cabe holgadamente en cualquier GPU de consumo, e incluso en CPU, dado su tamaño.
- Opciones de despliegue: PyTorch con safetensors y huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10,5 ms por comprobación en Apple M2 Max Neural Engine; no hay datos de throughput en otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único baseline reportado es una búsqueda por palabras clave (keyword search) y una regla de silencio, cuyos resultados se recogen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinal | 5,2M | 1.024 bytes | Clasificación de estado de terminal + ETA | CC BY-SA 4.0 | Hugging Face |
| Keyword search (baseline) | No aplica | No aplica | Detección de fallos por palabras clave | No aplica | No aplica |
| Regla de silencio (baseline) | No aplica | No aplica | Detección de atascos por inactividad | No aplica | No aplica |

## Limitaciones y advertencias

- Entrenado con logs de CI y sesiones de terminal de agentes; funciona mejor en builds, tests e instalaciones. Los programas interactivos y las TUI a pantalla completa quedan fuera de alcance.
- El conjunto de test contiene solo unos 23 trabajos atascados, por lo que los resultados de Stuck deben considerarse prometedores pero no probados.
- El ETA es aproximado; se recomienda mostrarlo como rango (eta/2 a eta×2).
- La clase Stuck está parcialmente definida por el silencio; la afirmación es que Sentinal reduce los falsos positivos de la regla de silencio, no que detecte atascos por sí solo. Solo debe confiarse en Stuck cuando gap ≥ 300 s.
- Las etiquetas describen el estado actual, no el resultado final: Failing significa que ya ha aparecido un error.
- La salida puede contener secretos; el modelo se ejecuta localmente y no envía nada, pero hay que tenerlo en cuenta si se registran sus entradas.
- Licencia CC BY-SA 4.0: impone atribución y compartir igual, lo que puede condicionar el uso comercial y la redistribución de derivados.
- Solo soporta inglés y una ventana de 1.024 bytes, insuficiente para logs con contexto más amplio.
- No se han publicado datos de cuantización ni de despliegue en GPUs convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAkh/Sentinal
- Dataset Nemotron-Terminal-Corpus: https://huggingface.co/datasets/nvidia/Nemotron-Terminal-Corpus
- Dataset SWE-ZERO-12M trajectories: https://huggingface.co/datasets/AlienKevin/SWE-ZERO-12M-trajectories
- Dataset GHALogs: https://zenodo.org/records/10154920
- Web del autor: https://akhmedbayev.com
- GitHub del autor: https://github.com/davidakh
