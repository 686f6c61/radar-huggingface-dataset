# anonymous2paper/SketchLoRA-Qwen3.5-9B-MATH

## Resumen

SketchLoRA-Qwen3.5-9B-MATH es un conjunto de pesos publicados de forma anonima para una submission en revision doble ciega a ICML 2027. No es un modelo completo, sino una posterior bayesiana de adaptadores LoRA de rango 40 sobre el modelo base Qwen/Qwen3.5-9B, ajustada para razonamiento matematico de multiples pasos sobre el conjunto de datos MATH. La release contiene tres posteriores, uno por semilla de entrenamiento (semillas 1, 2 y 3), cada uno de aproximadamente 21,5 MB en formato safetensors, y cada muestra de la posterior se materializa como un adaptador LoRA estandar que un motor de inferencia sin modificar como vLLM puede servir.

El objetivo del trabajo es la estimacion de incertidumbre y la calibracion en tareas de razonamiento: en lugar de un unico adaptador determinista, se muestrean multiples adaptadores que admiten decodificacion especulativa o generacion de multiples soluciones para agregar predicciones y medir confianza. El modelo esta pensado para evaluar en MATH-500, GSM8K y BBH con 8 muestras de pesos, cada una usada para una solucion completa.

La relevancia ahora es metodologica: los adaptadores anonimizados permiten reproducir el pipeline (exportacion de adaptadores y servicio en vLLM) sin requerir acceso a los datos privados del autor, y el repositorio tiene 0 descargas y 0 likes, por lo que es material de investigacion muy reciente e inmaduro para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 40) sobre Qwen/Qwen3.5-9B, con posterior bayesiana (SketchLoRA) que almacena variables inducidoras |
| Parametros totales | No disponible. El adaptador contiene cinco tensores por capa adaptada (z_col, _d_col, inducing_mean, _inducing_sd, _lambda); no se publica el recuento de adaptadores |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (la del modelo base Qwen3.5-9B no se detalla en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (posterior); exportable a adaptadores LoRA para vLLM |

## Arquitectura y entrenamiento

SketchLoRA es un esquema de inferencia bayesiana aplicada a adaptadores de bajo rango. El archivo de posterior contiene, por cada capa adaptada, cinco tensores: los puntos de entrada inducidora z_col, sus escalas _d_col, la media y desviacion tipica de las variables inducidoras (inducing_mean y _inducing_sd, denominados en la model card como _inducing_mean y _inducing_sd) y la escala de ruido _lambda. El rango de cada adaptador es 40, lo que permite que cada muestra posterior sea un LoRA estandar interpretable por vLLM sin modificar el motor.

El entrenamiento se realizo sobre el conjunto MATH (razonamiento matematico multi-paso) y se conserva el checkpoint con menor NLL de validacion por semilla. Las semillas 1 y 2 llegan al paso 1440; la semilla 3 se detiene en el paso 1080. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de RLHF o DPO. El flujo de uso documentado exige clonar el repositorio SketchLoRA, instalar dependencias, descargar los pesos de Hugging Face y ejecutar scripts especificos (export_adapters.py, serve_vllm.py y generate.py) para muestrear y servir 16 adaptadores o evaluar con 8 muestras en MODE per_seq.

## Capacidades

- Razonamiento matematico de multiples pasos sobre problemas tipo MATH, evaluable en MATH-500 y GSM8K.
- Estimacion de incertidumbre: las muestras de la posterior ofrecen una distribucion de soluciones que permite medir calibracion y agregar respuestas.
- Generacion de multiples soluciones por problema mediante muestreo de pesos o de cadenas (modo per_seq).
- Razonamiento de sentido comun y tareas complejas de razonamiento multietapa (mencionado BBH como benchmark objetivo).
- Exportacion de adaptadores LoRA compatibles con vLLM para servir en produccion o investigacion.
- Reproducibilidad mediante semillas explicitas y checkpoint por NLL.
- No se documentan capacidades de tool calling, agentes, vision o audio.

## Casos de uso

- Evaluacion de calibracion en matematicas competitivas: usar las 8 muestras de pesos por solucion para estimar la probabilidad de acierto en MATH-500 y comparar con la correccion real, lo que permite construir curvas de fiabilidad y detectar sobreconfianza.
- Escalado de inferencia con ensembles: servir 16 adaptadores en vLLM y agregar predicciones para problemas de GSM8K donde un unico LoRA puede fallar en pasos intermedios, reduciendo errores estocasticos.
- Validacion de tecnicas de decodificacion especulativa: los adaptadores de rango 40 sirven para probar metodos de muestreo de pesos en motores de inferencia estandar sin cambios de codigo.
- Reproduccion de resultados de investigacion: con el repositorio SketchLoRA y los tres seeds publicados se puede validar la estabilidad del entrenamiento entre 1440 y 1080 pasos.
- Filtrado activo de soluciones: en un pipeline de datos, generar varias soluciones por problema matematico y seleccionar por confianza estimada antes de entrenar un modelo mayor.
- Investigacion en deteccion de alucinacion: comparar la dispersion entre adaptadores como indicador de incertidumbre en tareas BBH, donde el modelo debe justificar razonamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo se evalua en MATH-500, GSM8K y BBH con 8 muestras de pesos y el modo per_seq, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como LoRA de rango 40 sobre Qwen3.5-9B, la parte adaptada es de 21,5 MB por posterior, pero la huella dominante es el modelo base, cuyo requisito exacto depende de la precision y cuantizacion no documentadas.
- GPU recomendadas: no especificadas; vLLM es el motor citado y puede ejecutar modelos 9B en GPUs de centro de datos tiek como A100 o H100.
- Consumer GPU: no confirmado, pero un base de 9B es habitual en RTX 4090 y GPUs de 24 GB con cuantizacion; los adaptadores de 21,5 MB no anaden requisitos relevantes.
- Despliegue: vLLM mediante serve_vllm.py y export_adapters.py; no se indican soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchLoRA-Qwen3.5-9B-MATH | LoRA rank 40 sobre Qwen3.5-9B; adaptador 21,5 MB | No disponible | No publicado | No disponible | Repo anonimo, 0 descargas |
| SketchLoRA-Qwen3.5-9B-MMLU-Pro | LoRA sobre Qwen3.5-9B | No disponible | No publicado | No disponible | Repo anonimo |
| SketchLoRA-Qwen3.6-27B-MMLU-Pro | LoRA sobre Qwen3.6-27B | No disponible | No publicado | No disponible | Repo anonimo |
| SketchLoRA-Gemma-4-31B-MMLU-Pro | LoRA sobre Gemma-4-31B | No disponible | No publicado | No disponible | Repo anonimo |

No se dispone de comparativa cuantitativa con adaptadores LoRA estandar en MATH por falta de resultados publicados.

## Limitaciones y advertencias

- Modelo anonimo para revision doble ciega (ICML 2027): sin autor, licencia ni garante de soporte; no apto para uso comercial sin aclaracion previa de licencia.
- Licencia no disponible: debe tratarse como uso unicamente de investigacion hasta que el autor la publique.
- Idiomas no declarados: aunque hereda las capacidades de Qwen3.5-9B, el ajuste especifico es matematico y en ingles, segun el conjunto MATH.
- Riesgo de alucinacion en problemas fuera de la distribucion de MATH; la calibracion bayesiana ayuda a detectarlo pero no lo elimina.
- Requiere clonar un repositorio de terceros anonimo y ejecutar scripts de descarga y exportacion; hay que revisar el codigo antes de ejecutarlo en entornos de produccion.
- Los checkpoints tienen pasos distintos (1440 y 1080), por lo que las comparaciones entre semillas no son completamente equivalentes.
- No hay resultados publicados en MATH-500, GSM8K ni BBH; cualquier afirmacion sobre calidad debe verificarse mediante el scrip generate.py.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria que respalde los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MATH
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo: https://github.com/anonymouspaper987/SketchLoRA
- SketchLoRA-Qwen3.5-9B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-MMLU-Pro
- SketchLoRA-Qwen3.6-27B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.6-27B-MMLU-Pro
- SketchLoRA-Gemma-4-31B-MMLU-Pro: https://huggingface.co/anonymous2paper/SketchLoRA-Gemma-4-31B-MMLU-Pro
- SketchLoRA-Qwen3.5-9B-Open-Jev: https://huggingface.co/anonymous2paper/SketchLoRA-Qwen3.5-9B-Open-Jev
