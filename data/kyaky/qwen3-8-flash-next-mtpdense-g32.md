# kyaky/qwen3.8-flash-next-mtpdense-g32

## Resumen

Qwen3.8 Flash-Next MTP-dense (g32) es un checkpoint de servicio derivado del modelo Qwen3.8 Flash-Next, publicado por el usuario kyaky. Se trata de una conversión W4A16-AutoRound-hybrid en la que se ha integrado una cabeza borrador (drafter) MTP densa a tamaño de grupo 32, generada mediante una conversión T80 sobre el modelo base cuantizado `Saren/Qwen3.8-Flash-Next-W4A16-AutoRound-hybrid`. El objetivo no es entrenar un modelo nuevo, sino producir un artefacto listo para montar y servir con decodificación especulativa (MTP=4) bajo la receta de despliegue `qwen3.8-flash-next-gb10-ultrafast` en sistemas GB10 (DGX Spark, sm_121).

El interés práctico del checkpoint radica en que elimina los pasos de descarga del checkpoint fuente y de construcción (`recipe/build/model/build.sh`) dentro de la receta: el repositorio ya contiene exactamente lo que ese script produce, verificado byte a byte frente a una reconstrucción desde cero en un segundo GB10. La receta reporta una mediana de 76,7 tok/s con un solo flujo y 261,2 tok/s agregados con ocho flujos en una DGX Spark, con un incremento del 31,3% en prosa china gracias a un vocabulario borrador con un 39,5% de caracteres Han.

Es un artefacto de nicho, orientado a un hardware concreto (GB10) y a una pila de servicio concreta (vLLM con la cadena de imágenes de la receta), no un modelo de propósito general para descarga y uso inmediato en cualquier entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza MTP (multi-token prediction) densa; cuantización W4A16-AutoRound-hybrid |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (W4A16), GPTQ/AutoRound-hybrid; tabla PLE auxiliar en FP8 |
| Idiomas soportados | No disponibles (el vocabulario borrador incluye un 39,5% de caracteres Han, con mejora medida en prosa china) |
| Licencia | Qwen (`license: other`, `license_name: qwen`) |
| Formato de pesos | safetensors (67 shards base + `model_extra_tensors.safetensors` + `model.safetensors.index.json`) |

Otros datos del repositorio: tamaño de 75,2 GB (unos 70 GiB según la model card), 10 descargas, 0 likes, creado el 2026-10-16 y actualizado el 2026-12-16. Modelo base declarado: `Saren/Qwen3.8-Flash-Next-W4A16-AutoRound-hybrid`. Linaje citado en la model card: `Qwen/Qwen3.8-Flash-Next` como base, cuantizado desde `Intel/Qwen3.8-Flash-Next-W4A16-AutoRound` y checkpoint publicado por Saren.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de identificarlo como Qwen3.8 Flash-Next. Lo que sí documenta es el proceso de construcción del artefacto: se parte del checkpoint cuantizado W4A16-AutoRound-hybrid y se le incorpora una cabeza borrador MTP densa a tamaño de grupo 32 mediante una conversión denominada T80. El resultado son 67 shards base idénticos a la revisión fijada `8b82f0b7` del modelo fuente, más un fichero `model_extra_tensors.safetensors` que contiene los tensores adicionales del borrador, y un índice de safetensors actualizado. Una reconstrucción desde cero en un segundo GB10 el 2026-12-15 coincidió byte a byte en todos los ficheros de pesos y en el índice; las únicas diferencias fueron la marca de tiempo de construcción en `config.json` y un campo de reloj en `dense-mtp-build-report.json`.

No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO. La innovación técnica destacable es la decodificación especulativa con MTP=4, ventana de 5 y verificación por bloques, implementada en la línea `v19a-w5` de la receta. El vocabulario del borrador mezcla un 39,5% de caracteres Han, lo que según la model card aporta un +31,3% de rendimiento en prosa china. El servicio requiere además una tabla PLE en FP8 (`Saren/Qwen3.8-Flash-Next-ple-table-fp8`, revisión `50511b0a41aa1d34b8beb7e5d4bb06a0b650dc14`, unos 49 GiB) que se mapea en memoria desde su propio directorio en tiempo de ejecución y no se carga desde este repositorio.

## Capacidades

- Generación de texto autoregresiva mediante un servidor compatible con la API de OpenAI en el puerto 8000, bajo el nombre de modelo `qwen`.
- Decodificación especulativa con cabeza MTP densa (MTP=4, ventana 5, verificación por bloques), que acelera la generación respecto a la decodificación estándar.
- Servicio concurrente: la receta reporta rendimiento agregado con 8 flujos simultáneos.
- Mejora específica en prosa en chino gracias al vocabulario borrador con un 39,5% de caracteres Han (+31,3% medido).
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking), audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia de alta velocidad en DGX Spark o cualquier sistema GB10 (sm_121): el checkpoint está pensado para montarse directamente con el script de lanzamiento `recipe/config/v19a-w5/launch.sh`, saltándose la descarga del checkpoint fuente y la compilación del modelo, lo que reduce el tiempo de puesta en marcha a la descarga de los pesos y de la tabla PLE.
- Despliegue de API compatible con OpenAI para aplicaciones internas: el servidor expone el puerto 8000 con el nombre de modelo `qwen`, de modo que cualquier cliente OpenAI puede apuntar a él sin cambios de código.
- Cargas de trabajo con muchos flujos concurrentes: con 8 flujos la receta mide 261,2 tok/s agregados (265,9 tok/s de pico), adecuado para servir a varios usuarios o procesos simultáneos desde un único GB10.
- Generación de texto en chino: el vocabulario borrador con un 39,5% de caracteres Han aporta un +31,3% en prosa china, por lo que es la configuración preferente dentro de esta receta para contenido en ese idioma.
- Reproducibilidad y auditoría de despliegues: al estar el artefacto verificado byte a byte frente a una reconstrucción desde cero, encaja en entornos donde se exige trazabilidad de los pesos servidos y comparación con una compilación de referencia.
- Integración en pipelines de agentes de código: la receta incluye una ruta de configuración para agentes de programación (coding-agent setup path) descrita en su README, aunque las capacidades concretas de código del modelo no se detallan en la información disponible.
- Evaluación comparativa de decodificación especulativa: el repositorio de la receta publica la metodología y los datos brutos por ronda, lo que permite usar este checkpoint como referencia reproducible para medir el efecto de MTP=4 frente a decodificación sin borrador.

