# linroex/o11y-1-flash-MLX

## Resumen

O11y-1 Flash MLX es un conjunto de cuantizaciones en formato MLX del modelo Grafana Labs O11y-1 Flash, publicadas por el usuario linroex. Se trata de una conversión preliminar pensada para ejecutar el modelo base en hardware Apple Silicon mediante la librería MLX, ofreciendo tres variantes de precisión mixta (2, 4 y 8 bits) que reducen el peso original desde los 59,4 GB del repositorio hasta los 11,83 GB de la variante más agresiva. El modelo base está orientado a tareas de observabilidad, según indican las etiquetas del repositorio.

La relevancia de esta publicación es práctica: permite a desarrolladores que trabajan en Mac con chip Apple probar O11y-1 Flash sin depender de GPUs NVIDIA ni de infraestructura en la nube. Las cuantizaciones se distribuyen como directorios independientes (`oQ2e/`, `oQ4e/`, `oQ8e/`) que deben descargarse por separado, ya que la carga directa desde el ID del repositorio puede fallar al esperar los ficheros en la raíz.

El autor advierte que se trata de un lanzamiento preliminar: la evaluación oficial completa de 64 tareas con tres intentos no ha finalizado, y las validaciones de visión, MTP y tool calling están pendientes. Los datos de fidelidad publicados (KL medio y coincidencia de token superior frente a BF16) son métricas de texto sobre WikiText-2, no medidas de precisión en tareas de observabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Grafana Labs O11y-1 Flash; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la medicion de KL uso contexto 512 y 8192 posiciones puntuadas) |
| Tipos de cuantizacion | 2 bits mixto (oQ2e), 4 bits mixto (oQ4e), 8 bits (oQ8e) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado |
| Tamano del repositorio | 59,4 GB (incluye las tres variantes) |
| Tamano por variante | oQ2e: 11,83 GB; oQ4e: 17,52 GB; oQ8e: 30,00 GB |
| Modelo base | grafanalabs/o11y-1-flash (revision `fa9d1604b16a9f6bbbca0604132d75925a3a186c`) |
| Libreria | mlx |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base O11y-1 Flash en la documentacion proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de parametros o de tokens de entrenamiento. El nombre y las etiquetas sugieren un modelo especializado en observabilidad (telemetria, metricas, logs), pero no se aportan detalles sobre la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO.

Lo que si esta documentado es el proceso de conversion a MLX. Las tres variantes emplean cuantizacion de precision mixta (salvo la de 8 bits, que es uniforme) y se evaluaron frente al modelo original en BF16 usando las primeras 32 particiones del test raw de WikiText-2, con contexto 512 y 8192 posiciones puntuadas. La herramienta `mlx-kld` empleada requiere formalmente Python 3.14 o superior, aunque la medicion se ejecuto sobre Python 3.13, por lo que los resultados son preliminares. El autor senala ademas que existe un `REPORT.md` con detalles de conversion, comparaciones con GGUF y compatibilidad de runtime.

## Capacidades

- Generacion de texto: las tres variantes devolvieron respuestas de texto cortas en MLX-Serve v26.11.4 y oMLX v0.8.6rc2, segun el autor.
- Tareas de observabilidad: el modelo base esta etiquetado como especializado en observabilidad; una prueba de la variante oQ4e supero la tarea oficial `query-cpu-metrics` en oMLX y MLX-Serve con el timeout del agente extendido a 1800 segundos.
- Tool calling: validacion pendiente segun la model card.
- Vision: validacion pendiente segun la model card.
- MTP (multi-token prediction): validacion pendiente segun la model card.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Analisis de metricas en local sobre Mac: un ingeniero de fiabilidad puede cargar la variante oQ4e (17,52 GB) en un Mac con memoria unificada suficiente y consultar metricas de CPU o series temporales sin enviar telemetria a un servicio externo, lo que resulta adecuado por la especializacion del modelo base en observabilidad.
- Prototipado de agentes de observabilidad en Apple Silicon: la variante oQ8e (30 GB) preserva mejor la fidelidad frente a BF16 (98,462 % de coincidencia de token superior) y sirve para validar flujos de agente antes de desplegar en infraestructura con GPU, ya que el autor confirmo que la tarea `query-cpu-metrics` pasa en oMLX y MLX-Serve.
- Experimentacion con cuantizacion agresiva: la variante oQ2e (11,83 GB) permite estudiar el degradado de calidad en un modelo de observabilidad, con un KL medio de 0,168950 frente a BF16, util para decidir el punto de equilibrio entre memoria y fidelidad.
- Investigacion sobre conversion MLX: el repositorio incluye un `REPORT.md` con detalles de conversion y comparaciones con GGUF, lo que lo convierte en material de referencia para quienes convierten modelos a MLX.
- Evaluacion comparativa de runtimes: al haberse probado en MLX-Serve y oMLX, el modelo sirve para comparar el comportamiento de ambos runtimes con el mismo artefacto cuantizado.
- Despliegue de bajo coste en estaciones de trabajo Mac: la variante oQ4e cabe en equipos con memoria unificada de 32 GB o mas, lo que permite montar un asistente de diagnostico de infraestructura sin GPU dedicada.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de cuantizacion frente al modelo BF16, no resultados de tareas estandar:

| Variante | Cuantizacion | Tamano | KL medio vs BF16 | Coincidencia token superior |
|---|---|---:|---:|---:|
| oQ2e | Mixta, base 2 bits | 11,83 GB | 0,168950 | 83,240 % |
| oQ4e | Mixta, base 4 bits | 17,52 GB | 0,016341 | 94,165 % |
| oQ8e | 8 bits | 30,00 GB | 0,000935 | 98,462 % |

Estas cifras se obtuvieron sobre las primeras 32 particiones del test raw de WikiText-2, con contexto 512 y 8192 posiciones puntuadas. El autor advierte explicitamente que no miden respuestas identicas ni la precision en tareas de observabilidad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: la variante oQ2e requiere aproximadamente 12 GB, la oQ4e unos 18 GB y la oQ8e unos 30 GB de memoria unificada, a los que hay que sumar el margen para el contexto y el runtime.
- Hardware objetivo: chips Apple Silicon (serie M) con memoria unificada suficiente; MLX no se ejecuta en GPUs NVIDIA ni en CPU x86 convencional.
- GPU dedicadas: no aplica; este artefacto esta pensado para MLX. Para A100, H100 o RTX 4090 habria que usar los pesos originales en BF16 o conversiones GGUF.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o mas para oQ2e, 24-32 GB para oQ4e y 36 GB o mas para oQ8e.
- Despliegue: `mlx_lm.generate` y runtimes compatibles como MLX-Serve v26.11.4 y oMLX v0.8.6rc2, ambos verificados por el autor.
- Latencia y throughput: no disponibles.
- Nota de descarga: conviene bajar el subdirectorio deseado con `hf download linroex/o11y-1-flash-MLX --include 'oQ4e/*' --local-dir ./o11y-1-flash-MLX` y apuntar el runtime a esa ruta local, ya que la carga directa por ID de repositorio puede esperar los ficheros en la raiz.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, las tres variantes del propio repositorio se pueden comparar entre si:

| Variante | Tamano | KL medio | Coincidencia token superior | Uso recomendado |
|---|---:|---:|---:|---|
| oQ2e | 11,83 GB | 0,168950 | 83,240 % | Pruebas con memoria muy limitada |
| oQ4e | 17,52 GB | 0,016341 | 94,165 % | Equilibrio memoria/fidelidad |
| oQ8e | 30,00 GB | 0,000935 | 98,462 % | Maxima fidelidad en Mac de gama alta |

## Limitaciones y advertencias

- Lanzamiento preliminar: la evaluacion oficial completa de 64 tareas con tres intentos no ha finalizado; los resultados de tareas son pruebas aisladas, no un Pass³.
- Metricas de fidelidad limitadas: el KL y la coincidencia de token se midieron solo sobre WikiText-2 y no reflejan la precision en tareas de observabilidad.
- Validacion incompleta: vision, MTP y tool calling siguen pendientes de validacion segun el autor.
- Herramienta de medicion: `mlx-kld` requiere Python 3.14 o superior, pero la medicion se ejecuto en Python 3.13, por lo que las cifras son provisionales.
- Plataforma: al ser pesos MLX, no son directamente utilizables en ecosistemas CUDA, vLLM o llama.cpp; para esos entornos hay que recurrir al modelo base o a otras conversiones.
- Idiomas: no se documenta que idiomas soporta el modelo base.
- Sesgos y alucinacion: no se aporta informacion especifica; se aplican los riesgos habituales de un modelo de lenguaje, agravados en la variante de 2 bits por la perdida de fidelidad (83,240 % de coincidencia de token superior).
- Licencia: Apache 2.0 permite uso comercial, pero cada variante incluye la licencia y atribucion originales, que conviene revisar junto con las condiciones del modelo base.
- Descarga: cargar directamente por ID de repositorio puede fallar; es necesario descargar el subdirectorio de la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linroex/o11y-1-flash-MLX
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Informe de conversion: REPORT.md dentro del repositorio
- Model cards y reportes por variante: directorios `oQ2e/`, `oQ4e/` y `oQ8e/` del repositorio