## Benchmarks y rendimiento

Rendimiento medido en una DGX Spark con la línea `v19a-w5` de la receta (MTP=4, ventana 5, verificación por bloques) sobre la carga de trabajo "copy-heavy":

| Flujos | Mediana | Pico |
|---|---|---|
| 1 | 76,7 tok/s | 76,8 tok/s |
| 8 (agregado) | 261,2 tok/s | 265,9 tok/s |

Una repetición independiente en un segundo GB10 midió medianas de 77,66 tok/s (N=1) y 263,35 tok/s (N=8). El vocabulario borrador con un 39,5% de caracteres Han aporta un +31,3% en prosa china. La metodología y los datos brutos por ronda están en el repositorio de GitHub de la receta.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint ocupa unos 70 GiB (75,2 GB en el repositorio) y requiere además la tabla PLE en FP8, de unos 49 GiB, mapeada en memoria desde su propio directorio. En total, el despliegue necesita del orden de 119 GiB de espacio accesible.
- GPU recomendadas: DGX Spark u otro sistema GB10 (sm_121). No se documentan otros aceleradores compatibles.
- GPU de consumo: no disponible; no hay indicación de que el checkpoint quepa o funcione en GPUs de consumo.
- Opciones de despliegue: vLLM dentro de la cadena de imágenes construida por `recipe/build/image/build-chain.sh`, lanzada con `recipe/config/v19a-w5/launch.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 76,7 tok/s de mediana con un flujo y 261,2 tok/s agregados con ocho flujos en una DGX Spark; 77,66 y 263,35 tok/s respectivamente en una segunda unidad GB10. No se reportan latencias por petición.
- Dependencias de servicio: cadena de imágenes de contenedor de la receta y descarga previa de la tabla PLE en la revisión `50511b0a41aa1d34b8beb7e5d4bb06a0b650dc14`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyaky/qwen3.8-flash-next-mtpdense-g32 | No disponible | No disponible | 76,7 tok/s (N=1), 261,2 tok/s (N=8) en DGX Spark | Qwen | Hugging Face, 10 descargas |
| Saren/Qwen3.8-Flash-Next-W4A16-AutoRound-hybrid | No disponible | No disponible | No disponible | Qwen | Hugging Face (modelo base de este checkpoint) |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | No disponible | No disponible | No disponible | Qwen | Hugging Face (origen de la cuantización) |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Qwen | Hugging Face (modelo base original) |

La comparativa se limita a la línea de linaje declarada en la model card; no se dispone de datos de parámetros, contexto ni rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de servicio específico: está construido para GB10 (sm_121) y para la cadena de imágenes de la receta; no hay garantía de funcionamiento en otras GPUs o con otras pilas de inferencia.
- Dependencia externa obligatoria: sin la tabla PLE en FP8 (`Saren/Qwen3.8-Flash-Next-ple-table-fp8`, revisión fijada) el checkpoint no se puede servir; no está incluida en este repositorio.
- Licencia Qwen con términos de MAU e ingresos: la model card advierte explícitamente de revisar las condiciones de usuarios activos mensuales e ingresos antes de un uso en producción.
- Es un derivado cuantizado a 4 bits (W4A16): no se han publicado evaluaciones de la pérdida de calidad frente al modelo base sin cuantizar.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones de fiabilidad.
- Idiomas: no se declara una lista de idiomas soportados; solo hay evidencia de una mejora medida en prosa china por el vocabulario borrador.
- Longitud de contexto: no disponible, por lo que no se puede planificar su uso en tareas de contexto largo.
- Madurez y adopción: 10 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y de nicho, sin comunidad consolidada.
- Los benchmarks publicados miden velocidad de decodificación sobre una carga "copy-heavy", no calidad de las respuestas; no deben interpretarse como una evaluación de capacidades.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/kyaky/qwen3.8-flash-next-mtpdense-g32
- Repositorio de la receta: https://github.com/kyaky/qwen3.8-flash-next-gb10-ultrafast
- Modelo base cuantizado: https://huggingface.co/Saren/Qwen3.8-Flash-Next-W4A16-AutoRound-hybrid
- Tabla PLE en FP8: https://huggingface.co/Saren/Qwen3.8-Flash-Next-ple-table-fp8 (revisión `50511b0a41aa1d34b8beb7e5d4bb06a0b650dc14`)
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Origen de la cuantización: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
